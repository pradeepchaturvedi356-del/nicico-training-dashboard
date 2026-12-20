# -*- coding: utf-8 -*-
"""
report_core.py - هسته محاسبات سیستم گزارش‌گیری آموزش (بدون وابستگی به tkinter و streamlit)
توسط dashboard.py استفاده می‌شود.
"""
import json
import os
import re
import threading
import traceback

import numpy as np
import pandas as pd

APP_VERSION = "2.4"

# ----------------------------------------------------------------------------
# ثابت‌ها
# ----------------------------------------------------------------------------
SHEET_NAME = "گزارش"

C_CREATOR = "ایجاد کننده کلاس"
C_START = "تاریخ شروع"
C_CREATED = "تاریخ ایجاد"
C_END = "تاریخ پایان"
C_SESSION = "تاریخ جلسه"
C_COURSE = "کد دوره"
C_CLASS = "کد کلاس"
C_COURSE_TITLE = "دوره"
C_PRES = "حضور بر حسب ساعت"
C_ABS = "غیبت بر حسب ساعت"
C_NID = "کد ملی"
C_ROW = "ردیف"
ORG_COLUMNS = ("مجتمع", "معاونت", "امور")
ORG_DETAIL_COLUMNS = ("قسمت", "واحد")            # سطوح پایین‌تر چارت سازمانی (در فایل جدید)

REQUIRED_COLUMNS = [C_CREATOR, C_START, C_COURSE, C_PRES, C_ABS]

LEVEL_ALL = "کل داده‌ها (بدون فیلتر)"
LEVEL_OPTIONS = [LEVEL_ALL, "مجتمع", "معاونت", "امور"]
BREAKDOWN_NONE = "بدون تفکیک"
BREAKDOWN_OPTIONS = ["معاونت", "امور", "مجتمع", BREAKDOWN_NONE]
GROUP_PREFIX = "گروه آموزشی (دو حرف اول)"
GROUP_FULL = "کد دوره کامل"
BASIS_START = "تاریخ شروع کلاس"
BASIS_SESSION = "تاریخ جلسه (برای نفرساعت حضور دقیق‌تر است)"
SCOPE_EMP = "فقط کارکنان (دارای مجتمع/معاونت/امور)"
SCOPE_NON = "فقط غیرکارکنان (آزاد، پیمانکار، خانواده و ...)"
SCOPE_ALL = "همه شرکت‌کنندگان"

DEFAULT_GROUP_MAPPING = {
    "SA": "ایمنی",
    "CO": "زبان و کامپیوتر",
    "LA": "زبان و کامپیوتر",
    "OF": "صنایع اداری و مالی",
    "IN": "صنایع اداری و مالی",
    "FA": "خانواده",
    "ME": "مکانیک و هیدرولیک",
    "CI": "مکانیک و هیدرولیک",
    "MI": "معدن و کانه آرایی",
    "EL": "برق و ابزار دقیق",
    "MT": "شیمی و متالورژی",
    "ST": "دوره‌های خود توسعه‌ای",
}
UNKNOWN_GROUP = "سایر / نامشخص"

_CHAR_FIX = str.maketrans({"ي": "ی", "ك": "ک", "ى": "ی"})
_DIGIT_FIX = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")


# ----------------------------------------------------------------------------
# توابع کمکی (بدون وابستگی به رابط گرافیکی - قابل تست مستقل)
# ----------------------------------------------------------------------------
def log_error(title, tb_text=None):
    """خطاها را در error_log.txt کنار برنامه ذخیره می‌کند."""
    try:
        with open("error_log.txt", "a", encoding="utf-8") as f:
            f.write(f"\n--- {title} ---\n")
            f.write(tb_text or traceback.format_exc())
    except Exception:
        pass


def normalize_text(value):
    """ي/ك عربی را فارسی می‌کند و فاصله‌های اضافه را حذف می‌کند."""
    if not isinstance(value, str):
        return value
    value = value.translate(_CHAR_FIX).replace("\u200f", "").replace("\u200e", "")
    value = re.sub(r"\s+", " ", value).strip()
    return value if value else np.nan


def normalize_dataframe(df):
    df = df.copy()
    df.columns = [normalize_text(c) if isinstance(c, str) else c for c in df.columns]
    df = df.loc[:, ~pd.Index(df.columns).duplicated()]
    for col in df.columns:
        s = df[col]
        if s.dtype == object or pd.api.types.is_string_dtype(s):
            df[col] = s.map(normalize_text)
    return df


def parse_int(text):
    """عدد صحیح را با ارقام فارسی/عربی و جداکننده هزارگان می‌خواند."""
    cleaned = str(text).translate(_DIGIT_FIX).replace(",", "").replace("،", "").strip()
    return int(cleaned)


def read_excel_fast(path, sheet_name=0, nrows=None, header=0):
    """اگر python-calamine نصب باشد از آن (بسیار سریع‌تر) و در غیر این صورت از موتور پیش‌فرض استفاده می‌کند."""
    try:
        import python_calamine  # noqa: F401
        return pd.read_excel(path, sheet_name=sheet_name, nrows=nrows, header=header, engine="calamine")
    except (ImportError, ValueError):
        return pd.read_excel(path, sheet_name=sheet_name, nrows=nrows, header=header)


def load_report(path):
    """شیت صحیح را پیدا می‌کند، می‌خواند و نرمال‌سازی می‌کند. خروجی: (DataFrame, نام شیت)"""
    with pd.ExcelFile(path) as xls:
        names = xls.sheet_names
    ordered = ([SHEET_NAME] if SHEET_NAME in names else []) + [n for n in names if n != SHEET_NAME]
    preferred_missing = None
    for name in ordered:
        head = normalize_dataframe(read_excel_fast(path, name, nrows=0))
        missing = [c for c in REQUIRED_COLUMNS if c not in head.columns]
        if not missing:
            return normalize_dataframe(read_excel_fast(path, name)), name
        if preferred_missing is None:
            preferred_missing = missing
    raise ValueError("هیچ شیتی با ستون‌های لازم پیدا نشد.\nستون‌های مفقود: " + "، ".join(preferred_missing or REQUIRED_COLUMNS))


def load_personnel_table(path):
    """فایل اختیاری تعداد پرسنل هر واحد: ستون اول نام واحد، ستون دوم تعداد."""
    if path.lower().endswith(".csv"):
        try:
            raw = pd.read_csv(path, encoding="utf-8-sig")
        except UnicodeDecodeError:
            raw = pd.read_csv(path, encoding="cp1256")
    else:
        raw = read_excel_fast(path, 0)
    if raw.shape[1] < 2:
        raise ValueError("فایل باید حداقل دو ستون داشته باشد: نام واحد و تعداد پرسنل.")
    names = raw.iloc[:, 0].map(normalize_text)
    counts = pd.to_numeric(raw.iloc[:, 1], errors="coerce")
    table = pd.DataFrame({"name": names, "count": counts}).dropna()
    table = table[table["count"] > 0]
    if table.empty:
        raise ValueError("هیچ ردیف معتبری (نام واحد + تعداد مثبت) پیدا نشد.")
    return dict(zip(table["name"], table["count"].astype(float)))


def load_group_mapping():
    """گروه‌های پیش‌فرض + بازنویسی با group_mapping.json کنار برنامه (در صورت وجود)."""
    mapping = dict(DEFAULT_GROUP_MAPPING)
    try:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "group_mapping.json")
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8-sig") as f:
                extra = json.load(f)
            for key, value in extra.items():
                mapping[str(key).strip().upper()] = normalize_text(str(value))
    except Exception:
        log_error("خطا در خواندن group_mapping.json")
    return mapping


def _split_date(series):
    parts = series.astype(str).str.strip().str.split("/", expand=True)
    if parts.shape[1] < 3:
        nan = pd.Series(np.nan, index=series.index)
        return nan, nan, nan
    return tuple(pd.to_numeric(parts[i], errors="coerce") for i in range(3))


def unauthorized_mask(created, end, max_months=1):
    """کلاسی که بیش از max_months ماه (شمسی) بعد از تاریخ پایان ایجاد شده است."""
    cy, cm, cd = _split_date(created)
    ey, em, ed = _split_date(end)
    c_months = cy * 12 + cm
    e_months = ey * 12 + em
    return (c_months > e_months + max_months) | ((c_months == e_months + max_months) & (cd > ed))


def missing_columns(df, columns):
    return [c for c in columns if c not in df.columns]


def class_detail(frame, mask):
    """فهرست یکتای کلاس‌ها برای شیت‌های جزئیات."""
    sub = frame[mask]
    cols = [c for c in (C_CLASS, C_COURSE, C_COURSE_TITLE, C_CREATOR, C_CREATED, C_START, C_END) if c in sub.columns]
    first = sub.drop_duplicates(C_CLASS)[cols]
    hours = sub.groupby(C_CLASS)[C_PRES].sum().rename("مجموع نفرساعت حضور")
    out = first.merge(hours, left_on=C_CLASS, right_index=True, how="left")
    return out.sort_values([c for c in (C_START, C_CLASS) if c in out.columns]).reset_index(drop=True)


