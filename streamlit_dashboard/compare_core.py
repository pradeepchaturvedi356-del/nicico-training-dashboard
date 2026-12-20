# -*- coding: utf-8 -*-
"""
compare_core.py - هسته مقایسهٔ چندسالهٔ آمار آموزش (بدون وابستگی به رابط)

ایدهٔ کلی
  * هر فایل سالانه فقط یک‌بار از اکسل خوانده و به‌صورت «فشرده» در پوشهٔ year_cache ذخیره می‌شود؛
    دفعات بعد در چند ثانیه بارگذاری می‌شود.
  * فایل‌های سال‌های قبل کد خام پایگاه داده دارند (مثلاً وضعیت کلاس = 5) ولی فایل ۱۴۰۵ متن دارد (اختتام).
    کدها هنگام بارگذاری با جدول code_mapping.json به همان متن‌های فایل جدید تبدیل می‌شوند.
  * هر فایل شامل کلاس‌هایی است که در همان سال شروع شده‌اند (هم‌گروه). مقایسه روی همین پایه است.
  * بازهٔ مقایسه به‌صورت «ماه/روز» داده می‌شود و در همهٔ سال‌ها یکسان اعمال می‌شود
    (مثلاً ۰۱/۰۱ تا ۰۷/۱۳ یا فقط مهر).
"""
import hashlib
import json
import os
import re
import tempfile
import time

import numpy as np
import pandas as pd

import report_core as rc

APP_DIR = os.path.dirname(os.path.abspath(__file__))
MAP_FILE = os.path.join(APP_DIR, "code_mapping.json")


def _cache_dir():
    for base in (APP_DIR, tempfile.gettempdir()):
        path = os.path.join(base, "year_cache")
        try:
            os.makedirs(path, exist_ok=True)
            probe = os.path.join(path, ".probe")
            with open(probe, "w") as f:
                f.write("1")
            os.remove(probe)
            return path
        except OSError:
            continue
    return tempfile.gettempdir()


CACHE_DIR = _cache_dir()

# ----------------------------------------------------------------------------
# تقویم شمسی (برای بازه‌ها و محور روز سال)
# ----------------------------------------------------------------------------
MONTH_NAMES = ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور", "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"]
MONTH_DAYS = [31, 31, 31, 31, 31, 31, 30, 30, 30, 30, 30, 30]       # اسفند: ۳۰ (کبیسه) به‌عنوان سقف
_DAYS_BEFORE = [0]
for _d in MONTH_DAYS[:-1]:
    _DAYS_BEFORE.append(_DAYS_BEFORE[-1] + _d)


def parse_md(text):
    """«07/13» ← (7, 13) ؛ در صورت نامعتبر بودن None."""
    t = str(text).strip().translate(rc._DIGIT_FIX)
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})", t)
    if not m:
        return None
    mo, da = int(m.group(1)), int(m.group(2))
    if not (1 <= mo <= 12 and 1 <= da <= 31):
        return None
    return mo, da


def fmt_md(mo, da):
    return f"{mo:02d}/{da:02d}"


def day_of_year(mo, da):
    return _DAYS_BEFORE[mo - 1] + da


def md_label(md):
    p = parse_md(md)
    return f"{p[1]} {MONTH_NAMES[p[0] - 1]}" if p else str(md)


# ----------------------------------------------------------------------------
# تبدیل کدهای فایل‌های قدیمی به متن
# ----------------------------------------------------------------------------
_EVAL_DONE = {"0": "انجام نشده", "1": "انجام شده"}
_EVAL_APPROVED = {"0": "تایید نشده", "1": "تایید شده"}

DEFAULT_CODE_MAP = {
    "وضعیت کلاس": {"1": "برنامه ریزی", "2": "در حال اجرا", "3": "پایان یافته", "4": "لغو شده", "5": "اختتام"},
    "ارزیابی واکنشی": _EVAL_DONE, "ارزیابی یادگیری": _EVAL_DONE, "اثربخشی": _EVAL_DONE,
    "ارزیابی رفتاری": _EVAL_DONE, "ارزیابی نتایج": _EVAL_DONE,
    "وضعیت ارزیابی واکنشی": _EVAL_APPROVED, "وضعیت ارزیابی یادگیری": _EVAL_APPROVED,
    "وضعیت اثربخشی": _EVAL_APPROVED, "وضعیت ارزیابی رفتاری": _EVAL_APPROVED, "وضعیت ارزیابی نتایج": _EVAL_APPROVED,
    "نوع استاد": {"0": "بیرونی", "1": "داخلی شرکت مس"},
    "نوع تخصصی": {"1": "عمومی", "2": "فنی", "3": "مدیریتی"},
    "دوره ویژه": {"594": "مدیران و روسا", "595": "مدیران و روسا", "596": "پیمانکاران", "597": "کارکنان", "598": "سایر کاربران"},
    "نوع اجرا": {"615": "برون سازمانی داخل کشور", "616": "درون سازمانی"},
    "درخواست آموزشی": {"1": "نیازسنجی", "2": "درخواست واحد", "3": "نیاز موردی"},
    "نحوه ورود افراد به کلاس": {"1174": "کسر سنوات", "1179": "خانواده"},
}

