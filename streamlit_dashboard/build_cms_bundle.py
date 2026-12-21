# -*- coding: utf-8 -*-
"""
build_cms_bundle.py — سازنده بسته‌های داده سبک و بدون کد ملی برای داشبورد تمام‌وب در Esprit Portal CMS

ویژگی‌های نسخه ۲ (ویژه ۱۴۰۵ + تحقق تقویم دوفصلی):
  ۱. کش دائمی خودکار اکسل سال جدید (مانند ۱۴۰۵) در year_cache برای اجرای چندثانیه‌ای در دفعات بعد
  ۲. محاسبه هم‌زمان «مقایسه هم‌بازه (YTD) تا آخرین جلسه ثبت‌شده سال جاری» و «مقایسه کل سال» بین ۱۴۰۲ تا ۱۴۰۵
  ۳. تطبیق کامل تقویم آموزشی نیم‌سال اول و نیم‌سال دوم ۱۴۰۵ سایت با آمار واقعی (calendar_core) + نمایه فشرده کلاس‌ها برای تست مستقیم اکسل تقویم جدید در مرورگر ادمین

اجرا:
    py -3.13 build_cms_bundle.py
    py -3.13 build_cms_bundle.py --excel "E:\\hasanzadeh\\Claude\\excel\\na - Copy2.xlsx"
"""
import argparse
import datetime as _dt
import json
import os
import re
import shutil
import sys

import numpy as np
import pandas as pd

APP_DIR = os.path.dirname(os.path.abspath(__file__))
if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)

import calendar_core as calc
import compare_core as cc
import report_core as rc

MONTH_NAMES = cc.MONTH_NAMES  # فروردین .. اسفند

DEFAULT_EXCEL_1405 = r"E:\hasanzadeh\Claude\excel\na - Copy2.xlsx"
DEFAULT_CAL_SEM1 = r"E:\hasanzadeh\training_nicico_copy\site\uploads\42\2026\Mar\17\تقویم نیمسال اول 1405.xlsx"
DEFAULT_CAL_SEM2 = r"E:\hasanzadeh\Claude\excel\تقویم_سایت_دوم_1405.xlsx"

SITE_CAL_SEM1_URL = "/uploads/42/2026/Mar/17/تقویم نیمسال اول 1405.xlsx"
SITE_CAL_SEM2_URL = "/uploads/42/analytics_bundles/calendar_sem2_1405.xlsx"

CREATOR_COL = "ایجاد کننده کلاس"
SARCHESHMEH_CREATORS = (
    "abasi_sah",
    "abasinasab",
    "anari_e",
    "bagherpur_meysam",
    "esmaeili_mar",
    "ghalandari_l",
    "ghanatalnoji_s",
    "hajhasani_mo",
    "hasankhani_m",
    "kazeminejad",
    "khademi_r",
    "lotfi",
    "mahmoudy_a",
    "masoumi_mo",
    "mehravar_s",
    "mirzaee_me",
    "mohamadi_mostafa",
    "mohamadizadeh",
    "poormohamadali_alire",
    "pouladvand_m",
    "pouraminaie_ab",
    "pourbagheri_ha",
    "pouryousof",
    "raeisi_mey",
    "salaki_zohreh",
    "shahzadpoor",
    "shaikhakbari",
    "toraniyan_m",
    "zeynadini_reza",
)
SARCHESHMEH_CREATOR_SET = frozenset(SARCHESHMEH_CREATORS)


def _safe_float(v, digits=1):
    try:
        f = float(v)
        if np.isnan(f) or np.isinf(f):
            return 0.0
        return round(f, digits)
    except Exception:
        return 0.0


def _safe_int(v):
    try:
        f = float(v)
        if np.isnan(f) or np.isinf(f):
            return 0
        return int(round(f))
    except Exception:
        return 0


def _norm_date_series(series):
    return series.astype(str).str.translate(rc._DIGIT_FIX).str.strip()


def _extract_month(series):
    """استخراج عدد ماه (1..12) از تاریخ شمسی YYYY/MM/DD."""
    s = _norm_date_series(series)
    m = s.str.extract(r"^\s*\d{2,4}[/-](\d{1,2})[/-]\d{1,2}", expand=False)
    return pd.to_numeric(m, errors="coerce")


def _persian_md_label(md):
    """تبدیل '08/09' به '۹ آبان'."""
    try:
        m_str, d_str = md.split("/")
        m_i, d_i = int(m_str), int(d_str)
        if 1 <= m_i <= 12:
            return f"{d_i} {MONTH_NAMES[m_i - 1]}"
    except Exception:
        pass
    return md


def _detect_last_active_md(df, year):
    """آخرین ماه/روز (MM/DD) دارای فعالیت واقعی (حضور + غیبت > 0) در سال فعال."""
    act = (df[rc.C_PRES].fillna(0) + df[rc.C_ABS].fillna(0)) > 0
    prefix = f"{int(year)}/"
    candidates = []
    for col in (rc.C_SESSION, rc.C_START):
        if col in df.columns:
            s = _norm_date_series(df.loc[act, col])
            s = s[s.str.match(rf"^{int(year)}/\d{{2}}/\d{{2}}$")]
            if len(s):
                candidates.append(str(s.max())[5:10])
    if candidates:
        return max(candidates)
    return "12/29"


def _filter_ytd(df, year, end_md):
    """فیلتر هم‌بازه (۰۱/۰۱ تا end_md) مطابق منطق PeriodData در compare_core.py."""
    if len(df) == 0:
        return df
    lo, hi = f"{int(year)}/01/01", f"{int(year)}/{end_md}"
    date_col = rc.C_SESSION if rc.C_SESSION in df.columns else rc.C_START
    act = (df[rc.C_PRES].fillna(0) + df[rc.C_ABS].fillna(0)) > 0
    sd = _norm_date_series(df[date_col])
    return df[act & (sd >= lo) & (sd <= hi)]


def _prepare_df(df, code_map, group_map):
    df = cc.decode_codes(df, code_map)
    # محاسبه دقیق پرچم «کارکنان» مطابق منطق canonical در report_core.py (داشتن مجتمع، معاونت یا امور)
    org_cols = [c for c in rc.ORG_COLUMNS if c in df.columns]
    if org_cols:
        has_org = pd.Series(False, index=df.index)
        for oc in org_cols:
            s_oc = df[oc]
            valid_oc = s_oc.notna() & (~s_oc.astype(str).str.strip().isin(["", "nan", "None", "<NA>"]))
            has_org = has_org | valid_oc
        df["_emp"] = has_org.astype(int)
    else:
        df["_emp"] = 1

    # محاسبه پرچم «ایجاد کنندگان» (حوزه سرچشمه / دیگر حوزه‌ها) بر اساس ستون ایجاد کننده کلاس
    if CREATOR_COL in df.columns:
        cr_norm = (
            df[CREATOR_COL]
            .astype(object)
            .where(df[CREATOR_COL].notna(), "")
            .astype(str)
            .str.strip()
            .str.lower()
        )
        df["_creator_scope"] = np.where(cr_norm.isin(SARCHESHMEH_CREATOR_SET), "sarcheshmeh", "other")
        df["_creator_user"] = cr_norm
    else:
        df["_creator_scope"] = "sarcheshmeh"
        df["_creator_user"] = ""

    df = rc.add_groups(df, group_map)
    for col in (rc.C_PRES, rc.C_ABS):
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0.0)
        else:
            df[col] = 0.0

    m_col = pd.Series(np.nan, index=df.index, dtype="float64")
    if rc.C_SESSION in df.columns:
        m_col = _extract_month(df[rc.C_SESSION])
    if rc.C_START in df.columns:
        m_start = _extract_month(df[rc.C_START])
        m_col = m_col.fillna(m_start)
    df["_month"] = m_col.fillna(0).astype(int)

    # تاریخ جلسه نرمال‌شده (YYYY/MM/DD) با fallback به تاریخ شروع برای فیلتر بازه تاریخ جلسه
    s_dt = _norm_date_series(df[rc.C_SESSION]) if rc.C_SESSION in df.columns else pd.Series("", index=df.index)
    valid_s = s_dt.str.match(r"^\d{4}/\d{2}/\d{2}$")
    s_dt = s_dt.where(valid_s, "")
    if rc.C_START in df.columns:
        st_dt = _norm_date_series(df[rc.C_START])
        valid_st = st_dt.str.match(r"^\d{4}/\d{2}/\d{2}$")
        s_dt = s_dt.where(s_dt != "", st_dt.where(valid_st, ""))
    df["_sdate"] = s_dt

    df = cc.apply_aliases(df)

    text_cols = (
        "گروه آموزشی", "معاونت", "امور", "واحد", "مجتمع", "روش آموزش",
        "وضعیت کلاس", "نوع استاد", "نوع تخصصی", rc.C_COURSE, rc.C_COURSE_TITLE,
        rc.C_CLASS, "استاد",
    )
    for col in text_cols:
        if col in df.columns:
            # Categorical columns must be cast to object/str before replacing NaN with ""
            df[col] = df[col].astype(object).where(df[col].notna(), "").astype(str).replace({"nan": "", "None": "", "<NA>": ""}).str.strip()
        else:
            df[col] = ""

    return df


