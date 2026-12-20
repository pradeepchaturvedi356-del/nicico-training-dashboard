# -*- coding: utf-8 -*-
"""compare_view.py - تب «مقایسه سال‌ها» (رابط). محاسبات در compare_core.py است."""
import hashlib
import io
import json
import os
import tempfile

import numpy as np
import pandas as pd
import streamlit as st

import compare_core as cc
import report_core as rc
from ui import ACCENT, CHART_FONT, INK, card_title, kpi_row, show_chart

PALETTE = ["#2A669E", "#0C4A6E", "#0F766E", "#E08057", "#612C1D", "#0369A1"]


# ----------------------------------------------------------------------------
# کش منابع سنگین (فقط در حافظهٔ نشست؛ بدون ذخیره یا خواندن از year_cache)
# ----------------------------------------------------------------------------
@st.cache_resource(show_spinner=False, max_entries=10)
def _load_uploaded_year(sha, name, _data):
    """فایل اکسل بارگذاری‌شدهٔ یک سال قبل را می‌خواند و فشرده می‌کند."""
    suffix = os.path.splitext(name)[1] or ".xlsx"
    fd, tmp = tempfile.mkstemp(suffix=suffix)
    os.close(fd)
    try:
        with open(tmp, "wb") as f:
            f.write(_data)
        df, _sheet, kind = rc.load_any(tmp)
    finally:
        try:
            os.remove(tmp)
        except OSError:
            pass
    if kind != rc.KIND_PARTICIPANTS:
        raise ValueError("برای مقایسه فقط فایل «ریز حضور فراگیران» پشتیبانی می‌شود.")
    subset = [c for c in df.columns if c != rc.C_ROW]
    df = df.drop_duplicates(subset=subset)
    year = cc.detect_year(df)
    if year is None:
        raise ValueError("سال فایل از ستون «تاریخ شروع» تشخیص داده نشد.")
    return year, cc.slim(df)


@st.cache_resource(show_spinner="در حال آماده‌سازی داده سال‌ها ...", max_entries=3)
def get_frames(shas_key, cur_key, map_json, group_json, _uploaded_raw, _df_cur):
    code_map, group_map = json.loads(map_json), json.loads(group_json)
    frames = {}
    for year, raw in _uploaded_raw.items():
        frames[int(year)] = cc.prepare_frame(raw, code_map, group_map)
    base_year = cc.detect_year(_df_cur)
    frames[base_year] = cc.prepare_frame(_df_cur, code_map, group_map)
    return frames


@st.cache_resource(show_spinner="در حال محاسبهٔ بازه برای همهٔ سال‌ها ...", max_entries=4)
def get_period(frames_key, start_md, end_md, spec_json, max_months, _frames):
    return cc.PeriodData(_frames, start_md, end_md, json.loads(spec_json), max_months)


# ----------------------------------------------------------------------------
# کمکی‌ها
# ----------------------------------------------------------------------------
def fmt_val(label, v):
    if v is None or pd.isna(v):
        return "—"
    if cc.pct_kind(label):
        return f"{v:.1f}٪"
    if label.startswith("تعداد"):
        return f"{v:,.0f}"
    if "سرانه" in label or "نمره" in label:
        return f"{v:,.2f}"
    if label.startswith("میانگین"):
        return f"{v:,.1f}"
    return f"{v:,.0f}"


def year_colors(years, base):
    others = [y for y in sorted(years, reverse=True) if y != base]
    colors = {base: ACCENT}
    for i, y in enumerate(others):
        colors[y] = PALETTE[i % len(PALETTE)]
    return colors


def _alt():
    import altair as alt
    return alt


def _month_expr(lo_idx, hi_idx):
    parts = []
    for m, name in enumerate(cc.MONTH_NAMES, start=1):
        idx = cc.day_of_year(m, 1)
        if lo_idx <= idx <= hi_idx:
            parts.append((idx, name))
    expr = "''"
    for idx, name in reversed(parts):
        expr = f"datum.value == {idx} ? '{name}' : {expr}"
    return [i for i, _ in parts], expr