def build_report(df, p, group_mapping=None):
    """
    هسته محاسبات. خروجی: dict با کلیدهای
      ok (bool)، message (str)، sheets (dict نام شیت ← DataFrame)، stats (dict)
    """
    group_mapping = group_mapping or DEFAULT_GROUP_MAPPING
    d = df
    removed_dups = 0

    if p["drop_duplicates"]:
        subset = [c for c in d.columns if c != C_ROW]
        before = len(d)
        d = d.drop_duplicates(subset=subset)
        removed_dups = before - len(d)
    elif p.get("removed_dups_override") is not None:
        removed_dups = int(p["removed_dups_override"])

    # ۱) ایجادکننده و بازه تاریخ
    if p.get("creators") is not None:
        d = d[d[C_CREATOR].isin(p["creators"])]
    date_col = C_SESSION if p["date_basis"] == BASIS_SESSION else C_START
    ds = d[date_col].astype(str)
    d = d[(ds >= p["start_date"]) & (ds <= p["end_date"])]

    # ۲) دامنه شرکت‌کنندگان
    org_cols = [c for c in ORG_COLUMNS if c in d.columns]
    is_employee = d[org_cols].notna().any(axis=1) if org_cols else pd.Series(True, index=d.index)
    excluded_hours = None
    if p["scope"] == SCOPE_EMP:
        excluded_hours = int(p["excluded_hours_override"]) if p.get("excluded_hours_override") is not None else int(round(d.loc[~is_employee, C_PRES].sum()))
        d = d[is_employee]
    elif p["scope"] == SCOPE_NON:
        d = d[~is_employee]

    # ۳) فیلتر بخش
    matched_values = None
    if p["level_type"] != LEVEL_ALL:
        col = p["level_type"]
        name = normalize_text(p["level_name"])
        if p["level_contains"]:
            m = d[col].astype("string").str.contains(name, regex=False, na=False)
        else:
            m = d[col] == name
        d = d[m]
        matched_values = sorted(d[col].dropna().unique().tolist())

    if d.empty:
        hint = ""
        if p["level_type"] != LEVEL_ALL:
            hint = "\nنام بخش را از لیست کشویی انتخاب کنید یا گزینه «شامل این عبارت» را روشن بگذارید."
        return {"ok": False, "message": "هیچ رکوردی با تنظیمات فعلی یافت نشد." + hint}

    d = d.copy()
    d["شناسه آموزش"] = d[C_COURSE].astype(str).str[:2].str.upper()
    d["گروه آموزشی"] = d["شناسه آموزش"].map(group_mapping).fillna(UNKNOWN_GROUP)
    index_cols = [C_COURSE, "شناسه آموزش", "گروه آموزشی"] if p["grouping"] == GROUP_FULL else ["شناسه آموزش", "گروه آموزشی"]
    total_personnel = p["total_personnel"]

    # ۴) ستون‌های تحلیلی (هر ستون مستقل و روی ایندکس کامل محاسبه می‌شود)
    base_index = d.groupby(index_cols).size().index

    def unique_count(frame, col):
        return frame.groupby(index_cols)[col].nunique().reindex(base_index, fill_value=0)

    extra = pd.DataFrame(index=base_index)
    cal_mask = unauth_mask = None
    if p["course_count"]:
        extra["تعداد کل دوره‌ها"] = unique_count(d, C_COURSE)
    if p["class_count"]:
        extra["تعداد کل کلاس‌ها"] = unique_count(d, C_CLASS)
    if p["cal_classes"]:
        cal_mask = d[C_CREATED].astype(str).str.startswith(str(p["cal_created_year"])) & d[C_START].astype(str).str.startswith(str(p["cal_start_year"]))
        extra["کلاس‌های تقویمی"] = unique_count(d[cal_mask], C_CLASS)
    if p["unauth_classes"]:
        unauth_mask = unauthorized_mask(d[C_CREATED], d[C_END], p["unauth_months"])
        extra["کلاس‌های تقویمی غیرمجاز"] = unique_count(d[unauth_mask], C_CLASS)
    extra = extra.fillna(0).astype(int)
    extra_cols = list(extra.columns)

    # ۵) جدول اصلی
    unit_percap_cols = []
    unmatched_units = 0
    if p["breakdown"] != BREAKDOWN_NONE:
        bcol = p["breakdown"]
        d[bcol] = d[bcol].fillna("نامشخص")
        pres = pd.pivot_table(d, values=C_PRES, index=index_cols, columns=bcol, aggfunc="sum", fill_value=0)
        ab = pd.pivot_table(d, values=C_ABS, index=index_cols, columns=bcol, aggfunc="sum", fill_value=0)
        pres.columns = [f"{c} (حضور)" for c in pres.columns]
        ab.columns = [f"{c} (غیبت)" for c in ab.columns]
        result = pres.join(ab, how="outer").fillna(0).reset_index()
        presence_cols = list(pres.columns)
        absence_cols = list(ab.columns)
        result["مجموع حضور (کل)"] = result[presence_cols].sum(axis=1)
        result["مجموع غیبت (کل)"] = result[absence_cols].sum(axis=1)

        unit_map = p.get("unit_personnel")
        if unit_map:
            for c in presence_cols:
                unit = c[: -len(" (حضور)")]
                n = unit_map.get(unit)
                if n:
                    new_col = f"سرانه ({unit})"
                    result[new_col] = result[c] / n
                    unit_percap_cols.append(new_col)
                else:
                    unmatched_units += 1
    else:
        result = d.groupby(index_cols)[[C_PRES, C_ABS]].sum().reset_index()
        result = result.rename(columns={C_PRES: "مجموع حضور (کل)", C_ABS: "مجموع غیبت (کل)"})
        presence_cols, absence_cols = [], []

    total_both = result["مجموع حضور (کل)"] + result["مجموع غیبت (کل)"]
    result["درصد حضور"] = (result["مجموع حضور (کل)"] / total_both * 100).where(total_both > 0).round(1)
    result["سرانه حضور کل (ساعت بر نفر)"] = result["مجموع حضور (کل)"] / total_personnel

    if extra_cols:
        result = result.merge(extra.reset_index(), on=index_cols, how="left")
        result[extra_cols] = result[extra_cols].fillna(0).astype(int)

    cols_order = (index_cols + extra_cols + ["مجموع حضور (کل)", "مجموع غیبت (کل)", "درصد حضور", "سرانه حضور کل (ساعت بر نفر)"]
                  + presence_cols + absence_cols + unit_percap_cols)
    result = result[cols_order].sort_values(by="مجموع حضور (کل)", ascending=False).reset_index(drop=True)

    # ۶) خلاصه
    tot_p = int(round(d[C_PRES].sum()))
    tot_a = int(round(d[C_ABS].sum()))
    rows = [
        ("بازه تاریخ", f"{p['start_date']}  تا  {p['end_date']}"),
        ("مبنای فیلتر تاریخ", p["date_basis"]),
        ("دامنه شرکت‌کنندگان", p["scope"]),
        ("فیلتر بخش", LEVEL_ALL if p["level_type"] == LEVEL_ALL else f"{p['level_type']}: {p['level_name']}" + (" (شامل)" if p["level_contains"] else " (دقیق)")),
        ("تفکیک ستونی", p["breakdown"]),
        ("ردیف‌ها بر اساس", p["grouping"]),
        ("ایجادکنندگان انتخاب‌شده", "همه" if p.get("creators") is None else "، ".join(p["creators"])),
        ("تعداد کل پرسنل (مخرج سرانه)", total_personnel),
        ("", ""),
        ("تعداد ردیف‌های مبنای گزارش", len(d)),
        ("ردیف‌های کاملاً تکراری حذف‌شده", removed_dups),
        ("مجموع نفرساعت حضور", tot_p),
        ("مجموع نفرساعت غیبت", tot_a),
        ("درصد حضور", round(tot_p / (tot_p + tot_a) * 100, 1) if (tot_p + tot_a) else 0),
        ("سرانه حضور کل (ساعت بر نفر)", round(tot_p / total_personnel, 3)),
        ("تعداد افراد یکتا (بر اساس کد ملی)", int(d[C_NID].nunique()) if C_NID in d.columns else "نامشخص"),
        ("تعداد دوره‌های یکتا", int(d[C_COURSE].nunique())),
    ]
    if C_CLASS in d.columns:
        rows.append(("تعداد کلاس‌های یکتا", int(d[C_CLASS].nunique())))
    if excluded_hours is not None:
        rows.append(("نفرساعت حضور غیرکارکنان (خارج از محاسبه)", excluded_hours))
    if cal_mask is not None:
        rows.append((f"کلاس‌های تقویمی (ایجاد {p['cal_created_year']} ← شروع {p['cal_start_year']})", int(d[cal_mask][C_CLASS].nunique())))
    if unauth_mask is not None:
        rows.append((f"کلاس‌های غیرمجاز (ایجاد بیش از {p['unauth_months']} ماه پس از پایان)", int(d[unauth_mask][C_CLASS].nunique())))
    if matched_values is not None:
        shown = "، ".join(matched_values[:15]) + (f" ... (+{len(matched_values) - 15})" if len(matched_values) > 15 else "")
        rows.append(("مقادیر منطبق با فیلتر بخش", shown))
    if p.get("unit_personnel") and p["breakdown"] != BREAKDOWN_NONE:
        rows.append(("واحدهای بدون عدد پرسنل در فایل اختیاری", unmatched_units))
    rows.extend(p.get("extra_notes", []))
    summary = pd.DataFrame(rows, columns=["شاخص", "مقدار"])

    sheets = {"گزارش": result, "خلاصه": summary}
    if cal_mask is not None and cal_mask.any():
        sheets["کلاس های تقویمی"] = class_detail(d, cal_mask)
    if unauth_mask is not None and unauth_mask.any():
        sheets["کلاس های غیرمجاز"] = class_detail(d, unauth_mask)

    return {"ok": True, "message": "", "sheets": sheets,
            "stats": {"rows": len(d), "presence": tot_p, "absence": tot_a, "removed_dups": removed_dups}}


def write_report_excel(path, sheets):
    """نوشتن چندشیتی با قالب‌بندی (راست‌به‌چپ، هدر پررنگ، عرض ستون، فریز)."""
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter

    with pd.ExcelWriter(path, engine="openpyxl") as writer:
        for name, frame in sheets.items():
            frame.to_excel(writer, sheet_name=name, index=False)
        header_fill = PatternFill("solid", fgColor="DBEAFE")
        for ws in writer.book.worksheets:
            ws.sheet_view.rightToLeft = True
            ws.freeze_panes = "A2"
            for cell in ws[1]:
                cell.font = Font(bold=True)
                cell.fill = header_fill
                cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            for idx, col_cells in enumerate(ws.columns, start=1):
                longest = max((len(str(c.value)) for c in col_cells if c.value is not None), default=8)
                ws.column_dimensions[get_column_letter(idx)].width = min(max(longest + 2, 10), 45)
                header = str(col_cells[0].value or "")
                if "سرانه" in header:
                    for c in col_cells[1:]:
                        c.number_format = "0.00"