def _calc_kpis(df):
    pres = float(df[rc.C_PRES].sum()) if len(df) else 0.0
    abse = float(df[rc.C_ABS].sum()) if len(df) else 0.0
    tot = pres + abse
    att_pct = (pres / tot * 100.0) if tot > 0 else 0.0
    learners = int(df[rc.C_NID].dropna().astype(str).str.strip().replace("", np.nan).dropna().nunique()) if (len(df) and rc.C_NID in df.columns) else 0
    classes = int(df[rc.C_CLASS].replace("", np.nan).dropna().nunique()) if (len(df) and rc.C_CLASS in df.columns) else 0
    courses = int(df[rc.C_COURSE].replace("", np.nan).dropna().nunique()) if (len(df) and rc.C_COURSE in df.columns) else 0

    avg_score = 0.0
    scored_count = 0
    if len(df) and "نمره" in df.columns:
        sc = pd.to_numeric(df["نمره"], errors="coerce")
        sc = sc[(sc > 0) & (sc <= 100)]
        scored_count = int(sc.count())
        if scored_count > 0:
            avg_score = float(sc.mean())

    cancelled = 0
    if len(df) and "وضعیت کلاس" in df.columns and rc.C_CLASS in df.columns:
        c_df = df[df["وضعیت کلاس"].str.contains("لغو", na=False)]
        cancelled = int(c_df[rc.C_CLASS].replace("", np.nan).dropna().nunique())

    return {
        "presence_hours": _safe_float(pres, 1),
        "absence_hours": _safe_float(abse, 1),
        "attendance_pct": _safe_float(att_pct, 1),
        "unique_learners": learners,
        "total_classes": classes,
        "total_courses": courses,
        "avg_score": _safe_float(avg_score, 1),
        "scored_count": scored_count,
        "cancelled_classes": cancelled,
    }


def _calc_monthly(df):
    rows = []
    for m in range(1, 13):
        sub = df[df["_month"] == m] if len(df) else df
        p = float(sub[rc.C_PRES].sum()) if len(sub) else 0.0
        a = float(sub[rc.C_ABS].sum()) if len(sub) else 0.0
        t = p + a
        rows.append({
            "month": m,
            "name": MONTH_NAMES[m - 1],
            "presence": _safe_float(p, 1),
            "absence": _safe_float(a, 1),
            "attendance_pct": _safe_float((p / t * 100.0) if t > 0 else 0.0, 1),
            "classes": int(sub[rc.C_CLASS].replace("", np.nan).dropna().nunique()) if len(sub) else 0,
            "learners": int(sub[rc.C_NID].dropna().astype(str).str.strip().replace("", np.nan).dropna().nunique()) if (len(sub) and rc.C_NID in sub.columns) else 0,
        })
    return rows


def _calc_grouped(df, col, top_n=20, empty_label="نامشخص"):
    if col not in df.columns or len(df) == 0:
        return []
    tmp = df.copy()
    tmp["_k"] = tmp[col].replace("", empty_label)
    agg = tmp.groupby("_k", observed=True).agg(
        presence=(rc.C_PRES, "sum"),
        absence=(rc.C_ABS, "sum"),
        classes=(rc.C_CLASS, lambda s: s.replace("", np.nan).dropna().nunique()),
        learners=(rc.C_NID, lambda s: s.dropna().astype(str).str.strip().replace("", np.nan).dropna().nunique()) if rc.C_NID in tmp.columns else (rc.C_PRES, "count"),
    ).reset_index()
    agg = agg.sort_values("presence", ascending=False).head(top_n)
    out = []
    for _, r in agg.iterrows():
        p, a = float(r["presence"]), float(r["absence"])
        t = p + a
        out.append({
            "name": str(r["_k"]),
            "presence": _safe_float(p, 1),
            "absence": _safe_float(a, 1),
            "attendance_pct": _safe_float((p / t * 100.0) if t > 0 else 0.0, 1),
            "classes": _safe_int(r["classes"]),
            "learners": _safe_int(r["learners"]),
        })
    return out


def _calc_top_courses(df, top_n=18):
    if len(df) == 0:
        return []
    tmp = df[df[rc.C_COURSE] != ""].copy()
    if len(tmp) == 0:
        return []
    agg = tmp.groupby([rc.C_COURSE, rc.C_COURSE_TITLE, "گروه آموزشی"], observed=True).agg(
        presence=(rc.C_PRES, "sum"),
        absence=(rc.C_ABS, "sum"),
        classes=(rc.C_CLASS, lambda s: s.replace("", np.nan).dropna().nunique()),
        learners=(rc.C_NID, lambda s: s.dropna().astype(str).str.strip().replace("", np.nan).dropna().nunique()) if rc.C_NID in tmp.columns else (rc.C_PRES, "count"),
    ).reset_index()
    agg = agg.sort_values("presence", ascending=False).head(top_n)
    out = []
    for _, r in agg.iterrows():
        p, a = float(r["presence"]), float(r["absence"])
        t = p + a
        out.append({
            "code": str(r[rc.C_COURSE]),
            "title": str(r[rc.C_COURSE_TITLE]) or str(r[rc.C_COURSE]),
            "group": str(r["گروه آموزشی"]) or "سایر",
            "presence": _safe_float(p, 1),
            "classes": _safe_int(r["classes"]),
            "learners": _safe_int(r["learners"]),
            "attendance_pct": _safe_float((p / t * 100.0) if t > 0 else 0.0, 1),
        })
    return out


def _calc_evaluations(df):
    """درصد انجام ارزیابی‌ها در سطح کلاس یکتا (منطبق با report_core.evaluation_summary در داشبورد لوکال)."""
    out = {
        "reaction_pct": 0.0,
        "learning_pct": 0.0,
        "effectiveness_pct": 0.0,
        "behavioral_pct": 0.0,
        "results_pct": 0.0,
    }
    if len(df) == 0:
        return out
    try:
        es = rc.evaluation_summary(df)
    except Exception:
        return out
    key_map = {
        "ارزیابی واکنشی": "reaction_pct",
        "ارزیابی یادگیری": "learning_pct",
        "اثربخشی": "effectiveness_pct",
        "ارزیابی رفتاری": "behavioral_pct",
        "ارزیابی نتایج": "results_pct",
    }
    for _, r in es.iterrows():
        k = key_map.get(str(r.get("ارزیابی", "")).strip())
        if k:
            v = r.get("درصد انجام", 0.0)
            out[k] = 0.0 if pd.isna(v) else _safe_float(v, 1)
    return out


def _calc_teacher_types(df):
    """تفکیک نوع استاد بر مبنای report_core.teacher_summary (کلاس‌های دارای استاد معتبر — منطبق با ۷۱٫۸٪ لوکال)."""
    if len(df) == 0:
        return []
    try:
        ts = rc.teacher_summary(df)
    except Exception:
        return _calc_grouped(df, "نوع استاد", top_n=5, empty_label="نامشخص")
    if ts is None or len(ts) == 0 or "نوع استاد" not in ts.columns:
        return _calc_grouped(df, "نوع استاد", top_n=5, empty_label="نامشخص")
    agg = ts.groupby("نوع استاد", observed=True).agg(
        classes=("کلاس", "sum"),
        presence=("نفرساعت حضور", "sum"),
        teachers=("استاد", "count"),
    ).reset_index().sort_values("classes", ascending=False)
    out = []
    for _, r in agg.iterrows():
        nm = str(r["نوع استاد"] or "").strip() or "نامشخص"
        out.append({
            "name": nm,
            "presence": _safe_float(r["presence"], 1),
            "absence": 0.0,
            "attendance_pct": 0.0,
            "classes": _safe_int(r["classes"]),
            "learners": _safe_int(r["teachers"]),
        })
    return out


def _calc_eval_matrix(df):
    """ماتریس درصد انجام ارزیابی‌ها در سطح کلاس یکتا به تفکیک روش آموزش (منطبق با report_core.evaluation_summary)."""
    if len(df) == 0 or "روش آموزش" not in df.columns:
        return {"methods": [], "levels": [], "rows": []}
    levels = [
        ("ارزیابی واکنشی", "واکنشی"),
        ("ارزیابی یادگیری", "یادگیری"),
        ("اثربخشی", "اثربخشی"),
    ]
    avail = [(c, lbl) for c, lbl in levels if c in df.columns]
    if not avail:
        return {"methods": [], "levels": [], "rows": []}
    tmp = df[df["روش آموزش"] != ""].copy()
    top_methods = tmp.groupby("روش آموزش")[rc.C_PRES].sum().nlargest(6).index.tolist()
    rows = []
    for mt in top_methods:
        sub = tmp[tmp["روش آموزش"] == mt]
        vals = []
        try:
            es = rc.evaluation_summary(sub)
            es_map = {str(r["ارزیابی"]).strip(): (None if pd.isna(r["درصد انجام"]) else _safe_float(r["درصد انجام"], 1)) for _, r in es.iterrows()}
            for col, _ in avail:
                vals.append(es_map.get(col))
        except Exception:
            vals = [None for _ in avail]
        rows.append({"method": str(mt), "values": vals})
    return {"methods": top_methods, "levels": [lbl for _, lbl in avail], "rows": rows}