# میزان اطمینان تبدیل‌های پیش‌فرض (برای نمایش در جدول تبدیل کدها)
CODE_CONFIDENCE = {
    ("وضعیت کلاس", "1"): "محتمل", ("وضعیت کلاس", "4"): "محتمل",
    ("دوره ویژه", "594"): "ادغام (مدیران/روسا)", ("دوره ویژه", "595"): "ادغام (مدیران/روسا)",
    ("نوع اجرا", "615"): "محتمل", ("نوع اجرا", "616"): "محتمل",
    ("درخواست آموزشی", "1"): "حدسی", ("درخواست آموزشی", "2"): "حدسی", ("درخواست آموزشی", "3"): "حدسی",
    ("نحوه ورود افراد به کلاس", "1174"): "محتمل", ("نحوه ورود افراد به کلاس", "1179"): "محتمل",
    ("نوع تخصصی", "1"): "محتمل", ("نوع تخصصی", "2"): "محتمل", ("نوع تخصصی", "3"): "محتمل",
}

# یکسان‌سازی برچسب‌ها بین سال‌ها (فایل جدید دو مقدار جدا دارد که در فایل‌های قدیمی یک کد مشترک‌اند)
COMPARE_ALIASES = {
    "دوره ویژه": {"مدیران": "مدیران و روسا", "روسا": "مدیران و روسا"},
    "روش آموزش": {"بازآزموزی": "بازآموزی"},
}


def load_code_map():
    """جدول پیش‌فرض + بازنویسی با code_mapping.json (ساختار: {"ستون": {"کد": "متن"}})."""
    merged = {col: dict(m) for col, m in DEFAULT_CODE_MAP.items()}
    try:
        if os.path.exists(MAP_FILE):
            with open(MAP_FILE, "r", encoding="utf-8-sig") as f:
                extra = json.load(f)
            for col, m in extra.items():
                if not isinstance(m, dict):
                    continue
                target = merged.setdefault(rc.normalize_text(col), {})
                for code, text in m.items():
                    text = rc.normalize_text(str(text)) if text is not None else None
                    if isinstance(text, str) and text:
                        target[str(code).strip()] = text
    except Exception:  # noqa: BLE001
        rc.log_error("خطا در خواندن code_mapping.json")
    return merged


def save_code_overrides(overrides):
    """فقط تفاوت با پیش‌فرض را ذخیره می‌کند. overrides: {ستون: {کد: متن}}"""
    clean = {}
    for col, m in overrides.items():
        for code, text in m.items():
            text = rc.normalize_text(str(text)) if text is not None else None
            if isinstance(text, str) and text and DEFAULT_CODE_MAP.get(col, {}).get(str(code)) != text:
                clean.setdefault(col, {})[str(code)] = text
    with open(MAP_FILE, "w", encoding="utf-8") as f:
        json.dump(clean, f, ensure_ascii=False, indent=2)


def _num(v):
    try:
        return float(str(v).translate(rc._DIGIT_FIX).replace(",", "").strip())
    except (TypeError, ValueError):
        return None


def _unique_values(s):
    if isinstance(s.dtype, pd.CategoricalDtype):
        return list(s.cat.categories)
    return list(s.dropna().unique())


def _is_coded(s):
    if pd.api.types.is_bool_dtype(s):
        return False
    if pd.api.types.is_numeric_dtype(s):
        return True
    vals = _unique_values(s)
    return bool(vals) and sum(_num(v) is not None for v in vals) >= 0.9 * len(vals)


def _code_key(v):
    n = _num(v)
    if n is None:
        return None
    return str(int(n)) if float(n).is_integer() else str(n)


def decode_codes(df, code_map):
    """ستون‌هایی که کد عددی دارند به متن تبدیل می‌شوند؛ ستون‌های متنی دست‌نخورده می‌مانند. کد ناشناخته: «کد 1175»."""
    out = df.copy()
    for col, mapping in code_map.items():
        if col not in out.columns or not _is_coded(out[col]):
            continue
        s = out[col]
        lut = {}
        for v in _unique_values(s):
            key = _code_key(v)
            lut[v] = mapping.get(key) or f"کد {key}" if key is not None else v
        out[col] = s.astype(object).map(lut)
    return out