# ----------------------------------------------------------------------------
# توابع تحلیلی داشبورد (همگی روی DataFrame فیلترشده کار می‌کنند)
# ----------------------------------------------------------------------------
STATUS_DONE = "انجام شده"
STATUS_APPROVED = "تایید شده"          # املای موجود در خروجی سیستم (تایید)
EVAL_COLUMNS = [
    ("ارزیابی واکنشی", "وضعیت ارزیابی واکنشی"),
    ("ارزیابی یادگیری", "وضعیت ارزیابی یادگیری"),
    ("اثربخشی", "وضعیت اثربخشی"),
    ("ارزیابی رفتاری", "وضعیت ارزیابی رفتاری"),
    ("ارزیابی نتایج", "وضعیت ارزیابی نتایج"),
]
C_SCORE = "نمره"
C_SCORE_STATUS = "وضعیت نمره"
C_PERSONNEL_ID = "شماره پرسنلی"
C_ORGANIZER = "واحد آموزشی برگزار کننده"
CAT_BEFORE = "ایجاد قبل از شروع (عادی)"
CAT_DURING = "ایجاد پس از شروع (حین برگزاری)"
CAT_AFTER_OK = "ایجاد پس از پایان (در مهلت مجاز)"
CAT_AFTER_BAD = "ایجاد پس از پایان (غیرمجاز)"
CAT_UNKNOWN = "نامشخص (تاریخ ثبت نشده)"
SCORE_BINS = [0, 10, 12, 14, 16, 18, 20.0001, float("inf")]
SCORE_LABELS = ["کمتر از ۱۰", "۱۰ تا ۱۲", "۱۲ تا ۱۴", "۱۴ تا ۱۶", "۱۶ تا ۱۸", "۱۸ تا ۲۰", "بالاتر از ۲۰ (مشکوک)"]


def add_groups(d, mapping=None):
    mapping = mapping or DEFAULT_GROUP_MAPPING
    d = d.copy()
    d["شناسه آموزش"] = d[C_COURSE].astype(str).str[:2].str.upper()
    d["گروه آموزشی"] = d["شناسه آموزش"].map(mapping).fillna(UNKNOWN_GROUP)
    return d


def _nunique(d, col):
    return int(d[col].nunique()) if col in d.columns else 0


def _pct(num, den):
    return (num / den * 100) if den else 0.0


def class_level(d):
    """یک ردیف به ازای هر کلاس (ارزیابی‌ها و تاریخ‌ها ویژگی کلاس‌اند، نه فرد)."""
    return d.drop_duplicates(C_CLASS) if C_CLASS in d.columns else d


def person_class_level(d):
    """یک ردیف به ازای هر (فرد، کلاس) - برای نمره و وضعیت قبولی (ردیف‌های بدون کد ملی حذف می‌شوند)."""
    if C_NID in d.columns:
        d = d[d[C_NID].notna()]
    subset = [c for c in (C_NID, C_CLASS) if c in d.columns]
    return d.drop_duplicates(subset) if subset else d


def kpis(d, total_personnel=0):
    pres = int(round(d[C_PRES].sum()))
    ab = int(round(d[C_ABS].sum()))
    sessions = None
    if C_CLASS in d.columns and C_SESSION in d.columns:
        sessions = int(d[[C_CLASS, C_SESSION]].drop_duplicates().shape[0])
    return {
        "presence": pres, "absence": ab, "attendance_pct": _pct(pres, pres + ab),
        "per_capita": (pres / total_personnel) if total_personnel and total_personnel > 0 else None,
        "learners": _nunique(d, C_NID), "classes": _nunique(d, C_CLASS), "courses": _nunique(d, C_COURSE),
        "sessions": sessions, "rows": len(d),
    }


def trend_by_month(d, date_col=C_SESSION):
    col = date_col if date_col in d.columns else C_START
    key = d[col].astype(str).str[:7]
    g = d.groupby(key)
    out = pd.DataFrame({
        "نفرساعت حضور": g[C_PRES].sum(),
        "نفرساعت غیبت": g[C_ABS].sum(),
        "کلاس": g[C_CLASS].nunique() if C_CLASS in d.columns else 0,
        "فراگیر یکتا": g[C_NID].nunique() if C_NID in d.columns else 0,
    })
    out["درصد حضور"] = (out["نفرساعت حضور"] / (out["نفرساعت حضور"] + out["نفرساعت غیبت"]) * 100).round(1)
    out.index.name = "ماه"
    return out.reset_index().sort_values("ماه")


def _summary_by(d, by):
    g = d.groupby(by)
    out = pd.DataFrame({
        "نفرساعت حضور": g[C_PRES].sum(),
        "نفرساعت غیبت": g[C_ABS].sum(),
        "کلاس": g[C_CLASS].nunique() if C_CLASS in d.columns else 0,
        "دوره": g[C_COURSE].nunique(),
        "فراگیر یکتا": g[C_NID].nunique() if C_NID in d.columns else 0,
    })
    out["درصد حضور"] = (out["نفرساعت حضور"] / (out["نفرساعت حضور"] + out["نفرساعت غیبت"]) * 100).round(1)
    total = out["نفرساعت حضور"].sum()
    out["سهم از کل (٪)"] = (out["نفرساعت حضور"] / total * 100).round(1) if total else 0.0
    return out.sort_values("نفرساعت حضور", ascending=False)


def group_summary(d, total_personnel=0):
    out = _summary_by(d, "گروه آموزشی")
    if total_personnel and total_personnel > 0:
        out["سرانه (ساعت بر نفر)"] = (out["نفرساعت حضور"] / total_personnel).round(3)
    return out.reset_index()


def course_summary(d):
    g = d.groupby(C_COURSE)
    out = pd.DataFrame({
        "نفرساعت حضور": g[C_PRES].sum(), "نفرساعت غیبت": g[C_ABS].sum(),
        "کلاس": g[C_CLASS].nunique() if C_CLASS in d.columns else 0,
        "فراگیر یکتا": g[C_NID].nunique() if C_NID in d.columns else 0,
    })
    if C_NID in d.columns:
        # «افراد حاضر»: افراد یکتایی که در این دوره حداقل یک ساعت حضور داشته‌اند
        per_person = d[d[C_NID].notna()].groupby([C_COURSE, C_NID])[C_PRES].sum()
        attendees = (per_person > 0).groupby(level=0).sum()
        out.insert(2, "افراد حاضر (یکتا)", attendees.reindex(out.index, fill_value=0).astype(int))
    if C_COURSE_TITLE in d.columns:
        out.insert(0, C_COURSE_TITLE, g[C_COURSE_TITLE].first().fillna(""))
    out["درصد حضور"] = (out["نفرساعت حضور"] / (out["نفرساعت حضور"] + out["نفرساعت غیبت"]) * 100).round(1)
    return out.sort_values("نفرساعت حضور", ascending=False).reset_index()


def unit_summary(d, level, unit_map=None):
    d = d.copy()
    d[level] = d[level].fillna("نامشخص")
    out = _summary_by(d, level).drop(columns=["دوره"])
    if unit_map:
        out["تعداد پرسنل"] = [unit_map.get(u) for u in out.index]
        out["سرانه (ساعت بر نفر)"] = (out["نفرساعت حضور"] / out["تعداد پرسنل"]).round(2)
    else:
        learners = out["فراگیر یکتا"].replace(0, np.nan)
        out["سرانه (ساعت بر نفر)"] = (out["نفرساعت حضور"] / learners).round(2)
    return out.reset_index()


# ستون‌هایی که ترکیب فراگیران/کلاس‌ها بر اساس آن‌ها در تب «ترکیب و اساتید» نمایش داده می‌شود
MIX_DIMS = ["دوره ویژه", "نحوه ورود افراد به کلاس", "شرکت اعلام کننده", "محل جغرافیایی خدمت", "رده پستی", "شغل",
            "روش آموزش", "نوع دوره", "نوع تخصصی", "نوع اجرا", "درخواست آموزشی", "وضعیت کلاس", "نوع استاد",
            "واحد آموزشی برگزار کننده", "مجتمع برنامه‌ریز", "مجتمع کاربر ایجاد کننده کلاس", "امور کاربر ایجاد کننده کلاس"]
CLASS_STATUS_ORDER = ["اختتام", "پایان یافته", "در حال اجرا", "برنامه ریزی", "لغو شده"]


def dimension_summary(d, col):
    """حضور، غیبت و پوشش به تفکیک مقادیر یک ستون دسته‌ای (مقدار خالی = «نامشخص»)."""
    if col not in d.columns or d.empty:
        return pd.DataFrame()
    x = d.assign(**{col: d[col].fillna("نامشخص")})
    return _summary_by(x, col).reset_index()


def class_status_summary(d):
    """تعداد کلاس، فرد-کلاس و نفرساعت حضور/غیبت به تفکیک وضعیت کلاس (اختتام، در حال اجرا، برنامه‌ریزی، لغو ...)."""
    if C_STATUS not in d.columns or C_CLASS not in d.columns or d.empty:
        return pd.DataFrame()
    x = d.assign(**{C_STATUS: d[C_STATUS].fillna("نامشخص")})
    g = x.groupby(C_STATUS)
    out = pd.DataFrame({
        "کلاس": g[C_CLASS].nunique(),
        "ثبت‌نام (فرد-کلاس)": person_class_level(x).groupby(C_STATUS).size(),
        "فراگیر یکتا": g[C_NID].nunique() if C_NID in x.columns else 0,
        "نفرساعت حضور": g[C_PRES].sum(),
        "نفرساعت غیبت": g[C_ABS].sum(),
    }).fillna(0)
    out["درصد حضور"] = (out["نفرساعت حضور"] / (out["نفرساعت حضور"] + out["نفرساعت غیبت"]) * 100).where(
        (out["نفرساعت حضور"] + out["نفرساعت غیبت"]) > 0).round(1)
    order = {s: i for i, s in enumerate(CLASS_STATUS_ORDER)}
    out = out.assign(_o=[order.get(i, len(order)) for i in out.index]).sort_values("_o").drop(columns="_o")
    for c in ("کلاس", "ثبت‌نام (فرد-کلاس)", "فراگیر یکتا"):
        out[c] = out[c].astype(int)
    return out.rename_axis("وضعیت کلاس").reset_index()


