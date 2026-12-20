# -*- coding: utf-8 -*-
"""
calendar_view.py - تب «تقویم آموزشی» (مشترک بین هر دو نوع فایل)

۱) شناسایی خودکار کلاس‌های تقویمی نیمسال اول (ایجاد قبل از ۱ فروردین، شروع در ۱ فروردین تا ۳۱ شهریور)
   و نیمسال دوم (ایجاد قبل از ۱ مهر، شروع در ۱ مهر تا ۳۰ اسفند) از فایل اصلی
۲) بارگذاری جداگانه فایل تقویم آموزشی نیمسال اول و نیمسال دوم و محاسبه درصد تطابق هر نیمسال
"""
import json
import os
import re
import tempfile

import pandas as pd
import streamlit as st

import calendar_core as cc
import report_core as rc
from ui import CHART_FONT, INK, card_title, fmt_int, kpi_row, mini_strip, ring_card_row, show_chart, table

NONE = "—"
OUTCOME_COLORS = {
    cc.OUT_ON_TIME: "#0F766E",
    cc.OUT_SHIFTED: "#E08057",
    cc.OUT_CANCELLED: "#B04E2A",
    cc.OUT_NOT_HELD: "#2A669E",
    cc.OUT_MISSING: "#94A3B8",
    cc.OUT_NOT_DUE: "#C4DFF1",
}


@st.cache_data(show_spinner="در حال خواندن فایل تقویم ...")
def read_calendar_cached(data, name):
    suffix = os.path.splitext(name)[1] or ".xlsx"
    fd, path = tempfile.mkstemp(suffix=suffix)
    os.close(fd)
    try:
        with open(path, "wb") as f:
            f.write(data)
        return rc.read_calendar_raw(path)
    finally:
        try:
            os.remove(path)
        except OSError:
            pass


@st.cache_resource(show_spinner="در حال آماده‌سازی کلاس‌های فایل اصلی ...", max_entries=3)
def _main_classes_cached(main_key, map_json, kind, _df, _mapping):
    return cc.main_classes(_df, kind, _mapping)


def _stacked_chart(monthly):
    import altair as alt
    cols = [o for o in cc.OUTCOMES if o in monthly.columns and monthly[o].sum() > 0]
    if not cols:
        return
    long = monthly.melt(id_vars=["ماه", "_mk"], value_vars=cols, var_name="نتیجه", value_name="تعداد")
    long = long[long["تعداد"] > 0]
    month_order = list(monthly["ماه"])
    stack_order = {o: i for i, o in enumerate(cols)}
    long["_o"] = long["نتیجه"].map(stack_order)
    color = alt.Color("نتیجه:N", sort=cols, scale=alt.Scale(domain=cols, range=[OUTCOME_COLORS[o] for o in cols]),
                      legend=alt.Legend(title=None, orient="top", labelLimit=300))
    enc_x = alt.X("ماه:N", sort=month_order, title=None, axis=alt.Axis(labelAngle=0, labelLimit=120))
    enc_y = alt.Y("تعداد:Q", title=None, axis=alt.Axis(gridColor="#EAF0FA"), stack="zero")
    order = alt.Order("_o:Q")
    bars = alt.Chart(long).mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4).encode(
        x=enc_x, y=enc_y, color=color, order=order,
        tooltip=[alt.Tooltip("ماه:N"), alt.Tooltip("نتیجه:N"), alt.Tooltip("تعداد:Q")])
    txt = alt.Chart(long).mark_text(font=CHART_FONT, fontSize=11, fontWeight="bold", color="#FFFFFF").encode(
        x=enc_x, y=alt.Y("تعداد:Q", stack="zero"), order=order, text=alt.Text("تعداد:Q"),
        opacity=alt.condition(alt.datum["تعداد"] >= 4, alt.value(1), alt.value(0)))
    chart = (bars + txt).properties(height=310).configure_view(strokeWidth=0).configure_axis(
        labelColor=INK, labelFont=CHART_FONT, labelFontSize=12, domain=False, ticks=False).configure_legend(labelFont=CHART_FONT)
    show_chart(chart)