def _calc_score_dist(df):
    """توزیع نمره‌های معتبر (۰ تا ۲۰) برای نمودار منحنی مساحت."""
    labels = ["۰ تا ۴", "۴ تا ۸", "۸ تا ۱۰", "۱۰ تا ۱۲", "۱۲ تا ۱۴", "۱۴ تا ۱۶", "۱۶ تا ۱۸", "۱۸ تا ۲۰"]
    edges = [0, 4, 8, 10, 12, 14, 16, 18, 20.001]
    if len(df) == 0 or "نمره" not in df.columns:
        return {"labels": labels, "counts": [0] * len(labels), "mean": 0.0, "total": 0}
    sc = pd.to_numeric(df["نمره"], errors="coerce")
    sc = sc[(sc > 0) & (sc <= 20)]
    if len(sc) == 0:
        return {"labels": labels, "counts": [0] * len(labels), "mean": 0.0, "total": 0}
    hist, _ = np.histogram(sc.to_numpy(), bins=edges)
    return {
        "labels": labels,
        "counts": [int(x) for x in hist],
        "mean": _safe_float(float(sc.mean()), 2),
        "total": int(len(sc)),
    }


def _calc_teacher_details(df, top_n=12):
    """جزئیات اساتید برتر شامل نوع استاد (داخلی/بیرونی) برای نمودار آبنباتی و ماتریس حرارتی."""
    if len(df) == 0 or "استاد" not in df.columns:
        return []
    tmp = df[(df["استاد"] != "") & (~df["استاد"].str.contains("اعزام", na=False))].copy()
    if len(tmp) == 0:
        return []
    agg = tmp.groupby("استاد", observed=True).agg(
        presence=(rc.C_PRES, "sum"),
        absence=(rc.C_ABS, "sum"),
        classes=(rc.C_CLASS, lambda s: s.replace("", np.nan).dropna().nunique()),
        learners=(rc.C_NID, lambda s: s.dropna().astype(str).str.strip().replace("", np.nan).dropna().nunique()) if rc.C_NID in tmp.columns else (rc.C_PRES, "count"),
        teacher_type=("نوع استاد", lambda s: s.replace("", np.nan).dropna().mode().iloc[0] if len(s.replace("", np.nan).dropna()) else "نامشخص"),
    ).reset_index()
    agg = agg.sort_values("presence", ascending=False).head(top_n)
    out = []
    for _, r in agg.iterrows():
        p, a = float(r["presence"]), float(r["absence"])
        t = p + a
        cls_n = max(1, _safe_int(r["classes"]))
        out.append({
            "name": str(r["استاد"]),
            "presence": _safe_float(p, 1),
            "absence": _safe_float(a, 1),
            "attendance_pct": _safe_float((p / t * 100.0) if t > 0 else 0.0, 1),
            "classes": _safe_int(r["classes"]),
            "learners": _safe_int(r["learners"]),
            "hours_per_class": _safe_float(p / cls_n, 1),
            "teacher_type": str(r["teacher_type"] or "نامشخص"),
        })
    return out


def _calc_lead_time(raw_df):
    """زمان ایجاد کلاس نسبت به شروع/پایان (سطح کلاس، بدون داده فردی)."""
    if len(raw_df) == 0 or rc.C_CREATED not in raw_df.columns or rc.C_START not in raw_df.columns:
        return []
    cols = [c for c in (rc.C_CLASS, rc.C_CREATED, rc.C_START, rc.C_END) if c in raw_df.columns]
    cls_df = raw_df[cols].drop_duplicates(rc.C_CLASS).copy()
    cr = _norm_date_series(cls_df[rc.C_CREATED])
    st = _norm_date_series(cls_df[rc.C_START])
    en = _norm_date_series(cls_df[rc.C_END]) if rc.C_END in cls_df.columns else st
    valid = cr.str.match(r"^\d{4}/\d{2}/\d{2}$") & st.str.match(r"^\d{4}/\d{2}/\d{2}$")
    cr, st, en = cr[valid], st[valid], en[valid]
    if len(cr) == 0:
        return []
    before = int((cr < st).sum())
    during = int(((cr >= st) & (cr <= en)).sum())
    after = int((cr > en).sum())
    return [
        {"name": "ایجاد قبل از شروع کلاس", "classes": before},
        {"name": "ایجاد حین برگزاری", "classes": during},
        {"name": "ثبت پس از پایان کلاس", "classes": after},
    ]


def _calc_quality(df):
    total = len(df)
    zero_rows = int(((df[rc.C_PRES] == 0) & (df[rc.C_ABS] == 0)).sum()) if total else 0
    missing_org = int((df["معاونت"] == "").sum()) if total else 0
    cancelled_rows = int(df["وضعیت کلاس"].str.contains("لغو", na=False).sum()) if total else 0
    return {
        "total_rows": total,
        "zero_hour_rows": zero_rows,
        "zero_hour_pct": _safe_float((zero_rows / total * 100.0) if total else 0.0, 1),
        "missing_org_rows": missing_org,
        "missing_org_pct": _safe_float((missing_org / total * 100.0) if total else 0.0, 1),
        "cancelled_rows": cancelled_rows,
        "cancelled_pct": _safe_float((cancelled_rows / total * 100.0) if total else 0.0, 1),
    }


def _calc_cube(df, org_col):
    if len(df) == 0:
        return {"org_label": org_col, "groups": [], "orgs": [], "audience": ["non", "emp"], "rows": []}
    tmp = df[["_month", "گروه آموزشی", org_col, "_emp", rc.C_PRES, rc.C_ABS, rc.C_CLASS]].copy()
    tmp["گروه آموزشی"] = tmp["گروه آموزشی"].replace("", "سایر")
    tmp[org_col] = tmp[org_col].replace("", "سایر / غیرکارکنان")
    tmp["_emp"] = tmp["_emp"].fillna(0).astype(int)

    top_orgs = tmp.groupby(org_col)[rc.C_PRES].sum().nlargest(25).index
    tmp.loc[~tmp[org_col].isin(top_orgs), org_col] = "سایر واحدها"

    agg = tmp.groupby(["_month", "گروه آموزشی", org_col, "_emp"], observed=True).agg(
        presence=(rc.C_PRES, "sum"),
        absence=(rc.C_ABS, "sum"),
        classes=(rc.C_CLASS, lambda s: s.replace("", np.nan).dropna().nunique()),
        cnt=(rc.C_PRES, "count"),
    ).reset_index()

    groups = sorted(agg["گروه آموزشی"].unique().tolist())
    orgs = sorted(agg[org_col].unique().tolist())
    g_map = {v: i for i, v in enumerate(groups)}
    o_map = {v: i for i, v in enumerate(orgs)}

    rows = []
    for _, r in agg.iterrows():
        rows.append([
            int(r["_month"]),
            g_map[r["گروه آموزشی"]],
            o_map[r[org_col]],
            int(r["_emp"]),  # 1 = فقط کارکنان، 0 = فقط غیرکارکنان
            _safe_float(r["presence"], 1),
            _safe_float(r["absence"], 1),
            int(r["classes"]),
            int(r["cnt"]),
        ])
    return {"org_label": org_col, "groups": groups, "orgs": orgs, "audience": ["non", "emp"], "rows": rows}