def teacher_summary(d):
    """بار کاری اساتید (سطح کلاس): تعداد کلاس، دوره، مجموع مدت کلاس‌ها، فراگیران و نفرساعت حضور."""
    if C_TEACHER not in d.columns or C_CLASS not in d.columns or d.empty:
        return pd.DataFrame()
    cl = class_level(d)
    cl = cl[cl[C_TEACHER].notna() & (cl[C_TEACHER] != TEACHER_PLACEHOLDER)]      # جانگهدار «دوره اعزام است» استاد واقعی نیست
    if cl.empty:
        return pd.DataFrame()
    cl = cl.assign(_p=cl[C_CLASS].map(d.groupby(C_CLASS)[C_PRES].sum()),
                   _n=cl[C_CLASS].map(d.groupby(C_CLASS)[C_NID].nunique()) if C_NID in d.columns else 0)
    g = cl.groupby(C_TEACHER)
    out = pd.DataFrame({"کلاس": g.size(), "دوره": g[C_COURSE].nunique()})
    if "نوع استاد" in cl.columns:
        out.insert(0, "نوع استاد", g["نوع استاد"].first())
    if "مدت دوره" in cl.columns:
        out["مجموع مدت کلاس‌ها (ساعت)"] = g["مدت دوره"].sum()
    out["فراگیران (مجموع کلاس‌ها)"] = g["_n"].sum().astype(int)
    out["نفرساعت حضور"] = g["_p"].sum()
    return out.sort_values(["کلاس", "نفرساعت حضور"], ascending=False).reset_index()


def class_sizes(df):
    """تعداد فراگیران یکتای هر کلاس (روی کل داده، مستقل از فیلترهای بعدی)."""
    if C_NID not in df.columns or C_CLASS not in df.columns:
        return pd.Series(dtype=float)
    return df.groupby(C_CLASS)[C_NID].nunique()


REACTION = "ارزیابی واکنشی"


def _eligible(cl, min_participants, sizes):
    """کلاس‌های مشمول ارزیابی واکنشی: بیش از min_participants فراگیر."""
    if min_participants and min_participants > 0 and sizes is not None and len(sizes):
        return cl[C_CLASS].map(sizes).fillna(0) > min_participants
    return pd.Series(True, index=cl.index)


def evaluation_summary(d, min_participants=0, sizes=None):
    """
    درصد انجام هر نوع ارزیابی (سطح کلاس). ارزیابی واکنشی فقط برای کلاس‌های دارای بیش از min_participants فراگیر.
    تایید‌شده = کلاس‌هایی که ارزیابی انجام‌شده‌ی آن‌ها در ستون «وضعیت ...» تایید شده است.
    """
    cl = class_level(d)
    rows = []
    for col, status_col in EVAL_COLUMNS:
        if col not in cl.columns:
            continue
        base = cl[_eligible(cl, min_participants, sizes)] if col == REACTION else cl
        done = int((base[col] == STATUS_DONE).sum())
        row = {"ارزیابی": col, "کلاس مشمول": int(len(base)), "انجام‌شده": done, "درصد انجام": round(_pct(done, len(base)), 1)}
        if status_col in base.columns:
            approved = int(((base[col] == STATUS_DONE) & (base[status_col] == STATUS_APPROVED)).sum())
            row["تایید‌شده"] = approved
            row["درصد تایید (از انجام‌شده)"] = round(_pct(approved, done), 1) if done else np.nan
        rows.append(row)
    return pd.DataFrame(rows)


def _eval_pct_cols(cl, group_key, elig):
    """ستون‌های درصد انجام ارزیابی‌ها (واکنشی فقط روی کلاس‌های مشمول)."""
    out = {}
    for col, _ in EVAL_COLUMNS[:3]:
        if col not in cl.columns:
            continue
        base = cl[elig] if col == REACTION else cl
        out[f"{col} (٪ انجام)"] = ((base[col] == STATUS_DONE).groupby(base[group_key]).mean() * 100).round(1)
    return out


def evaluation_by(d, by, min_participants=0, sizes=None):
    """درصد انجام ارزیابی‌ها به تفکیک ستون سطح کلاس (ایجادکننده، واحد برگزارکننده)."""
    cl = class_level(d)
    if by not in cl.columns:
        return pd.DataFrame()
    elig = _eligible(cl, min_participants, sizes)
    out = pd.DataFrame({"تعداد کلاس": cl.groupby(by).size(), "کلاس مشمول (واکنشی)": cl[elig].groupby(by).size()}).fillna(0)
    out["کلاس مشمول (واکنشی)"] = out["کلاس مشمول (واکنشی)"].astype(int)
    for name, series in _eval_pct_cols(cl, by, elig).items():
        out[name] = series
    return out.sort_values("تعداد کلاس", ascending=False).reset_index()


def evaluation_by_unit(d, unit_col, min_participants=0, sizes=None):
    """
    درصد انجام ارزیابی‌ها و میانگین نمره به تفکیک معاونت/امور فراگیران.
    هر واحد: کلاس‌هایی که حداقل یک فرد از آن واحد در آن‌ها شرکت کرده است.
    """
    if unit_col not in d.columns or C_CLASS not in d.columns:
        return pd.DataFrame()
    x = d[d[unit_col].notna()]
    if x.empty:
        return pd.DataFrame()
    cl = class_level(d).set_index(C_CLASS)
    ev_cols = [c for c, _ in EVAL_COLUMNS[:3] if c in cl.columns]
    pairs = x[[unit_col, C_CLASS]].drop_duplicates().join(cl[ev_cols], on=C_CLASS)
    pairs["_size"] = pairs[C_CLASS].map(sizes) if sizes is not None and len(sizes) else float("inf")
    elig = (pairs["_size"].fillna(0) > min_participants) if min_participants and min_participants > 0 else pd.Series(True, index=pairs.index)
    out = pd.DataFrame({"کلاس": pairs.groupby(unit_col).size(),
                        "فراگیر یکتا": x.groupby(unit_col)[C_NID].nunique() if C_NID in x.columns else 0,
                        "کلاس مشمول (واکنشی)": pairs[elig].groupby(unit_col).size()}).fillna(0)
    out["کلاس مشمول (واکنشی)"] = out["کلاس مشمول (واکنشی)"].astype(int)
    for col in ev_cols:
        base = pairs[elig] if col == REACTION else pairs
        out[f"{col} (٪ انجام)"] = ((base[col] == STATUS_DONE).groupby(base[unit_col]).mean() * 100).round(1)
    pc = person_class_level(x)
    if C_SCORE in pc.columns:
        valid = pc[pc[C_SCORE].between(0, 20)]
        out["میانگین نمره"] = valid.groupby(unit_col)[C_SCORE].mean().round(2)
        out["تعداد نمره‌دار"] = valid.groupby(unit_col)[C_SCORE].count()
        out["تعداد نمره‌دار"] = out["تعداد نمره‌دار"].fillna(0).astype(int)
    return out.sort_values("کلاس", ascending=False).reset_index()


# نوع برگزاری: آنلاین = مجازی ؛ آفلاین = غیرحضوری و چندرسانه‌ای
METHOD_KIND = {"مجازی": "آنلاین", "غیر حضوری": "آفلاین", "چند رسانه ای": "آفلاین",
               "حضوری": "حضوری", "عملی و کارگاهی": "حضوری", "سمینار": "حضوری", "آموزش حین کار": "حین کار"}
METHOD_ORDER = {"آنلاین": 0, "آفلاین": 1, "حضوری": 2, "حین کار": 3, "سایر": 4}
FORM_COL = "فرم های تکمیلی ارزیابی واکنشی(%)"


def evaluation_by_method(d, min_participants=0, sizes=None):
    """جزئیات ارزیابی به تفکیک روش آموزش، با برچسب آنلاین/آفلاین."""
    cl = class_level(d)
    if "روش آموزش" not in cl.columns:
        return pd.DataFrame()
    cl = cl.copy()
    cl["روش آموزش"] = cl["روش آموزش"].fillna("نامشخص")
    elig = _eligible(cl, min_participants, sizes)
    dm = d.assign(**{"روش آموزش": d["روش آموزش"].fillna("نامشخص")})
    g = cl.groupby("روش آموزش")
    out = pd.DataFrame({"کلاس": g.size(), "کلاس مشمول (واکنشی)": cl[elig].groupby("روش آموزش").size()}).fillna(0)
    out["کلاس مشمول (واکنشی)"] = out["کلاس مشمول (واکنشی)"].astype(int)
    if C_NID in dm.columns:
        out["فراگیر یکتا"] = dm.groupby("روش آموزش")[C_NID].nunique()
    for name, series in _eval_pct_cols(cl, "روش آموزش", elig).items():
        out[name] = series
    if FORM_COL in cl.columns:
        done_elig = cl[elig & (cl[REACTION] == STATUS_DONE)] if REACTION in cl.columns else cl[elig]
        forms = pd.to_numeric(done_elig[FORM_COL], errors="coerce")
        out["میانگین تکمیل فرم (در انجام‌شده‌ها ٪)"] = forms[forms > 0].groupby(done_elig["روش آموزش"]).mean().round(1)
    pc = person_class_level(dm)
    if C_SCORE in pc.columns:
        out["میانگین نمره"] = pc[pc[C_SCORE].between(0, 20)].groupby("روش آموزش")[C_SCORE].mean().round(2)
    out = out.reset_index()
    out.insert(0, "نوع برگزاری", out["روش آموزش"].map(METHOD_KIND).fillna("سایر"))
    out["_o"] = out["نوع برگزاری"].map(METHOD_ORDER)
    return out.sort_values(["_o", "کلاس"], ascending=[True, False]).drop(columns="_o").reset_index(drop=True)