def _semester_mix_chart(by_month, accent="#0F766E"):
    """نمودار ماهانه تفکیک کلاس‌های تقویمی (ایجاد قبل از نیمسال) از موردی."""
    if by_month is None or by_month.empty:
        st.caption("کلاسی در این نیمسال ثبت نشده است.")
        return
    import altair as alt
    c_cal = "تقویمی (ایجاد قبل از نیمسال)"
    c_ad = "موردی (ایجاد حین نیمسال)"
    long = by_month.melt(id_vars=["ماه", "_mk"], value_vars=[c_cal, c_ad], var_name="نوع", value_name="تعداد")
    long = long[long["تعداد"] > 0]
    if long.empty:
        st.caption("داده‌ای برای رسم نیست.")
        return
    month_order = list(by_month["ماه"])
    chart = (alt.Chart(long).mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5).encode(
        x=alt.X("ماه:N", sort=month_order, title=None, axis=alt.Axis(labelAngle=-15, labelLimit=110)),
        y=alt.Y("تعداد:Q", title=None, axis=alt.Axis(gridColor="#EAF0FA"), stack="zero"),
        color=alt.Color("نوع:N", scale=alt.Scale(domain=[c_cal, c_ad], range=[accent, "#C4DFF1"]),
                        legend=alt.Legend(title=None, orient="top", labelFont=CHART_FONT)),
        tooltip=[alt.Tooltip("ماه:N"), alt.Tooltip("نوع:N"), alt.Tooltip("تعداد:Q")],
    ).properties(height=230).configure_view(strokeWidth=0).configure_axis(
        labelColor=INK, labelFont=CHART_FONT, labelFontSize=11, domain=False, ticks=False))
    show_chart(chart)


def _pct_text(v):
    return f"{v:.1f}٪"


def _default_cutoff(sem_start, sem_end):
    today = cc.today_jalali()
    if sem_start <= today <= sem_end:
        return today
    return sem_end


def _evaluate_semester_upload(up, main, year, semester, key_prefix, mapping):
    """فایل تقویم یک نیمسال را می‌خواند و با کلاس‌های همان نیمسال تطبیق می‌دهد."""
    sem_start, sem_end, label = cc.semester_bounds(year, semester)
    try:
        raw, _sheet = read_calendar_cached(up.getvalue(), up.name)
    except Exception as e:  # noqa: BLE001
        return {"error": f"امکان خواندن فایل تقویم نیمسال {'اول' if semester == 1 else 'دوم'} وجود ندارد: {e}"}
    if raw.empty:
        return {"error": "فایل تقویم خالی است."}

    guess = cc.guess_columns(raw.columns)
    cols = list(raw.columns)
    tag = f"{key_prefix}_s{semester}_{up.name}_{up.size}_{year}"

    # ستون‌ها خودکار شناسایی می‌شوند؛ تاریخ ارزیابی = امروز (یا پایان نیمسال اگر امروز خارج از نیمسال باشد)
    code_col = guess.get("code") or (cols[0] if cols else NONE)
    name_col = guess.get("name") or NONE
    date_col = guess.get("date") or NONE
    level_choice = "خودکار"
    cutoff = _default_cutoff(sem_start, sem_end)

    if code_col == NONE:
        return {"error": "ستون کد کلاس یا کد دوره در فایل تقویم پیدا نشد."}

    cal = cc.prepare_calendar(raw, code_col, None if name_col == NONE else name_col,
                              None if date_col == NONE else date_col, year, mapping)
    if cal.empty:
        return {"error": "هیچ کد معتبری در ستون انتخاب‌شده پیدا نشد."}
    level = cc.detect_level(cal) if level_choice == "خودکار" else level_choice
    res = cc.compare_semester(cal, main, year, semester, cutoff, level)
    res["filename"] = up.name
    res["cutoff"] = min(cutoff, sem_end)
    res["date_col"] = date_col
    res["tag"] = tag
    res["cal_empty_month"] = cal["month"].isna().all()
    return res


