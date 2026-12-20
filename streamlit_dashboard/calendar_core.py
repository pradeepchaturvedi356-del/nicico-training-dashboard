# -*- coding: utf-8 -*-
"""
calendar_core.py - تحقق تقویم آموزشی: تطبیق فایل تقویم با فایل اصلی (بدون وابستگی به رابط)

هر ردیف تقویم یک «برنامه» است (کد کلاس یا کد دوره). نتیجهٔ هر برنامه در فایل اصلی یکی از این‌هاست:
  برگزارشده در زمان تقویم / برگزارشده در ماه دیگر / لغوشده / در فایل اصلی هست ولی برگزار نشده /
  در فایل اصلی نیست / هنوز موعد نشده
تحقق = برگزارشده (اختتام، پایان‌یافته) + در حال اجرا. درصد تحقق روی برنامه‌های سررسیدشده حساب می‌شود.
"""
import datetime as _dt
import re

import numpy as np
import pandas as pd

import report_core as rc

MONTHS = ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور", "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"]

OUT_ON_TIME = "برگزارشده در زمان تقویم"
OUT_SHIFTED = "برگزارشده در ماه دیگر"
OUT_CANCELLED = "لغوشده"
OUT_NOT_HELD = "در فایل اصلی هست، برگزار نشده"
OUT_MISSING = "کد در فایل اصلی نیست"
OUT_NOT_DUE = "هنوز موعد نشده"
OUTCOMES = [OUT_ON_TIME, OUT_SHIFTED, OUT_CANCELLED, OUT_NOT_HELD, OUT_MISSING, OUT_NOT_DUE]

LEVEL_CLASS, LEVEL_COURSE = "کد کلاس", "کد دوره"
UNKNOWN_MONTH = "نامشخص"


# ----------------------------------------------------------------------------
# تاریخ و کد
# ----------------------------------------------------------------------------
def today_jalali():
    t = _dt.date.today()
    y, m, d = rc._g2j(t.year, t.month, t.day)
    return f"{y}/{m:02d}/{d:02d}"


def _jord(date):
    """شمارهٔ تقریبی روز برای محاسبهٔ اختلاف دو تاریخ شمسی."""
    y, m, d = (int(x) for x in date.split("/"))
    before = (m - 1) * 31 if m <= 7 else 186 + (m - 7) * 30
    return y * 366 + before + d


def day_gap(a, b):
    try:
        return abs(_jord(a) - _jord(b))
    except (AttributeError, ValueError, TypeError):
        return np.nan


def month_label(key):
    """«1405/04» ← «تیر 1405»."""
    if not isinstance(key, str) or not re.fullmatch(r"\d{4}/\d{2}", key):
        return UNKNOWN_MONTH
    return f"{MONTHS[int(key[5:7]) - 1]} {key[:4]}"


def month_sort_key(key):
    return key if isinstance(key, str) and re.fullmatch(r"\d{4}/\d{2}", key) else "9999/99"


def norm_code(v):
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return np.nan
    s = rc.normalize_text(str(v))
    if not isinstance(s, str):
        return np.nan
    s = s.translate(rc._DIGIT_FIX).upper().strip()
    return s or np.nan


def is_class_code(code):
    return isinstance(code, str) and code.count("-") >= 2


def course_of(code):
    return code.split("-")[0] if isinstance(code, str) else np.nan


def to_date(v, default_year=None):
    """سلول تقویم را به «YYYY/MM/DD» شمسی تبدیل می‌کند؛ اگر فقط ماه باشد NaN (ماه جدا خوانده می‌شود)."""
    if v is None:
        return np.nan
    try:
        if pd.isna(v):
            return np.nan
    except (TypeError, ValueError):
        pass
    if isinstance(v, (_dt.datetime, _dt.date, pd.Timestamp)):
        y, m, d = rc._g2j(v.year, v.month, v.day)
        return f"{y}/{m:02d}/{d:02d}"
    s = rc.normalize_text(str(v))
    if not isinstance(s, str):
        return np.nan
    s = s.translate(rc._DIGIT_FIX).strip()
    m = re.match(r"^(\d{4})[/\-.](\d{1,2})[/\-.](\d{1,2})", s)
    if m and 1 <= int(m.group(2)) <= 12 and 1 <= int(m.group(3)) <= 31:
        y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if y > 1700:          # تاریخ میلادی نوشته‌شده به‌صورت متن
            y, mo, d = rc._g2j(y, mo, d)
        return f"{y}/{mo:02d}/{d:02d}"
    return np.nan