def online_offline_classes(d, min_participants=0, sizes=None):
    """فهرست کلاس‌های آنلاین و آفلاین با وضعیت ارزیابی هر کلاس."""
    cl = class_level(d)
    if "روش آموزش" not in cl.columns:
        return pd.DataFrame()
    cl = cl.copy()
    cl["نوع برگزاری"] = cl["روش آموزش"].map(METHOD_KIND).fillna("سایر")
    cl = cl[cl["نوع برگزاری"].isin(["آنلاین", "آفلاین"])]
    if cl.empty:
        return pd.DataFrame()
    cl["تعداد فراگیران"] = cl[C_CLASS].map(sizes).fillna(0).astype(int) if sizes is not None and len(sizes) else 0
    cl["مشمول ارزیابی واکنشی"] = _eligible(cl, min_participants, sizes).map({True: "بله", False: "خیر"})
    cols = [c for c in ("نوع برگزاری", C_CLASS, C_COURSE, C_COURSE_TITLE, "روش آموزش", "تعداد فراگیران", "مشمول ارزیابی واکنشی",
                        REACTION, FORM_COL, "ارزیابی یادگیری", C_START, C_STATUS) if c in cl.columns]
    return cl[cols].sort_values(["نوع برگزاری", C_START]).reset_index(drop=True)


# ----------------------------------------------------------------------------
# جزئیات یک فرد
# ----------------------------------------------------------------------------
def person_detail(d, nid):
    """اطلاعات و فهرست دوره‌های یک فرد (کلید: کد ملی). خروجی: (dict خلاصه، DataFrame دوره‌ها)"""
    if C_NID not in d.columns:
        return {}, pd.DataFrame()
    x = d[d[C_NID] == nid]
    if x.empty:
        return {}, pd.DataFrame()

    def first(col):
        return x[col].dropna().iloc[0] if col in x.columns and x[col].notna().any() else None

    name = f"{first(C_FIRST_NAME) or ''} {first(C_LAST_NAME) or ''}".strip()
    pres, ab = float(x[C_PRES].sum()), float(x[C_ABS].sum())
    info = {"name": name, "personnel": first(C_PERSONNEL_ID), "unit": first("معاونت") or first("مجتمع") or first("شرکت اعلام کننده"),
            "affair": first("امور"), "job": first("شغل"), "presence": pres, "absence": ab, "rate": _pct(pres, pres + ab),
            "classes": int(x[C_CLASS].nunique()), "courses": int(x[C_COURSE].nunique())}
    g = x.groupby(C_CLASS)
    cols = {}
    cols["کد دوره"] = g[C_COURSE].first()
    if C_COURSE_TITLE in x.columns:
        cols["نام دوره"] = g[C_COURSE_TITLE].first()
    if C_START in x.columns:
        cols["تاریخ شروع"] = g[C_START].first()
    if "روش آموزش" in x.columns:
        cols["روش آموزش"] = g["روش آموزش"].first()
    if "مدت دوره" in x.columns:
        cols["مدت دوره (ساعت)"] = g["مدت دوره"].first()
    if C_SESSION in x.columns:
        cols["تعداد جلسه"] = g[C_SESSION].nunique()
    cols["نفرساعت حضور"] = g[C_PRES].sum()
    cols["نفرساعت غیبت"] = g[C_ABS].sum()
    out = pd.DataFrame(cols)
    out["نرخ حضور (٪)"] = (out["نفرساعت حضور"] / (out["نفرساعت حضور"] + out["نفرساعت غیبت"]) * 100).where((out["نفرساعت حضور"] + out["نفرساعت غیبت"]) > 0).round(1)
    if C_SCORE in x.columns:
        out["نمره"] = g[C_SCORE].first()
    if C_SCORE_STATUS in x.columns:
        out["وضعیت نمره"] = g[C_SCORE_STATUS].first()
    if C_STATUS in x.columns:
        out["وضعیت کلاس"] = g[C_STATUS].first()
    out = out.reset_index().rename(columns={C_CLASS: "کد کلاس"})
    for c in ("نفرساعت حضور", "نفرساعت غیبت"):
        out[c] = out[c].astype(float).round(2)
        if (out[c] % 1 == 0).all():
            out[c] = out[c].astype(int)
    sort_cols = [c for c in ("تاریخ شروع", "کد کلاس") if c in out.columns]
    return info, out.sort_values(sort_cols).reset_index(drop=True)


def people_details_table(d, ids, label_by_id=None):
    """جزئیات چند فرد در یک جدول (برای خروجی اکسل): هر ردیف = یک فرد × یک کلاس."""
    frames = []
    for i, nid in enumerate(ids, start=1):
        info, det = person_detail(d, nid)
        if det.empty:
            continue
        det.insert(0, COL_NAME, info["name"])
        det.insert(0, COL_RANK, i)
        frames.append(det)
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()


def result_status(d):
    pc = person_class_level(d)
    if C_SCORE_STATUS not in pc.columns:
        return pd.DataFrame()
    vc = pc[C_SCORE_STATUS].fillna("نامشخص").value_counts()
    out = vc.rename_axis("وضعیت").reset_index(name="تعداد")
    out["درصد"] = (out["تعداد"] / out["تعداد"].sum() * 100).round(1)
    return out


def score_stats(d):
    pc = person_class_level(d)
    if C_SCORE not in pc.columns:
        return None, pd.DataFrame()
    s = pc[C_SCORE].dropna()
    if s.empty:
        return None, pd.DataFrame()
    valid = s[s.between(0, 20)]
    stats = {
        "count": int(s.size),
        "valid_count": int(valid.size),
        "mean": float(valid.mean()) if not valid.empty else None,
        "median": float(valid.median()) if not valid.empty else None,
        "min": float(valid.min()) if not valid.empty else None,
        "max": float(valid.max()) if not valid.empty else None,
        "over20": int((s > 20).sum()),
        "under0": int((s < 0).sum()),
        "pct_16_plus": round(_pct(int((valid >= 16).sum()), int(valid.size)), 1) if not valid.empty else 0.0,
    }
    hist = pd.cut(s[s >= 0], SCORE_BINS, labels=SCORE_LABELS, right=False).value_counts().reindex(SCORE_LABELS).fillna(0).astype(int)
    return stats, hist.rename_axis("بازه نمره").reset_index(name="تعداد")


def creation_timing(d, max_months=1):
    """زمان ایجاد هر کلاس نسبت به شروع/پایان آن؛ خروجی در سطح کلاس."""
    needed = (C_CLASS, C_CREATED, C_START, C_END)
    if any(c not in d.columns for c in needed):
        return pd.DataFrame()
    cl = class_level(d).copy()
    missing_dt = (cl[C_CREATED].isna() | cl[C_START].isna() | cl[C_END].isna()).to_numpy()
    cr, st_, en = (cl[c].fillna("").astype(str) for c in (C_CREATED, C_START, C_END))
    bad = unauthorized_mask(cl[C_CREATED], cl[C_END], max_months).to_numpy()
    cl["دسته ایجاد"] = np.select(
        [missing_dt, bad, (cr > en).to_numpy(), (cr > st_).to_numpy()],
        [CAT_UNKNOWN, CAT_AFTER_BAD, CAT_AFTER_OK, CAT_DURING],
        default=CAT_BEFORE,
    )
    return cl


def creation_by_creator(cl):
    if cl.empty or C_CREATOR not in cl.columns:
        return pd.DataFrame()
    after = cl["دسته ایجاد"].isin([CAT_AFTER_OK, CAT_AFTER_BAD])
    g = pd.DataFrame({"کلاس": cl.groupby(C_CREATOR).size(), "ثبت پس از پایان": after.groupby(cl[C_CREATOR]).sum().astype(int),
                      "غیرمجاز": (cl["دسته ایجاد"] == CAT_AFTER_BAD).groupby(cl[C_CREATOR]).sum().astype(int)})
    g["درصد ثبت پس از پایان"] = (g["ثبت پس از پایان"] / g["کلاس"] * 100).round(1)
    return g.sort_values("درصد ثبت پس از پایان", ascending=False).reset_index()


def data_quality(d, removed_dups=0):
    """چند شاخص کیفیت داده روی داده فیلترشده."""
    rows = [("ردیف تکراری حذف‌شده", removed_dups, "ردیف‌هایی که به‌جز ستون «ردیف» کاملاً یکسان بودند")]
    if C_NID in d.columns:
        rows.append(("ردیف بدون کد ملی", int(d[C_NID].isna().sum()), "این ردیف‌ها در شمارش فراگیر یکتا نمی‌آیند"))
    no_att = d[C_PRES].isna() & d[C_ABS].isna()
    rows.append(("ردیف ثبت‌نام بدون حضور و غیبت ثبت‌شده", int(no_att.sum()),
                 "معمولاً کلاس‌های در حال اجرا/برنامه‌ریزی‌شده؛ در ساعت‌ها صفر حساب می‌شوند"))
    if C_SESSION in d.columns:
        rows.append(("ردیف بدون تاریخ جلسه", int(d[C_SESSION].isna().sum()), "در فیلتر «تاریخ جلسه» نمی‌آیند؛ با مبنای «تاریخ شروع» دیده می‌شوند"))
    if C_STATUS in d.columns and C_CLASS in d.columns:
        cl_ = class_level(d)
        rows.append(("کلاس لغوشده یا برنامه‌ریزی‌شده در داده", int(cl_[C_STATUS].isin([ST_CANCELLED, ST_PLANNED]).sum()),
                     "در شمارش کلاس/فراگیر می‌آیند؛ با فیلتر «وضعیت کلاس» قابل حذف‌اند"))
    if C_TEACHER in d.columns:
        rows.append(("کلاس بدون نام استاد", int(class_level(d)[C_TEACHER].isna().sum()), ""))
        rows.append(("کلاس با استاد «دوره اعزام است»", int((class_level(d)[C_TEACHER] == TEACHER_PLACEHOLDER).sum()),
                     "نام استاد واقعی ثبت نشده؛ در جدول اساتید نیامده"))
    if C_PERSONNEL_ID in d.columns and C_NID in d.columns:
        shared = d.groupby(C_PERSONNEL_ID)[C_NID].nunique()
        rows.append(("شماره پرسنلی مشترک بین چند کد ملی", int((shared > 1).sum()), "معمولاً اعضای خانواده؛ شماره پرسنلی کلید یکتا نیست"))
    g = add_groups(d)
    other = g.loc[g["گروه آموزشی"] == UNKNOWN_GROUP, C_PRES].sum()
    rows.append(("نفرساعت حضور در گروه «سایر / نامشخص»", int(other), f"{_pct(other, g[C_PRES].sum()):.1f}٪ از کل؛ پیشوند جدید را به group_mapping.json اضافه کنید"))
    pc = person_class_level(d)
    if C_SCORE in pc.columns:
        s = pc[C_SCORE].dropna()
        rows.append(("نمره‌های خارج از بازه ۰ تا ۲۰", int(((s > 20) | (s < 0)).sum()), "احتمالاً خطای ثبت نمره"))
    return pd.DataFrame(rows, columns=["مورد", "مقدار", "توضیح"])