def _render_semester_detail(res, sem_short):
    """نمایش جزئیات تطبیق تقویم یک نیمسال و تولید شیت‌های اکسل."""
    k, detail, monthly, out = res["kpis"], res["detail"], res["monthly"], res["out"]
    c = k["counts"]
    level = res["level"]
    sem_start, sem_end = res["sem_bounds"]

    notes = [
        f"بازه بررسی: {sem_start} تا {sem_end}",
        f"تطبیق بر اساس «{level}»",
        f"{fmt_int(k['planned'])} ردیف تقویم",
        f"ارزیابی تا {res['cutoff']}",
    ]
    if res["date_col"] == NONE or res["cal_empty_month"]:
        notes.append("ستون تاریخ/ماه در فایل تقویم نیست")
    if res["duplicates"]:
        notes.append(f"{res['duplicates']} کد تکراری یک‌بار شمرده شد")
    st.caption(" · ".join(notes))

    if k["has_created"]:
        kpi_row([
            ("تطابق با کلاس‌های تقویمی", _pct_text(k["cal_strict_pct"]),
             f"{fmt_int(k['cal_strict_realized'])} از {fmt_int(k['cal_strict_due'])} برنامهٔ سررسیدشده (ایجاد قبل از {sem_start}) · کل ردیف تقویم: {fmt_int(k['planned'])}", "accent"),
            ("تحقق کل در نیمسال", _pct_text(k["pct"]),
             f"{fmt_int(k['realized'])} از {fmt_int(k['due'])} (شامل ایجاد حین نیمسال)", "good"),
            ("پوشش تقویمی‌های فایل اصلی", _pct_text(k["cal_file_coverage_pct"]),
             f"{fmt_int(k['cal_matched_total'])} از {fmt_int(k['sem_cal_classes'])} کلاس تقویمی فایل", ""),
            ("لغوشده", fmt_int(c[cc.OUT_CANCELLED]),
             f"{_pct_text(100 * c[cc.OUT_CANCELLED] / k['planned'] if k['planned'] else 0)} از برنامه‌ها", "bad"),
            ("خارج از تقویم", fmt_int(k["out_classes"]),
             f"{_pct_text(k['pct_out_classes'])} از {fmt_int(k['scope_classes'])} کلاس اجراشده", ""),
        ])
    else:
        kpi_row([
            ("درصد تطابق با تقویم", _pct_text(k["pct"]),
             f"{fmt_int(k['realized'])} از {fmt_int(k['due'])} برنامهٔ سررسیدشده", "accent"),
            ("دارای فراگیر", fmt_int(k["with_learner"]),
             f"{_pct_text(k['pct_learner'])} از {fmt_int(k['planned'])} برنامه", "good"),
            ("لغوشده", fmt_int(c[cc.OUT_CANCELLED]),
             f"{_pct_text(100 * c[cc.OUT_CANCELLED] / k['planned'] if k['planned'] else 0)} از برنامه‌ها", "bad"),
            ("برگزارنشده در زمان تقویم", fmt_int(k["off_time"]), "لغو + مفقود + برگزارنشده + ماه دیگر", "bad"),
            ("خارج از تقویم", fmt_int(k["out_classes"]),
             f"{_pct_text(k['pct_out_classes'])} از {fmt_int(k['scope_classes'])} کلاس اجراشده", ""),
        ])

    left, right = st.columns([3, 2])
    with left:
        st.markdown("**نتیجهٔ برنامه‌های تقویم**")
        summary = pd.DataFrame({"نتیجه": cc.OUTCOMES, "تعداد": [c[o] for o in cc.OUTCOMES]})
        summary["درصد"] = (summary["تعداد"] / k["planned"] * 100).round(1) if k["planned"] else 0.0
        table(summary, pct_cols=["درصد"])
    with right:
        st.markdown("**کلاس‌ها و دوره‌های خارج از تقویم در این نیمسال**")
        what = "کدشان در تقویم نیست" if level == cc.LEVEL_CLASS else "به هیچ ردیف تقویم نرسیدند"
        ext = pd.DataFrame([
            ("کلاس اجراشده در بازهٔ نیمسال", k["scope_classes"], ""),
            (f"کلاس خارج از تقویم ({what})", k["out_classes"], _pct_text(k["pct_out_classes"])),
            ("   از آن‌ها: دورهٔ کلاس در تقویم هست", k["out_with_course_in_cal"], ""),
            ("دورهٔ اجراشده (یکتا)", k["scope_courses"], ""),
            ("دورهٔ خارج از تقویم", k["out_courses"], _pct_text(k["pct_out_courses"])),
        ], columns=["مورد", "تعداد", "درصد"])
        st.dataframe(ext, hide_index=True)

    if len(monthly):
        st.markdown("**روند ماهانهٔ تطابق**")
        _stacked_chart(monthly)
        shown = monthly.drop(columns="_mk")
        total = {"ماه": "جمع"}
        for col in shown.columns[1:]:
            total[col] = shown[col].sum() if col != "درصد تحقق" else k["pct"]
        shown = pd.concat([shown, pd.DataFrame([total])], ignore_index=True)
        shown["درصد تحقق"] = pd.to_numeric(shown["درصد تحقق"], errors="coerce").round(1)
        table(shown, pct_cols=["درصد تحقق"])

    summary_x = pd.DataFrame([
        ("نیمسال", res["label"]), ("فایل تقویم", res["filename"]), ("تطبیق بر اساس", level),
        ("ارزیابی تا تاریخ", res["cutoff"]), ("برنامه‌ریزی‌شده (ردیف تقویم)", k["planned"]),
        ("برنامهٔ سررسیدشده", k["due"]), ("تحقق‌یافته کل در نیمسال", k["realized"]),
        ("درصد تحقق کل در نیمسال", round(k["pct"], 1)),
        ("کلاس‌های تقویمی فایل اصلی (ایجاد قبل از نیمسال)", k["sem_cal_classes"]),
        ("درصد تطابق با کلاس‌های تقویمی", round(k["cal_strict_pct"], 1)),
    ] + [(o, c[o]) for o in cc.OUTCOMES] + [
        ("کلاس اجراشده در بازهٔ نیمسال", k["scope_classes"]),
        ("کلاس خارج از تقویم", k["out_classes"]),
        ("درصد کلاس خارج از تقویم", round(k["pct_out_classes"], 1)),
    ], columns=["شاخص", "مقدار"])
    sheets = {
        f"تقویم {sem_short} - خلاصه"[:31]: summary_x,
        f"تقویم {sem_short} - جزئیات"[:31]: detail.drop(columns="_mk"),
        f"تقویم {sem_short} - ماهانه"[:31]: monthly.drop(columns="_mk"),
    }
    if len(out):
        sheets[f"تقویم {sem_short} - خارج تقویم"[:31]] = out.drop(columns="_mk")
    return sheets