def cumulative_chart(cum, col, title, years, base, start_md, end_md):
    alt = _alt()
    data = cum[["سال", "روز سال", "تاریخ", col]].rename(columns={"سال": "year", "روز سال": "day", "تاریخ": "date", col: "value"}).copy()
    data["year"] = data["year"].astype(str)
    colors = year_colors(years, base)
    order = [str(y) for y in sorted(years, reverse=True)]
    lo, hi = cc.day_of_year(*cc.parse_md(start_md)), cc.day_of_year(*cc.parse_md(end_md))
    ticks, expr = _month_expr(lo, hi)
    pad = max(3, int((hi - lo) * 0.10))
    scale = alt.Scale(domain=order, range=[colors[int(y)] for y in order])
    base_lines = alt.Chart(data).mark_line(interpolate="step-after", strokeWidth=2.6).encode(
        x=alt.X("day:Q", title=None, scale=alt.Scale(domain=[lo, hi + pad], nice=False),
                axis=alt.Axis(values=ticks, labelExpr=expr, grid=False, labelAngle=0)),
        y=alt.Y("value:Q", title=None, axis=alt.Axis(format=",.0f", grid=True, gridColor="#EAF0FA")),
        color=alt.Color("year:N", scale=scale, legend=alt.Legend(title="سال", orient="top")),
        tooltip=[alt.Tooltip("year:N", title="سال"), alt.Tooltip("date:N", title="تاریخ"), alt.Tooltip("value:Q", title=title, format=",.0f")])
    last = data.sort_values("day").groupby("year").tail(1)
    labels = alt.Chart(last).mark_text(align="left", dx=6, fontSize=11, font=CHART_FONT, fontWeight="bold").encode(
        x="day:Q", y="value:Q", text=alt.Text("value:Q", format=",.0f"), color=alt.Color("year:N", scale=scale, legend=None))
    chart = (base_lines + labels).properties(height=360).configure_view(strokeWidth=0).configure_axis(
        labelColor=INK, labelFont=CHART_FONT, labelFontSize=12, domain=False, ticks=False).configure_legend(labelFont=CHART_FONT, titleFont=CHART_FONT)
    show_chart(chart)


def _label_fmt(title):
    return ",.1f" if cc.pct_kind(title) else ",.0f"


def monthly_chart(long, col, title, years, base, labels=True, height=340, heading=None):
    alt = _alt()
    data = long[["سال", "ماه (عدد)", "ماه", "ناقص", col]].rename(columns={"سال": "year", "ماه (عدد)": "mnum", "ماه": "month", "ناقص": "partial", col: "value"}).copy()
    data["year"] = data["year"].astype(str)
    data["partial"] = data["partial"].map({True: "ماه ناقص", False: ""})
    colors = year_colors(years, base)
    order = [str(y) for y in sorted(years, reverse=True)]
    month_order = [cc.MONTH_NAMES[m - 1] for m in sorted(data["mnum"].unique())]
    fmt = _label_fmt(title)
    vmax = float(data["value"].max() or 0) or 1.0
    color = alt.Color("year:N", sort=order, scale=alt.Scale(domain=order, range=[colors[int(y)] for y in order]),
                      legend=alt.Legend(title="سال", orient="top"))
    enc_x = alt.X("month:N", sort=month_order, title=None, axis=alt.Axis(labelAngle=0))
    enc_xo = alt.XOffset("year:N", sort=order)
    enc_y = alt.Y("value:Q", title=None, axis=alt.Axis(format=",.0f", gridColor="#EAF0FA"),
                  scale=alt.Scale(domain=[0, vmax * (1.22 if labels else 1.05)], nice=False))
    chart = alt.Chart(data).mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4).encode(
        x=enc_x, xOffset=enc_xo, y=enc_y, color=color,
        tooltip=[alt.Tooltip("year:N", title="سال"), alt.Tooltip("month:N", title="ماه"),
                 alt.Tooltip("value:Q", title=title, format=",.1f"), alt.Tooltip("partial:N", title="")])
    if labels:
        n_bars = max(1, data["mnum"].nunique() * len(years))
        # با تعداد میله‌های زیاد، عدد را عمودی می‌نویسیم تا روی هم نیفتد
        vertical = n_bars > 18
        txt = alt.Chart(data).mark_text(
            fontSize=10 if vertical else 11, font=CHART_FONT, fontWeight="bold", color=INK,
            angle=270 if vertical else 0, align="left" if vertical else "center", baseline="middle" if vertical else "bottom",
            dx=3 if vertical else 0, dy=0 if vertical else -3).encode(
            x=enc_x, xOffset=enc_xo, y=alt.Y("value:Q"), text=alt.Text("value:Q", format=fmt))
        chart = chart + txt
    if heading:
        chart = chart.properties(height=height, title=alt.TitleParams(str(heading), font=CHART_FONT, fontSize=14, anchor="middle", color=INK))
    else:
        chart = chart.properties(height=height)
    chart = chart.configure_view(strokeWidth=0).configure_axis(
        labelColor=INK, labelFont=CHART_FONT, labelFontSize=12, domain=False, ticks=False).configure_legend(labelFont=CHART_FONT, titleFont=CHART_FONT)
    show_chart(chart)