def observed_codes(df, code_map):
    """برای جدول تبدیل کدها: {ستون: {کد: تعداد ردیف}} فقط برای ستون‌های کددار."""
    result = {}
    for col in code_map:
        if col in df.columns and _is_coded(df[col]):
            counts = {}
            for v, n in df[col].value_counts(dropna=True).items():
                key = _code_key(v)
                if key is not None:
                    counts[key] = counts.get(key, 0) + int(n)
            if counts:
                result[col] = counts
    return result


def apply_aliases(df):
    for col, alias in COMPARE_ALIASES.items():
        if col in df.columns:
            s = df[col]
            if isinstance(s.dtype, pd.CategoricalDtype):
                s = s.astype(object)
            df[col] = s.replace(alias)
    return df


# ----------------------------------------------------------------------------
# آماده‌سازی یک سال
# ----------------------------------------------------------------------------
DIMENSIONS = ["گروه آموزشی", "معاونت", "مجتمع", "امور", "قسمت", "واحد", "روش آموزش", "نوع دوره", "نوع تخصصی", "نوع استاد", "نوع اجرا",
              "دوره ویژه", "نحوه ورود افراد به کلاس", "درخواست آموزشی", "وضعیت کلاس", "شرکت اعلام کننده", "محل جغرافیایی خدمت",
              "رده پستی", rc.C_ORGANIZER, "مجتمع برنامه‌ریز", "مجتمع کاربر ایجاد کننده کلاس", "امور کاربر ایجاد کننده کلاس"]
KEEP_COLUMNS = list(dict.fromkeys(
    [rc.C_NID, rc.C_CLASS, rc.C_COURSE, rc.C_COURSE_TITLE, rc.C_CREATOR, rc.C_START, rc.C_CREATED, rc.C_END, rc.C_SESSION,
     rc.C_PRES, rc.C_ABS, rc.C_SCORE, rc.C_SCORE_STATUS, rc.C_STATUS, rc.C_TEACHER, "مدت دوره"]
    + DIMENSIONS + [c for pair in rc.EVAL_COLUMNS for c in pair]))


def slim(df):
    """فقط ستون‌های لازم مقایسه؛ ستون‌های متنی به category (حافظهٔ بسیار کمتر) تبدیل می‌شوند."""
    cols = [c for c in KEEP_COLUMNS if c in df.columns]
    out = df[cols].copy()
    for c in out.columns:
        if not pd.api.types.is_numeric_dtype(out[c]):
            out[c] = out[c].astype("category")
    return out


def to_category(df, cols):
    for c in cols:
        if c in df.columns and not pd.api.types.is_numeric_dtype(df[c]) and not isinstance(df[c].dtype, pd.CategoricalDtype):
            df[c] = df[c].astype("category")
    return df


def prepare_frame(raw, code_map, group_mapping):
    """قاب خام فشرده ← قاب آمادهٔ مقایسه (کدها تبدیل، گروه آموزشی و یکسان‌سازی برچسب‌ها)."""
    df = decode_codes(slim(raw), code_map)
    code = df[rc.C_COURSE].astype(str).str[:2].str.upper()
    df["گروه آموزشی"] = code.map(group_mapping or rc.DEFAULT_GROUP_MAPPING).fillna(rc.UNKNOWN_GROUP)
    df = apply_aliases(df)
    return to_category(df, [c for c in df.columns if c in KEEP_COLUMNS or c == "گروه آموزشی"])


def detect_year(df):
    if rc.C_START not in df.columns:
        return None
    s = df[rc.C_START].dropna().astype(str).str[:4]
    s = s[s.str.fullmatch(r"\d{4}")]
    return int(s.mode().iloc[0]) if len(s) else None


# ----------------------------------------------------------------------------
# ذخیرهٔ دائمی سال‌ها
# ----------------------------------------------------------------------------
def file_sha(data):
    return hashlib.sha1(data).hexdigest()[:20]


def _paths(sha):
    return os.path.join(CACHE_DIR, f"{sha}.pkl"), os.path.join(CACHE_DIR, f"{sha}.json")