# ----------------------------------------------------------------------------
# رتبه‌بندی افراد
# ----------------------------------------------------------------------------
C_FIRST_NAME = "نام"
C_LAST_NAME = "نام خانوادگی"
COL_RANK = "رتبه"
COL_NAME = "نام و نام خانوادگی"
COL_UNIT = "واحد / شرکت"
COL_P = "نفرساعت حضور"
COL_A = "نفرساعت غیبت"
COL_T = "کل ساعت برنامه‌ریزی‌شده"
COL_RP = "نرخ حضور (٪)"
COL_RA = "نرخ غیبت (٪)"
COL_CLS = "تعداد کلاس"
RATE_BINS = [0, 50, 60, 70, 80, 90, 100, 100.0001]
RATE_LABELS = ["کمتر از ۵۰٪", "۵۰ تا ۶۰٪", "۶۰ تا ۷۰٪", "۷۰ تا ۸۰٪", "۸۰ تا ۹۰٪", "۹۰ تا کمتر از ۱۰۰٪", "۱۰۰٪ (حضور کامل)"]


def person_summary(d, min_hours=0):
    """خلاصه هر فرد (کلید: کد ملی). افراد با کل ساعت صفر یا کمتر از min_hours حذف می‌شوند."""
    if C_NID not in d.columns:
        return pd.DataFrame()
    x = d[d[C_NID].notna()]
    if x.empty:
        return pd.DataFrame()
    g = x.groupby(C_NID)
    out = pd.DataFrame(index=g.size().index)

    def first(col):
        return g[col].first() if col in x.columns else pd.Series(np.nan, index=out.index)

    out[COL_NAME] = (first(C_FIRST_NAME).fillna("") + " " + first(C_LAST_NAME).fillna("")).str.strip()
    out["شماره پرسنلی"] = first(C_PERSONNEL_ID)
    out[COL_UNIT] = first("معاونت").fillna(first("مجتمع")).fillna(first("شرکت اعلام کننده"))
    out[COL_P] = g[C_PRES].sum()
    out[COL_A] = g[C_ABS].sum()
    out[COL_CLS] = g[C_CLASS].nunique() if C_CLASS in x.columns else 0
    out[COL_T] = out[COL_P] + out[COL_A]
    out = out[(out[COL_T] > 0) & (out[COL_T] >= min_hours)].copy()
    out[COL_RP] = out[COL_P] / out[COL_T] * 100
    out[COL_RA] = out[COL_A] / out[COL_T] * 100
    return out.reset_index()


def _nid_text(value):
    """کد ملی در اکسل عدد است؛ به متن ۱۰ رقمی (با صفر ابتدایی) تبدیل می‌شود."""
    try:
        text = str(int(float(value)))
    except (TypeError, ValueError):
        return str(value)
    return text.zfill(10) if len(text) < 10 else text


def _order_people(ps, by):
    if by == "attendance":
        return ps.sort_values([COL_RP, COL_P, COL_A], ascending=[False, False, True], kind="mergesort")
    return ps.sort_values([COL_RA, COL_A, COL_P], ascending=[False, False, True], kind="mergesort")


def rank_people_ids(ps, n=50, by="attendance"):
    """کد ملی افراد برتر، دقیقاً به همان ترتیب جدول rank_people (برای نمایش جزئیات با کلیک روی ردیف)."""
    if ps is None or ps.empty:
        return []
    return _order_people(ps, by).head(n)[C_NID].tolist()


def rank_people(ps, n=50, by="attendance", show_nid=False):
    """
    by="attendance": نرخ حضور ↓ ، سپس نفرساعت حضور ↓ (در تساوی، فرد با سابقه حضور بیشتر بالاتر)
    by="absence"   : نرخ غیبت ↓ ، سپس نفرساعت غیبت ↓
    """
    if ps is None or ps.empty:
        return pd.DataFrame()
    s = _order_people(ps, by).head(n).reset_index(drop=True)
    cols = ([C_NID] if show_nid else []) + [COL_NAME, "شماره پرسنلی", COL_UNIT, COL_P, COL_A, COL_T, COL_RP, COL_RA, COL_CLS]
    s = s[cols].copy()
    if show_nid:
        s[C_NID] = s[C_NID].map(_nid_text)
    for c in (COL_P, COL_A, COL_T):
        s[c] = s[c].astype(float).round(2)
        if (s[c] % 1 == 0).all():
            s[c] = s[c].astype(int)
    s[COL_CLS] = s[COL_CLS].astype(int)
    s[COL_RP] = s[COL_RP].round(1)
    s[COL_RA] = s[COL_RA].round(1)
    s.insert(0, COL_RANK, range(1, len(s) + 1))
    return s


def people_overview(ps):
    if ps is None or ps.empty:
        return {"n": 0, "full": 0, "zero": 0, "mean_rate": 0.0}
    return {"n": int(len(ps)), "full": int((ps[COL_A] == 0).sum()), "zero": int((ps[COL_P] == 0).sum()),
            "mean_rate": float(ps[COL_RP].mean())}


def rate_distribution(ps):
    if ps is None or ps.empty:
        return pd.DataFrame()
    cut = pd.cut(ps[COL_RP], RATE_BINS, labels=RATE_LABELS, right=False)
    return cut.value_counts().reindex(RATE_LABELS).fillna(0).astype(int).rename_axis("بازه نرخ حضور").reset_index(name="تعداد افراد")


# ----------------------------------------------------------------------------
# تشخیص خودکار نوع فایل + گزارش سطح کلاس («فرم گزارش کلاس‌های آموزشی»)
# ----------------------------------------------------------------------------
KIND_PARTICIPANTS = "participants"
KIND_CLASSES = "classes"

C_DUR = "مدت کلاس"
C_LEARN = "تعداد فراگیران"
C_CLS_P = "جمع نفر ساعت حضور"
C_CLS_A = "جمع نفر ساعت غیبت"
C_STATUS = "وضعیت کلاس"
C_CANCEL_REASON = "علت لغو"
C_TEACHER = "استاد"
C_PLANNER = "برنامه ریز"
C_RESP = "مسئول اجرا"
C_HOST = "برگزار کننده"
C_DOMAIN = "حوزه برگزار کننده"
C_REQUEST = "درخواست آموزشی"
CLASS_REQUIRED = [C_CLASS, C_COURSE, C_START, C_LEARN, C_CLS_P]
ST_CANCELLED = "لغو شده"
ST_PLANNED = "برنامه ریزی"
ST_RUNNING = "در حال اجرا"
ST_HELD = ("اختتام", "پایان یافته")
TEACHER_PLACEHOLDER = "دوره اعزام است"
UNKNOWN = "نامشخص"
# ستون‌های دسته‌ای که مقدار خالی آن‌ها به «نامشخص» تبدیل می‌شود (تا قابل فیلتر و شمارش باشند)
CLASS_DIMS = [C_DOMAIN, C_HOST, C_REQUEST, "سطح ارزیابی", "نوع اجرا", "روش آموزش", "سطح دوره",
              "نوع تخصصی دوره", "نوع دوره", "نوع اجرای دوره", C_STATUS]
CLASS_COMPOSITION_DIMS = ["روش آموزش", "نوع تخصصی دوره", "سطح دوره", "نوع اجرا", "نوع اجرای دوره", "نوع دوره",
                          C_REQUEST, "گروه آموزشی", "سطح ارزیابی"]


def _find_header(path, sheet):
    """ردیف سربرگ واقعی را پیدا می‌کند (گزارش‌های سیستم آموزش چند ردیف عنوان بالای جدول دارند)."""
    head = read_excel_fast(path, sheet, nrows=15, header=None)
    for i in range(len(head)):
        cells = {normalize_text(v) for v in head.iloc[i].tolist() if isinstance(v, str)}
        if set(REQUIRED_COLUMNS) <= cells:
            return i, KIND_PARTICIPANTS
        if set(CLASS_REQUIRED) <= cells:
            return i, KIND_CLASSES
    return None, None


def clean_classes(df):
    df = df.dropna(how="all")
    df = df[df[C_CLASS].notna()].copy()
    for col in (C_DUR, C_LEARN, C_CLS_P, C_CLS_A):
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df.reset_index(drop=True)


C_TEACHER_FIRST = "نام استاد"
C_TEACHER_LAST = "نام خانوادگی استاد"
C_MONTH_START_NO = "ماه شروع (عدد)"
C_MONTH_SESSION_NO = "ماه جلسه (عدد)"
NUMERIC_PARTICIPANT_COLS = (C_NID, C_PRES, C_ABS, "حضور بر حسب دقیقه", "غیبت بر حسب دقیقه", C_SCORE, "مدت دوره")