def _calc_daily_cube(df, org_col, cube):
    """مکعب روزانه بر مبنای تاریخ جلسه (فقط ردیف‌های فعال با حضور/غیبت > ۰) + بازه زمانی هر کلاس برای شمارش دقیق کلاس‌های یکتا."""
    if len(df) == 0 or "_sdate" not in df.columns or not cube or not cube.get("groups"):
        return {"basis": "تاریخ جلسه", "min": "", "max": "", "dates": [], "rows": [], "cls": []}
    act = ((df[rc.C_PRES] + df[rc.C_ABS]) > 0) & (df["_sdate"] != "")
    sub = df.loc[act, ["_sdate", "گروه آموزشی", org_col, "_emp", rc.C_CLASS, rc.C_PRES, rc.C_ABS]].copy()
    if len(sub) == 0:
        return {"basis": "تاریخ جلسه", "min": "", "max": "", "dates": [], "rows": [], "cls": []}

    sub["گروه آموزشی"] = sub["گروه آموزشی"].replace("", "سایر")
    sub[org_col] = sub[org_col].replace("", "سایر / غیرکارکنان")
    sub["_emp"] = sub["_emp"].fillna(0).astype(int)

    orgs_list = cube["orgs"]
    groups_list = cube["groups"]
    orgs_set = set(orgs_list)
    fallback_org = "سایر واحدها" if "سایر واحدها" in orgs_set else orgs_list[-1]
    sub.loc[~sub[org_col].isin(orgs_set), org_col] = fallback_org

    dates = sorted(sub["_sdate"].unique().tolist())
    d_map = {v: i for i, v in enumerate(dates)}
    g_map = {v: i for i, v in enumerate(groups_list)}
    o_map = {v: i for i, v in enumerate(orgs_list)}

    agg = sub.groupby(["_sdate", "گروه آموزشی", org_col, "_emp"], observed=True).agg(
        presence=(rc.C_PRES, "sum"),
        absence=(rc.C_ABS, "sum"),
    ).reset_index()

    rows = []
    for _, r in agg.iterrows():
        gi = g_map.get(r["گروه آموزشی"])
        oi = o_map.get(r[org_col])
        if gi is None or oi is None:
            continue
        rows.append([
            int(d_map[r["_sdate"]]),
            int(gi),
            int(oi),
            int(r["_emp"]),
            _safe_float(r["presence"], 1),
            _safe_float(r["absence"], 1),
        ])

    # بازه زمانی هر کلاس یکتا با bitmask معاونت و شرکت‌کنندگان (بدون شمارش تکراری کلاس‌های چندروزه!)
    sub["_di"] = sub["_sdate"].map(d_map)
    sub["_oi"] = sub[org_col].map(o_map)
    sub_cls = sub[sub[rc.C_CLASS] != ""]
    cls_rows = []
    for _, cg in sub_cls.groupby(rc.C_CLASS, observed=True):
        gi = g_map.get(cg["گروه آموزشی"].iloc[0])
        if gi is None:
            continue
        om = 0
        for oi in cg["_oi"].unique():
            if pd.notna(oi) and int(oi) < 30:
                om |= (1 << int(oi))
        em = 0
        for ev in cg["_emp"].unique():
            if pd.notna(ev):
                em |= (1 << int(ev))
        cls_rows.append([int(cg["_di"].min()), int(cg["_di"].max()), int(gi), int(om), int(em)])

    return {
        "basis": "تاریخ جلسه",
        "min": dates[0],
        "max": dates[-1],
        "dates": dates,
        "rows": rows,
        "cls": cls_rows,
    }


def _calc_audience_summaries(df):
    """آمار دقیق (فراگیر یکتا، دوره، نمره، ارزیابی، میکس روش) برای فیلتر شرکت‌کنندگان (کارکنان / غیرکارکنان)."""
    out = {}
    if "_emp" not in df.columns:
        return out
    for key, val in (("emp", 1), ("non", 0)):
        sub = df[df["_emp"] == val]
        out[key] = {
            "kpis": _calc_kpis(sub),
            "evaluations": _calc_evaluations(sub),
            "eval_matrix": _calc_eval_matrix(sub),
            "score_dist": _calc_score_dist(sub),
            "mix": {
                "methods": _calc_grouped(sub, "روش آموزش", top_n=10, empty_label="نامشخص"),
                "class_status": _calc_grouped(sub, "وضعیت کلاس", top_n=10, empty_label="نامشخص"),
                "teacher_types": _calc_teacher_types(sub),
            },
            "top_courses": _calc_top_courses(sub, top_n=15),
        }
    return out


def _serialize_calendar_scope(res, label, file_url=""):
    """تبدیل خروجی calendar_core.compare به ساختار JSON سبک و بدون هیچ داده فردی."""
    k = res["kpis"]
    c = k["counts"]
    detail = res["detail"]
    m_df = res["monthly"]

    monthly_rows = []
    for _, r in m_df.iterrows():
        mk = str(r.get("_mk", ""))
        m_num = int(mk[5:7]) if re.fullmatch(r"\d{4}/\d{2}", mk) else 0
        pct_v = r.get("درصد تحقق")
        monthly_rows.append({
            "mk": mk,
            "month": m_num,
            "name": MONTH_NAMES[m_num - 1] if 1 <= m_num <= 12 else str(r.get("ماه", "")),
            "label": str(r.get("ماه", "")),
            "planned": _safe_int(r.get("برنامه‌ریزی‌شده", 0)),
            "on_time": _safe_int(r.get(calc.OUT_ON_TIME, 0)),
            "shifted": _safe_int(r.get(calc.OUT_SHIFTED, 0)),
            "pct": None if pd.isna(pct_v) else _safe_float(pct_v, 1),
            "cancelled": _safe_int(r.get(calc.OUT_CANCELLED, 0)),
            "not_held": _safe_int(r.get(calc.OUT_NOT_HELD, 0)),
            "missing": _safe_int(r.get(calc.OUT_MISSING, 0)),
            "not_due": _safe_int(r.get(calc.OUT_NOT_DUE, 0)),
            "out_classes": _safe_int(r.get("اجراشده خارج از تقویم", 0)),
        })

    # تفکیک بر اساس گروه آموزشی
    by_group = []
    if len(detail) and "گروه آموزشی" in detail.columns:
        for grp, gdf in detail.groupby("گروه آموزشی", observed=True):
            vc = gdf["نتیجه"].value_counts()
            g_plan = int(len(gdf))
            g_not_due = int(vc.get(calc.OUT_NOT_DUE, 0))
            g_due = g_plan - g_not_due
            g_on = int(vc.get(calc.OUT_ON_TIME, 0))
            g_sh = int(vc.get(calc.OUT_SHIFTED, 0))
            g_real = g_on + g_sh
            g_canc = int(vc.get(calc.OUT_CANCELLED, 0))
            g_unheld = int(vc.get(calc.OUT_NOT_HELD, 0)) + int(vc.get(calc.OUT_MISSING, 0))
            by_group.append({
                "name": str(grp) or "سایر",
                "planned": g_plan,
                "due": g_due,
                "realized": g_real,
                "pct": _safe_float((g_real / g_due * 100.0) if g_due > 0 else 0.0, 1),
                "on_time": g_on,
                "shifted": g_sh,
                "cancelled": g_canc,
                "unheld": g_unheld,
                "not_due": g_not_due,
            })
        by_group.sort(key=lambda x: (-x["planned"], -x["realized"]))

    # فهرست نمونه برنامه‌های سررسیدشده‌ای که محقق نشده‌اند (برای پیگیری مدیریتی — بدون هیچ داده فردی)
    code_col = res["level"]
    unreal_mask = detail["نتیجه"].isin([calc.OUT_CANCELLED, calc.OUT_NOT_HELD, calc.OUT_MISSING])
    unreal_df = detail[unreal_mask].head(30)
    unrealized_items = []
    for _, r in unreal_df.iterrows():
        unrealized_items.append({
            "code": str(r.get(code_col, "") or ""),
            "title": str(r.get("نام دوره", "") or ""),
            "group": str(r.get("گروه آموزشی", "") or "سایر"),
            "month": str(r.get("ماه", "") or ""),
            "date": str(r.get("تاریخ برنامه", "") or "") if pd.notna(r.get("تاریخ برنامه")) else "",
            "outcome": str(r.get("نتیجه", "") or ""),
        })

    return {
        "label": label,
        "file_url": file_url,
        "level": res["level"],
        "cutoff": res.get("cutoff", ""),
        "sem_bounds": list(res.get("sem_bounds", ())),
        "kpis": {
            "planned": _safe_int(k["planned"]),
            "due": _safe_int(k["due"]),
            "realized": _safe_int(k["realized"]),
            "pct": _safe_float(k["pct"], 1),
            "on_time": _safe_int(c.get(calc.OUT_ON_TIME, 0)),
            "shifted": _safe_int(c.get(calc.OUT_SHIFTED, 0)),
            "cancelled": _safe_int(c.get(calc.OUT_CANCELLED, 0)),
            "not_held": _safe_int(c.get(calc.OUT_NOT_HELD, 0)),
            "missing": _safe_int(c.get(calc.OUT_MISSING, 0)),
            "not_due": _safe_int(c.get(calc.OUT_NOT_DUE, 0)),
            "off_time": _safe_int(k.get("off_time", 0)),
            "with_learner": _safe_int(k["with_learner"]),
            "pct_learner": _safe_float(k["pct_learner"], 1),
            "scope_classes": _safe_int(k["scope_classes"]),
            "out_classes": _safe_int(k["out_classes"]),
            "pct_out_classes": _safe_float(k["pct_out_classes"], 1),
            "scope_courses": _safe_int(k.get("scope_courses", 0)),
            "out_courses": _safe_int(k.get("out_courses", 0)),
            "pct_out_courses": _safe_float(k.get("pct_out_courses", 0.0), 1),
            "out_with_course_in_cal": _safe_int(k.get("out_with_course_in_cal", 0)),
            # فیلدهای جدید بازطراحی تقویم (compare_semester در calendar_core.py)
            "has_created": bool(k.get("has_created", False)),
            "sem_total_classes": _safe_int(k.get("sem_total_classes", 0)),
            "sem_cal_classes": _safe_int(k.get("sem_cal_classes", 0)),
            "cal_matched_total": _safe_int(k.get("cal_matched_total", 0)),
            "cal_matched_executed": _safe_int(k.get("cal_matched_executed", 0)),
            "cal_strict_realized": _safe_int(k.get("cal_strict_realized", k["realized"])),
            "cal_strict_due": _safe_int(k.get("cal_strict_due", k["due"])),
            "cal_strict_pct": _safe_float(k.get("cal_strict_pct", k["pct"]), 1),
            "cal_strict_found": _safe_int(k.get("cal_strict_found", 0)),
            "cal_file_coverage_pct": _safe_float(k.get("cal_file_coverage_pct", 0.0), 1),
        },
        "monthly": monthly_rows,
        "by_group": by_group,
        "unrealized_sample": unrealized_items,
    }