def import_year_file(data, name, code_map=None):
    """فایل اکسل یک سال را می‌خواند و در year_cache ذخیره می‌کند. خروجی: meta (dict)."""
    code_map = code_map or load_code_map()
    sha = file_sha(data)
    pkl, js = _paths(sha)
    if os.path.exists(pkl) and os.path.exists(js):
        return read_meta(sha)
    suffix = os.path.splitext(name)[1] or ".xlsx"
    fd, tmp = tempfile.mkstemp(suffix=suffix)
    os.close(fd)
    try:
        with open(tmp, "wb") as f:
            f.write(data)
        t0 = time.time()
        df, sheet, kind = rc.load_any(tmp)
    finally:
        try:
            os.remove(tmp)
        except OSError:
            pass
    if kind != rc.KIND_PARTICIPANTS:
        raise ValueError("برای مقایسه فقط فایل «ریز حضور فراگیران» پشتیبانی می‌شود.")
    subset = [c for c in df.columns if c != rc.C_ROW]
    df = df.drop_duplicates(subset=subset)
    year = detect_year(df)
    if year is None:
        raise ValueError("سال فایل از ستون «تاریخ شروع» تشخیص داده نشد.")
    codes = observed_codes(df, code_map)
    raw = slim(df)
    raw.to_pickle(pkl)
    meta = {"sha": sha, "name": name, "year": year, "rows": int(len(raw)), "classes": int(df[rc.C_CLASS].nunique()),
            "size_mb": round(os.path.getsize(pkl) / 1e6, 1), "saved": time.strftime("%Y-%m-%d %H:%M"),
            "read_seconds": round(time.time() - t0, 1), "codes": codes}
    with open(js, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False)
    return meta


def is_saved(sha):
    pkl, js = _paths(sha)
    return os.path.exists(pkl) and os.path.exists(js)


def read_meta(sha):
    with open(_paths(sha)[1], "r", encoding="utf-8") as f:
        return json.load(f)


def list_saved():
    metas = []
    try:
        names = os.listdir(CACHE_DIR)
    except OSError:
        return metas
    for fn in names:
        if fn.endswith(".json"):
            sha = fn[:-5]
            try:
                if os.path.exists(_paths(sha)[0]):
                    metas.append(read_meta(sha))
            except (OSError, ValueError):
                continue
    return sorted(metas, key=lambda m: (m.get("year", 0), m.get("saved", "")))


def load_raw(sha):
    return pd.read_pickle(_paths(sha)[0])


def delete_saved(sha):
    for p in _paths(sha):
        try:
            os.remove(p)
        except OSError:
            pass


# ----------------------------------------------------------------------------
# فیلتر مشترک بین سال‌ها
# ----------------------------------------------------------------------------
def apply_filter_spec(frame, spec):
    """spec: {"creators": [...] یا None، "scope": ثابت‌های SCOPE_*، "values": {ستون: [مقادیر]}}"""
    if not spec:
        return frame
    f = frame
    creators = spec.get("creators")
    if creators and rc.C_CREATOR in f.columns:
        f = f[f[rc.C_CREATOR].isin(creators)]
    scope = spec.get("scope")
    org_cols = [c for c in rc.ORG_COLUMNS if c in f.columns]
    if org_cols and scope in (rc.SCOPE_EMP, rc.SCOPE_NON):
        employee = f[org_cols].notna().any(axis=1)
        f = f[employee] if scope == rc.SCOPE_EMP else f[~employee]
    for col, vals in (spec.get("values") or {}).items():
        if vals and col in f.columns:
            f = f[f[col].isin(vals)]
    return f


# ----------------------------------------------------------------------------
# محاسبات یک بازه در چند سال
# ----------------------------------------------------------------------------
KPI_KINDS = {}          # برچسب شاخص ← "int" | "pct" | "float" (برای قالب و نحوهٔ محاسبهٔ تغییر)
CUM_METRICS = {"نفرساعت حضور": "pres", "نفرساعت غیبت": "abs", "فراگیر یکتا": "learners", "کلاس": "classes", "جلسه": "sessions"}


def _safe(a, b):
    return float(a) / float(b) if b else np.nan


def _obj(s):
    return s.astype(object) if isinstance(s.dtype, pd.CategoricalDtype) else s