def _frame_key(main_key, df):
    """کلید کش وابسته به محتوای واقعی داده (ردیف‌های باقی‌مانده پس از فیلترهای نوار کناری)."""
    try:
        h = int(pd.util.hash_pandas_object(df.index, index=False).sum())
    except Exception:  # noqa: BLE001
        h = 0
    return f"{main_key}|{len(df)}|{h}"


def render_semesters(main_df, kind, main_key, key, default_year, mapping=None, filters_text=None):
    """
    تب کامل «تقویم آموزشی» با پشتیبانی از دو نیمسال:
      - نیمسال اول: ۱ فروردین تا ۳۱ شهریور (کلاس تقویمی = ایجاد قبل از ۱ فروردین)
      - نیمسال دوم: ۱ مهر تا ۳۰ اسفند (کلاس تقویمی = ایجاد قبل از ۱ مهر)
    main_df باید همان دادهٔ فیلترشده با نوار کناری باشد؛ filters_text توضیح فیلترهای فعال است.
    خروجی: dict شیت‌های اکسل برای گزارش خروجی.
    """
    sheets = {}
    main_key = _frame_key(main_key, main_df)
    main = _main_classes_cached(main_key, json.dumps(mapping or {}, sort_keys=True, ensure_ascii=False), kind, main_df, mapping)

    # ------------------------------------------------------------------ هدر و انتخاب سال
    with st.container(border=True):
        hc = st.columns([3, 1])
        with hc[0]:
            card_title("تقویم آموزشی نیمسال اول و دوم",
                       "تشخیص خودکار کلاس‌های تقویمی (ایجادشده قبل از شروع نیمسال) و محاسبه درصد تطابق با فایل تقویم هر نیمسال")
        with hc[1]:
            cal_year = int(st.number_input("سال تقویم", min_value=1395, max_value=1450, value=int(default_year or 1405),
                                           step=1, key=f"{key}_cal_year"))

        if filters_text:
            st.caption(f"🔎 این تب هم مثل بقیهٔ تب‌ها از فیلترهای نوار کناری پیروی می‌کند: {filters_text}")

        ov1 = cc.semester_overview(main, cal_year, 1)
        ov2 = cc.semester_overview(main, cal_year, 2)
        has_created = ov1["has_created"] or ov2["has_created"]

        if has_created:
            ring_card_row([
                {
                    "title": f"نیمسال اول {cal_year} (فروردین تا شهریور)",
                    "subtitle": f"ایجاد قبل از {cal_year}/01/01 · شروع در {cal_year}/01/01 تا {cal_year}/06/31",
                    "pct": ov1["cal_share_pct"],
                    "detail": f"{fmt_int(ov1['cal_created'])} کلاس تقویمی از {fmt_int(ov1['total'])} کلاس نیمسال اول",
                    "color": "#B04E2A",
                    "badge": f"{fmt_int(ov1['cal_held'])} برگزارشده · {fmt_int(ov1['cal_running'])} در حال اجرا · {fmt_int(ov1['cal_cancelled'])} لغو",
                    "badge_bg": "#FDF6F2",
                    "badge_fg": "#923D22",
                },
                {
                    "title": f"نیمسال دوم {cal_year} (مهر تا اسفند)",
                    "subtitle": f"ایجاد قبل از {cal_year}/07/01 · شروع در {cal_year}/07/01 تا {cal_year}/12/30",
                    "pct": ov2["cal_share_pct"],
                    "detail": f"{fmt_int(ov2['cal_created'])} کلاس تقویمی از {fmt_int(ov2['total'])} کلاس نیمسال دوم",
                    "color": "#2A669E",
                    "badge": f"{fmt_int(ov2['cal_held'])} برگزارشده · {fmt_int(ov2['cal_running'])} در حال اجرا · {fmt_int(ov2['cal_cancelled'])} لغو",
                    "badge_bg": "#E2EFF8",
                    "badge_fg": "#0C4A6E",
                },
            ])
            c1, c2 = st.columns(2)
            with c1:
                st.markdown(f"**ترکیب ماهانه نیمسال اول {cal_year}**")
                _semester_mix_chart(ov1["by_month"], accent="#B04E2A")
            with c2:
                st.markdown(f"**ترکیب ماهانه نیمسال دوم {cal_year}**")
                _semester_mix_chart(ov2["by_month"], accent="#2A669E")
        else:
            mini_strip([
                (f"کلاس‌های نیمسال اول {cal_year}", fmt_int(ov1["total"])),
                (f"کلاس‌های نیمسال دوم {cal_year}", fmt_int(ov2["total"])),
            ])
            st.caption("این فایل ستون «تاریخ ایجاد» ندارد؛ تطبیق فایل‌های تقویم نیمسال اول و دوم بر اساس بازهٔ «تاریخ شروع» انجام می‌شود.")

    # ------------------------------------------------------------------ بارگذاری فایل تقویم نیمسال اول و دوم
    with st.container(border=True):
        card_title("بارگذاری فایل تقویم آموزشی نیمسال اول و دوم",
                   "فایل اکسل تقویم هر نیمسال را بارگذاری کنید تا درصد تطابق با کلاس‌های اجراشده و تقویمی آن نیمسال محاسبه شود")
        u1, u2 = st.columns(2)
        with u1:
            st.markdown(f"**تقویم آموزشی نیمسال اول ({cal_year}/01/01 تا {cal_year}/06/31)**")
            up1 = st.file_uploader("فایل تقویم نیمسال اول", type=["xlsx", "xlsm", "xls", "csv"],
                                   key=f"{key}_cal_sem1", label_visibility="collapsed")
        with u2:
            st.markdown(f"**تقویم آموزشی نیمسال دوم ({cal_year}/07/01 تا {cal_year}/12/30)**")
            up2 = st.file_uploader("فایل تقویم نیمسال دوم", type=["xlsx", "xlsm", "xls", "csv"],
                                   key=f"{key}_cal_sem2", label_visibility="collapsed")

        if up1 is None and up2 is None:
            st.caption("هر فایل تقویم باید حداقل ستون «کد کلاس» یا «کد دوره» داشته باشد؛ ستون تاریخ/ماه برنامه برای گزارش ماهانه و تشخیص تاخیر استفاده می‌شود.")
            return sheets

        res1 = _evaluate_semester_upload(up1, main, cal_year, 1, key, mapping) if up1 is not None else None
        res2 = _evaluate_semester_upload(up2, main, cal_year, 2, key, mapping) if up2 is not None else None

        # کارت خلاصه مقایسه درصد تطابق دو نیمسال
        cards = []
        for sem_no, res, col_hex, bg_hex in (
            (1, res1, "#B04E2A", "#FDF6F2"),
            (2, res2, "#2A669E", "#E2EFF8"),
        ):
            name_sem = f"تطابق تقویم نیمسال {'اول' if sem_no == 1 else 'دوم'} {cal_year}"
            rng = f"{cal_year}/01/01 تا {cal_year}/06/31" if sem_no == 1 else f"{cal_year}/07/01 تا {cal_year}/12/30"
            if res is None:
                cards.append({
                    "title": name_sem, "subtitle": rng, "pct": None,
                    "detail": "فایل تقویم این نیمسال هنوز بارگذاری نشده است",
                    "color": "#94A3B8", "badge": "در انتظار بارگذاری", "badge_bg": "#F1F5F9", "badge_fg": "#64748B",
                })
            elif "error" in res:
                cards.append({
                    "title": name_sem, "subtitle": rng, "pct": None,
                    "detail": res["error"], "color": "#E11D48",
                    "badge": "خطا در خواندن فایل", "badge_bg": "#FFE4E6", "badge_fg": "#E11D48",
                })
            else:
                kk = res["kpis"]
                main_pct = kk["cal_strict_pct"] if kk["has_created"] else kk["pct"]
                sub_detail = (
                    f"{fmt_int(kk['cal_strict_realized'])} از {fmt_int(kk['cal_strict_due'])} برنامهٔ سررسیدشده از {fmt_int(kk['planned'])} ردیف تقویم (ارزیابی تا {res['cutoff']})"
                    if kk["has_created"]
                    else f"{fmt_int(kk['realized'])} از {fmt_int(kk['due'])} برنامهٔ سررسیدشده از {fmt_int(kk['planned'])} ردیف تقویم (ارزیابی تا {res['cutoff']})"
                )
                badge_txt = (
                    f"تحقق کل با کلاس‌های موردی: {_pct_text(kk['pct'])} · خارج از تقویم: {fmt_int(kk['out_classes'])}"
                    if kk["has_created"]
                    else f"خارج از تقویم: {fmt_int(kk['out_classes'])} کلاس ({_pct_text(kk['pct_out_classes'])})"
                )
                cards.append({
                    "title": name_sem, "subtitle": rng, "pct": main_pct,
                    "detail": sub_detail, "color": col_hex,
                    "badge": badge_txt, "badge_bg": bg_hex, "badge_fg": col_hex,
                })
        ring_card_row(cards)

    # ------------------------------------------------------------------ تب‌های جزئیات نیمسال اول و دوم
    t1, t2 = st.tabs([f"جزئیات نیمسال اول ({cal_year}/01 تا 06)", f"جزئیات نیمسال دوم ({cal_year}/07 تا 12)"])
    with t1:
        with st.container(border=True):
            if res1 is None:
                st.info("فایل تقویم آموزشی نیمسال اول را در بخش بالا بارگذاری کنید.")
            elif "error" in res1:
                st.error(res1["error"])
            else:
                sheets.update(_render_semester_detail(res1, "ن۱"))
    with t2:
        with st.container(border=True):
            if res2 is None:
                st.info("فایل تقویم آموزشی نیمسال دوم را در بخش بالا بارگذاری کنید.")
            elif "error" in res2:
                st.error(res2["error"])
            else:
                sheets.update(_render_semester_detail(res2, "ن۲"))
    return sheets


# نگه‌داری سازگاری با ارجاعات احتمالی قبلی
def render_calendar_classes(by_status, by_month, created_year, start_year):
    pass


def render_realization(main_df, kind, main_key, key, default_year, mapping=None, filters_text=None):
    return render_semesters(main_df, kind, main_key, key, default_year, mapping, filters_text)