def guess_columns(columns):
    cols = [str(c) for c in columns]

    def find(keys, exclude=()):
        for k in keys:
            for c in cols:
                if k in c and not any(e in c for e in exclude):
                    return c
        return None
    return {"code": find(("کد کلاس", "کد دوره", "کد")),
            "name": find(("نام دوره", "عنوان دوره", "عنوان", "دوره"), exclude=("کد",)),
            "date": find(("تاریخ شروع", "تاریخ برنامه", "تاریخ اجرا", "ماه", "تاریخ"), exclude=("پایان",))}


# ----------------------------------------------------------------------------
# آماده‌سازی تقویم و فایل اصلی
# ----------------------------------------------------------------------------
def prepare_calendar(raw, code_col, name_col=None, date_col=None, default_year=None, mapping=None):
    """ردیف‌های تقویم ← جدول استاندارد (code, course, name, date, month, group)."""
    mapping = mapping or rc.DEFAULT_GROUP_MAPPING
    out = pd.DataFrame({"code": raw[code_col].map(norm_code)})
    out = out[out["code"].notna()]
    ok = out["code"].astype(str).str.contains(r"[A-Z0-9]", regex=True)      # ردیف‌های «جمع» و مانند آن حذف شوند
    out = out[ok]
    src = raw.loc[out.index]
    out["name"] = src[name_col].map(lambda v: rc.normalize_text(v) if isinstance(v, str) else v) if name_col else np.nan
    if date_col:
        out["date"] = src[date_col].map(lambda v: to_date(v, default_year))
        month = out["date"].astype(str).str[:7].where(out["date"].notna(), np.nan)
        fallback = src[date_col].map(lambda v: rc._to_month(v, default_year))
        out["month"] = month.fillna(fallback)
    else:
        out["date"] = np.nan
        out["month"] = np.nan
    out["course"] = out["code"].map(course_of)
    out["group"] = out["course"].astype(str).str[:2].map(mapping).fillna(rc.UNKNOWN_GROUP)
    return out.reset_index(drop=True)


def detect_level(cal):
    """اگر بیشتر کدها شکل کد کلاس (با خط تیره) دارند، تطبیق در سطح کلاس است؛ وگرنه در سطح دوره."""
    if cal.empty:
        return LEVEL_COURSE
    return LEVEL_CLASS if cal["code"].map(is_class_code).mean() >= 0.5 else LEVEL_COURSE


def main_classes(df, kind, mapping=None):
    """جدول یک‌ردیف-برای-هر-کلاس از فایل اصلی: class, course, title, status, state, start, created, month, learners."""
    ex = rc.executed_classes_frame(df, mapping)
    start_s = ex[rc.C_START].map(to_date) if rc.C_START in ex.columns else pd.Series(np.nan, index=ex.index)
    created_s = ex[rc.C_CREATED].map(to_date) if rc.C_CREATED in ex.columns else pd.Series(np.nan, index=ex.index)
    out = pd.DataFrame({
        "class": ex[rc.C_CLASS].map(norm_code) if rc.C_CLASS in ex.columns else np.nan,
        "course": ex[rc.C_COURSE].map(norm_code),
        "status": ex[rc.C_STATUS] if rc.C_STATUS in ex.columns else np.nan,
        "state": ex["_state"],
        "start": start_s,
        "created": created_s,
        "group": ex["_group"],
    })
    title = "نام دوره" if "نام دوره" in ex.columns else (rc.C_COURSE_TITLE if rc.C_COURSE_TITLE in ex.columns else None)
    out["title"] = ex[title] if title else np.nan
    out["month"] = out["start"].astype(str).str[:7].where(out["start"].notna(), np.nan)
    if kind == rc.KIND_CLASSES and rc.C_LEARN in ex.columns:
        out["learners"] = pd.to_numeric(ex[rc.C_LEARN], errors="coerce").fillna(0).astype(int)
    else:
        src = df
        if rc.C_CLASS in src.columns:
            g = src.groupby(src[rc.C_CLASS].astype(object), observed=True)
            cnt = g[rc.C_NID].nunique() if rc.C_NID in src.columns else g.size()
            out["learners"] = ex[rc.C_CLASS].astype(object).map(cnt).fillna(0).astype(int).to_numpy()
        else:
            out["learners"] = 1
    out = out[out["class"].notna()] if out["class"].notna().any() else out
    return out.reset_index(drop=True)