class PeriodData:
    """داده‌های یک بازهٔ «ماه/روز» در همهٔ سال‌ها؛ نتایج سنگین یک‌بار محاسبه و حافظه‌دار می‌شوند."""

    def __init__(self, frames, start_md, end_md, spec=None, max_months=1):
        self.years = sorted(frames)
        self.start_md, self.end_md = start_md, end_md
        self.max_months = max_months
        self.held, self.cls, self.pc, self.rows_in_filter = {}, {}, {}, {}
        self._memo = {}
        for y in self.years:
            f = apply_filter_spec(frames[y], spec)
            self.rows_in_filter[y] = len(f)
            lo, hi = f"{y}/{start_md}", f"{y}/{end_md}"
            date_col = rc.C_SESSION if rc.C_SESSION in f.columns else rc.C_START
            activity = (f[rc.C_PRES].fillna(0) + f[rc.C_ABS].fillna(0)) > 0
            sd = f[date_col].astype(str)
            h = f[activity & sd.between(lo, hi)]
            keep = [c for c in dict.fromkeys([rc.C_NID, rc.C_CLASS, rc.C_COURSE, rc.C_COURSE_TITLE, date_col, rc.C_SESSION, rc.C_PRES, rc.C_ABS]
                                             + DIMENSIONS) if c in h.columns]
            h = h[keep].copy()
            for c in (rc.C_CLASS, rc.C_COURSE):          # برای nunique سریع‌تر و بدون دردسر category
                if c in h.columns:
                    h[c] = _obj(h[c])
            self.held[y] = h
            st_ = f[rc.C_START].astype(str)
            fs = f[st_.between(lo, hi)]
            self.cls[y] = rc.class_level(fs).reset_index(drop=True)
            pc_cols = [c for c in (rc.C_NID, rc.C_CLASS, rc.C_SCORE, rc.C_SCORE_STATUS, rc.C_STATUS) if c in fs.columns]
            self.pc[y] = rc.person_class_level(fs)[pc_cols].reset_index(drop=True)

    # ---------------------------------------------------------------- KPI
    def kpi_table(self, personnel=None):
        key = ("kpi", tuple(sorted((personnel or {}).items())))
        if key in self._memo:
            return self._memo[key]
        cols = {}
        for y in self.years:
            h = self.held[y]
            pres, ab = float(h[rc.C_PRES].sum()), float(h[rc.C_ABS].sum())
            learners = int(h[rc.C_NID].nunique()) if rc.C_NID in h.columns else 0
            classes = int(h[rc.C_CLASS].nunique())
            sessions = int(h[[rc.C_CLASS, rc.C_SESSION]].drop_duplicates().shape[0]) if rc.C_SESSION in h.columns else np.nan
            pairs = int(h[[rc.C_NID, rc.C_CLASS]].drop_duplicates().shape[0]) if rc.C_NID in h.columns else np.nan
            online = np.nan
            if "روش آموزش" in h.columns and pres:
                kind = _obj(h["روش آموزش"]).map(rc.METHOD_KIND)
                online = float(h.loc[kind.eq("آنلاین").to_numpy(), rc.C_PRES].sum()) / pres * 100
            values = {
                "نفرساعت حضور": pres, "نفرساعت غیبت": ab, "درصد حضور": _safe(pres, pres + ab) * 100,
                "فراگیر یکتا": learners, "کلاس برگزارشده": classes, "دوره یکتا": int(h[rc.C_COURSE].nunique()),
                "جلسه برگزارشده": sessions, "فرد-کلاس (ثبت‌نام فعال)": pairs,
                "میانگین فراگیر هر کلاس": _safe(pairs, classes), "میانگین ساعت حضور هر فراگیر": _safe(pres, learners),
                "میانگین نفرساعت حضور هر کلاس": _safe(pres, classes), "سهم نفرساعت آنلاین (٪)": online,
            }
            pers = (personnel or {}).get(y)
            if pers:
                values["سرانه حضور (ساعت بر نفر)"] = pres / pers
            cols[y] = values
        table = pd.DataFrame(cols)
        table = table.reindex([r for r in KPI_ORDER if r in table.index])
        self._memo[key] = table
        return table

    # ---------------------------------------------------------------- ماهانه
    def monthly(self):
        if "monthly" in self._memo:
            return self._memo["monthly"]
        rows = []
        lo_m, lo_d = parse_md(self.start_md)
        hi_m, hi_d = parse_md(self.end_md)
        for y in self.years:
            h = self.held[y]
            dcol = rc.C_SESSION if rc.C_SESSION in h.columns else rc.C_START
            if h.empty or dcol not in h.columns:
                continue
            mon = h[dcol].astype(str).str[5:7].astype(int)
            g = h.groupby(mon.to_numpy())
            if rc.C_SESSION in h.columns:
                sess = h[[rc.C_CLASS, rc.C_SESSION]].drop_duplicates()
                sess_m = sess.groupby(sess[rc.C_SESSION].astype(str).str[5:7].astype(int).to_numpy()).size()
            else:
                sess_m = np.nan
            out = pd.DataFrame({"نفرساعت حضور": g[rc.C_PRES].sum(), "نفرساعت غیبت": g[rc.C_ABS].sum(),
                                "کلاس": g[rc.C_CLASS].nunique(), "فراگیر یکتا": g[rc.C_NID].nunique() if rc.C_NID in h.columns else np.nan,
                                "جلسه": sess_m})
            out["درصد حضور"] = out["نفرساعت حضور"] / (out["نفرساعت حضور"] + out["نفرساعت غیبت"]) * 100
            out.index.name = "ماه (عدد)"
            out = out.reset_index()
            out.insert(0, "سال", y)
            out["ماه"] = out["ماه (عدد)"].map(lambda m: MONTH_NAMES[m - 1] if 1 <= m <= 12 else str(m))
            out["ناقص"] = [(m == hi_m and hi_d < MONTH_DAYS[m - 1]) or (m == lo_m and lo_d > 1) for m in out["ماه (عدد)"]]
            rows.append(out)
        res = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()
        self._memo["monthly"] = res
        return res

    # ---------------------------------------------------------------- تجمعی روزانه
    def cumulative(self):
        if "cum" in self._memo:
            return self._memo["cum"]
        rows = []
        for y in self.years:
            h = self.held[y]
            if h.empty or rc.C_SESSION not in h.columns:
                continue
            dates = h[rc.C_SESSION].astype(str)
            daily = pd.DataFrame({"pres": h.groupby(dates.to_numpy())[rc.C_PRES].sum(), "abs": h.groupby(dates.to_numpy())[rc.C_ABS].sum()})
            first_class = h.assign(_d=dates.to_numpy()).groupby(rc.C_CLASS)["_d"].min().value_counts()
            sess = h.assign(_d=dates.to_numpy())[[rc.C_CLASS, "_d"]].drop_duplicates()["_d"].value_counts()
            daily["classes"] = first_class.reindex(daily.index).fillna(0)
            daily["sessions"] = sess.reindex(daily.index).fillna(0)
            if rc.C_NID in h.columns:
                first_nid = h.assign(_d=dates.to_numpy()).dropna(subset=[rc.C_NID]).groupby(rc.C_NID)["_d"].min().value_counts()
                daily["learners"] = first_nid.reindex(daily.index).fillna(0)
            else:
                daily["learners"] = 0.0
            daily = daily.sort_index()
            cum = daily.cumsum()
            cum.index.name = "تاریخ"
            cum = cum.reset_index()
            md = cum["تاریخ"].str[5:10]
            parsed = md.map(parse_md)
            cum["روز سال"] = [day_of_year(*p) if p else np.nan for p in parsed]
            cum["ماه/روز"] = md
            # نقطهٔ پایانی بازه تا خطوط همهٔ سال‌ها به یک تاریخ برسند
            end_p = parse_md(self.end_md)
            end_idx = day_of_year(*end_p)
            if len(cum) and cum["روز سال"].iloc[-1] < end_idx:
                last = cum.iloc[-1].copy()
                last["روز سال"], last["ماه/روز"], last["تاریخ"] = end_idx, self.end_md, f"{y}/{self.end_md}"
                cum = pd.concat([cum, last.to_frame().T], ignore_index=True)
            cum.insert(0, "سال", y)
            rows.append(cum)
        res = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()
        for c in ("pres", "abs", "classes", "sessions", "learners", "روز سال"):
            if c in res.columns:
                res[c] = pd.to_numeric(res[c])
        if "سال" in res.columns:
            res["سال"] = res["سال"].astype(int)
        self._memo["cum"] = res
        return res

    # ---------------------------------------------------------------- تفکیک بر اساس یک ستون
    def dimension_long(self, dim):
        key = ("dim", dim)
        if key in self._memo:
            return self._memo[key]
        rows = []
        for y in self.years:
            h = self.held[y]
            if dim not in h.columns or h.empty:
                continue
            by = _obj(h[dim]).fillna("نامشخص").astype(str)
            g = h.groupby(by.to_numpy())
            out = pd.DataFrame({"نفرساعت حضور": g[rc.C_PRES].sum(), "نفرساعت غیبت": g[rc.C_ABS].sum(), "کلاس": g[rc.C_CLASS].nunique(),
                                "فراگیر یکتا": g[rc.C_NID].nunique() if rc.C_NID in h.columns else np.nan})
            out["درصد حضور"] = out["نفرساعت حضور"] / (out["نفرساعت حضور"] + out["نفرساعت غیبت"]) * 100
            total = out["نفرساعت حضور"].sum()
            out["سهم از نفرساعت حضور (٪)"] = out["نفرساعت حضور"] / total * 100 if total else np.nan
            out.index.name = "دسته"
            out = out.reset_index()
            out.insert(0, "سال", y)
            rows.append(out)
        res = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()
        self._memo[key] = res
        return res

    def dimension_month_long(self, dim):
        """تفکیک دسته × ماه × سال: نفرساعت حضور/غیبت، درصد حضور، کلاس و فراگیر یکتا برای هر ماه."""
        key = ("dimmon", dim)
        if key in self._memo:
            return self._memo[key]
        lo_m, lo_d = parse_md(self.start_md)
        hi_m, hi_d = parse_md(self.end_md)
        rows = []
        for y in self.years:
            h = self.held[y]
            dcol = rc.C_SESSION if rc.C_SESSION in h.columns else rc.C_START
            if dim not in h.columns or h.empty or dcol not in h.columns:
                continue
            by = _obj(h[dim]).fillna("نامشخص").astype(str).to_numpy()
            mon = h[dcol].astype(str).str[5:7].astype(int).to_numpy()
            g = h.groupby([by, mon])
            out = pd.DataFrame({"نفرساعت حضور": g[rc.C_PRES].sum(), "نفرساعت غیبت": g[rc.C_ABS].sum(), "کلاس": g[rc.C_CLASS].nunique(),
                                "فراگیر یکتا": g[rc.C_NID].nunique() if rc.C_NID in h.columns else np.nan})
            out["درصد حضور"] = out["نفرساعت حضور"] / (out["نفرساعت حضور"] + out["نفرساعت غیبت"]) * 100
            out.index.names = ["دسته", "ماه (عدد)"]
            out = out.reset_index()
            out.insert(0, "سال", y)
            out["ماه"] = out["ماه (عدد)"].map(lambda m: MONTH_NAMES[m - 1] if 1 <= m <= 12 else str(m))
            out["ناقص"] = [(m == hi_m and hi_d < MONTH_DAYS[m - 1]) or (m == lo_m and lo_d > 1) for m in out["ماه (عدد)"]]
            rows.append(out)
        res = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()
        self._memo[key] = res
        return res

    def dimension_wide(self, dim, metric, base_year):
        long = self.dimension_long(dim)
        if long.empty or metric not in long.columns:
            return pd.DataFrame()
        wide = long.pivot(index="دسته", columns="سال", values=metric)
        order_col = base_year if base_year in wide.columns else wide.columns[-1]
        wide = wide.sort_values(order_col, ascending=False, na_position="last")
        wide.columns = [int(c) for c in wide.columns]
        return wide

    # ---------------------------------------------------------------- دوره‌ها
    def course_wide(self, base_year):
        if "course" in self._memo:
            return self._memo["course"]
        parts = {}
        titles = {}
        for y in self.years:
            h = self.held[y]
            if h.empty:
                continue
            g = h.groupby(_obj(h[rc.C_COURSE]).astype(str).to_numpy())
            parts[(y, "نفرساعت حضور")] = g[rc.C_PRES].sum()
            parts[(y, "کلاس")] = g[rc.C_CLASS].nunique()
            if rc.C_NID in h.columns:
                parts[(y, "فراگیر یکتا")] = g[rc.C_NID].nunique()
            if rc.C_COURSE_TITLE in h.columns:
                t = h.drop_duplicates(rc.C_COURSE)
                for code, title in zip(t[rc.C_COURSE].astype(str), _obj(t[rc.C_COURSE_TITLE])):
                    titles[code] = title        # آخرین سال نام را تعیین می‌کند
        wide = pd.DataFrame(parts)
        if wide.empty:
            return wide
        wide.columns = pd.MultiIndex.from_tuples(wide.columns)
        wide = wide.fillna(0)
        wide.index.name = "کد دوره"
        wide.insert(0, ("", "نام دوره"), [titles.get(c, "") for c in wide.index])
        self._memo["course"] = wide
        return wide

    # ---------------------------------------------------------------- کیفیت و ارزیابی (کلاس‌های شروع‌شده در بازه)
    def quality_table(self):
        if "quality" in self._memo:
            return self._memo["quality"]
        cols = {}
        for y in self.years:
            cl, pc = self.cls[y], self.pc[y]
            started = len(cl)
            v = {"کلاس شروع‌شده در بازه": started}
            if rc.C_STATUS in cl.columns:
                st_ = _obj(cl[rc.C_STATUS])
                fin = cl[st_.isin(rc.ST_HELD).to_numpy()]
                v["برگزارشده (اختتام/پایان‌یافته)"] = len(fin)
                v["در حال اجرا"] = int(st_.eq(rc.ST_RUNNING).sum())
                v["برنامه‌ریزی‌شده"] = int(st_.eq(rc.ST_PLANNED).sum())
                v["لغو‌شده"] = int(st_.eq(rc.ST_CANCELLED).sum())
                v["درصد لغو (٪ از شروع‌شده)"] = _safe(v["لغو‌شده"], started) * 100
            else:
                fin = cl
            for col, status_col in rc.EVAL_COLUMNS[:3]:
                if col in fin.columns and len(fin):
                    done = _obj(fin[col]).eq(rc.STATUS_DONE)
                    v[f"{col} (٪ انجام، از کلاس‌های برگزارشده)"] = done.mean() * 100
                    if status_col in fin.columns and done.sum():
                        appr = (done & _obj(fin[status_col]).eq(rc.STATUS_APPROVED)).sum()
                        v[f"{col} (٪ تایید، از انجام‌شده)"] = _safe(appr, done.sum()) * 100
            if {rc.C_CREATED, rc.C_END}.issubset(fin.columns) and len(fin):
                bad = rc.unauthorized_mask(fin[rc.C_CREATED], fin[rc.C_END], self.max_months)
                v["ثبت پس از پایان (غیرمجاز) (٪ برگزارشده)"] = float(bad.mean()) * 100
            if "روش آموزش" in fin.columns and len(fin):
                kind = _obj(fin["روش آموزش"]).map(rc.METHOD_KIND)
                v["کلاس آنلاین (٪ برگزارشده)"] = float(kind.eq("آنلاین").mean()) * 100
            if rc.C_SCORE in pc.columns and rc.C_STATUS in pc.columns:
                done_pc = pc[_obj(pc[rc.C_STATUS]).isin(rc.ST_HELD).to_numpy()]
                score = done_pc[rc.C_SCORE]
                valid = score[score.between(0, 20)]
                v["میانگین نمره"] = float(valid.mean()) if len(valid) else np.nan
                v["تعداد نمره‌دار"] = int(len(valid))
                if rc.C_SCORE_STATUS in done_pc.columns:
                    stt = _obj(done_pc[rc.C_SCORE_STATUS])
                    passed = stt.isin(["قبول با نمره", "قبول بدون نمره"]).sum()
                    failed = stt.eq("مردود").sum()
                    v["درصد قبولی (٪ از قبول+مردود)"] = _safe(passed, passed + failed) * 100
            cols[y] = v
        table = pd.DataFrame(cols)
        self._memo["quality"] = table
        return table