def _load_calendar_df(path, active_year, group_map):
    if not path or not os.path.exists(path):
        return None
    raw, _ = rc.read_calendar_raw(path)
    g = calc.guess_columns(raw.columns)
    if not g["code"]:
        return None
    return calc.prepare_calendar(raw, g["code"], g["name"], g["date"], default_year=active_year, mapping=group_map)


def _compute_calendar_scopes(main_cls, cal1, cal2, active_year, cutoff_date):
    """محاسبه scopes و semester_analysis برای یک برش main_cls (همه / فقط کارکنان / فقط غیرکارکنان)."""
    scopes = {}
    semester_analysis = {}
    frames = []
    sem1_codes, sem2_codes = set(), set()
    if cal1 is not None and len(cal1):
        frames.append(cal1)
        sem1_codes = set(cal1["code"].dropna().astype(str))
        sem1_start, sem1_end, _ = calc.semester_bounds(active_year, 1)
        eff1 = min(cutoff_date, sem1_end) if cutoff_date else sem1_end
        res1 = calc.compare_semester(cal1, main_cls, active_year, 1, cutoff=eff1)
        res1["cutoff"] = eff1
        scopes["sem1"] = _serialize_calendar_scope(res1, f"نیم‌سال اول {active_year}", SITE_CAL_SEM1_URL)
        try:
            ov1 = calc.semester_overview(main_cls, active_year, 1)
            semester_analysis["sem1"] = _serialize_semester_overview(ov1, res1["kpis"])
        except Exception as _e:
            print(f"  WARN sem1 overview: {_e}")
    if cal2 is not None and len(cal2):
        frames.append(cal2)
        sem2_codes = set(cal2["code"].dropna().astype(str))
        sem2_start, sem2_end, _ = calc.semester_bounds(active_year, 2)
        eff2 = min(cutoff_date, sem2_end) if cutoff_date else sem2_end
        res2 = calc.compare_semester(cal2, main_cls, active_year, 2, cutoff=eff2)
        res2["cutoff"] = eff2
        scopes["sem2"] = _serialize_calendar_scope(res2, f"نیم‌سال دوم {active_year}", SITE_CAL_SEM2_URL)
        try:
            ov2 = calc.semester_overview(main_cls, active_year, 2)
            semester_analysis["sem2"] = _serialize_semester_overview(ov2, res2["kpis"])
        except Exception as _e:
            print(f"  WARN sem2 overview: {_e}")

    if len(frames) == 2:
        cal_all = pd.concat(frames, ignore_index=True)
        res_all = calc.compare(cal_all, main_cls, cutoff=cutoff_date)
        res_all["cutoff"] = cutoff_date
        # جمع دقیق آمار سخت‌گیرانه (ایجاد قبل از نیمسال) دو نیمسال برای نمای کل سال
        s1k = scopes.get("sem1", {}).get("kpis", {})
        s2k = scopes.get("sem2", {}).get("kpis", {})
        if s1k.get("has_created") or s2k.get("has_created"):
            st_real = _safe_int(s1k.get("cal_strict_realized")) + _safe_int(s2k.get("cal_strict_realized"))
            st_due = _safe_int(s1k.get("cal_strict_due")) + _safe_int(s2k.get("cal_strict_due"))
            st_cal_tot = _safe_int(s1k.get("sem_cal_classes")) + _safe_int(s2k.get("sem_cal_classes"))
            st_match_tot = _safe_int(s1k.get("cal_matched_total")) + _safe_int(s2k.get("cal_matched_total"))
            st_match_ex = _safe_int(s1k.get("cal_matched_executed")) + _safe_int(s2k.get("cal_matched_executed"))
            res_all["kpis"].update({
                "has_created": True,
                "sem_total_classes": _safe_int(s1k.get("sem_total_classes")) + _safe_int(s2k.get("sem_total_classes")),
                "sem_cal_classes": st_cal_tot,
                "cal_matched_total": st_match_tot,
                "cal_matched_executed": st_match_ex,
                "cal_strict_realized": st_real,
                "cal_strict_due": st_due,
                "cal_strict_pct": _safe_float((st_real / st_due * 100.0) if st_due > 0 else 0.0, 1),
                "cal_file_coverage_pct": _safe_float((st_match_tot / st_cal_tot * 100.0) if st_cal_tot > 0 else 0.0, 1),
            })
        scopes["all"] = _serialize_calendar_scope(res_all, f"کل سال {active_year} (نیم‌سال اول و دوم)", "")
    elif "sem1" in scopes:
        scopes["all"] = scopes["sem1"]
    elif "sem2" in scopes:
        scopes["all"] = scopes["sem2"]
    return scopes, semester_analysis, sem1_codes, sem2_codes


def _raw_employee_mask(raw_df):
    """پرچم دقیق کارکنان مطابق report_core.ORG_COLUMNS و dashboard.py."""
    org_cols = [c for c in rc.ORG_COLUMNS if c in raw_df.columns]
    if not org_cols:
        return pd.Series(True, index=raw_df.index)
    has_org = pd.Series(False, index=raw_df.index)
    for oc in org_cols:
        s_oc = raw_df[oc]
        valid_oc = s_oc.notna() & (~s_oc.astype(str).str.strip().isin(["", "nan", "None", "<NA>"]))
        has_org = has_org | valid_oc
    return has_org


def _build_calendar_package(raw_active_df, active_year, cutoff_date, group_map, sem1_path, sem2_path, group_filter=None):
    """ساخت بسته کامل تحقق تقویم دوفصلی (همه + فقط کارکنان + فقط غیرکارکنان) + نمایه فشرده کلاس‌ها."""
    cal1 = _load_calendar_df(sem1_path, active_year, group_map)
    cal2 = _load_calendar_df(sem2_path, active_year, group_map)
    if cal1 is None and cal2 is None:
        return None, set(), set()

    if group_filter:
        if cal1 is not None and "group" in cal1.columns:
            cal1 = cal1[cal1["group"].astype(str).str.strip() == group_filter].copy()
        if cal2 is not None and "group" in cal2.columns:
            cal2 = cal2[cal2["group"].astype(str).str.strip() == group_filter].copy()

    def _to_main(sub_raw):
        mc = calc.main_classes(sub_raw, rc.KIND_PARTICIPANTS, group_map)
        if group_filter and "group" in mc.columns:
            mc = mc[mc["group"].astype(str).str.strip() == group_filter].copy()
        return mc

    main_cls = _to_main(raw_active_df)
    scopes, semester_analysis, sem1_codes, sem2_codes = _compute_calendar_scopes(main_cls, cal1, cal2, active_year, cutoff_date)

    # تفکیک دقیق تقویم بر اساس فیلتر شرکت‌کنندگان (emp = فقط کارکنان، منطبق با پیش‌فرض داشبورد گیت‌هاب؛ non = فقط غیرکارکنان)
    by_audience = {}
    emp_mask = _raw_employee_mask(raw_active_df)
    for aud_key, mask in (("emp", emp_mask), ("non", ~emp_mask)):
        sub_raw = raw_active_df[mask]
        if len(sub_raw) == 0:
            continue
        mc_aud = _to_main(sub_raw)
        a_scopes, a_sem, _, _ = _compute_calendar_scopes(mc_aud, cal1, cal2, active_year, cutoff_date)
        by_audience[aud_key] = {"scopes": a_scopes, "semester_analysis": a_sem}

    # نمایه فشرده کلاس‌های سال فعال برای تست مستقیم اکسل تقویم جدید در مرورگر (بدون کد ملی)
    # state_code: 1=اجراشده/درحال‌اجرا، 2=برنامه‌ریزی‌شده، 3=لغوشده
    state_to_int = {rc.STATE_HELD: 1, rc.STATE_RUNNING: 1, rc.STATE_PLANNED: 2, rc.STATE_CANCELLED: 3}
    class_index = {}
    for _, r in main_cls.drop_duplicates("class").iterrows():
        cls_code = str(r["class"] or "").strip()
        if not cls_code:
            continue
        st_i = state_to_int.get(r["state"], 2)
        m_str = str(r["month"] or "") if pd.notna(r["month"]) else ""
        lrn = _safe_int(r["learners"])
        class_index[cls_code] = [st_i, m_str, lrn]

    pkg = {
        "year": int(active_year),
        "cutoff": cutoff_date,
        "cutoff_label": _persian_md_label(cutoff_date[5:10]),
        "default_scope": "all",
        "scopes": scopes,
        "semester_analysis": semester_analysis,
        "by_audience": by_audience,
        "class_index": class_index,
    }
    return pkg, sem1_codes, sem2_codes