# ----------------------------------------------------------------------------
# تطبیق
# ----------------------------------------------------------------------------
_STATE_RANK = {rc.STATE_HELD: 0, rc.STATE_RUNNING: 0, rc.STATE_PLANNED: 1, rc.STATE_CANCELLED: 2}


def _assign_by_course(cal, main):
    """وقتی تقویم فقط کد دوره دارد: هر ردیف تقویم به یک کلاس همان دوره نسبت داده می‌شود (اول هم‌ماه، بعد هر ماه)."""
    result = pd.Series(np.nan, index=cal.index, dtype=object)
    used = set()
    by_course = {c: g for c, g in main.groupby("course")}
    order = cal.assign(_m=cal["month"].map(month_sort_key), _d=cal["date"].fillna("")).sort_values(["_m", "_d"]).index
    for pass_no in (1, 2):
        for idx in order:
            if pd.notna(result[idx]):
                continue
            g = by_course.get(cal.at[idx, "course"])
            if g is None:
                continue
            cand = g[~g["class"].isin(used)]
            if pass_no == 1:
                if pd.isna(cal.at[idx, "month"]):
                    continue
                cand = cand[cand["month"] == cal.at[idx, "month"]]
            if cand.empty:
                continue
            is_cal_rank = (~cand["is_cal_created"]).astype(int) if "is_cal_created" in cand.columns else 0
            cand = cand.assign(_c=is_cal_rank, _r=cand["state"].map(_STATE_RANK).fillna(1)).sort_values(["_c", "_r", "start"])
            pick = cand.iloc[0]["class"]
            result[idx] = pick
            used.add(pick)
    return result