def grouped_hbar(wide, years, base, title, top_n, labels=True):
    alt = _alt()
    top = wide.head(top_n)
    long = top.reset_index().melt(id_vars="دسته", var_name="year", value_name="value").dropna()
    long["year"] = long["year"].astype(str)
    colors = year_colors(years, base)
    order = [str(y) for y in sorted(years, reverse=True)]
    cats = list(top.index)
    height = max(220, len(cats) * (len(years) * (16 if labels else 13) + 14))
    fmt = _label_fmt(title)
    vmax = float(long["value"].max() or 0) or 1.0
    enc_y = alt.Y("دسته:N", sort=cats, title=None, axis=alt.Axis(labelLimit=260, labelFontSize=12))
    enc_yo = alt.YOffset("year:N", sort=order)
    enc_x = alt.X("value:Q", title=None, axis=alt.Axis(format=",.0f", gridColor="#EAF0FA"),
                  scale=alt.Scale(domain=[0, vmax * (1.16 if labels else 1.03)], nice=False))
    chart = alt.Chart(long).mark_bar(cornerRadiusTopRight=4, cornerRadiusBottomRight=4).encode(
        y=enc_y, yOffset=enc_yo, x=enc_x,
        color=alt.Color("year:N", sort=order, scale=alt.Scale(domain=order, range=[colors[int(y)] for y in order]),
                        legend=alt.Legend(title="سال", orient="top")),
        tooltip=[alt.Tooltip("year:N", title="سال"), alt.Tooltip("دسته:N", title="مورد"), alt.Tooltip("value:Q", title=title, format=",.1f")])
    if labels:
        txt = alt.Chart(long).mark_text(align="left", baseline="middle", dx=4, fontSize=11, font=CHART_FONT, fontWeight="bold", color=INK).encode(
            y=enc_y, yOffset=enc_yo, x=alt.X("value:Q"), text=alt.Text("value:Q", format=fmt))
        chart = chart + txt
    chart = chart.properties(height=height).configure_view(strokeWidth=0).configure_axis(
        labelColor=INK, labelFont=CHART_FONT, domain=False, ticks=False).configure_legend(labelFont=CHART_FONT, titleFont=CHART_FONT)
    show_chart(chart)


def with_changes(wide, base, pct=False, ref_years=None):
    """جدول wide (سال‌ها ستون) + ستون‌های تغییر پایه نسبت به هر سال دیگر (رشتهٔ فرمت‌شده)."""
    out = wide.copy()
    out.columns = [str(c) for c in out.columns]
    for y in ref_years if ref_years is not None else [c for c in wide.columns if c != base]:
        if base in wide.columns and y in wide.columns:
            out[f"تغییر {base} نسبت به {y}"] = [cc.change_text(b, o, pct) for b, o in zip(wide[base], wide[y])]
    return out


def _flat(frame):
    f = frame.copy()
    if isinstance(f.columns, pd.MultiIndex):
        f.columns = [" - ".join(str(x) for x in c if str(x)) for c in f.columns]
    f.columns = [str(c) for c in f.columns]
    return f.reset_index()


# ----------------------------------------------------------------------------
# بخش‌های رابط
# ----------------------------------------------------------------------------
def _files_section(base_year):
    """کارت بالای صفحه: فقط بارگذاری فایل‌های سال‌های قبل در همین نشست. خروجی: ({year: slim_df}, [(year, sha), ...])."""
    uploaded_raw = {}
    shas = {}
    with st.container(border=True):
        card_title("فایل‌های سال‌های قبل", f"فایل‌های اکسل ریز حضور سال‌های قبل را برای مقایسه با سال {base_year} بارگذاری کنید")
        files = st.file_uploader(
            "فایل‌های ریز حضور سال‌های قبل (می‌توانید چند فایل را یک‌جا بگذارید)",
            type=["xlsx", "xlsm", "xls"], accept_multiple_files=True, key="cmp_files", label_visibility="collapsed",
        )
        if not files:
            st.caption(f"فایل سال جاری ({base_year}) مبنا است؛ پس از بارگذاری فایل سال‌های قبل، کارت‌های شاخص و تب‌های مقایسه نمایش داده می‌شوند.")
            return {}, []
        dup_years = set()
        for f in files:
            data = f.getvalue()
            sha = cc.file_sha(data)
            with st.spinner(f"در حال خواندن «{f.name}» ..."):
                try:
                    year, raw = _load_uploaded_year(sha, f.name, data)
                except Exception as e:  # noqa: BLE001
                    st.error(f"خواندن «{f.name}» ناموفق بود: {e}")
                    continue
            if year == base_year:
                st.caption(f"فایل «{f.name}» مربوط به سال جاری ({base_year}) است و نادیده گرفته شد.")
                continue
            if year in uploaded_raw:
                dup_years.add(year)
            uploaded_raw[year] = raw
            shas[year] = sha
        if dup_years:
            st.warning("برای سال(های) " + "، ".join(map(str, sorted(dup_years))) + " بیش از یک فایل بارگذاری شده؛ از آخرین فایل استفاده می‌شود.")
    return uploaded_raw, sorted([y, s] for y, s in shas.items())