def _serialize_semester_overview(ov, strict_k):
    """تبدیل خروجی semester_overview و compare_semester (ویژگی جدید نسخه گیت‌هاب v2)."""
    by_month = []
    bm = ov.get("by_month")
    if bm is not None and len(bm):
        for _, r in bm.iterrows():
            mk = str(r.get("_mk", ""))
            m_num = int(mk[5:7]) if re.fullmatch(r"\d{4}/\d{2}", mk) else 0
            by_month.append({
                "mk": mk,
                "name": MONTH_NAMES[m_num - 1] if 1 <= m_num <= 12 else str(r.get("ماه", "")),
                "cal_created": _safe_int(r.get("تقویمی (ایجاد قبل از نیمسال)", 0)),
                "adhoc": _safe_int(r.get("موردی (ایجاد حین نیمسال)", 0)),
            })
    return {
        "semester": int(ov["semester"]),
        "year": int(ov["year"]),
        "label": str(ov["label"]),
        "total": _safe_int(ov["total"]),
        "cal_created": _safe_int(ov["cal_created"]),
        "adhoc": _safe_int(ov["adhoc"]),
        "cal_share_pct": _safe_float(ov["cal_share_pct"], 1),
        "cal_held": _safe_int(ov["cal_held"]),
        "cal_running": _safe_int(ov["cal_running"]),
        "cal_planned": _safe_int(ov["cal_planned"]),
        "cal_cancelled": _safe_int(ov["cal_cancelled"]),
        "strict_realized": _safe_int(strict_k.get("cal_strict_realized", 0)),
        "strict_due": _safe_int(strict_k.get("cal_strict_due", 0)),
        "strict_pct": _safe_float(strict_k.get("cal_strict_pct", 0.0), 1),
        "file_coverage_pct": _safe_float(strict_k.get("cal_file_coverage_pct", 0.0), 1),
        "by_month": by_month,
    }


def _build_deputy_calendar_summary(dep_df, active_year, cutoff_label, sem1_codes, sem2_codes):
    """خلاصه ایزوله مشارکت یک معاونت در کلاس‌های تقویمی در برابر کلاس‌های خارج از تقویم (بدون افشای سایر معاونت‌ها)."""
    all_cal_codes = sem1_codes | sem2_codes
    if not all_cal_codes or len(dep_df) == 0:
        return None
    norm_cls = dep_df[rc.C_CLASS].map(calc.norm_code)
    in_sem1 = norm_cls.isin(sem1_codes)
    in_sem2 = norm_cls.isin(sem2_codes)
    in_cal = in_sem1 | in_sem2

    def _stat(mask):
        sub = dep_df[mask]
        return {
            "classes": int(norm_cls[mask].dropna().nunique()),
            "presence": _safe_float(sub[rc.C_PRES].sum(), 1) if len(sub) else 0.0,
            "learners": int(sub[rc.C_NID].dropna().astype(str).str.strip().replace("", np.nan).dropna().nunique()) if (len(sub) and rc.C_NID in sub.columns) else 0,
        }

    tot_cls = int(norm_cls.dropna().nunique())
    cal_st = _stat(in_cal)
    out_st = _stat(~in_cal & norm_cls.notna())
    return {
        "year": int(active_year),
        "cutoff_label": cutoff_label,
        "total_deputy_classes": tot_cls,
        "in_calendar": cal_st,
        "sem1": _stat(in_sem1),
        "sem2": _stat(in_sem2),
        "outside_calendar": out_st,
        "calendar_share_pct": _safe_float((cal_st["classes"] / tot_cls * 100.0) if tot_cls > 0 else 0.0, 1),
    }


def _build_yearly_list(years_dfs, ytd_end_md=None):
    yearly = []
    for yr in sorted(years_dfs.keys()):
        ydf = _filter_ytd(years_dfs[yr], yr, ytd_end_md) if ytd_end_md else years_dfs[yr]
        yk = _calc_kpis(ydf)
        ym = _calc_monthly(ydf)
        yearly.append({
            "year": int(yr),
            "presence": yk["presence_hours"],
            "absence": yk["absence_hours"],
            "attendance_pct": yk["attendance_pct"],
            "classes": yk["total_classes"],
            "courses": yk["total_courses"],
            "learners": yk["unique_learners"],
            "monthly_presence": [x["presence"] for x in ym],
            "monthly_classes": [x["classes"] for x in ym],
        })
    return yearly


def _split_raw_by_creator(raw_df):
    """تفکیک DataFrame خام بر اساس ستون ایجاد کننده کلاس به دو حوزه سرچشمه و دیگر حوزه‌ها."""
    if CREATOR_COL not in raw_df.columns or len(raw_df) == 0:
        return raw_df, raw_df.iloc[0:0].copy()
    cr_norm = (
        raw_df[CREATOR_COL]
        .astype(object)
        .where(raw_df[CREATOR_COL].notna(), "")
        .astype(str)
        .str.strip()
        .str.lower()
    )
    mask_sc = cr_norm.isin(SARCHESHMEH_CREATOR_SET)
    return raw_df[mask_sc].copy(), raw_df[~mask_sc].copy()


def _build_creator_meta(active_df):
    if "_creator_user" not in active_df.columns:
        return {
            "sarcheshmeh": {"label": "حوزه سرچشمه", "user_count": len(SARCHESHMEH_CREATORS), "users": list(SARCHESHMEH_CREATORS)},
            "other": {"label": "دیگر حوزه‌ها", "user_count": 0},
        }
    sc_users = sorted({u for u in active_df.loc[active_df["_creator_scope"] == "sarcheshmeh", "_creator_user"].unique() if u})
    ot_users = sorted({u for u in active_df.loc[active_df["_creator_scope"] == "other", "_creator_user"].unique() if u})
    return {
        "sarcheshmeh": {
            "label": "حوزه سرچشمه",
            "user_count": len(SARCHESHMEH_CREATORS),
            "active_user_count": len(sc_users),
            "users": list(SARCHESHMEH_CREATORS),
        },
        "other": {
            "label": "دیگر حوزه‌ها",
            "user_count": len(ot_users),
            "active_user_count": len(ot_users),
        },
    }


def _strip_cal_index(cal_pkg):
    if not cal_pkg:
        return None
    out = dict(cal_pkg)
    out.pop("class_index", None)
    return out


def _build_bundle(active_year, active_df, all_years_dfs, ytd_end_md, scope_label, role_target, is_full=True, source_name="", calendar_pkg=None, deputy_cal=None, creator_scope="sarcheshmeh", creator_label="حوزه سرچشمه", include_daily=False):
    kpis = _calc_kpis(active_df)
    monthly = _calc_monthly(active_df)

    yearly_full = _build_yearly_list(all_years_dfs, ytd_end_md=None)
    is_partial = bool(ytd_end_md and ytd_end_md < "12/25")
    yearly_ytd = _build_yearly_list(all_years_dfs, ytd_end_md=ytd_end_md) if is_partial else yearly_full
    ytd_label = _persian_md_label(ytd_end_md) if ytd_end_md else "پایان سال"

    # رشد نسبت به سال قبل: اگر سال جاری نیمه‌تمام است، مقایسه منصفانه هم‌بازه (YTD) ملاک رشد است
    cmp_series = yearly_ytd if is_partial else yearly_full
    yoy_presence_pct = None
    yoy_classes_pct = None
    if len(cmp_series) >= 2:
        prev_y, curr_y = cmp_series[-2], cmp_series[-1]
        if prev_y["presence"] > 0:
            yoy_presence_pct = _safe_float((curr_y["presence"] - prev_y["presence"]) / prev_y["presence"] * 100.0, 1)
        if prev_y["classes"] > 0:
            yoy_classes_pct = _safe_float((curr_y["classes"] - prev_y["classes"]) / prev_y["classes"] * 100.0, 1)

    kpis["yoy_presence_pct"] = yoy_presence_pct
    kpis["yoy_classes_pct"] = yoy_classes_pct
    kpis["yoy_basis"] = f"هم‌بازه تا {ytd_label}" if is_partial else "نسبت به کل سال قبل"

    org_col = "معاونت" if is_full else "امور"
    bundle = {
        "meta": {
            "generated_at": _dt.datetime.now().strftime("%Y-%m-%d %H:%M"),
            "active_year": int(active_year),
            "source_name": source_name,
            "scope_label": scope_label,
            "role_target": role_target,
            "years_available": [int(y) for y in sorted(all_years_dfs.keys())],
            "is_partial_year": is_partial,
            "ytd_end_md": ytd_end_md,
            "ytd_label": ytd_label,
            "creator_scope": creator_scope,
            "creator_label": creator_label,
            "pii_stripped": True,
        },
        "kpis": kpis,
        "monthly": monthly,
        "yearly_comparison": yearly_full,
        "yearly_ytd": yearly_ytd,
        "groups": _calc_grouped(active_df, "گروه آموزشی", top_n=15, empty_label="سایر"),
        "top_courses": _calc_top_courses(active_df, top_n=15),
        "org_units": {
            "primary_label": "معاونت" if is_full else "امور زیرمجموعه",
            "primary": _calc_grouped(active_df, org_col, top_n=15, empty_label="سایر / ثبت‌نشده"),
            "affairs": _calc_grouped(active_df, "امور", top_n=15, empty_label="سایر") if is_full else _calc_grouped(active_df, "واحد", top_n=15, empty_label="سایر"),
            "complexes": _calc_grouped(active_df, "مجتمع", top_n=10, empty_label="سایر") if is_full else [],
        },
        "mix": {
            "methods": _calc_grouped(active_df, "روش آموزش", top_n=10, empty_label="نامشخص"),
            "class_status": _calc_grouped(active_df, "وضعیت کلاس", top_n=10, empty_label="نامشخص"),
            "teacher_types": _calc_teacher_types(active_df),
            "course_types": _calc_grouped(active_df, "نوع تخصصی", top_n=8, empty_label="نامشخص"),
        },
        "evaluations": _calc_evaluations(active_df),
        "eval_matrix": _calc_eval_matrix(active_df),
        "score_dist": _calc_score_dist(active_df),
        "audience_summary": _calc_audience_summaries(active_df),
        "cube": _calc_cube(active_df, org_col),
    }

    if is_full:
        bundle["instructors"] = _calc_teacher_details(active_df, top_n=12)
        bundle["quality"] = _calc_quality(active_df)
        bundle["lead_time"] = _calc_lead_time(active_df)
        if calendar_pkg:
            bundle["calendar"] = calendar_pkg
    else:
        if deputy_cal:
            bundle["deputy_calendar"] = deputy_cal
        if calendar_pkg and role_target == "hse":
            bundle["calendar"] = calendar_pkg

    if include_daily:
        bundle["daily"] = _calc_daily_cube(active_df, org_col, bundle["cube"])

    return bundle