def compare(cal, main, cutoff, level=None):
    """
    cal: خروجی prepare_calendar ؛ main: خروجی main_classes ؛ cutoff: «YYYY/MM/DD» (برنامه‌های بعد از آن «هنوز موعد نشده»).
    خروجی: dict(detail, monthly, out, kpis, level, scope, duplicates)
    """
    level = level or detect_level(cal)
    cal = cal.copy()
    dupes = 0
    if level == LEVEL_CLASS:
        dupes = int(cal["code"].duplicated().sum())
        cal = cal.drop_duplicates("code").reset_index(drop=True)
        cal["main_class"] = cal["code"]
    else:
        cal["main_class"] = _assign_by_course(cal, main)
    m = main.drop_duplicates("class").set_index("class")
    j = cal.join(m[["status", "state", "start", "month", "learners", "title"]].add_prefix("m_"), on="main_class")
    j.loc[j["main_class"].isna(), ["m_status", "m_state", "m_start", "m_month", "m_learners", "m_title"]] = np.nan

    state = j["m_state"]
    found = state.notna()
    executed = state.isin([rc.STATE_HELD, rc.STATE_RUNNING])
    shifted = executed & j["month"].notna() & j["m_month"].notna() & (j["m_month"] != j["month"])
    cut_m = cutoff[:7]
    due = np.where(j["date"].notna(), j["date"].fillna("") <= cutoff, np.where(j["month"].notna(), j["month"].fillna("") <= cut_m, True))
    j["نتیجه"] = np.select(
        [executed & ~shifted, shifted, state.eq(rc.STATE_CANCELLED), ~due, found],
        [OUT_ON_TIME, OUT_SHIFTED, OUT_CANCELLED, OUT_NOT_DUE, OUT_NOT_HELD], default=OUT_MISSING)
    course_n = main.groupby("course").size()
    course_exec = main[main["state"].isin([rc.STATE_HELD, rc.STATE_RUNNING])].groupby("course").size()
    j["ماه"] = j["month"].map(month_label)
    j["_mk"] = j["month"].map(month_sort_key)
    j["اختلاف (روز)"] = [day_gap(a, b) if (isinstance(a, str) and isinstance(b, str)) else np.nan for a, b in zip(j["date"], j["m_start"])]
    detail = pd.DataFrame({
        "ماه": j["ماه"], "_mk": j["_mk"], level: j["code"], "نام دوره": j["name"], "گروه آموزشی": j["group"],
        "تاریخ برنامه": j["date"], "کد کلاس در فایل اصلی": j["main_class"] if level == LEVEL_COURSE else np.nan,
        "وضعیت در فایل اصلی": j["m_status"], "تاریخ شروع در فایل اصلی": j["m_start"],
        "فراگیر در فایل اصلی": j["m_learners"],
        "کلاس‌های این دوره در فایل اصلی": j["course"].map(course_n).fillna(0).astype(int),
        "از آن‌ها اجراشده": j["course"].map(course_exec).fillna(0).astype(int),
        "نتیجه": j["نتیجه"], "اختلاف (روز)": j["اختلاف (روز)"]})
    if level == LEVEL_CLASS:
        detail = detail.drop(columns="کد کلاس در فایل اصلی")
    if detail["نام دوره"].isna().all():
        detail["نام دوره"] = j["m_title"]
    else:
        detail["نام دوره"] = detail["نام دوره"].fillna(j["m_title"])
    detail = detail.sort_values(["_mk", level]).reset_index(drop=True)

    # --- کلاس‌های اجراشده‌ای که در تقویم نیستند (در بازهٔ ماه‌های تقویم)
    months = cal["month"].dropna()
    lo, hi = (months.min(), months.max()) if len(months) else (None, None)
    exe = main[main["state"].isin([rc.STATE_HELD, rc.STATE_RUNNING])]
    scope = exe[(exe["month"] >= lo) & (exe["month"] <= hi)] if lo else exe
    matched = set(cal["main_class"].dropna())
    out = scope[~scope["class"].isin(matched)].copy()
    out_course = scope[~scope["course"].isin(set(cal["course"]))]
    out = out.assign(**{"دورهٔ این کلاس در تقویم": np.where(out["course"].isin(set(cal["course"])), "هست", "نیست")})
    out_tbl = pd.DataFrame({
        "ماه": out["month"].map(month_label), "_mk": out["month"].map(month_sort_key), "کد کلاس": out["class"], "کد دوره": out["course"],
        "نام دوره": out["title"], "گروه آموزشی": out["group"], "تاریخ شروع": out["start"], "وضعیت": out["status"],
        "فراگیر": out["learners"], "دورهٔ این کلاس در تقویم": out["دورهٔ این کلاس در تقویم"]}).sort_values(["_mk", "کد کلاس"]).reset_index(drop=True)

    # --- جدول ماهانه
    counts = detail.groupby(["_mk", "ماه", "نتیجه"]).size().unstack(fill_value=0)
    for o in OUTCOMES:
        if o not in counts.columns:
            counts[o] = 0
    counts = counts[OUTCOMES]
    monthly = counts.copy()
    monthly.insert(0, "برنامه‌ریزی‌شده", monthly.sum(axis=1))
    due_n = monthly["برنامه‌ریزی‌شده"] - monthly[OUT_NOT_DUE]
    monthly["درصد تحقق"] = np.where(due_n > 0, (monthly[OUT_ON_TIME] + monthly[OUT_SHIFTED]) / due_n.replace(0, np.nan) * 100, np.nan).round(1)
    if len(out_tbl):
        extra_m = out_tbl.groupby(["_mk", "ماه"]).size().rename("اجراشده خارج از تقویم")
        monthly = monthly.join(extra_m, how="outer")
    else:
        monthly["اجراشده خارج از تقویم"] = 0
    for c in monthly.columns:
        if c != "درصد تحقق":
            monthly[c] = monthly[c].fillna(0).astype(int)
    monthly = monthly.reset_index().sort_values("_mk")
    monthly = monthly[["ماه", "_mk", "برنامه‌ریزی‌شده"] + OUTCOMES[:2] + ["درصد تحقق"] + OUTCOMES[2:] + ["اجراشده خارج از تقویم"]]

    # --- شاخص‌ها
    n = len(detail)
    vc = detail["نتیجه"].value_counts()
    c = {o: int(vc.get(o, 0)) for o in OUTCOMES}
    realized = c[OUT_ON_TIME] + c[OUT_SHIFTED]
    due_total = n - c[OUT_NOT_DUE]
    with_learner = int((detail["فراگیر در فایل اصلی"].fillna(0) > 0).sum())
    miss = detail[detail["نتیجه"] == OUT_MISSING]
    missing_course_present = int((miss["کلاس‌های این دوره در فایل اصلی"] > 0).sum())
    scope_classes, out_classes = int(len(scope)), int(len(out))
    scope_courses, out_courses = int(scope["course"].nunique()), int(out_course["course"].nunique())
    kpis = {
        "planned": n, "due": due_total, "realized": realized, "pct": rc._pct(realized, due_total),
        "with_learner": with_learner, "pct_learner": rc._pct(with_learner, n),
        "missing_course_present": missing_course_present, "missing_course_absent": int(len(miss)) - missing_course_present,
        "counts": c, "off_time": c[OUT_SHIFTED] + c[OUT_CANCELLED] + c[OUT_NOT_HELD] + c[OUT_MISSING],
        "scope_classes": scope_classes, "out_classes": out_classes, "pct_out_classes": rc._pct(out_classes, scope_classes),
        "scope_courses": scope_courses, "out_courses": out_courses, "pct_out_courses": rc._pct(out_courses, scope_courses),
        "out_with_course_in_cal": int((out["دورهٔ این کلاس در تقویم"] == "هست").sum()),
    }
    return {"detail": detail, "monthly": monthly, "out": out_tbl, "kpis": kpis, "level": level,
            "scope": (lo, hi), "duplicates": dupes}


