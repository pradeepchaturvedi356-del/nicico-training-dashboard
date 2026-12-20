# -*- coding: utf-8 -*-
"""
class_view.py - داشبورد «گزارش کلی کلاس‌ها»

برای فایل‌های سیستم آموزش که به‌ازای هر کلاس یک ردیف دارند (ستون‌هایی مثل کد کلاس، تعداد فراگیران،
جمع نفر ساعت حضور). dashboard.py نوع فایل را تشخیص می‌دهد و render() را صدا می‌زند.
"""
import hashlib
import io
import re

import pandas as pd
import streamlit as st

import calendar_view as cv
import report_core as rc
from ui import bar, card_title, fmt_int, hero, kpi_row, side_title, table

ORG_FILTERS = [rc.C_DOMAIN, rc.C_HOST]
STAFF_FILTERS = [rc.C_RESP, rc.C_PLANNER, rc.C_TEACHER]
PROP_FILTERS = ["گروه آموزشی", "روش آموزش", "نوع تخصصی دوره", "سطح دوره", "نوع اجرا", "نوع اجرای دوره",
                "نوع دوره", rc.C_REQUEST, "سطح ارزیابی"]
SHARE_COLS = {"کلاس": "سهم کلاس (٪)", "نفرساعت حضور": "سهم نفرساعت (٪)", "فراگیران (ثبت‌نام)": "سهم فراگیران (٪)"}
COMPOSITION_SHEETS = {
    "روش آموزش": "ترکیب روش آموزش", "نوع تخصصی دوره": "ترکیب نوع تخصصی", "سطح دوره": "ترکیب سطح دوره",
    "نوع اجرا": "ترکیب نوع اجرا", "نوع اجرای دوره": "ترکیب نوع اجرای دوره", "نوع دوره": "ترکیب نوع دوره",
    rc.C_REQUEST: "ترکیب درخواست آموزشی", "سطح ارزیابی": "ترکیب سطح ارزیابی", "گروه آموزشی": "گروه آموزشی",
}


def _valid_date(text):
    return re.fullmatch(r"\d{4}/\d{2}/\d{2}", text) is not None