def _sidebar_md_range(base_frame, start_date, end_date):
    """تبدیل بازهٔ تاریخ نوار کناری به «ماه/روز» برای مقایسهٔ هم‌بازه میان سال‌ها."""
    cutoff = cc.last_activity_md(base_frame) or "12/29"
    if start_date and end_date and start_date[:4] == end_date[:4]:
        start_md, end_md = start_date[5:], end_date[5:]
    else:
        start_md, end_md = "01/01", cutoff
    a, b = cc.parse_md(start_md), cc.parse_md(end_md)
    if not a or not b:
        return "01/01", cutoff, False
    start_md, end_md = cc.fmt_md(*a), cc.fmt_md(*b)
    if start_md > end_md:
        return "01/01", cutoff, False
    trimmed = False
    if cutoff and start_md <= cutoff < end_md:
        end_md = cutoff
        trimmed = True
    return start_md, end_md, trimmed


def _kpi_cards(pdta, base, ref, personnel):
    t = pdta.kpi_table(personnel)

    def item(label, tone, hint_label=None):
        b = t.loc[label, base] if label in t.index else np.nan
        o = t.loc[label, ref] if label in t.index and ref in t.columns else np.nan
        delta = cc.change_text(b, o, cc.pct_kind(label))
        return (label, fmt_val(label, b), f"نسبت به {ref}: {delta}", tone)

    kpi_row([item("نفرساعت حضور", "accent"), item("نفرساعت غیبت", "bad"), item("درصد حضور", "good"),
             item("فراگیر یکتا", ""), item("کلاس برگزارشده", ""), item("جلسه برگزارشده", "")])


def _kpi_tab(pdta, base, ref, personnel, others):
    t = pdta.kpi_table(personnel)
    shown = pd.DataFrame({str(y): [fmt_val(label, t.loc[label, y]) for label in t.index] for y in t.columns}, index=t.index)
    for y in others:
        shown[f"تغییر {base} نسبت به {y}"] = [cc.change_text(t.loc[l, base], t.loc[l, y], cc.pct_kind(l)) for l in t.index]
    shown.index.name = "شاخص"
    with st.container(border=True):
        card_title("شاخص‌های کلیدی در بازهٔ انتخابی", "فقط جلسات دارای حضور یا غیبت ثبت‌شده؛ تغییر درصدها بر حسب «واحد درصدی» است")
        st.dataframe(shown.reset_index(), hide_index=True)
    return t


def _cumulative_tab(pdta, years, base, start_md, end_md):
    cum = pdta.cumulative()
    if cum.empty:
        st.caption("داده‌ای برای نمایش نیست.")
        return
    with st.container(border=True):
        card_title("روند تجمعی از ابتدای بازه", "هر خط = یک سال؛ ببینید در همین تاریخ در سال‌های قبل چه وضعیتی داشته‌اید")
        label = st.selectbox("شاخص", list(cc.CUM_METRICS), key="cmp_cum_metric")
        cumulative_chart(cum, cc.CUM_METRICS[label], label, years, base, start_md, end_md)
        last = cum.sort_values("روز سال").groupby("سال").tail(1).set_index("سال")[cc.CUM_METRICS[label]]
        st.caption("مقدار تجمعی تا پایان بازه: " + " · ".join(f"{y}: {last.get(y, float('nan')):,.0f}" for y in sorted(years, reverse=True)))