# ----------------------------------------------------------------------------
# تحلیل نیمسال اول و دوم (تشخیص کلاس تقویمی از روی تاریخ ایجاد قبل از نیمسال)
# ----------------------------------------------------------------------------
def semester_bounds(year, semester):
    """بازه تاریخ شروع و عنوان نیمسال اول (۱ فروردین تا ۳۱ شهریور) یا دوم (۱ مهر تا ۳۰ اسفند)."""
    y = int(year)
    if int(semester) == 1:
        return f"{y}/01/01", f"{y}/06/31", f"نیمسال اول {y} (۱ فروردین تا ۳۱ شهریور)"
    return f"{y}/07/01", f"{y}/12/30", f"نیمسال دوم {y} (۱ مهر تا ۳۰ اسفند)"


def semester_slice(main, year, semester):
    """کلاس‌های شروع‌شده در بازه نیمسال + برچسب تقویمی (ایجاد قبل از شروع نیمسال)."""
    sem_start, sem_end, label = semester_bounds(year, semester)
    has_created = "created" in main.columns and main["created"].notna().any()
    st_s = main["start"].fillna("").astype(str)
    sem = main[(st_s >= sem_start) & (st_s <= sem_end)].copy()
    if has_created:
        cr_s = sem["created"].fillna("").astype(str)
        sem["is_cal_created"] = sem["created"].notna() & (cr_s < sem_start)
    else:
        sem["is_cal_created"] = False
    return sem.reset_index(drop=True), has_created, sem_start, sem_end, label


def semester_overview(main, year, semester):
    """آمار کلاس‌های نیمسال و تفکیک کلاس‌های تقویمی (ایجاد قبل از بازه نیمسال) از موردی."""
    sem, has_created, sem_start, sem_end, label = semester_slice(main, year, semester)
    total = int(len(sem))
    cal_df = sem[sem["is_cal_created"]] if has_created else sem.iloc[0:0]
    cal_n = int(len(cal_df))
    adhoc_n = total - cal_n
    cal_held = int(cal_df["state"].eq(rc.STATE_HELD).sum())
    cal_running = int(cal_df["state"].eq(rc.STATE_RUNNING).sum())
    cal_cancelled = int(cal_df["state"].eq(rc.STATE_CANCELLED).sum())
    cal_planned = int(cal_df["state"].eq(rc.STATE_PLANNED).sum())
    by_status = pd.DataFrame()
    if not cal_df.empty:
        s_col = cal_df["status"].fillna(rc.UNKNOWN)
        by_status = s_col.value_counts().rename_axis("وضعیت").reset_index(name="تعداد کلاس")
    by_month = pd.DataFrame()
    if not sem.empty:
        m_df = sem.assign(
            _mk=sem["month"].map(month_sort_key),
            ماه=sem["month"].map(month_label),
            نوع=np.where(sem["is_cal_created"], "تقویمی (ایجاد قبل از نیمسال)", "موردی (ایجاد حین نیمسال)"),
        )
        piv = m_df.groupby(["_mk", "ماه", "نوع"]).size().unstack(fill_value=0).reset_index().sort_values("_mk")
        for col in ("تقویمی (ایجاد قبل از نیمسال)", "موردی (ایجاد حین نیمسال)"):
            if col not in piv.columns:
                piv[col] = 0
        by_month = piv[["_mk", "ماه", "تقویمی (ایجاد قبل از نیمسال)", "موردی (ایجاد حین نیمسال)"]].reset_index(drop=True)
    return {
        "semester": int(semester), "year": int(year), "label": label,
        "start": sem_start, "end": sem_end, "has_created": has_created,
        "total": total, "cal_created": cal_n, "adhoc": adhoc_n,
        "cal_share_pct": round(rc._pct(cal_n, total), 1),
        "cal_held": cal_held, "cal_running": cal_running,
        "cal_planned": cal_planned, "cal_cancelled": cal_cancelled,
        "by_status": by_status, "by_month": by_month, "sem_df": sem,
    }