def render(df, filename, sheet_name, mapping):
    c = rc.prepare_classes(df, mapping)

    # ------------------------------------------------------------------ نوار کناری
    with st.sidebar:
        side_title("بازه زمانی (تاریخ شروع کلاس)")
        dates = c[rc.C_START].dropna().astype(str)
        d_min = dates.min() if len(dates) else "1405/01/01"
        d_max = dates.max() if len(dates) else "1405/12/29"
        d1, d2 = st.columns(2)
        start_raw = d1.text_input("از تاریخ", value=d_min, key="cls_start", help="مثال: 1405/01/01")
        end_raw = d2.text_input("تا تاریخ", value=d_max, key="cls_end")

        side_title("وضعیت کلاس")
        statuses_all = sorted(c[rc.C_STATUS].unique().tolist())
        statuses = st.multiselect("وضعیت کلاس", statuses_all, default=statuses_all, label_visibility="collapsed")

    start_date = start_raw.strip().translate(rc._DIGIT_FIX)
    end_date = end_raw.strip().translate(rc._DIGIT_FIX)
    for label, value in (("از تاریخ", start_date), ("تا تاریخ", end_date)):
        if not _valid_date(value):
            st.sidebar.error(f"«{label}» باید به شکل 1405/01/01 باشد.")
            st.stop()
    if start_date > end_date:
        st.sidebar.error("تاریخ شروع بازه بعد از تاریخ پایان است.")
        st.stop()
    if not statuses:
        st.warning("حداقل یک وضعیت کلاس را انتخاب کنید.")
        st.stop()

    starts = c[rc.C_START].astype(str)
    c = c[(starts >= start_date) & (starts <= end_date) & c[rc.C_STATUS].isin(statuses)]

    active_filters = []
    with st.sidebar:
        side_title("فیلتر برگزارکننده")
        with st.expander("برگزارکننده و حوزه"):
            for col in ORG_FILTERS:
                if col in c.columns:
                    chosen = st.multiselect(col, sorted(c[col].dropna().unique().tolist()), key=f"cls_f_{col}")
                    if chosen:
                        c = c[c[col].isin(chosen)]
                        active_filters.append(f"{col}: {len(chosen)} مورد")
        if any(col in c.columns for col in STAFF_FILTERS):
            with st.expander("مسئول اجرا، برنامه‌ریز و استاد"):
                for col in STAFF_FILTERS:
                    if col in c.columns:
                        chosen = st.multiselect(col, sorted(c[col].dropna().unique().tolist()), key=f"cls_f_{col}")
                        if chosen:
                            c = c[c[col].isin(chosen)]
                            active_filters.append(f"{col}: {len(chosen)} مورد")
        side_title("فیلتر ویژگی دوره")
        with st.expander("ویژگی‌های دوره"):
            for col in PROP_FILTERS:
                if col in c.columns:
                    chosen = st.multiselect(col, sorted(c[col].dropna().unique().tolist()), key=f"cls_f_{col}")
                    if chosen:
                        c = c[c[col].isin(chosen)]
                        active_filters.append(f"{col}: {len(chosen)} مورد")
        side_title("پرسنل و سرانه")
        with st.expander("تعداد پرسنل"):
            personnel = st.number_input("تعداد کل پرسنل", min_value=0, value=0, step=1, key="cls_personnel",
                                        help="برای محاسبه سرانه کل؛ ۰ یعنی نامشخص")

    chips = [(f"{start_date} تا {end_date}", ""), (f"{len(c):,} کلاس", "muted")]
    if len(statuses) < len(statuses_all):
        chips.append((f"{len(statuses)} از {len(statuses_all)} وضعیت", "muted"))
    chips += [(f, "") for f in active_filters]
    hero("", chips, filename=filename, sheet=sheet_name)
    if c.empty:
        st.warning("با فیلترهای فعلی هیچ کلاسی پیدا نشد. فیلترها یا بازه تاریخ را تغییر دهید.")
        st.stop()

    # ------------------------------------------------------------------ محاسبات مشترک
    act = rc.active_classes(c)                      # برگزارشده یا در حال اجرا
    kp = rc.class_kpis(c, personnel)
    monthly = rc.class_monthly(c)
    groups = rc.composition(act, "گروه آموزشی")
    courses = rc.class_course_table(act)
    quality = rc.class_quality(c)

    tab_sum, tab_comp, tab_org, tab_staff, tab_cal, tab_quality, tab_xlsx = st.tabs(
        ["خلاصه", "ترکیب آموزش‌ها", "برگزارکنندگان و لغو", "دوره‌ها و اساتید", "تقویم آموزشی", "کیفیت داده", "خروجی اکسل"])

    # ------------------------------------------------------------------ خلاصه
    with tab_sum:
        kpi_row([
            ("کلاس", fmt_int(kp["classes"]), f"{fmt_int(kp['held'])} برگزارشده · {fmt_int(kp['running'])} در حال اجرا", "accent"),
            ("مجموع نفرساعت حضور", fmt_int(kp["presence"]), "", "accent"),
            ("مجموع نفرساعت غیبت", fmt_int(kp["absence"]), "", "bad"),
            ("درصد حضور", f"{kp['attendance_pct']:.1f}٪", "", "good"),
            ("ثبت‌نام (غیریکتا)", fmt_int(kp["enrolled"]), f"میانگین {kp['avg_learners']:.1f} نفر در کلاس", ""),
            ("سرانه حضور", f"{kp['per_capita']:.2f}" if kp["per_capita"] is not None else "—",
             "ساعت بر نفر" if kp["per_capita"] is not None else "تعداد پرسنل را وارد کنید", ""),
        ])
        kpi_row([
            ("دوره (یکتا)", fmt_int(kp["courses"]), "", ""),
            ("ساعت کلاس‌های برگزارشده", fmt_int(kp["class_hours"]), "مجموع «مدت کلاس»", ""),
            ("لغوشده", fmt_int(kp["cancelled"]), f"{kp['cancel_pct']:.1f}٪ از کلاس‌ها", "bad"),
            ("برنامه‌ریزی‌شده", fmt_int(kp["planned"]), "هنوز آغاز نشده", ""),
        ])
        left, right = st.columns(2)
        with left:
            with st.container(border=True):
                card_title("روند ماهانه", "نفرساعت حضور بر اساس ماه شروع کلاس")
                bar(monthly, "ماه", "نفرساعت حضور", "نفرساعت حضور", horizontal=False, sort_by_value=False)
        with right:
            with st.container(border=True):
                card_title("تعداد کلاس در ماه", "همه وضعیت‌ها، به‌همراه لغوشده‌ها")
                bar(monthly, "ماه", "کلاس", "تعداد کلاس", horizontal=False, sort_by_value=False)
        with st.container(border=True):
            card_title("گروه‌های آموزشی", "سهم هر گروه از نفرساعت حضور")
            bar(groups, "گروه آموزشی", "نفرساعت حضور", "نفرساعت حضور")
            if not groups.empty and (groups["گروه آموزشی"] == rc.UNKNOWN_GROUP).any():
                st.warning("بخشی از دوره‌ها در گروه «سایر / نامشخص» است؛ پیشوند آن‌ها را در group_mapping.json اضافه کنید.")
        with st.expander("جزئیات: جدول روند ماهانه"):
            table(monthly, pct_cols=["درصد حضور"])

    # ------------------------------------------------------------------ ترکیب آموزش‌ها
    with tab_comp:
        with st.container(border=True):
            card_title("ترکیب آموزش‌ها", "سهم هر دسته از کلاس‌های برگزارشده و در حال اجرا")
            dims = [d for d in rc.CLASS_COMPOSITION_DIMS if d in act.columns]
            cc = st.columns(2)
            dim = cc[0].selectbox("ترکیب بر اساس", dims)
            basis = cc[1].radio("مبنای سهم", list(SHARE_COLS), horizontal=True)
        comp = rc.composition(act, dim)
        with st.container(border=True):
            card_title(f"سهم هر دسته از «{dim}»", f"بر مبنای {basis}")
            bar(comp, dim, SHARE_COLS[basis], SHARE_COLS[basis], fmt=",.1f")
        with st.container(border=True):
            card_title("جدول کامل", "تعداد و سهم هر دسته بر سه مبنا")
            table(comp, pct_cols=list(SHARE_COLS.values()))

    # ------------------------------------------------------------------ برگزارکنندگان و لغو
    with tab_org:
        host_cols = [x for x in ORG_FILTERS if x in c.columns]
        with st.container(border=True):
            card_title("برگزارکنندگان", "کلاس، نرخ لغو و درصد حضور هر برگزارکننده")
            host_col = st.selectbox("تفکیک بر اساس", host_cols, label_visibility="collapsed")
            org = rc.organizer_summary(c, host_col)
            bar(org, host_col, "کلاس", "تعداد کلاس")
            table(org, pct_cols=["درصد لغو", "درصد حضور"])
        with st.container(border=True):
            card_title("علل لغو کلاس", f"{kp['cancelled']:,} کلاس لغوشده")
            reasons = rc.cancel_reasons(c)
            if reasons.empty:
                st.caption("کلاس لغوشده‌ای در این بازه نیست.")
            else:
                bar(reasons, "علت لغو", "تعداد", "تعداد")
                table(reasons, pct_cols=["درصد"])

    # ------------------------------------------------------------------ دوره‌ها و اساتید
    with tab_staff:
        with st.container(border=True):
            card_title("دوره‌ها", "نام یا کد دوره را جستجو کنید")
            query = st.text_input("جستجوی دوره", label_visibility="collapsed", placeholder="جستجوی نام یا کد دوره ...", key="cls_q")
            shown = courses
            if query.strip():
                q = rc.normalize_text(query)
                mask = shown[rc.C_COURSE].astype(str).str.contains(q, case=False, regex=False, na=False)
                if "نام دوره" in shown.columns:
                    mask |= shown["نام دوره"].astype(str).str.contains(q, regex=False, na=False)
                shown = shown[mask]
            table(shown, pct_cols=["درصد حضور"])
        staff_cols = [x for x in (rc.C_TEACHER, rc.C_RESP, rc.C_PLANNER) if x in act.columns]
        if staff_cols:
            with st.container(border=True):
                card_title("بار کاری", "اساتید، مسئولان اجرا و برنامه‌ریزان")
                sc = st.columns(3)
                role = sc[0].selectbox("نقش", staff_cols)
                metric = sc[1].selectbox("معیار نمودار", ["کلاس", "ساعت کلاس", "نفرساعت حضور", "فراگیران (ثبت‌نام)"])
                top_n = sc[2].slider("تعداد در نمودار", 5, 50, 15)
                staff = rc.staff_summary(act, role)
                if staff.empty:
                    st.caption("داده‌ای برای نمایش نیست.")
                else:
                    bar(staff.sort_values(metric, ascending=False).head(top_n), role, metric, metric)
                    if role == rc.C_TEACHER:
                        hidden = int((act[rc.C_TEACHER] == rc.TEACHER_PLACEHOLDER).sum())
                        if hidden:
                            st.caption(f"{hidden:,} کلاس با عبارت «{rc.TEACHER_PLACEHOLDER}» (دوره‌های اعزام/جعبه ابزار) در این فهرست نیامده است.")
                    table(staff)

    # ------------------------------------------------------------------ تقویم آموزشی
    with tab_cal:
        _cal_filters = " · ".join([f"{start_date} تا {end_date}"]
                                  + ([f"{len(statuses)} از {len(statuses_all)} وضعیت"] if len(statuses) < len(statuses_all) else [])
                                  + active_filters)
        cal_sheets = cv.render_semesters(c, rc.KIND_CLASSES, filename, "c", int(start_date[:4]), mapping, filters_text=_cal_filters)

    # ------------------------------------------------------------------ کیفیت داده
    with tab_quality:
        with st.container(border=True):
            card_title("کیفیت داده", "مواردی که بهتر است بررسی شوند")
            table(quality)

    # ------------------------------------------------------------------ خروجی اکسل
    with tab_xlsx:
        with st.container(border=True):
            card_title("گزارش اکسل چندشیتی", "خلاصه، روند ماهانه، ترکیب‌ها، برگزارکنندگان، دوره‌ها، اساتید، کیفیت داده و (در صورت بارگذاری) تقویم")
            summary = pd.DataFrame([
                ("بازه تاریخ شروع", f"{start_date}  تا  {end_date}"),
                ("وضعیت‌های انتخاب‌شده", "، ".join(statuses)),
                ("فیلترهای اضافی", "؛ ".join(active_filters) if active_filters else "ندارد"),
                ("تعداد کلاس", kp["classes"]), ("برگزارشده", kp["held"]), ("در حال اجرا", kp["running"]),
                ("برنامه‌ریزی‌شده", kp["planned"]), ("لغوشده", kp["cancelled"]), ("درصد لغو", round(kp["cancel_pct"], 1)),
                ("مجموع نفرساعت حضور", kp["presence"]), ("مجموع نفرساعت غیبت", kp["absence"]),
                ("درصد حضور", round(kp["attendance_pct"], 1)), ("ثبت‌نام (غیریکتا)", kp["enrolled"]),
                ("دوره (یکتا)", kp["courses"]), ("ساعت کلاس‌های برگزارشده", kp["class_hours"]),
                ("تعداد کل پرسنل", int(personnel) if personnel else "نامشخص"),
                ("سرانه حضور (ساعت بر نفر)", round(kp["per_capita"], 3) if kp["per_capita"] is not None else "نامشخص"),
            ], columns=["شاخص", "مقدار"])
            signature = hashlib.sha256(repr((start_date, end_date, tuple(statuses), tuple(active_filters), len(c), int(personnel), tuple((k_, len(v_)) for k_, v_ in cal_sheets.items()))).encode("utf-8")).hexdigest()

            if st.button("ساخت گزارش اکسل", type="primary", key="cls_build"):
                sheets = {"خلاصه": summary, "ماهانه": monthly}
                for dim_name, sheet in COMPOSITION_SHEETS.items():
                    frame = rc.composition(act, dim_name)
                    if not frame.empty:
                        sheets[sheet] = frame
                for col in host_cols:
                    sheets["برگزارکنندگان" if col == rc.C_HOST else "حوزه برگزارکننده"] = rc.organizer_summary(c, col)
                reasons_frame = rc.cancel_reasons(c)
                if not reasons_frame.empty:
                    sheets["علل لغو"] = reasons_frame
                sheets["دوره‌ها"] = courses
                if rc.C_TEACHER in act.columns:
                    sheets["اساتید"] = rc.staff_summary(act, rc.C_TEACHER)
                sheets["کیفیت داده"] = quality
                sheets.update(cal_sheets)          # شیت‌های تقویم (در صورت بارگذاری فایل تقویم)
                buffer = io.BytesIO()
                rc.write_report_excel(buffer, sheets)
                st.session_state["xlsx_cls"] = (signature, buffer.getvalue(), list(sheets))

            saved = st.session_state.get("xlsx_cls")
            if saved and saved[0] == signature:
                st.success(f"گزارش آماده است: {kp['classes']:,} کلاس · {kp['presence']:,} نفرساعت حضور")
                st.caption("شیت‌ها: " + " ، ".join(saved[2]))
                st.download_button("دانلود گزارش اکسل", data=saved[1], file_name="گزارش_کلاس‌ها.xlsx", type="primary",
                                   mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
            elif saved:
                st.info("فیلترها تغییر کرده است؛ دوباره «ساخت گزارش اکسل» را بزنید.")
        st.caption("هر جدول داخل داشبورد هم با نگه داشتن ماوس روی آن، دکمه دانلود CSV دارد.")