def _monthly_tab(pdta, years, base, others):
    mon = pdta.monthly()
    if mon.empty:
        st.caption("داده‌ای برای نمایش نیست.")
        return
    with st.container(border=True):
        card_title("ماه‌به‌ماه", "ماه‌های ناقص (ابتدا/انتهای بازه) با علامت مشخص شده‌اند")
        metrics = ["نفرساعت حضور", "نفرساعت غیبت", "درصد حضور", "کلاس", "فراگیر یکتا", "جلسه"]
        c1, c2 = st.columns([3, 2])
        metric = c1.selectbox("شاخص", metrics, key="cmp_mon_metric")
        labels = c2.checkbox("نمایش عدد روی نمودار", value=True, key="cmp_mon_labels")
        monthly_chart(mon, metric, metric, years, base, labels=labels)
        wide = mon.pivot(index="ماه (عدد)", columns="سال", values=metric).sort_index()
        wide.index = [cc.MONTH_NAMES[m - 1] for m in wide.index]
        wide.index.name = "ماه"
        pct = metric == "درصد حضور"
        shown = with_changes(wide, base, pct, others)
        partial = mon[mon["ناقص"]].groupby("ماه")["سال"].apply(lambda s: "، ".join(map(str, sorted(set(s)))))
        if len(partial):
            shown["توضیح"] = [("ماه ناقص" if m in partial.index else "") for m in shown.index]
        st.dataframe(shown.reset_index(), hide_index=True)


def _dimension_tab(pdta, years, base, others):
    dims = [d for d in cc.DIMENSIONS if any(d in pdta.held[y].columns for y in years)]
    with st.container(border=True):
        card_title("مقایسه به تفکیک", "گروه آموزشی، معاونت، روش آموزش، دوره ویژه و ...")
        c1, c2, c3, c4 = st.columns([2, 2, 1, 1])
        dim = c1.selectbox("تفکیک بر اساس", dims, key="cmp_dim")
        metric = c2.selectbox("شاخص", ["نفرساعت حضور", "نفرساعت غیبت", "درصد حضور", "کلاس", "فراگیر یکتا", "سهم از نفرساعت حضور (٪)"], key="cmp_dim_metric")
        top_n = int(c3.number_input("تعداد برتر", min_value=3, max_value=40, value=10, step=1, key="cmp_dim_n"))
        labels = c4.checkbox("عدد روی نمودار", value=True, key="cmp_dim_labels")
        wide = pdta.dimension_wide(dim, metric, base)
        if wide.empty:
            st.caption("برای این تفکیک داده‌ای نیست.")
            return
        grouped_hbar(wide.fillna(0), years, base, metric, top_n, labels=labels)
        pct = cc.pct_kind(metric)
        shown = with_changes(wide, base, pct, others)
        shown.index.name = dim
        st.dataframe(shown.reset_index(), hide_index=True)
        missing = [y for y in years if y not in wide.columns]
        if missing:
            st.caption("برای سال(های) " + "، ".join(map(str, missing)) + " این ستون در فایل نبود یا بعد از فیلترها داده‌ای نماند.")


DIM_MONTH_METRICS = ["نفرساعت حضور", "نفرساعت غیبت", "درصد حضور", "کلاس", "فراگیر یکتا"]