def compare_semester(cal, main, year, semester, cutoff, level=None):
    """
    تطبیق فایل تقویم آموزشی یک نیمسال با کلاس‌های شروع‌شده در بازه همان نیمسال.
    اگر ستون «تاریخ ایجاد» در فایل اصلی باشد، تطابق دقیق با کلاس‌های تقویمی (ایجاد قبل از شروع نیمسال)
    به‌صورت مجزا محاسبه و گزارش می‌شود.
    """
    sem, has_created, sem_start, sem_end, label = semester_slice(main, year, semester)
    effective_cutoff = min(cutoff, sem_end) if cutoff else sem_end
    res = compare(cal, sem, effective_cutoff, level=level)
    detail = res["detail"].copy()
    k = dict(res["kpis"])
    cal_map = sem.drop_duplicates("class").set_index("class")[["created", "is_cal_created"]] if not sem.empty else pd.DataFrame(columns=["created", "is_cal_created"])
    match_col = "کد کلاس در فایل اصلی" if "کد کلاس در فایل اصلی" in detail.columns else (LEVEL_CLASS if LEVEL_CLASS in detail.columns else None)
    if has_created and match_col and not cal_map.empty:
        matched_ids = detail[match_col]
        detail["تاریخ ایجاد در فایل اصلی"] = matched_ids.map(cal_map["created"])
        is_cal = matched_ids.map(cal_map["is_cal_created"]).fillna(False)
        in_main = detail["نتیجه"].isin([OUT_ON_TIME, OUT_SHIFTED, OUT_CANCELLED, OUT_NOT_HELD])
        detail["نوع کلاس در فایل اصلی"] = np.select(
            [in_main & is_cal, in_main & ~is_cal],
            ["تقویمی (ایجاد قبل از نیمسال)", "موردی (ایجاد حین نیمسال)"],
            default="—",
        )
        cal_only = sem[sem["is_cal_created"]].copy()
        res_cal_only = compare(cal, cal_only, effective_cutoff, level=level)
        kc = res_cal_only["kpis"]
        matched_cal_in_file = int((in_main & is_cal).sum())
        executed_cal_in_file = int((detail["نتیجه"].isin([OUT_ON_TIME, OUT_SHIFTED]) & is_cal).sum())
        k.update({
            "has_created": True,
            "sem_total_classes": int(len(sem)),
            "sem_cal_classes": int(len(cal_only)),
            "cal_matched_total": matched_cal_in_file,
            "cal_matched_executed": executed_cal_in_file,
            "cal_strict_realized": kc["realized"],
            "cal_strict_due": kc["due"],
            "cal_strict_pct": kc["pct"],
            "cal_strict_found": int(kc["planned"] - kc["counts"][OUT_MISSING] - kc["counts"][OUT_NOT_DUE]),
            "cal_file_coverage_pct": rc._pct(matched_cal_in_file, len(cal_only)),
        })
    else:
        k.update({
            "has_created": False,
            "sem_total_classes": int(len(sem)),
            "sem_cal_classes": 0,
            "cal_matched_total": 0,
            "cal_matched_executed": 0,
            "cal_strict_realized": k["realized"],
            "cal_strict_due": k["due"],
            "cal_strict_pct": k["pct"],
            "cal_strict_found": int(k["planned"] - k["counts"][OUT_MISSING] - k["counts"][OUT_NOT_DUE]),
            "cal_file_coverage_pct": 0.0,
        })
    res["detail"] = detail
    res["kpis"] = k
    res["semester"] = int(semester)
    res["year"] = int(year)
    res["label"] = label
    res["sem_bounds"] = (sem_start, sem_end)
    return res