def _teacher_full_name(first, last):
    """نام کامل استاد؛ در بعضی ردیف‌ها نام کامل هم در «نام» و هم در «نام خانوادگی» آمده است."""
    a = first if isinstance(first, str) else ""
    b = last if isinstance(last, str) else ""
    if a and b and (a in b or b in a):
        return a if len(a) >= len(b) else b
    return f"{a} {b}".strip() or np.nan


def prepare_participants(df):
    """
    آماده‌سازی فایل «ریز حضور فراگیران»:
      - دو ستون هم‌نام «ماه» (ماه شروع و ماه جلسه که فرمول اکسل‌اند) تفکیک می‌شوند؛
      - ستون‌های عددی در صورت متنی‌بودن به عدد تبدیل می‌شوند؛
      - ستون «استاد» (نام کامل) از «نام استاد» و «نام خانوادگی استاد» ساخته می‌شود.
    """
    df = df.copy()
    if "ماه" in df.columns and "ماه.1" in df.columns:
        df = df.rename(columns={"ماه": C_MONTH_START_NO, "ماه.1": C_MONTH_SESSION_NO})
    for col in NUMERIC_PARTICIPANT_COLS:
        if col in df.columns and not pd.api.types.is_numeric_dtype(df[col]):
            df[col] = pd.to_numeric(df[col].map(lambda v: str(v).translate(_DIGIT_FIX).replace(",", "") if v is not None else v),
                                    errors="coerce")
    if C_TEACHER_FIRST in df.columns or C_TEACHER_LAST in df.columns:
        firsts = df[C_TEACHER_FIRST].fillna("").astype(str) if C_TEACHER_FIRST in df.columns else pd.Series("", index=df.index)
        lasts = df[C_TEACHER_LAST].fillna("").astype(str) if C_TEACHER_LAST in df.columns else pd.Series("", index=df.index)
        unique_pairs = pd.DataFrame({"a": firsts, "b": lasts}).drop_duplicates().itertuples(index=False, name=None)
        lookup = {(a, b): _teacher_full_name(a, b) for a, b in unique_pairs}
        df[C_TEACHER] = [lookup[k] for k in zip(firsts, lasts)]
    return df


def load_any(path):
    """فایل را می‌خواند و نوعش را تشخیص می‌دهد. خروجی: (DataFrame، نام شیت، kind)"""
    with pd.ExcelFile(path) as xls:
        names = xls.sheet_names
    ordered = ([SHEET_NAME] if SHEET_NAME in names else []) + [n for n in names if n != SHEET_NAME]
    for name in ordered:
        header_row, kind = _find_header(path, name)
        if kind is None:
            continue
        df = normalize_dataframe(read_excel_fast(path, name, header=header_row))
        if kind == KIND_CLASSES:
            df = clean_classes(df)
        else:
            df = prepare_participants(df)
        return df, name, kind
    raise ValueError(
        "نوع فایل شناخته نشد. دو قالب پشتیبانی می‌شود:\n"
        "۱) ریز حضور فراگیران: " + "، ".join(REQUIRED_COLUMNS) + "\n"
        "۲) گزارش کلی کلاس‌ها: " + "، ".join(CLASS_REQUIRED))


def prepare_classes(c, mapping=None):
    mapping = mapping or DEFAULT_GROUP_MAPPING
    c = c.copy()
    for col, default in ((C_DUR, 0), (C_STATUS, UNKNOWN)):   # ستون‌های اختیاری
        if col not in c.columns:
            c[col] = default
    c["شناسه آموزش"] = c[C_COURSE].astype(str).str[:2].str.upper()
    c["گروه آموزشی"] = c["شناسه آموزش"].map(mapping).fillna(UNKNOWN_GROUP)
    c["نفرساعت حضور"] = c[C_CLS_P].fillna(0) if C_CLS_P in c.columns else 0.0
    c["نفرساعت غیبت"] = c[C_CLS_A].fillna(0) if C_CLS_A in c.columns else 0.0
    c["ماه شروع"] = c[C_START].astype(str).str[:7]
    for col in CLASS_DIMS:
        if col in c.columns:
            c[col] = c[col].fillna(UNKNOWN)
    return c


def active_classes(c):
    """کلاس‌های برگزارشده یا در حال اجرا (بدون لغوشده و برنامه‌ریزی‌شده)."""
    return c[~c[C_STATUS].isin([ST_CANCELLED, ST_PLANNED])]


def class_kpis(c, personnel=0):
    st_ = c[C_STATUS]
    act = active_classes(c)
    presence = int(round(c["نفرساعت حضور"].sum()))
    absence = int(round(c["نفرساعت غیبت"].sum()))
    cancelled = int((st_ == ST_CANCELLED).sum())
    with_learners = act[act[C_LEARN] > 0]
    return {
        "classes": int(len(c)), "held": int(st_.isin(ST_HELD).sum()), "running": int((st_ == ST_RUNNING).sum()),
        "planned": int((st_ == ST_PLANNED).sum()), "cancelled": cancelled, "cancel_pct": _pct(cancelled, len(c)),
        "presence": presence, "absence": absence, "attendance_pct": _pct(presence, presence + absence),
        "enrolled": int(act[C_LEARN].sum()),
        "avg_learners": float(with_learners[C_LEARN].mean()) if len(with_learners) else 0.0,
        "courses": int(c[C_COURSE].nunique()), "class_hours": int(round(act[C_DUR].sum())),
        "per_capita": (presence / personnel) if personnel and personnel > 0 else None,
    }


def class_monthly(c):
    g = c.groupby("ماه شروع")
    out = pd.DataFrame({
        "کلاس": g.size(),
        "لغوشده": g[C_STATUS].apply(lambda s: int((s == ST_CANCELLED).sum())),
        "نفرساعت حضور": g["نفرساعت حضور"].sum(),
        "نفرساعت غیبت": g["نفرساعت غیبت"].sum(),
        "فراگیران (ثبت‌نام)": g[C_LEARN].sum(),
    })
    tot = out["نفرساعت حضور"] + out["نفرساعت غیبت"]
    out["درصد حضور"] = (out["نفرساعت حضور"] / tot * 100).where(tot > 0).round(1)
    out.index.name = "ماه"
    return out.reset_index().sort_values("ماه")


def composition(c, col):
    """ترکیب کلاس‌ها بر اساس یک ستون: تعداد، نفرساعت حضور، ثبت‌نام و سهم هر کدام."""
    if col not in c.columns or c.empty:
        return pd.DataFrame()
    x = c.copy()
    x[col] = x[col].fillna(UNKNOWN)
    g = x.groupby(col)
    out = pd.DataFrame({"کلاس": g.size(), "نفرساعت حضور": g["نفرساعت حضور"].sum(),
                        "فراگیران (ثبت‌نام)": g[C_LEARN].sum(), "ساعت کلاس": g[C_DUR].sum()})
    for base, name in (("کلاس", "سهم کلاس (٪)"), ("نفرساعت حضور", "سهم نفرساعت (٪)"), ("فراگیران (ثبت‌نام)", "سهم فراگیران (٪)")):
        total = out[base].sum()
        out[name] = (out[base] / total * 100).round(1) if total else 0.0
    return out.sort_values("کلاس", ascending=False).reset_index()


def organizer_summary(c, col):
    """آمار هر برگزارکننده/حوزه، با نرخ لغو (روی همه وضعیت‌ها)."""
    if col not in c.columns or c.empty:
        return pd.DataFrame()
    g = c.groupby(col)
    out = pd.DataFrame({
        "کلاس": g.size(),
        "لغوشده": g[C_STATUS].apply(lambda s: int((s == ST_CANCELLED).sum())),
        "نفرساعت حضور": g["نفرساعت حضور"].sum(),
        "نفرساعت غیبت": g["نفرساعت غیبت"].sum(),
        "فراگیران (ثبت‌نام)": g[C_LEARN].sum(),
    })
    out["درصد لغو"] = (out["لغوشده"] / out["کلاس"] * 100).round(1)
    tot = out["نفرساعت حضور"] + out["نفرساعت غیبت"]
    out["درصد حضور"] = (out["نفرساعت حضور"] / tot * 100).where(tot > 0).round(1)
    return out.sort_values("کلاس", ascending=False).reset_index()


def class_course_table(c):
    g = c.groupby(C_COURSE)
    out = pd.DataFrame({"کلاس": g.size(), "فراگیران (ثبت‌نام)": g[C_LEARN].sum(),
                        "نفرساعت حضور": g["نفرساعت حضور"].sum(), "نفرساعت غیبت": g["نفرساعت غیبت"].sum()})
    if "نام دوره" in c.columns:
        out.insert(0, "نام دوره", g["نام دوره"].first().fillna(""))
    tot = out["نفرساعت حضور"] + out["نفرساعت غیبت"]
    out["درصد حضور"] = (out["نفرساعت حضور"] / tot * 100).where(tot > 0).round(1)
    return out.sort_values("نفرساعت حضور", ascending=False).reset_index()


def staff_summary(c, col, exclude=(TEACHER_PLACEHOLDER,)):
    """بار کاری اساتید / مسئولان اجرا / برنامه‌ریزان (جانگهدار «دوره اعزام است» کنار گذاشته می‌شود)."""
    if col not in c.columns:
        return pd.DataFrame()
    x = c[~c[col].isin(exclude)] if exclude else c
    x = x[x[col].notna()]
    if x.empty:
        return pd.DataFrame()
    g = x.groupby(col)
    out = pd.DataFrame({"کلاس": g.size(), "ساعت کلاس": g[C_DUR].sum(),
                        "فراگیران (ثبت‌نام)": g[C_LEARN].sum(), "نفرساعت حضور": g["نفرساعت حضور"].sum()})
    return out.sort_values(["کلاس", "نفرساعت حضور"], ascending=False).reset_index()


def cancel_reasons(c):
    x = c[c[C_STATUS] == ST_CANCELLED]
    if x.empty or C_CANCEL_REASON not in x.columns:
        return pd.DataFrame()
    vc = x[C_CANCEL_REASON].fillna("ثبت نشده").value_counts()
    out = vc.rename_axis("علت لغو").reset_index(name="تعداد")
    out["درصد"] = (out["تعداد"] / out["تعداد"].sum() * 100).round(1)
    return out