def _dim_month_tab(pdta, years, base, others):
    dims = [d for d in cc.DIMENSIONS if any(d in pdta.held[y].columns for y in years)]
    with st.container(border=True):
        card_title("گروه (یا هر تفکیک دیگر) در هر ماه", "مثلاً نفرساعت حضور یا غیبت گروه «ایمنی» در اردیبهشت و خرداد، در مقایسه با همان ماه سال‌های قبل")
        c1, c2, c3 = st.columns([2, 2, 1])
        dim = c1.selectbox("تفکیک بر اساس", dims, index=dims.index("گروه آموزشی") if "گروه آموزشی" in dims else 0, key="cmp_dm_dim")
        metric = c2.selectbox("شاخص", DIM_MONTH_METRICS, key="cmp_dm_metric")
        labels = c3.checkbox("عدد روی نمودار", value=True, key="cmp_dm_labels")
        long = pdta.dimension_month_long(dim)
        if long.empty:
            st.caption("برای این تفکیک داده‌ای نیست.")
            return
        # دسته‌ها به ترتیب مجموع نفرساعت حضور در سال جاری (و در نبود آن، آخرین سال)
        ref_year = base if (long["سال"] == base).any() else int(long["سال"].max())
        totals = long[long["سال"] == ref_year].groupby("دسته")["نفرساعت حضور"].sum().sort_values(ascending=False)
        all_cats = list(totals.index) + [c for c in long["دسته"].unique() if c not in totals.index]
        months_present = sorted(long["ماه (عدد)"].unique())
        month_names = [cc.MONTH_NAMES[m - 1] for m in months_present]
        d1, d2 = st.columns(2)
        picked_cats = d1.multiselect(f"{dim} (یک یا چند مورد)", all_cats, default=all_cats[:2], key=f"cmp_dm_cats_{dim}")
        picked_months = d2.multiselect("ماه‌ها", month_names, default=month_names, key="cmp_dm_months")
        if not picked_cats or not picked_months:
            st.caption("حداقل یک مورد و یک ماه را انتخاب کنید.")
            return
        sel_m = [months_present[month_names.index(n)] for n in picked_months]
        sub = long[long["دسته"].isin(picked_cats) & long["ماه (عدد)"].isin(sel_m)]
        if sub.empty:
            st.caption("برای این انتخاب داده‌ای نیست.")
            return
        for cat in picked_cats:
            part = sub[sub["دسته"] == cat]
            if part.empty:
                st.caption(f"«{cat}»: در ماه‌های انتخابی داده‌ای نیست.")
                continue
            monthly_chart(part, metric, metric, years, base, labels=labels, height=290, heading=str(cat))

        pivot = sub.pivot_table(index=["دسته", "ماه (عدد)"], columns="سال", values=metric, aggfunc="sum")
        pivot.columns = [int(c) for c in pivot.columns]
        cat_pos = {c: i for i, c in enumerate(picked_cats)}
        pivot = pivot.reset_index()
        pivot["_o"] = pivot["دسته"].map(cat_pos)
        pivot = pivot.sort_values(["_o", "ماه (عدد)"]).drop(columns="_o")
        pivot["ماه"] = pivot["ماه (عدد)"].map(lambda m: cc.MONTH_NAMES[m - 1])
        pivot = pivot.set_index(["دسته", "ماه"]).drop(columns="ماه (عدد)")
        pivot = pivot[[y for y in sorted(years, reverse=True) if y in pivot.columns]]
        shown = with_changes(pivot, base, cc.pct_kind(metric), others)
        partial_m = set(long.loc[long["ناقص"], "ماه"])
        if partial_m:
            shown["توضیح"] = ["ماه ناقص" if ix[1] in partial_m else "" for ix in shown.index]
        card_title("جدول مقایسه", f"{metric}؛ هر ردیف یک ماه از یک مورد، ستون‌ها سال‌ها و تغییر {base} نسبت به هر سال")
        st.dataframe(shown.reset_index(), hide_index=True)
        with st.expander("همهٔ شاخص‌ها کنار هم (نفرساعت حضور، غیبت، درصد، کلاس، فراگیر)"):
            full = sub.copy()
            full["_o"] = full["دسته"].map(cat_pos)
            full = full.sort_values(["_o", "ماه (عدد)", "سال"], ascending=[True, True, False])
            cols = ["دسته", "ماه", "سال"] + DIM_MONTH_METRICS
            st.dataframe(full[cols], hide_index=True)


def _course_tab(pdta, years, base, ref):
    wide = pdta.course_wide(base)
    if wide.empty:
        st.caption("داده‌ای برای نمایش نیست.")
        return
    with st.container(border=True):
        card_title("مقایسهٔ دوره‌ها", "بر اساس «کد دوره»؛ نفرساعت حضور هر دوره در هر سال")
        c1, c2, c3 = st.columns([2, 1, 2])
        metric = c1.selectbox("شاخص", ["نفرساعت حضور", "کلاس", "فراگیر یکتا"], key="cmp_course_metric")
        top_n = int(c2.number_input("تعداد", min_value=5, max_value=500, value=30, step=5, key="cmp_course_n"))
        query = c3.text_input("جستجوی نام یا کد دوره", key="cmp_course_q")
        cols = {y: wide[(y, metric)] for y in years if (y, metric) in wide.columns}
        table_ = pd.DataFrame(cols)
        table_.insert(0, "نام دوره", wide[("", "نام دوره")])
        if query.strip():
            q = rc.normalize_text(query)
            mask = table_.index.astype(str).str.contains(q, case=False, regex=False) | table_["نام دوره"].astype(str).str.contains(q, regex=False)
            table_ = table_[mask]
        order_year = base if base in cols else list(cols)[-1]
        table_ = table_.sort_values(order_year, ascending=False).head(top_n)
        numeric = table_.drop(columns="نام دوره")
        shown = with_changes(numeric, base, False, [y for y in years if y != base and y in numeric.columns])
        shown.insert(0, "نام دوره", table_["نام دوره"])
        shown.index.name = "کد دوره"
        st.dataframe(shown.reset_index(), hide_index=True)
    if ref in years and (ref, "نفرساعت حضور") in wide.columns and (base, "نفرساعت حضور") in wide.columns:
        new = wide[(wide[(base, "نفرساعت حضور")] > 0) & (wide[(ref, "نفرساعت حضور")] == 0)]
        gone = wide[(wide[(base, "نفرساعت حضور")] == 0) & (wide[(ref, "نفرساعت حضور")] > 0)]
        with st.container(border=True):
            card_title(f"دوره‌های جدید و برگزارنشده نسبت به {ref}", f"{len(new):,} دوره فقط در {base} و {len(gone):,} دوره فقط در {ref} برگزار شده است")
            l, r = st.columns(2)
            for col, title, frame, year in ((l, f"فقط در {base}", new, base), (r, f"فقط در {ref} (در {base} برگزار نشده)", gone, ref)):
                with col:
                    st.markdown(f"**{title}**")
                    out = pd.DataFrame({"نام دوره": frame[("", "نام دوره")], "نفرساعت حضور": frame[(year, "نفرساعت حضور")]})
                    out = out.sort_values("نفرساعت حضور", ascending=False).head(50)
                    out.index.name = "کد دوره"
                    st.dataframe(out.reset_index(), hide_index=True)