def run_bundle_build(
    excel=None,
    cal_sem1=DEFAULT_CAL_SEM1,
    cal_sem2=DEFAULT_CAL_SEM2,
    out=r"e:\hasanzadeh\training_nicico_copy\cms_deploy\analytics_bundles",
    preview_out=None,
    top_deputies=12,
    cache_dir=None,
):
    """اجرای کامل ساخت بسته‌های JSON از اکسل/کش سال‌ها و تطبیق تقویم (قابل فراخوانی از CLI و GUI)."""
    if cache_dir:
        os.makedirs(cache_dir, exist_ok=True)
        cc.CACHE_DIR = cache_dir

    code_map = cc.load_code_map()
    group_map = rc.load_group_mapping()

    # ۱) اگر فایل اکسل جدید معرفی شده (یا فایل پیش‌فرض ۱۴۰۵ موجود است و هنوز کش نشده)، در year_cache ذخیره دائمی شود
    excel_candidate = excel
    if not excel_candidate and os.path.exists(DEFAULT_EXCEL_1405):
        saved_years = {int(m.get("year") or 0) for m in cc.list_saved()}
        if 1405 not in saved_years:
            excel_candidate = DEFAULT_EXCEL_1405

    if excel_candidate and os.path.exists(excel_candidate):
        print(f"Importing/checking Excel in year_cache: {excel_candidate} ...")
        with open(excel_candidate, "rb") as ef:
            meta = cc.import_year_file(ef.read(), os.path.basename(excel_candidate), code_map=code_map)
        print(f"  -> Cached year {meta.get('year')} (sha={meta.get('sha')}, rows={meta.get('rows')})")

    # ۲) خواندن تمام سال‌های کش‌شده (۱۴۰۲ تا ۱۴۰۵)؛ در صورت تکرار یک سال، آخرین نسخه ذخیره‌شده انتخاب می‌شود
    years_raw = {}
    years_dfs = {}
    years_sources = {}
    for meta in cc.list_saved():
        yr = int(meta.get("year") or 0)
        sha = meta.get("sha")
        if not yr or not sha:
            continue
        print(f"Loading cached year {yr}: {meta.get('name')} ...")
        raw_df = cc.load_raw(sha)
        years_raw[yr] = raw_df
        years_dfs[yr] = _prepare_df(raw_df, code_map, group_map)
        years_sources[yr] = meta.get("name", sha)

    if not years_dfs:
        raise RuntimeError("هیچ فایل اکسل یا سال کش‌شده‌ای در year_cache یافت نشد! لطفاً فایل اکسل آمار را انتخاب کنید.")

    active_year = max(years_dfs.keys())
    active_df = years_dfs[active_year]
    raw_active_df = years_raw[active_year]

    ytd_end_md = _detect_last_active_md(active_df, active_year)
    cutoff_date = f"{active_year}/{ytd_end_md}"
    cutoff_label = _persian_md_label(ytd_end_md)
    # منطبق با dashboard.py: حذف ردیف‌های فاقد تاریخ جلسه یا جلسات آینده بعد از امروز (همه صفرساعته)
    session_ceil = max(cutoff_date, calc.today_jalali())
    if rc.C_SESSION in active_df.columns:
        _ss_act = active_df[rc.C_SESSION].astype(str)
        _keep_act = _ss_act.str.match(r"^\d{4}/\d{2}/\d{2}$") & (_ss_act <= session_ceil)
        _dropped_n = int((~_keep_act).sum())
        _dropped_p = float(active_df.loc[~_keep_act, rc.C_PRES].sum()) if _dropped_n else 0.0
        if _dropped_n > 0 and _dropped_p == 0.0:
            print(f"  Session-date filter (<= {session_ceil}): dropped {_dropped_n} blank/future zero-hour rows")
            active_df = active_df[_keep_act].copy()
            raw_active_df = raw_active_df.loc[active_df.index].copy()
    print(f"Active year: {active_year} | Latest active session date: {cutoff_date} ({cutoff_label}) | Session ceiling: {session_ceil}")

    # تفکیک دقیق داده‌ها به دو حوزه «ایجاد کنندگان»: حوزه سرچشمه (پیش‌فرض) و دیگر حوزه‌ها
    active_sc = active_df[active_df["_creator_scope"] == "sarcheshmeh"]
    active_ot = active_df[active_df["_creator_scope"] == "other"]
    years_sc = {yr: ydf[ydf["_creator_scope"] == "sarcheshmeh"] for yr, ydf in years_dfs.items()}
    years_ot = {yr: ydf[ydf["_creator_scope"] == "other"] for yr, ydf in years_dfs.items()}
    raw_sc, raw_ot = _split_raw_by_creator(raw_active_df)
    creator_meta = _build_creator_meta(active_df)
    print(
        f"  Creator split: sarcheshmeh={len(active_sc)} rows ({creator_meta['sarcheshmeh']['active_user_count']}/{len(SARCHESHMEH_CREATORS)} users) | "
        f"other={len(active_ot)} rows ({creator_meta['other']['user_count']} users)"
    )

    # ۳) محاسبه تحقق تقویم آموزشی دوفصلی سال فعال (مجزا برای حوزه سرچشمه و دیگر حوزه‌ها)
    calendar_pkg_sc, sem1_codes, sem2_codes = _build_calendar_package(
        raw_active_df=raw_sc,
        active_year=active_year,
        cutoff_date=cutoff_date,
        group_map=group_map,
        sem1_path=cal_sem1,
        sem2_path=cal_sem2,
    )
    if calendar_pkg_sc:
        for sk, sv in calendar_pkg_sc["scopes"].items():
            kp = sv["kpis"]
            print(f"  Calendar [sarcheshmeh/{sk}]: planned={kp['planned']}, due={kp['due']}, realized={kp['realized']} ({kp['pct']}%)")

    calendar_pkg_ot = None
    if len(raw_ot):
        calendar_pkg_ot, _, _ = _build_calendar_package(
            raw_active_df=raw_ot,
            active_year=active_year,
            cutoff_date=cutoff_date,
            group_map=group_map,
            sem1_path=cal_sem1,
            sem2_path=cal_sem2,
        )
        calendar_pkg_ot = _strip_cal_index(calendar_pkg_ot)

    os.makedirs(out, exist_ok=True)

    # ۴) ساخت بسته کامل (ادمین و کاربر آموزش) — پیش‌فرض: حوزه سرچشمه + scope دیگر حوزه‌ها
    print(f"Building bundle_full.json (active year {active_year}, default=sarcheshmeh) ...")
    full_bundle = _build_bundle(
        active_year=active_year,
        active_df=active_sc,
        all_years_dfs=years_sc,
        ytd_end_md=ytd_end_md,
        scope_label="کل شرکت / امور آموزش",
        role_target="manager",
        is_full=True,
        source_name=years_sources.get(active_year, ""),
        calendar_pkg=calendar_pkg_sc,
        creator_scope="sarcheshmeh",
        creator_label="حوزه سرچشمه",
        include_daily=True,
    )
    full_bundle["creator_meta"] = creator_meta
    full_other = _build_bundle(
        active_year=active_year,
        active_df=active_ot,
        all_years_dfs=years_ot,
        ytd_end_md=ytd_end_md,
        scope_label="کل شرکت / امور آموزش",
        role_target="manager",
        is_full=True,
        source_name=years_sources.get(active_year, ""),
        calendar_pkg=calendar_pkg_ot,
        creator_scope="other",
        creator_label="دیگر حوزه‌ها",
        include_daily=True,
    )
    full_other["creator_meta"] = creator_meta
    full_bundle["creator_scopes"] = {"other": full_other}

    full_path = os.path.join(out, "bundle_full.json")
    with open(full_path, "w", encoding="utf-8") as f:
        json.dump(full_bundle, f, ensure_ascii=False, separators=(",", ":"))
    full_kb = round(os.path.getsize(full_path) / 1024, 1)
    print(
        f"  -> bundle_full.json written ({full_kb} KB) | "
        f"SC: {full_bundle['kpis']['presence_hours']}h/{full_bundle['kpis']['total_classes']}c | "
        f"OT: {full_other['kpis']['presence_hours']}h/{full_other['kpis']['total_classes']}c"
    )

    # ۴-ب) ساخت بسته ایزوله مدیر HSE (فقط دوره‌های گروه آموزشی ایمنی) — به تفکیک حوزه سرچشمه و دیگر حوزه‌ها
    print(f"Building bundle_hse.json (ایمنی only, active year {active_year}) ...")
    def _build_hse_scope(a_df, y_dfs, r_df, cr_scope, cr_label, keep_cal_index=True):
        h_act = a_df[a_df["گروه آموزشی"] == "ایمنی"]
        h_yrs = {yr: ydf[ydf["گروه آموزشی"] == "ایمنی"] for yr, ydf in y_dfs.items()}
        h_cal = None
        if len(r_df):
            h_cal, _, _ = _build_calendar_package(
                raw_active_df=r_df,
                active_year=active_year,
                cutoff_date=cutoff_date,
                group_map=group_map,
                sem1_path=cal_sem1,
                sem2_path=cal_sem2,
                group_filter="ایمنی",
            )
            if not keep_cal_index:
                h_cal = _strip_cal_index(h_cal)
        hb = _build_bundle(
            active_year=active_year,
            active_df=h_act,
            all_years_dfs=h_yrs,
            ytd_end_md=ytd_end_md,
            scope_label="مدیریت ایمنی و بهداشت (HSE) — دوره‌های ایمنی",
            role_target="hse",
            is_full=False,
            source_name=years_sources.get(active_year, ""),
            calendar_pkg=h_cal,
            creator_scope=cr_scope,
            creator_label=cr_label,
        )
        hb["org_units"]["primary_label"] = "معاونت"
        hb["org_units"]["primary"] = _calc_grouped(h_act, "معاونت", top_n=15, empty_label="سایر / غیرکارکنان")
        hb["cube"] = _calc_cube(h_act, "معاونت")
        hb["daily"] = _calc_daily_cube(h_act, "معاونت", hb["cube"])
        hb["instructors"] = _calc_teacher_details(h_act, top_n=10)
        hb["creator_meta"] = creator_meta
        return hb

    hse_bundle = _build_hse_scope(active_sc, years_sc, raw_sc, "sarcheshmeh", "حوزه سرچشمه", keep_cal_index=True)
    hse_other = _build_hse_scope(active_ot, years_ot, raw_ot, "other", "دیگر حوزه‌ها", keep_cal_index=False)
    hse_bundle["creator_scopes"] = {"other": hse_other}

    hse_path = os.path.join(out, "bundle_hse.json")
    with open(hse_path, "w", encoding="utf-8") as f:
        json.dump(hse_bundle, f, ensure_ascii=False, separators=(",", ":"))
    hse_kb = round(os.path.getsize(hse_path) / 1024, 1)
    print(
        f"  -> bundle_hse.json written ({hse_kb} KB) | "
        f"SC: {hse_bundle['kpis']['presence_hours']}h/{hse_bundle['kpis']['total_classes']}c | "
        f"OT: {hse_other['kpis']['presence_hours']}h/{hse_other['kpis']['total_classes']}c"
    )

    # ۵) ساخت بسته‌های ایزوله برای هر معاونت (پیش‌نمایش ادمین) — پیش‌فرض سرچشمه + دیگر حوزه‌ها
    dep_totals = active_df[active_df["معاونت"] != ""].groupby("معاونت")[rc.C_PRES].sum().sort_values(ascending=False)
    top_deps = dep_totals.head(int(top_deputies)).index.tolist()

    manifest = {
        "generated_at": full_bundle["meta"]["generated_at"],
        "active_year": active_year,
        "ytd_end_md": ytd_end_md,
        "ytd_label": cutoff_label,
        "years_available": full_bundle["meta"]["years_available"],
        "creator_summary": {
            "sarcheshmeh_users": creator_meta["sarcheshmeh"]["user_count"],
            "other_users": creator_meta["other"]["user_count"],
            "sarcheshmeh_classes": full_bundle["kpis"]["total_classes"],
            "other_classes": full_other["kpis"]["total_classes"],
        },
        "full_bundle": {"file": "bundle_full.json", "size_kb": full_kb, "label": "کل مجتمع (ادمین / کاربر آموزش)"},
        "hse_bundle": {"file": "bundle_hse.json", "size_kb": hse_kb, "label": "مدیر HSE (فقط دوره‌های ایمنی)"},
        "deputies": [],
    }

    for idx, dep_name in enumerate(top_deps, start=1):
        dep_slug = f"dep_{idx:02d}"
        fname = f"bundle_{dep_slug}.json"
        dep_sc = active_sc[active_sc["معاونت"] == dep_name]
        dep_ot = active_ot[active_ot["معاونت"] == dep_name]
        dep_years_sc = {yr: ydf[ydf["معاونت"] == dep_name] for yr, ydf in years_sc.items()}
        dep_years_ot = {yr: ydf[ydf["معاونت"] == dep_name] for yr, ydf in years_ot.items()}
        dep_cal_sc = _build_deputy_calendar_summary(dep_sc, active_year, cutoff_label, sem1_codes, sem2_codes)
        dep_bundle = _build_bundle(
            active_year=active_year,
            active_df=dep_sc,
            all_years_dfs=dep_years_sc,
            ytd_end_md=ytd_end_md,
            scope_label=dep_name,
            role_target="external",
            is_full=False,
            source_name=years_sources.get(active_year, ""),
            deputy_cal=dep_cal_sc,
            creator_scope="sarcheshmeh",
            creator_label="حوزه سرچشمه",
        )
        dep_bundle["creator_meta"] = creator_meta
        dep_cal_ot = _build_deputy_calendar_summary(dep_ot, active_year, cutoff_label, sem1_codes, sem2_codes)
        dep_other = _build_bundle(
            active_year=active_year,
            active_df=dep_ot,
            all_years_dfs=dep_years_ot,
            ytd_end_md=ytd_end_md,
            scope_label=dep_name,
            role_target="external",
            is_full=False,
            source_name=years_sources.get(active_year, ""),
            deputy_cal=dep_cal_ot,
            creator_scope="other",
            creator_label="دیگر حوزه‌ها",
        )
        dep_other["creator_meta"] = creator_meta
        dep_bundle["creator_scopes"] = {"other": dep_other}
        fpath = os.path.join(out, fname)
        with open(fpath, "w", encoding="utf-8") as f:
            json.dump(dep_bundle, f, ensure_ascii=False, separators=(",", ":"))
        sz_kb = round(os.path.getsize(fpath) / 1024, 1)
        manifest["deputies"].append({
            "id": dep_slug,
            "name": dep_name,
            "file": fname,
            "size_kb": sz_kb,
            "presence_hours": dep_bundle["kpis"]["presence_hours"],
            "classes": dep_bundle["kpis"]["total_classes"],
        })
        print(f"  -> {fname} ({sz_kb} KB) | {dep_name}")

    manifest_path = os.path.join(out, "manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    if preview_out and os.path.abspath(preview_out) != os.path.abspath(out):
        os.makedirs(preview_out, exist_ok=True)
        for fn in os.listdir(out):
            if fn.endswith(".json"):
                shutil.copy2(os.path.join(out, fn), os.path.join(preview_out, fn))
        print(f"Synced bundles to {preview_out}")

    print("DONE!")
    return manifest


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="ساخت بسته‌های JSON بدون کد ملی برای داشبورد وب در CMS")
    parser.add_argument("--excel", default=None, help="مسیر فایل اکسل سال جدید برای افزودن دائمی به year_cache")
    parser.add_argument("--cal-sem1", default=DEFAULT_CAL_SEM1, help="مسیر فایل اکسل تقویم نیم‌سال اول")
    parser.add_argument("--cal-sem2", default=DEFAULT_CAL_SEM2, help="مسیر فایل اکسل تقویم نیم‌سال دوم")
    parser.add_argument("--out", default=r"e:\hasanzadeh\training_nicico_copy\cms_deploy\analytics_bundles", help="پوشه خروجی JSONها")
    parser.add_argument("--preview-out", default=r"e:\hasanzadeh\training_nicico_copy\redesign_preview\analytics_bundles", help="پوشه همگام‌سازی پیش‌نمایش محلی")
    parser.add_argument("--top-deputies", type=int, default=12, help="تعداد معاونت‌های برتر برای ساخت فایل ایزوله مدیر بیرونی")
    args = parser.parse_args()

    try:
        run_bundle_build(
            excel=args.excel,
            cal_sem1=args.cal_sem1,
            cal_sem2=args.cal_sem2,
            out=args.out,
            preview_out=args.preview_out,
            top_deputies=args.top_deputies,
        )
    except Exception as exc:
        print(f"ERROR: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()