def class_quality(c):
    st_ = c[C_STATUS]
    n = len(c)
    rows = []
    finished = st_.isin(ST_HELD)
    rows.append(("کلاس پایان‌یافته بدون ثبت نفرساعت حضور", int((finished & c[C_CLS_P].isna()).sum()),
                 "وضعیت «اختتام» یا «پایان یافته» ولی حضور ثبت نشده"))
    rows.append(("کلاس در حال اجرا بدون ثبت حضور", int(((st_ == ST_RUNNING) & c[C_CLS_P].isna()).sum()),
                 "ممکن است هنوز جلسه‌ای برگزار نشده باشد"))
    rows.append(("کلاس لغوشده دارای حضور ثبت‌شده", int(((st_ == ST_CANCELLED) & (c["نفرساعت حضور"] > 0)).sum()), "ناسازگاری وضعیت و حضور"))
    rows.append(("کلاس غیرلغو و غیربرنامه‌ریزی با صفر فراگیر", int((~st_.isin([ST_CANCELLED, ST_PLANNED]) & (c[C_LEARN] == 0)).sum()),
                 "ثبت‌نام انجام نشده یا دوره اعزام"))
    missing_req = int((c[C_REQUEST] == UNKNOWN).sum()) if C_REQUEST in c.columns else 0
    rows.append(("کلاس بدون «درخواست آموزشی»", missing_req, f"{_pct(missing_req, n):.1f}٪ کلاس‌ها؛ در محاسبه سهم دوره‌های موردی اثر دارد"))
    if C_TEACHER in c.columns:
        rows.append(("کلاس با استاد «دوره اعزام است»", int((c[C_TEACHER] == TEACHER_PLACEHOLDER).sum()),
                     "نام استاد واقعی ثبت نشده؛ در رتبه‌بندی اساتید نیامده"))
    other = c.loc[c["گروه آموزشی"] == UNKNOWN_GROUP, "نفرساعت حضور"].sum()
    rows.append(("نفرساعت حضور در گروه «سایر / نامشخص»", int(other),
                 f"{_pct(other, c['نفرساعت حضور'].sum()):.1f}٪ از کل؛ پیشوندهای ناشناخته: "
                 + ("، ".join(sorted(c.loc[c['گروه آموزشی'] == UNKNOWN_GROUP, 'شناسه آموزش'].unique())) or "—")))
    bad_dates = int((c[C_END].notna() & c[C_START].notna() & (c[C_END].astype(str) < c[C_START].astype(str))).sum()) if C_END in c.columns else 0
    rows.append(("کلاس با تاریخ پایان قبل از شروع", bad_dates, ""))
    return pd.DataFrame(rows, columns=["مورد", "مقدار", "توضیح"])


# ----------------------------------------------------------------------------
# تقویم آموزشی: وضعیت کلاس‌های تقویمی و درصد تحقق تقویم
# ----------------------------------------------------------------------------
MONTH_NAMES = {"فروردین": 1, "اردیبهشت": 2, "خرداد": 3, "تیر": 4, "مرداد": 5, "شهریور": 6,
               "مهر": 7, "آبان": 8, "آذر": 9, "دی": 10, "بهمن": 11, "اسفند": 12}
CAL_CODE, CAL_NAME, CAL_MONTH, CAL_COUNT = "کد دوره", "نام دوره", "ماه", "تعداد برنامه‌ریزی‌شده"
STATE_HELD, STATE_RUNNING, STATE_CANCELLED, STATE_PLANNED = "برگزارشده", "در حال اجرا", "لغوشده", "برنامه‌ریزی‌شده (آغاز نشده)"


def _g2j(gy, gm, gd):
    """تبدیل تاریخ میلادی به شمسی (الگوریتم استاندارد جلالی)."""
    g_d_m = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
    gy2 = gy + 1 if gm > 2 else gy
    days = 355666 + (365 * gy) + ((gy2 + 3) // 4) - ((gy2 + 99) // 100) + ((gy2 + 399) // 400) + gd + g_d_m[gm - 1]
    jy = -1595 + (33 * (days // 12053))
    days %= 12053
    jy += 4 * (days // 1461)
    days %= 1461
    if days > 365:
        jy += (days - 1) // 365
        days = (days - 1) % 365
    jm = 1 + (days // 31) if days < 186 else 7 + ((days - 186) // 30)
    jd = 1 + (days % 31) if days < 186 else 1 + ((days - 186) % 30)
    return jy, jm, jd


def _norm_course_code(v):
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return np.nan
    s = normalize_text(str(v))
    if not isinstance(s, str):
        return np.nan
    return s.upper().split("-")[0].strip() or np.nan     # اگر کد کلاس باشد، پیشوند کد دوره برداشته می‌شود


def _to_month(v, default_year=None):
    """مقدار سلول تقویم را به «سال/ماه» شمسی تبدیل می‌کند؛ در صورت ناتوانی NaN."""
    import datetime as _dt
    if v is None:
        return np.nan
    try:
        if pd.isna(v):
            return np.nan
    except (TypeError, ValueError):
        pass
    if isinstance(v, (_dt.datetime, _dt.date, pd.Timestamp)):
        jy, jm, _ = _g2j(v.year, v.month, v.day)
        return f"{jy}/{jm:02d}"
    if isinstance(v, (int, float)) and 1 <= int(v) <= 12:
        return f"{default_year}/{int(v):02d}" if default_year else np.nan
    s = normalize_text(str(v))
    if not isinstance(s, str):
        return np.nan
    s = s.translate(_DIGIT_FIX)
    m = re.match(r"^(\d{4})[/\-.](\d{1,2})", s)
    if m and 1 <= int(m.group(2)) <= 12:
        return f"{m.group(1)}/{int(m.group(2)):02d}"
    if s in MONTH_NAMES and default_year:
        return f"{default_year}/{MONTH_NAMES[s]:02d}"
    if s.isdigit() and 1 <= int(s) <= 12 and default_year:
        return f"{default_year}/{int(s):02d}"
    return np.nan


def read_calendar_raw(path, sheet=None):
    """فایل تقویم آموزشی را می‌خواند؛ ردیف سربرگ را خودکار پیدا می‌کند. خروجی: (DataFrame، نام شیت)"""
    if str(path).lower().endswith(".csv"):
        try:
            raw = pd.read_csv(path, encoding="utf-8-sig")
        except UnicodeDecodeError:
            raw = pd.read_csv(path, encoding="cp1256")
        return normalize_dataframe(raw).dropna(how="all"), "csv"
    with pd.ExcelFile(path) as xls:
        names = xls.sheet_names
    sheet = sheet if sheet in names else names[0]
    head = read_excel_fast(path, sheet, nrows=25, header=None)
    counts = [sum(isinstance(v, str) and v.strip() != "" for v in head.iloc[i].tolist()) for i in range(len(head))]
    need = max(2, int(0.6 * max(counts or [0])))
    header_row = next((i for i, c in enumerate(counts) if c >= need), 0)
    raw = normalize_dataframe(read_excel_fast(path, sheet, header=header_row))
    raw = raw.dropna(how="all").dropna(axis=1, how="all")
    raw.columns = [str(c) for c in raw.columns]
    return raw.reset_index(drop=True), sheet


def executed_classes_frame(c, mapping=None):
    """جدول یک‌ردیف-به-ازای-هر-کلاس با ستون‌های لازم برای تطبیق با تقویم (از هر دو نوع فایل)."""
    mapping = mapping or DEFAULT_GROUP_MAPPING
    cols = [x for x in (C_CLASS, C_COURSE, C_COURSE_TITLE, "نام دوره", C_STATUS, C_START, C_CREATED) if x in c.columns]
    ex = c.drop_duplicates(C_CLASS)[cols].copy() if C_CLASS in c.columns else c[cols].copy()
    ex["_code"] = ex[C_COURSE].map(_norm_course_code)
    ex["_month"] = ex[C_START].astype(str).str[:7] if C_START in ex.columns else np.nan
    st_ = ex[C_STATUS] if C_STATUS in ex.columns else pd.Series(STATE_RUNNING, index=ex.index)
    ex["_state"] = np.select([st_.isin(ST_HELD), st_ == ST_CANCELLED, st_ == ST_PLANNED], [STATE_HELD, STATE_CANCELLED, STATE_PLANNED], default=STATE_RUNNING)
    ex["_group"] = ex["_code"].astype(str).str[:2].map(mapping).fillna(UNKNOWN_GROUP)
    return ex


def calendar_class_status(d, created_year, start_year):
    """کلاس‌های تقویمی (ایجاد در سال قبل و شروع در سال جاری) به تفکیک وضعیت و ماه شروع."""
    need = (C_CLASS, C_CREATED, C_START)
    if any(c not in d.columns for c in need):
        return pd.DataFrame(), pd.DataFrame()
    cl = class_level(d)
    m = cl[C_CREATED].astype(str).str.startswith(str(created_year)) & cl[C_START].astype(str).str.startswith(str(start_year))
    cal = cl[m]
    if cal.empty:
        return pd.DataFrame(), pd.DataFrame()
    status = cal[C_STATUS].fillna(UNKNOWN) if C_STATUS in cal.columns else pd.Series(UNKNOWN, index=cal.index)
    pres = d[d[C_CLASS].isin(cal[C_CLASS])].groupby(C_CLASS)[C_PRES].sum()
    by_status = pd.DataFrame({"کلاس": status.groupby(status).size(),
                              "نفرساعت حضور": cal.assign(_p=cal[C_CLASS].map(pres)).groupby(status)["_p"].sum().astype(int)})
    by_status = by_status.rename_axis("وضعیت").reset_index()
    by_month = cal.groupby(cal[C_START].astype(str).str[:7]).size().rename("کلاس").rename_axis("ماه شروع").reset_index()
    return by_status, by_month