def _quality_tab(pdta, base, ref, others):
    q = pdta.quality_table()
    if q.empty:
        st.caption("داده‌ای برای نمایش نیست.")
        return
    shown = pd.DataFrame({str(y): [fmt_val(l, q.loc[l, y]) for l in q.index] for y in q.columns}, index=q.index)
    for y in others:
        shown[f"تغییر {base} نسبت به {y}"] = [cc.change_text(q.loc[l, base], q.loc[l, y], cc.pct_kind(l)) for l in q.index]
    shown.index.name = "شاخص"
    with st.container(border=True):
        card_title("کیفیت اجرا و ارزیابی", "کلاس‌هایی که تاریخ شروعشان در بازه است؛ ارزیابی و نمره فقط برای کلاس‌های برگزارشده (اختتام/پایان‌یافته)")
        st.dataframe(shown.reset_index(), hide_index=True)
        st.caption("کلاس‌های «در حال اجرا» هنوز ارزیابی کامل ندارند و در درصدهای ارزیابی حساب نمی‌شوند؛ درصد لغو بر پایهٔ همهٔ کلاس‌های شروع‌شده است.")


def _export_tab(pdta, years, base, personnel, others):
    with st.container(border=True):
        card_title("خروجی اکسل مقایسه", "جدول‌های این تب در یک فایل چندشیتی")
        dims = [d for d in cc.DIMENSIONS if any(d in pdta.held[y].columns for y in years)]
        chosen = st.multiselect("تفکیک‌های داخل گزارش", dims, default=[d for d in ("گروه آموزشی", "معاونت", "روش آموزش", "دوره ویژه") if d in dims],
                                key="cmp_x_dims")
        signature = hashlib.sha256(repr((
            tuple(pdta.years), pdta.start_md, pdta.end_md, tuple(sorted(pdta.rows_in_filter.items())),
            pdta.max_months, base, tuple(sorted((personnel or {}).items())), tuple(chosen),
        )).encode("utf-8")).hexdigest()
        if st.button("ساخت فایل اکسل مقایسه", key="cmp_x_build", type="primary"):
            sheets = {}
            kpi = pdta.kpi_table(personnel)
            k = kpi.copy()
            k.columns = [str(c) for c in k.columns]
            for y in others:
                k[f"تغییر {base} نسبت به {y} (٪ یا واحد)"] = [
                    (kpi.loc[l, base] - kpi.loc[l, y]) if cc.pct_kind(l) else ((kpi.loc[l, base] - kpi.loc[l, y]) / abs(kpi.loc[l, y]) * 100 if kpi.loc[l, y] else np.nan)
                    for l in kpi.index]
            k.index.name = "شاخص"
            sheets["شاخص‌ها"] = k.reset_index()
            sheets["ماه‌به‌ماه"] = pdta.monthly().drop(columns=["ماه (عدد)"]).rename(columns={"ناقص": "ماه ناقص"})
            cum = pdta.cumulative()
            if not cum.empty:
                sheets["تجمعی روزانه"] = cum.rename(columns={"pres": "حضور تجمعی", "abs": "غیبت تجمعی", "classes": "کلاس تجمعی",
                                                            "sessions": "جلسه تجمعی", "learners": "فراگیر تجمعی"})
            for d in chosen:
                long = pdta.dimension_long(d)
                if not long.empty:
                    sheets[f"تفکیک {d}"[:31]] = long
                dm = pdta.dimension_month_long(d)
                if not dm.empty:
                    sheets[f"{d} در ماه"[:31]] = dm.sort_values(["دسته", "سال", "ماه (عدد)"], ascending=[True, False, True]).drop(
                        columns=["ماه (عدد)"]).rename(columns={"ناقص": "ماه ناقص"})
            course = pdta.course_wide(base)
            if not course.empty:
                sheets["دوره‌ها"] = _flat(course)
            qual = pdta.quality_table()
            if not qual.empty:
                qq = qual.copy()
                qq.columns = [str(c) for c in qq.columns]
                qq.index.name = "شاخص"
                sheets["کیفیت و ارزیابی"] = qq.reset_index()
            buffer = io.BytesIO()
            rc.write_report_excel(buffer, sheets)
            st.session_state["cmp_xlsx"] = (signature, buffer.getvalue(), list(sheets))
        saved = st.session_state.get("cmp_xlsx")
        if isinstance(saved, tuple) and saved[0] == signature:
            st.caption("شیت‌ها: " + " ، ".join(saved[2]))
            st.download_button("دانلود گزارش مقایسه", data=saved[1], file_name="مقایسه_سال‌ها.xlsx",
                               key="cmp_x_dl", type="primary", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
        elif saved:
            st.info("بازه، فیلترها یا تنظیمات مقایسه تغییر کرده است؛ دوباره «ساخت فایل اکسل مقایسه» را بزنید.")


# ----------------------------------------------------------------------------
# نقطهٔ ورود
# ----------------------------------------------------------------------------
def render(df_cur, cur_key, spec, group_mapping, max_months, total_personnel, active_filters,
           start_date=None, end_date=None):
    base = cc.detect_year(df_cur)
    if base is None:
        st.error("سال فایل جاری از ستون «تاریخ شروع» تشخیص داده نشد.")
        return
    uploaded_raw, sha_pairs = _files_section(base)
    if not uploaded_raw:
        return

    code_map = cc.load_code_map()
    map_json = json.dumps(code_map, sort_keys=True, ensure_ascii=False)
    group_json = json.dumps(group_mapping, sort_keys=True, ensure_ascii=False)
    shas_key = json.dumps(sha_pairs)
    frames = get_frames(shas_key, cur_key, map_json, group_json, uploaded_raw, df_cur)
    years = sorted(frames)
    others = sorted([y for y in years if y != base], reverse=True)

    start_md, end_md, trimmed = _sidebar_md_range(frames[base], start_date, end_date)
    personnel = {base: float(total_personnel)} if total_personnel and total_personnel > 0 else {}
    spec_json = json.dumps(spec or {"creators": None, "scope": None, "values": {}}, sort_keys=True, ensure_ascii=False)
    frames_key = f"{shas_key}|{cur_key}|{map_json}|{group_json}"
    pdta = get_period(frames_key, start_md, end_md, spec_json, int(max_months), frames)

    empty = [y for y in years if pdta.held[y].empty]
    if base in empty:
        st.warning(f"در سال {base} با این بازه و فیلترها هیچ جلسهٔ دارای حضور/غیبت پیدا نشد.")
        return
    if empty:
        st.warning("برای سال(های) " + "، ".join(map(str, empty)) + " با این بازه و فیلترها داده‌ای نیست (ممکن است مقدار فیلتر در آن سال وجود نداشته باشد).")

    ref = others[0] if others else None
    _kpi_cards(pdta, base, ref, personnel)
    note_parts = [f"بازه: {cc.period_description(start_md, end_md)}" + (" (تا آخرین جلسهٔ ثبت‌شده)" if trimmed else ""),
                  "سال‌ها: " + "، ".join(map(str, sorted(years, reverse=True)))]
    if active_filters:
        note_parts.append("فیلترها: " + "، ".join(active_filters))
    st.caption(" · ".join(note_parts))

    t_kpi, t_cum, t_mon, t_dim, t_dm, t_course, t_q, t_x = st.tabs(
        ["شاخص‌ها", "روند تجمعی تا امروز", "ماه‌به‌ماه", "به تفکیک", "تفکیک در هر ماه", "دوره‌ها", "کیفیت و ارزیابی", "خروجی"])
    with t_kpi:
        _kpi_tab(pdta, base, ref, personnel, others)
    with t_cum:
        _cumulative_tab(pdta, years, base, start_md, end_md)
    with t_mon:
        _monthly_tab(pdta, years, base, others)
    with t_dim:
        _dimension_tab(pdta, years, base, others)
    with t_dm:
        _dim_month_tab(pdta, years, base, others)
    with t_course:
        _course_tab(pdta, years, base, ref)
    with t_q:
        _quality_tab(pdta, base, ref, others)
    with t_x:
        _export_tab(pdta, years, base, personnel, others)