KPI_ORDER = ["نفرساعت حضور", "نفرساعت غیبت", "درصد حضور", "فراگیر یکتا", "کلاس برگزارشده", "دوره یکتا", "جلسه برگزارشده",
             "فرد-کلاس (ثبت‌نام فعال)", "میانگین فراگیر هر کلاس", "میانگین ساعت حضور هر فراگیر", "میانگین نفرساعت حضور هر کلاس",
             "سهم نفرساعت آنلاین (٪)", "سرانه حضور (ساعت بر نفر)"]
for _k in KPI_ORDER:
    KPI_KINDS[_k] = "pct" if "٪" in _k or _k == "درصد حضور" else ("float" if ("میانگین" in _k or "سرانه" in _k) else "int")


def pct_kind(label):
    return "٪" in label or label.startswith("درصد")


def change_text(base, other, pct):
    """تغییر مقدار پایه نسبت به مقدار مقایسه: برای درصدها «واحد درصدی»، برای بقیه درصد تغییر."""
    if base is None or other is None or pd.isna(base) or pd.isna(other):
        return "—"
    lrm = "‎"          # علامت چپ‌به‌راست تا + و - در متن راست‌به‌چپ جابه‌جا نشوند
    if pct:
        diff = base - other
        return f"{lrm}{diff:+.1f}{lrm} واحد"
    if other == 0:
        return "—" if base == 0 else "جدید"
    return f"{lrm}{(base - other) / abs(other) * 100:+.1f}٪{lrm}"


def change_series(base, other):
    """درصد تغییر عددی (برای مرتب‌سازی)؛ other صفر ← NaN."""
    return (base - other) / other.abs().replace(0, np.nan) * 100


def period_description(start_md, end_md):
    return f"از {md_label(start_md)} تا {md_label(end_md)} (در هر سال)"


def last_activity_md(df):
    """آخرین تاریخ (ماه/روز) سالی که در آن حضور یا غیبت ثبت شده است؛ پیش‌فرض «تا امروز»."""
    if rc.C_SESSION not in df.columns:
        return None
    act = (df[rc.C_PRES].fillna(0) + df[rc.C_ABS].fillna(0)) > 0
    s = df.loc[act, rc.C_SESSION].dropna().astype(str)
    s = s[s.str.fullmatch(r"\d{4}/\d{2}/\d{2}")]
    return s.max()[5:10] if len(s) else None
