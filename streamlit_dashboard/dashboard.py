# -*- coding: utf-8 -*-
"""
داشبورد تحلیل آموزش (Streamlit) - نسخه ۲

اجرا:
    pip install -r requirements.txt
    streamlit run dashboard.py          (یا دوبار کلیک روی run_dashboard.bat)

فایل‌های لازم در یک پوشه:  dashboard.py ، class_view.py ، calendar_view.py ، ui.py ، report_core.py

دو نوع فایل اکسل پشتیبانی می‌شود (نوع به‌صورت خودکار تشخیص داده می‌شود):
  ۱) ریز حضور فراگیران (هر ردیف = یک فرد در یک جلسه)
  ۲) گزارش کلی کلاس‌ها / «فرم گزارش کلاس‌های آموزشی» (هر ردیف = یک کلاس)
"""
import hashlib
import io
import os
import re
import tempfile

import pandas as pd
import streamlit as st

import report_core as rc
import calendar_view as cv
from ui import (ACCENT, BASE_CSS, INK, PALETTE, RTL_CSS, SIDEBAR_MINI_CSS, area_curve, bar,
                card_title, cohort_stacked_bar, donut_chart, esc, fmt_int, heatmap_matrix, hero,
                kpi_row, lollipop_chart, mini_strip, podium_row, ring_card_row, show_chart,
                stacked_compare_bar, table, table_select)

st.set_page_config(page_title="داشبورد تحلیل آموزش", page_icon="⬡", layout="wide", initial_sidebar_state="expanded")

ADV_FILTERS = ["گروه آموزشی", "روش آموزش", "نوع دوره", "نوع تخصصی", "نوع استاد", "نوع اجرا",
               "دوره ویژه", "وضعیت کلاس", rc.C_ORGANIZER, "نحوه ورود افراد به کلاس", "درخواست آموزشی", "شرکت اعلام کننده",
               "محل جغرافیایی خدمت", "رده پستی", "شغل", "مجتمع برنامه‌ریز", "مجتمع کاربر ایجاد کننده کلاس",
               "امور کاربر ایجاد کننده کلاس", rc.C_RESP, rc.C_PLANNER, rc.C_TEACHER]
ORG_ALL = rc.ORG_COLUMNS + rc.ORG_DETAIL_COLUMNS          # مجتمع ← معاونت ← امور ← قسمت ← واحد

SARCHESHMEH_CREATORS = {
    "abasi_sah", "abasinasab", "anari_e", "bagherpur_meysam", "esmaeili_mar",
    "ghalandari_l", "ghanatalnoji_s", "hajhasani_mo", "hasankhani_m", "kazeminejad",
    "khademi_r", "lotfi", "mahmoudy_a", "masoumi_mo", "mehravar_s", "mirzaee_me",
    "mohamadi_mostafa", "mohamadizadeh", "poormohamadali_alire", "pouladvand_m",
    "pouraminaie_ab", "pourbagheri_ha", "pouryousof", "raeisi_mey", "salaki_zohreh",
    "shahzadpoor", "shaikhakbari", "toraniyan_m", "zeynadini_reza",
}


# ----------------------------------------------------------------------------
# بارگذاری (با کش)
# ----------------------------------------------------------------------------
def _write_temp(data, name):
    suffix = os.path.splitext(name)[1] or ".xlsx"
    fd, path = tempfile.mkstemp(suffix=suffix)
    os.close(fd)
    with open(path, "wb") as f:
        f.write(data)
    return path


def _remove(path):
    try:
        os.remove(path)
    except OSError:
        pass


@st.cache_resource(show_spinner="در حال خواندن فایل اکسل (چند ثانیه)...", max_entries=2)
def load_cached(file_key, _data, name):
    path = _write_temp(_data, name)
    try:
        raw_df, sheet_name, kind = rc.load_any(path)
    finally:
        _remove(path)
    mapping = rc.load_group_mapping()
    if kind != rc.KIND_PARTICIPANTS:
        return {"df": raw_df, "sheet_name": sheet_name, "kind": kind, "mapping": mapping}
    df_g = rc.add_groups(raw_df, mapping)
    subset = [c for c in df_g.columns if c != rc.C_ROW]
    before = len(df_g)
    df_g = df_g.drop_duplicates(subset=subset)
    removed_dups = before - len(df_g)
    sizes = rc.class_sizes(df_g)
    creators_all = sorted(df_g[rc.C_CREATOR].dropna().unique().tolist())
    date_bounds = {}
    for col in (rc.C_SESSION, rc.C_START):
        if col in df_g.columns:
            s = df_g[col].dropna().astype(str)
            date_bounds[col] = (s.min() if len(s) else "1405/01/01", s.max() if len(s) else "1405/12/29")
    return {
        "df": df_g, "sheet_name": sheet_name, "kind": kind, "mapping": mapping,
        "removed_dups": removed_dups, "sizes": sizes, "creators_all": creators_all,
        "date_bounds": date_bounds,
    }


@st.cache_resource(show_spinner=False, max_entries=6)
def _compute_common(cache_key, _d, date_col, total_personnel):
    return (
        rc.kpis(_d, total_personnel),
        rc.trend_by_month(_d, date_col),
        rc.group_summary(_d, total_personnel),
        rc.course_summary(_d),
        rc.class_status_summary(_d),
        rc.teacher_summary(_d),
    )


@st.cache_data(show_spinner=False)
def load_units_cached(data, name):
    path = _write_temp(data, name)
    try:
        return rc.load_personnel_table(path)
    finally:
        _remove(path)


# ----------------------------------------------------------------------------
# نوار کناری (بخش ۱): لوگوی قابل‌کلیک و فایل ورودی
# ----------------------------------------------------------------------------
if "sidebar_mini" not in st.session_state:
    st.session_state["sidebar_mini"] = False

SB_MENUS = [
    ("sb_exp_file", "فایل ورودی", ":material/upload_file:"),
    ("sb_exp_time", "بازه زمانی", ":material/calendar_month:"),
    ("sb_exp_sort", "مرتب سازی", ":material/sort:"),
    ("sb_exp_creators", "ایجاد کنندگان", ":material/manage_accounts:"),
    ("sb_exp_scope", "شرکت کنندگان", ":material/groups:"),
    ("sb_exp_org", "فیلتر های سازمانی", ":material/account_tree:"),
    ("sb_exp_adv", "فیلتر های پیشرفته", ":material/tune:"),
    ("sb_exp_pers", "پرسنل و سرانه", ":material/badge:"),
    ("sb_exp_about", "درباره ما", ":material/info:"),
]


def _render_about_menu():
    with st.container(key="sb_full_about", gap=None):
        with st.expander("درباره ما", expanded=False, key="sb_exp_about"):
            st.markdown(
                '<div class="about-box">'
                'ساخته شده توسط علیرضا حسن زاده در واحد پایش و مطالعات امورآموزش و توسعه شایستگی مجتمع مس رفسنجان (پاییز 1405)'
                '</div>',
                unsafe_allow_html=True,
            )


def _toggle_sidebar_mini():
    st.session_state["sidebar_mini"] = not st.session_state.get("sidebar_mini", False)


def _open_from_rail(exp_key):
    st.session_state["sidebar_mini"] = False
    for k, _, _ in SB_MENUS:
        st.session_state[k] = (k == exp_key)


st.markdown(BASE_CSS, unsafe_allow_html=True)
st.markdown(RTL_CSS, unsafe_allow_html=True)
if st.session_state["sidebar_mini"]:
    st.markdown(SIDEBAR_MINI_CSS, unsafe_allow_html=True)

with st.sidebar:
    st.button(
        "مجتمع مس سرچشمه رفسنجان",
        key="brand_toggle_btn",
        help="برای جمع‌کردن یا بازکردن نوار کناری کلیک کنید",
        on_click=_toggle_sidebar_mini,
        width="stretch",
    )
    rail_slot = st.container()
    menus_shell = st.container(key="sb_menus_shell", gap=None)
    with menus_shell:
        with st.container(key="sb_full_top", gap=None):
            with st.expander("فایل ورودی", expanded=True, key="sb_exp_file"):
                uploaded = st.file_uploader("فایل اکسل سیستم آموزش", type=["xlsx", "xlsm", "xls"],
                                            key="main_file_upload", label_visibility="collapsed")

if uploaded is None:
    with menus_shell:
        _render_about_menu()
    if st.session_state["sidebar_mini"]:
        with rail_slot:
            st.button("", icon=":material/upload_file:", key="rail_btn_file", help="فایل ورودی",
                      on_click=_open_from_rail, args=("sb_exp_file",))
            st.button("", icon=":material/info:", key="rail_btn_about", help="درباره ما",
                      on_click=_open_from_rail, args=("sb_exp_about",))
    hero("گزارش‌های آموزشی را در چند ثانیه تحلیل کنید.")
    st.markdown("""
<div class="empty"><h3>شروع کنید</h3><ol>
<li>فایل اکسل خروجی سیستم آموزش (ریز حضور فراگیران یا گزارش کلی کلاس‌ها) را از نوار کناری بارگذاری کنید؛ نوع فایل خودکار تشخیص داده می‌شود.</li>
<li>بازه زمانی، ایجادکنندگان و بخش سازمانی را انتخاب کنید.</li>
<li>تحلیل‌ها را در تب‌ها ببینید و گزارش اکسل چندشیتی بگیرید.</li>
</ol></div>""", unsafe_allow_html=True)
    st.stop()

file_key = f"{getattr(uploaded, 'file_id', '')}|{uploaded.name}|{uploaded.size}"
try:
    loaded = load_cached(file_key, uploaded.getvalue(), uploaded.name)
except Exception as e:  # noqa: BLE001
    st.error(f"امکان خواندن فایل وجود ندارد:\n\n{e}")
    st.stop()

df, sheet_name, kind, mapping = loaded["df"], loaded["sheet_name"], loaded["kind"], loaded["mapping"]
if kind == rc.KIND_CLASSES:          # «گزارش کلی کلاس‌ها»: هر ردیف یک کلاس
    if st.session_state["sidebar_mini"]:
        with rail_slot:
            st.button("", icon=":material/upload_file:", key="rail_btn_file", help="بازکردن نوار کناری",
                      on_click=_open_from_rail, args=("sb_exp_file",))
    import class_view
    class_view.render(df, uploaded.name, sheet_name, mapping)
    st.stop()

removed_dups = loaded["removed_dups"]
sizes = loaded["sizes"]
creators_all = loaded["creators_all"]
date_bounds = loaded["date_bounds"]

# در حالت جمع‌شده (مینی‌ریل) فقط آیکون‌های منوها زیر لوگو نمایش داده شوند
if st.session_state["sidebar_mini"]:
    with rail_slot:
        for exp_key, label_m, icon_m in SB_MENUS:
            st.button("", icon=icon_m, key=f"rail_btn_{exp_key}", help=label_m,
                      on_click=_open_from_rail, args=(exp_key,))

# ----------------------------------------------------------------------------
# نوار کناری (بخش ۲): منوهای آبشاری فیلترها (کادر خط‌چین یکدست)
# ----------------------------------------------------------------------------
has_session = rc.C_SESSION in df.columns
if "date_basis" not in st.session_state or (not has_session and st.session_state["date_basis"] == rc.BASIS_SESSION):
    st.session_state["date_basis"] = rc.BASIS_SESSION if has_session else rc.BASIS_START
if "participant_scope" not in st.session_state:
    st.session_state["participant_scope"] = rc.SCOPE_EMP


def _set_basis(val):
    st.session_state["date_basis"] = val


def _set_scope(val):
    st.session_state["participant_scope"] = val


SCOPE_OPTIONS = [
    ("emp", "فقط کارکنان", ":material/badge:", rc.SCOPE_EMP),
    ("all", "همه شرکت‌کنندگان", ":material/groups:", rc.SCOPE_ALL),
    ("non", "فقط غیرکارکنان", ":material/person_outline:", rc.SCOPE_NON),
]

basis = st.session_state["date_basis"]
date_col = rc.C_SESSION if basis == rc.BASIS_SESSION else rc.C_START
d_min, d_max = date_bounds.get(date_col, ("1405/01/01", "1405/12/29"))

with menus_shell:
    filters_box = st.container(key="sb_full_filters", gap=None)

with filters_box:
    with st.expander("بازه زمانی", expanded=False, key="sb_exp_time"):
        c1, c2 = st.columns(2)
        start_raw = c1.text_input("از تاریخ", value=d_min, key=f"start_{date_col}", help="مثال: 1405/04/01")
        end_raw = c2.text_input("تا تاریخ", value=d_max, key=f"end_{date_col}")

    with st.expander("مرتب سازی", expanded=False, key="sb_exp_sort"):
        with st.container(key="basis_cards_wrap", gap="small"):
            st.button(
                "تاریخ جلسه",
                icon=":material/event_available:",
                key="basis_card_session",
                type="primary" if basis == rc.BASIS_SESSION else "secondary",
                disabled=not has_session,
                help=rc.BASIS_SESSION,
                on_click=_set_basis,
                args=(rc.BASIS_SESSION,),
                width="stretch",
            )
            st.button(
                "تاریخ شروع",
                icon=":material/play_circle:",
                key="basis_card_start",
                type="primary" if basis == rc.BASIS_START else "secondary",
                help=rc.BASIS_START,
                on_click=_set_basis,
                args=(rc.BASIS_START,),
                width="stretch",
            )

    sarcheshmeh_creators = [c for c in creators_all if str(c).strip().lower() in SARCHESHMEH_CREATORS]
    other_creators = [c for c in creators_all if str(c).strip().lower() not in SARCHESHMEH_CREATORS]

    _ctab_file_key = f"creator_tab_init_{file_key}"
    _ms_sar_key = f"creators_ms_sar_{file_key}"
    _ms_oth_key = f"creators_ms_oth_{file_key}"
    if _ctab_file_key not in st.session_state:
        st.session_state[_ctab_file_key] = True
        st.session_state["creator_tab"] = "sarcheshmeh" if sarcheshmeh_creators else "other"
        st.session_state["creator_all_mode"] = False
        st.session_state[_ms_sar_key] = list(sarcheshmeh_creators)
        st.session_state[_ms_oth_key] = list(other_creators)

    def _pick_creator_tab(tab_name):
        st.session_state["creator_tab"] = tab_name
        st.session_state["creator_all_mode"] = False
        if tab_name == "sarcheshmeh":
            st.session_state[_ms_sar_key] = list(sarcheshmeh_creators)
        else:
            st.session_state[_ms_oth_key] = list(other_creators)

    def _pick_all_creators():
        st.session_state["creator_all_mode"] = True

    with st.expander("ایجاد کنندگان", expanded=False, key="sb_exp_creators"):
        cur_ctab = st.session_state.get("creator_tab", "sarcheshmeh")
        all_mode = st.session_state.get("creator_all_mode", False)
        with st.container(key="creator_tabs_wrap", gap=None):
            ct1, ct2 = st.columns(2)
            ct1.button(
                f"حوزه سرچشمه ({len(sarcheshmeh_creators)})",
                key="creator_tab_sarcheshmeh",
                type="primary" if (not all_mode and cur_ctab == "sarcheshmeh") else "secondary",
                disabled=not sarcheshmeh_creators,
                on_click=_pick_creator_tab,
                args=("sarcheshmeh",),
                width="stretch",
            )
            ct2.button(
                f"دیگر حوزه‌ها ({len(other_creators)})",
                key="creator_tab_other",
                type="primary" if (not all_mode and cur_ctab == "other") else "secondary",
                disabled=not other_creators,
                on_click=_pick_creator_tab,
                args=("other",),
                width="stretch",
            )
        if all_mode:
            creators = list(creators_all)
            st.caption(f"همه ایجادکنندگان هر دو حوزه انتخاب شده‌اند ({len(creators)} نفر).")
        elif cur_ctab == "sarcheshmeh":
            creators = st.multiselect(
                "ایجادکنندگان حوزه سرچشمه",
                sarcheshmeh_creators,
                key=_ms_sar_key,
                label_visibility="collapsed",
            )
            st.caption(f"حوزه سرچشمه: {len(creators)} از {len(sarcheshmeh_creators)} ایجادکننده انتخاب شده")
        else:
            creators = st.multiselect(
                "ایجادکنندگان دیگر حوزه‌ها",
                other_creators,
                key=_ms_oth_key,
                label_visibility="collapsed",
            )
            st.caption(f"دیگر حوزه‌ها: {len(creators)} از {len(other_creators)} ایجادکننده انتخاب شده")
        if sarcheshmeh_creators and other_creators and not all_mode:
            st.button(
                f"انتخاب همه حوزه‌ها ({len(creators_all)})",
                key="creator_all_btn",
                on_click=_pick_all_creators,
                width="stretch",
            )

    with st.expander("شرکت کنندگان", expanded=False, key="sb_exp_scope"):
        with st.container(key="scope_cards_wrap", gap="small"):
            cur_scope = st.session_state["participant_scope"]
            for sk, slabel, sicon, sval in SCOPE_OPTIONS:
                st.button(
                    slabel,
                    icon=sicon,
                    key=f"scope_pill_{sk}",
                    type="primary" if cur_scope == sval else "secondary",
                    help=sval,
                    on_click=_set_scope,
                    args=(sval,),
                    width="stretch",
                )
        scope = st.session_state["participant_scope"]

start_date = start_raw.strip().translate(rc._DIGIT_FIX)
end_date = end_raw.strip().translate(rc._DIGIT_FIX)
for label, value in (("از تاریخ", start_date), ("تا تاریخ", end_date)):
    if not re.fullmatch(r"\d{4}/\d{2}/\d{2}", value):
        st.sidebar.error(f"«{label}» باید به شکل 1405/04/01 باشد.")
        st.stop()
if start_date > end_date:
    st.sidebar.error("تاریخ شروع بازه بعد از تاریخ پایان است.")
    st.stop()
if not creators:
    st.warning("حداقل یک ایجادکننده را انتخاب کنید.")
    st.stop()

d = df if len(creators) == len(creators_all) else df[df[rc.C_CREATOR].isin(creators)]
ds = d[date_col].astype(str)
d = d[(ds >= start_date) & (ds <= end_date)]

org_cols = [c for c in rc.ORG_COLUMNS if c in d.columns]
is_employee = d[org_cols].notna().any(axis=1) if org_cols else pd.Series(True, index=d.index)
excluded_hours = None
if scope == rc.SCOPE_EMP:
    excluded_hours = int(round(d.loc[~is_employee, rc.C_PRES].sum()))
    d = d[is_employee]
elif scope == rc.SCOPE_NON:
    d = d[~is_employee]

active_filters = []
filter_values = {}          # ستون ← مقادیر انتخاب‌شده (برای اعمال همان فیلترها روی سال‌های قبل در تب مقایسه)
with filters_box:
    with st.expander("فیلتر های سازمانی", expanded=False, key="sb_exp_org"):
        for col in ORG_ALL:
            if col in d.columns:
                chosen = st.multiselect(col, sorted(d[col].dropna().unique().tolist()))
                if chosen:
                    d = d[d[col].isin(chosen)]
                    active_filters.append(f"{col}: {len(chosen)} مورد")
                    filter_values[col] = chosen
    with st.expander("فیلتر های پیشرفته", expanded=False, key="sb_exp_adv"):
        for col in ADV_FILTERS:
            if col in d.columns:
                chosen = st.multiselect(col, sorted(d[col].dropna().unique().tolist()), key=f"adv_{col}")
                if chosen:
                    d = d[d[col].isin(chosen)]
                    active_filters.append(f"{col}: {len(chosen)} مورد")
                    filter_values[col] = chosen

    with st.expander("پرسنل و سرانه", expanded=False, key="sb_exp_pers"):
        total_personnel = st.number_input("تعداد کل پرسنل", min_value=0, value=0, step=1, help="برای محاسبه سرانه کل؛ ۰ یعنی نامشخص")
        units_file = st.file_uploader("فایل پرسنل هر واحد (اختیاری)", type=["xlsx", "xls", "csv"],
                                      help="ستون اول: نام واحد، ستون دوم: تعداد پرسنل")
        unit_map = None
        if units_file is not None:
            try:
                unit_map = load_units_cached(units_file.getvalue(), units_file.name)
                st.caption(f"{len(unit_map)} واحد خوانده شد.")
            except Exception as e:  # noqa: BLE001
                st.error(f"خواندن فایل پرسنل ناموفق بود: {e}")

with menus_shell:
    _render_about_menu()

cal_start = int(start_date[:4])
cal_created = cal_start - 1
unauth_months = 1

basis_short = basis.split(" (")[0]
if d.empty:
    hero("", [(f"{start_date} تا {end_date}", ""), (basis_short, "muted")], filename=uploaded.name)
    st.warning("با فیلترهای فعلی هیچ رکوردی پیدا نشد. فیلترها یا بازه تاریخ را تغییر دهید.")
    st.stop()

chip_list = [(f"{start_date} تا {end_date}", ""), (basis_short, "muted"), (scope.split(" (")[0], "muted"), (f"{len(d):,} ردیف", "muted")]
if not st.session_state.get("creator_all_mode", False) and len(creators) < len(creators_all):
    _ct_lbl = "حوزه سرچشمه" if st.session_state.get("creator_tab") == "sarcheshmeh" else "دیگر حوزه‌ها"
    chip_list.append((f"{_ct_lbl}: {len(creators)} ایجادکننده", ""))
chip_list += [(f, "") for f in active_filters]
if excluded_hours:
    chip_list.append((f"{excluded_hours:,} نفرساعت غیرکارکنان خارج از محاسبه", "warn"))
hero("", chip_list, filename=uploaded.name, sheet=sheet_name)

# ----------------------------------------------------------------------------
# محاسبات مشترک (کش‌شده بر اساس فیلترهای فعال برای پاسخ فوری در تعامل‌ها)
# ----------------------------------------------------------------------------
common_key = (
    file_key, date_col, start_date, end_date,
    tuple(creators) if len(creators) < len(creators_all) else None,
    scope, tuple((k, tuple(v)) for k, v in sorted(filter_values.items())),
    int(total_personnel),
)
kp, trend, gs, cs, status_tbl, teachers = _compute_common(common_key, d, date_col, total_personnel)


def _pid(value):
    try:
        return str(int(float(value)))
    except (TypeError, ValueError):
        return str(value)


def person_panel(nid):
    """جزئیات یک فرد: دوره‌ها، ساعت هر دوره، حضور و غیبت و نمره."""
    info, det = rc.person_detail(d, nid)
    if det.empty:
        st.caption("جزئیاتی برای این فرد پیدا نشد.")
        return
    sub = " · ".join(x for x in (info.get("unit"), info.get("affair"), info.get("job"),
                                 f"شماره پرسنلی {_pid(info['personnel'])}" if info.get("personnel") else None) if x)
    with st.container(border=True):
        card_title(info["name"] or "فرد انتخاب‌شده", sub)
        kpi_row([("نفرساعت حضور", fmt_int(info["presence"]), "", "accent"), ("نفرساعت غیبت", fmt_int(info["absence"]), "", "bad"),
                 ("نرخ حضور", f"{info['rate']:.1f}٪", "", "good"), ("دوره / کلاس", f"{info['courses']} / {info['classes']}", "", "")])
        table(det, pct_cols=["نرخ حضور (٪)"])
        if "نمره" in det.columns and (det["نمره"] > 20).any():
            st.caption("نمره‌های بالاتر از 20 احتمالاً خطای ثبت‌اند.")


def people_table(top, ids, key):
    """جدول رتبه‌بندی؛ با کلیک روی هر ردیف جزئیات فرد زیر جدول نمایش داده می‌شود."""
    supported, idx = table_select(top, pct_cols=[rc.COL_RP, rc.COL_RA], key=key)
    if supported:
        if idx is None:
            st.caption("برای دیدن جزئیات هر فرد (دوره‌ها، ساعت، حضور و غیبت و نمره) روی ردیف او در جدول کلیک کنید.")
        elif idx < len(ids):
            person_panel(ids[idx])
    else:   # نسخه‌های قدیمی Streamlit: انتخاب از فهرست
        names = [f"{r}. {n}" for r, n in zip(top[rc.COL_RANK], top[rc.COL_NAME])]
        pick = st.selectbox("انتخاب فرد برای دیدن جزئیات", ["—"] + names, key=f"{key}_pick")
        if pick != "—":
            person_panel(ids[names.index(pick)])


tab_sum, tab_cmp, tab_course, tab_unit, tab_teachers, tab_people, tab_eval, tab_cal, tab_time, tab_xlsx = st.tabs(
    ["خلاصه", "مقایسه سال‌ها", "دوره‌ها", "واحدها", "اساتید", "افراد", "ارزیابی", "تقویم", "کیفیت داده", "اکسل"])

# ---------------------------------------------------------------- خلاصه
with tab_sum:
    kpi_row([
        ("مجموع نفرساعت حضور", fmt_int(kp["presence"]), "", "accent", "clock"),
        ("مجموع نفرساعت غیبت", fmt_int(kp["absence"]), "", "bad", "user_x"),
        ("درصد حضور", f"{kp['attendance_pct']:.1f}٪", "", "good", "check_circle"),
        ("سرانه حضور", f"{kp['per_capita']:.2f}" if kp["per_capita"] is not None else "—",
         "ساعت بر نفر" if kp["per_capita"] is not None else "تعداد پرسنل را وارد کنید", "", "trending"),
        ("فراگیر یکتا", fmt_int(kp["learners"]), "بر اساس کد ملی", "", "users"),
        ("کلاس", fmt_int(kp["classes"]), f"{fmt_int(kp['courses'])} دوره", "", "layers"),
    ])
    left, right = st.columns(2)
    with left:
        with st.container(border=True):
            card_title("روند ماهانه", "نفرساعت حضور به تفکیک ماه")
            area_curve(trend, "ماه", "نفرساعت حضور", "نفرساعت حضور", color="#B04E2A", height=310)
    with right:
        with st.container(border=True):
            card_title("گروه‌های آموزشی", "سهم هر گروه از نفرساعت حضور")
            bar(gs, "گروه آموزشی", "نفرساعت حضور", "نفرساعت حضور")
    if not status_tbl.empty:
        with st.container(border=True):
            card_title("وضعیت کلاس‌ها", "کلاس‌های لغوشده و برنامه‌ریزی‌شده هم در شمارش کلی آمده‌اند؛ برای حذف آن‌ها از «وضعیت کلاس» در فیلترهای پیشرفته استفاده کنید")
            sl, sr = st.columns([3, 2])
            with sl:
                table(status_tbl, pct_cols=["درصد حضور"])
            with sr:
                bar(status_tbl, "وضعیت کلاس", "کلاس", "تعداد کلاس")
    with st.expander("جزئیات: جدول روند ماهانه"):
        table(trend, pct_cols=["درصد حضور"])

# ---------------------------------------------------------------- مقایسه سال‌ها
with tab_cmp:
    import compare_view
    compare_spec = {"creators": creators if len(creators) < len(creators_all) else None, "scope": scope, "values": filter_values}
    compare_key = f"{uploaded.name}|{uploaded.size}|{len(df)}"
    chips = list(active_filters) + [scope.split(" (")[0]]
    if len(creators) < len(creators_all):
        chips.append(f"ایجادکنندگان: {len(creators)} از {len(creators_all)}")
    try:
        compare_view.render(df, compare_key, compare_spec, mapping, unauth_months, total_personnel, chips,
                            start_date=start_date, end_date=end_date)
    except Exception as e:  # noqa: BLE001
        st.error(f"خطا در تب مقایسه: {e}")
        rc.log_error("خطا در تب مقایسه")

# ---------------------------------------------------------------- گروه‌ها و دوره‌ها
with tab_course:
    with st.container(border=True):
        card_title("گروه‌های آموزشی", "حضور، غیبت و پوشش هر گروه")
        table(gs, pct_cols=["درصد حضور", "سهم از کل (٪)"])
        if gs["گروه آموزشی"].eq(rc.UNKNOWN_GROUP).any():
            st.warning("بخشی از دوره‌ها در گروه «سایر / نامشخص» است. پیشوند آن‌ها را در فایل group_mapping.json اضافه کنید.")
    with st.container(border=True):
        card_title("دوره‌ها", "برای یافتن دوره، نام یا کد آن را جستجو کنید")
        query = st.text_input("جستجوی دوره", label_visibility="collapsed", placeholder="جستجوی نام یا کد دوره ...")
        shown = cs
        if query.strip():
            q = rc.normalize_text(query)
            mask = shown[rc.C_COURSE].astype(str).str.contains(q, case=False, regex=False, na=False)
            if rc.C_COURSE_TITLE in shown.columns:
                mask |= shown[rc.C_COURSE_TITLE].astype(str).str.contains(q, regex=False, na=False)
            shown = shown[mask]
        table(shown, pct_cols=["درصد حضور"])

# ---------------------------------------------------------------- واحدها
with tab_unit:
    levels = [c for c in rc.ORG_COLUMNS if c in d.columns]
    if not levels:
        st.info("ستون‌های مجتمع/معاونت/امور در فایل نیست.")
    else:
        with st.container(border=True):
            card_title("تنظیم نمودار واحدها", "تفکیک سازمانی (مجتمع، معاونت، امور) و معیار مقایسه را انتخاب کنید")
            c = st.columns(3)
            level = c[0].selectbox("تفکیک بر اساس", levels, index=min(1, len(levels) - 1), key="unit_level")
            us = rc.unit_summary(d, level, unit_map)
            metrics = ["نفرساعت حضور", "نفرساعت غیبت", "سرانه (ساعت بر نفر)", "فراگیر یکتا"]
            metric = c[1].selectbox("معیار", metrics, key="unit_metric")
            top_n_units = c[2].slider("تعداد واحد در نمودار", 5, 30, 12, key="unit_topn")

        valid_us = us.dropna(subset=[metric]).sort_values(metric, ascending=False).reset_index(drop=True)
        plot = valid_us.head(top_n_units)
        is_rate = "سرانه" in metric
        fmt_u = ",.2f" if is_rate else ",.0f"

        if not valid_us.empty:
            top1 = valid_us.iloc[0]
            top1_val = f"{top1[metric]:,.2f}" if is_rate else fmt_int(round(top1[metric]))
            total_m = float(valid_us[metric].sum())
            top3_share = (float(valid_us.head(3)[metric].sum()) / total_m * 100) if (not is_rate and total_m > 0) else None
            avg_m = float(valid_us[metric].mean())
            kpi_row([
                (f"تعداد {level} فعال", fmt_int(len(valid_us)), "دارای رکورد در بازه انتخابی", "accent", "building"),
                (f"رتبه اول ({metric})", top1_val, str(top1[level]), "good", "trophy"),
                (f"میانگین در هر {level}" if is_rate else f"مجموع {metric}",
                 f"{avg_m:,.2f}" if is_rate else fmt_int(round(total_m)),
                 "ساعت بر نفر" if is_rate else f"میانگین: {fmt_int(round(avg_m))}", "", "chart_bar"),
                ("تمرکز ۳ واحد برتر" if top3_share is not None else "میانه سرانه",
                 f"{top3_share:.1f}٪" if top3_share is not None else f"{float(valid_us[metric].median()):,.2f}",
                 "سهم ۳ واحد اول از کل" if top3_share is not None else "ساعت بر نفر", "bad" if metric == "نفرساعت غیبت" else "", "target"),
            ])

        with st.container(border=True):
            sub_desc = f"رتبه‌بندی رنگی بر اساس «{metric}»"
            if is_rate:
                sub_desc += " (بر اساس فایل پرسنل هر واحد)" if unit_map else " (نسبت نفرساعت حضور به فراگیر یکتا — برای سرانه کل پرسنل، فایل پرسنل واحدها را در نوار کناری بارگذاری کنید)"
            card_title(f"نمای رنگی و مقایسه‌ای {level}‌ها", sub_desc)
            lollipop_chart(
                plot, level, metric, metric, multi_color=True, fmt=fmt_u,
                extra_tips=[
                    ("نفرساعت حضور", "نفرساعت حضور", ",.0f"),
                    ("نفرساعت غیبت", "نفرساعت غیبت", ",.0f"),
                    ("فراگیر یکتا", "فراگیر یکتا", ",.0f"),
                    ("سرانه (ساعت بر نفر)", "سرانه", ",.2f"),
                    ("درصد حضور", "درصد حضور (٪)", ".1f"),
                    ("کلاس", "تعداد کلاس", ",.0f"),
                ],
            )
            if unit_map and "تعداد پرسنل" in us.columns:
                missing = int(us["تعداد پرسنل"].isna().sum())
                if missing:
                    st.caption(f"{missing} واحد در فایل پرسنل پیدا نشد (برای آن‌ها سرانه محاسبه نمی‌شود).")

        cl_u, cr_u = st.columns([5, 6])
        with cl_u:
            with st.container(border=True):
                share_col = metric if not is_rate else "نفرساعت حضور"
                card_title(f"سهم {level}‌های برتر", f"توزیع سهم در «{share_col}»")
                top_share = us.sort_values(share_col, ascending=False).copy()
                if len(top_share) > 7:
                    head7 = top_share.head(7)[[level, share_col]]
                    other_v = float(top_share.iloc[7:][share_col].sum())
                    donut_df = pd.concat([head7, pd.DataFrame([{level: "سایر واحدها", share_col: other_v}])], ignore_index=True)
                else:
                    donut_df = top_share[[level, share_col]]
                donut_chart(donut_df, level, share_col, share_col,
                            center_text=fmt_int(round(donut_df[share_col].sum())),
                            center_sub="مجموع کل", height=320)
        with cr_u:
            with st.container(border=True):
                card_title(f"مقایسه حضور در برابر غیبت ({level}‌های برتر)", "ترکیب نفرساعت حضور و غیبت در ۱۰ واحد اول")
                stacked_compare_bar(
                    us.sort_values("نفرساعت حضور", ascending=False).head(10),
                    level, "نفرساعت حضور", "نفرساعت غیبت",
                    "نفرساعت حضور", "نفرساعت غیبت",
                    color_a="#0C4A6E", color_b="#C8643C", height=320,
                )

        with st.container(border=True):
            card_title("جدول کامل واحدها", "")
            table(us, pct_cols=["درصد حضور", "سهم از کل (٪)"])

# ---------------------------------------------------------------- اساتید
with tab_teachers:
    if teachers.empty:
        st.info("ستون نام استاد در داده نیست.")
    else:
        n_int = int((teachers["نوع استاد"] == "داخلی شرکت مس").sum()) if "نوع استاد" in teachers.columns else None
        n_ext = int((teachers["نوع استاد"] == "بیرونی").sum()) if "نوع استاد" in teachers.columns else None
        tot_cls_t = int(teachers["کلاس"].sum())
        tot_hrs_t = int(round(teachers["نفرساعت حضور"].sum()))
        kpi_row([
            ("تعداد اساتید فعال", fmt_int(len(teachers)), "با حداقل یک کلاس", "accent", "grad"),
            ("استاد داخلی شرکت مس", fmt_int(n_int) if n_int is not None else "—",
             f"{n_int / len(teachers) * 100:.1f}٪ از اساتید" if n_int is not None and len(teachers) else "", "good", "briefcase"),
            ("استاد بیرونی", fmt_int(n_ext) if n_ext is not None else "—",
             f"{n_ext / len(teachers) * 100:.1f}٪ از اساتید" if n_ext is not None and len(teachers) else "", "", "globe"),
            ("مجموع بار تدریس", fmt_int(tot_cls_t), f"{fmt_int(tot_hrs_t)} نفرساعت حضور", "", "layers"),
        ])

        with st.container(border=True):
            card_title("تحلیل و فیلتر اساتید", "معیار مقایسه و نوع استاد را انتخاب کنید")
            tc = st.columns([2, 2, 1])
            t_metrics = ["کلاس", "نفرساعت حضور", "فراگیران (مجموع کلاس‌ها)"] + (
                ["مجموع مدت کلاس‌ها (ساعت)"] if "مجموع مدت کلاس‌ها (ساعت)" in teachers.columns else [])
            t_metric = tc[0].selectbox("معیار رتبه‌بندی اساتید", t_metrics, key="t_metric")
            if "نوع استاد" in teachers.columns:
                t_types = ["همه انواع"] + sorted(teachers["نوع استاد"].dropna().unique().tolist())
                t_type = tc[1].selectbox("نوع استاد", t_types, key="t_type")
            else:
                t_type = "همه انواع"
            t_topn = int(tc[2].slider("تعداد در نمودار", 5, 25, 12, key="t_topn"))

        shown_t = teachers if t_type == "همه انواع" else teachers[teachers["نوع استاد"] == t_type]
        shown_t = shown_t.sort_values([t_metric, "نفرساعت حضور"], ascending=False).reset_index(drop=True)

        # سکوی ۳ استاد برتر
        if len(shown_t) >= 1:
            medals = [("رتبه ۱", "#B04E2A"), ("رتبه ۲", "#0C4A6E"), ("رتبه ۳", "#2A669E")]
            pod_items = []
            for idx_p, (_, row_t) in enumerate(shown_t.head(3).iterrows()):
                rank_lbl, col_hex = medals[idx_p]
                ttype_lbl = str(row_t["نوع استاد"]) if "نوع استاد" in row_t and pd.notna(row_t["نوع استاد"]) else ""
                is_internal = ttype_lbl == "داخلی شرکت مس"
                pod_items.append({
                    "rank": rank_lbl,
                    "name": row_t[rc.C_TEACHER],
                    "tag": ttype_lbl,
                    "tag_bg": "#FDF6F2" if is_internal else "#E2EFF8",
                    "tag_fg": "#923D22" if is_internal else "#0369A1",
                    "value": fmt_int(round(row_t[t_metric])),
                    "value_label": t_metric,
                    "accent": col_hex,
                    "subs": [
                        f"{fmt_int(row_t['کلاس'])} کلاس",
                        f"{fmt_int(row_t['دوره'])} دوره",
                        f"{fmt_int(row_t['فراگیران (مجموع کلاس‌ها)'])} فراگیر",
                        f"{fmt_int(round(row_t['نفرساعت حضور']))} نفرساعت",
                    ],
                })
            podium_row(pod_items)

        tl, tr = st.columns([6, 5])
        with tl:
            with st.container(border=True):
                card_title(f"برترین اساتید بر اساس «{t_metric}»", "رنگ نقاط بیانگر نوع استاد است")
                lollipop_chart(
                    shown_t.head(t_topn), rc.C_TEACHER, t_metric, t_metric,
                    color_col="نوع استاد" if "نوع استاد" in shown_t.columns else None,
                    multi_color="نوع استاد" not in shown_t.columns,
                    colors=["#B04E2A", "#2A669E", "#0F766E", "#612C1D"],
                    extra_tips=[
                        ("نوع استاد", "نوع استاد", None),
                        ("کلاس", "تعداد کلاس", ",.0f"),
                        ("دوره", "تعداد دوره", ",.0f"),
                        ("فراگیران (مجموع کلاس‌ها)", "فراگیران", ",.0f"),
                        ("نفرساعت حضور", "نفرساعت حضور", ",.0f"),
                    ],
                )
        with tr:
            with st.container(border=True):
                card_title("سهم نوع اساتید و ماتریس عملکرد ۸ استاد برتر", "توزیع سهم بر اساس نوع استاد و نقشه حرارتی شاخص‌های کلیدی")
                if "نوع استاد" in teachers.columns:
                    by_type = teachers.assign(**{"نوع استاد": teachers["نوع استاد"].fillna("نامشخص")}).groupby("نوع استاد")[t_metric].sum().reset_index()
                    donut_chart(by_type, "نوع استاد", t_metric, t_metric,
                                colors=["#B04E2A", "#2A669E", "#0F766E", "#612C1D"],
                                center_text=fmt_int(round(by_type[t_metric].sum())),
                                center_sub=t_metric, height=230)
                hm_cols = [("کلاس", "کلاس"), ("دوره", "دوره"), ("فراگیران (مجموع کلاس‌ها)", "فراگیران"), ("نفرساعت حضور", "نفرساعت")]
                top_hm = shown_t.head(8)
                hm_rows = []
                for col_raw, col_lbl in hm_cols:
                    if col_raw not in top_hm.columns:
                        continue
                    vmax_c = float(top_hm[col_raw].max() or 0) or 1.0
                    for _, r_t in top_hm.iterrows():
                        v_num = float(r_t[col_raw])
                        hm_rows.append({
                            "استاد": r_t[rc.C_TEACHER],
                            "شاخص": col_lbl,
                            "نرمال": round(v_num / vmax_c * 100, 1),
                            "متن": fmt_int(round(v_num)),
                        })
                if hm_rows:
                    heatmap_matrix(
                        pd.DataFrame(hm_rows), "استاد", "شاخص", "نرمال", text_col="متن",
                        row_order=list(top_hm[rc.C_TEACHER]),
                        col_order=[lbl for _, lbl in hm_cols],
                        height=max(240, len(top_hm) * 34 + 50),
                        domain=(0, 100), low_color="#F3F8FC", mid_color="#97C7E7", high_color="#0C4A6E",
                    )

        with st.container(border=True):
            card_title("فهرست کامل اساتید", "جستجو بر اساس نام استاد")
            tq = st.text_input("جستجوی نام استاد", placeholder="جستجوی نام ...", key="teacher_q", label_visibility="collapsed")
            tbl_t = shown_t[shown_t[rc.C_TEACHER].astype(str).str.contains(rc.normalize_text(tq), regex=False, na=False)] if tq.strip() else shown_t
            table(tbl_t)
            n_placeholder = int((rc.class_level(d)[rc.C_TEACHER] == rc.TEACHER_PLACEHOLDER).sum())
            if n_placeholder:
                st.caption(f"{n_placeholder:,} کلاس با نام استاد «{rc.TEACHER_PLACEHOLDER}» (نام استاد واقعی ثبت نشده) در این جدول نیامده است.")

# ---------------------------------------------------------------- افراد
with tab_people:
    with st.container(border=True):
        card_title("تنظیم رتبه‌بندی افراد", "نرخ حضور = نفرساعت حضور ÷ (نفرساعت حضور + نفرساعت غیبت)")
        c = st.columns(3)
        top_n = int(c[0].number_input("تعداد افراد در هر فهرست", min_value=5, max_value=500, value=50, step=5))
        min_hours = int(c[1].number_input("حداقل کل ساعت برنامه‌ریزی‌شده", min_value=0, max_value=500, value=8, step=1,
                                          help="افرادی که مجموع نفرساعت حضور و غیبتشان کمتر از این مقدار است در رتبه‌بندی نمی‌آیند"))
        show_nid = c[2].checkbox("نمایش کد ملی", value=False)

    ps = rc.person_summary(d, min_hours)
    ids_att, ids_abs = [], []
    if ps.empty:
        st.info("با این تنظیمات فردی برای رتبه‌بندی پیدا نشد (ستون کد ملی لازم است یا حداقل ساعت را کمتر کنید).")
        top_att = top_abs = pd.DataFrame()
    else:
        ov = rc.people_overview(ps)
        med_rate = float(ps[rc.COL_RP].median())
        kpi_row([
            ("افراد در رتبه‌بندی", fmt_int(ov["n"]), f"حداقل {min_hours} ساعت برنامه‌ریزی‌شده", "accent", "users"),
            ("حضور کامل (۱۰۰٪)", fmt_int(ov["full"]), f"{ov['full'] / ov['n'] * 100:.1f}٪ از افراد بدون غیبت", "good", "award"),
            ("غیبت کامل (۰٪)", fmt_int(ov["zero"]), f"{ov['zero'] / ov['n'] * 100:.1f}٪ از افراد بدون حضور", "bad", "user_x"),
            ("میانگین نرخ حضور", f"{ov['mean_rate']:.1f}٪", f"میانه: {med_rate:.1f}٪", "", "trending"),
        ])

        # نمای بصری ترکیبی (دونات وضعیت + ترکیب نرخ حضور در بازه‌های حجم ساعت آموزش)
        tier_labels = ["حضور کامل (۱۰۰٪)", "حضور بالا (۸۰ تا ۹۹٪)", "حضور متوسط (۵۰ تا ۷۹٪)", "نیازمند پیگیری (کمتر از ۵۰٪)"]
        tier_colors = ["#0F766E", "#2A669E", "#E08057", "#B04E2A"]
        ps_viz = ps.copy()
        rp = ps_viz[rc.COL_RP]
        ps_viz["وضعیت حضور"] = pd.Series(
            ["حضور کامل (۱۰۰٪)" if v >= 99.999 else ("حضور بالا (۸۰ تا ۹۹٪)" if v >= 80 else ("حضور متوسط (۵۰ تا ۷۹٪)" if v >= 50 else "نیازمند پیگیری (کمتر از ۵۰٪)")) for v in rp],
            index=ps_viz.index,
        )
        pl, pr = st.columns([5, 7])
        with pl:
            with st.container(border=True):
                card_title("سلامت حضور فراگیران", "دسته‌بندی افراد در چهار طیف عملکرد حضور")
                tier_df = ps_viz["وضعیت حضور"].value_counts().reindex(tier_labels).fillna(0).astype(int).rename_axis("طیف").reset_index(name="تعداد")
                donut_chart(tier_df, "طیف", "تعداد", "تعداد افراد", colors=tier_colors,
                            center_text=f"{ov['mean_rate']:.1f}٪", center_sub="میانگین حضور", height=320)
        with pr:
            with st.container(border=True):
                card_title("سهم طیف‌های حضور بر اساس حجم ساعت آموزش", "در هر بازه ساعت برنامه‌ریزی‌شده، چه درصدی حضور کامل یا غیبت بالا دارند")
                h_bins = [0, 20, 40, 80, 150, float("inf")]
                h_labels = ["کمتر از ۲۰ ساعت", "۲۰ تا ۴۰ ساعت", "۴۰ تا ۸۰ ساعت", "۸۰ تا ۱۵۰ ساعت", "بیش از ۱۵۰ ساعت"]
                ps_viz["بازه ساعت"] = pd.cut(ps_viz[rc.COL_T], h_bins, labels=h_labels, right=False)
                coh = ps_viz.groupby(["بازه ساعت", "وضعیت حضور"], observed=True).size().reset_index(name="تعداد")
                coh = coh[coh["تعداد"] > 0]
                present_groups = [g for g in h_labels if g in set(coh["بازه ساعت"].astype(str))]
                coh["بازه ساعت"] = coh["بازه ساعت"].astype(str)
                cohort_stacked_bar(coh, "بازه ساعت", "وضعیت حضور", "تعداد", present_groups, tier_labels, tier_colors, height=320)

        top_att = rc.rank_people(ps, top_n, "attendance", show_nid)
        top_abs = rc.rank_people(ps, top_n, "absence", show_nid)
        ids_att = rc.rank_people_ids(ps, top_n, "attendance")
        ids_abs = rc.rank_people_ids(ps, top_n, "absence")
        t_att, t_abs, t_dist = st.tabs([f"{top_n} نفر با بیشترین نرخ حضور", f"{top_n} نفر با بیشترین نرخ غیبت", "منحنی توزیع و مقایسه واحدها"])
        with t_att:
            if len(top_att) >= 1:
                podium_row([{
                    "rank": f"رتبه {int(r[rc.COL_RANK])}",
                    "name": r[rc.COL_NAME],
                    "tag": f"{r[rc.COL_RP]:.1f}٪ حضور",
                    "tag_bg": "#E2EFF8", "tag_fg": "#0F766E",
                    "value": f"{fmt_int(round(r[rc.COL_P]))} ساعت",
                    "value_label": str(r[rc.COL_UNIT] or "—"),
                    "accent": ["#0F766E", "#2A669E", "#0369A1"][i],
                    "subs": [f"{int(r[rc.COL_CLS])} کلاس", f"غیبت: {r[rc.COL_A]} ساعت"],
                } for i, (_, r) in enumerate(top_att.head(3).iterrows())])
            with st.container(border=True):
                card_title("بیشترین نرخ حضور", "در تساوی نرخ، فرد با نفرساعت حضور بیشتر بالاتر می‌آید")
                if ov["full"] > top_n:
                    st.caption(f"{ov['full']:,} نفر حضور کامل (۱۰۰٪) دارند؛ در این فهرست از میان آن‌ها کسانی آمده‌اند که نفرساعت حضور بیشتری دارند.")
                people_table(top_att, ids_att, "sel_att")
        with t_abs:
            if len(top_abs) >= 1:
                podium_row([{
                    "rank": f"رتبه {int(r[rc.COL_RANK])}",
                    "name": r[rc.COL_NAME],
                    "tag": f"{r[rc.COL_RA]:.1f}٪ غیبت",
                    "tag_bg": "#FAE8DE", "tag_fg": "#923D22",
                    "value": f"{fmt_int(round(r[rc.COL_A]))} ساعت",
                    "value_label": str(r[rc.COL_UNIT] or "—"),
                    "accent": ["#B04E2A", "#923D22", "#612C1D"][i],
                    "subs": [f"{int(r[rc.COL_CLS])} کلاس", f"حضور: {r[rc.COL_P]} ساعت"],
                } for i, (_, r) in enumerate(top_abs.head(3).iterrows())])
            with st.container(border=True):
                card_title("بیشترین نرخ غیبت", "در تساوی نرخ، فرد با نفرساعت غیبت بیشتر بالاتر می‌آید")
                if ov["zero"] > top_n:
                    st.caption(f"{ov['zero']:,} نفر هیچ ساعت حضوری ندارند؛ در این فهرست از میان آن‌ها کسانی آمده‌اند که نفرساعت غیبت بیشتری دارند.")
                people_table(top_abs, ids_abs, "sel_abs")
        with t_dist:
            dl, dr = st.columns(2)
            with dl:
                with st.container(border=True):
                    card_title("منحنی توزیع نرخ حضور افراد", "تعداد افراد در هر بازه نرخ حضور")
                    area_curve(rc.rate_distribution(ps), "بازه نرخ حضور", "تعداد افراد", "تعداد افراد", color="#B04E2A", height=320)
            with dr:
                with st.container(border=True):
                    card_title("میانگین نرخ حضور افراد به تفکیک واحد", "واحدهای دارای حداقل ۳ فرد در رتبه‌بندی")
                    by_u = ps.dropna(subset=[rc.COL_UNIT]).groupby(rc.COL_UNIT).agg(
                        افراد=(rc.C_NID, "count"),
                        میانگین_حضور=(rc.COL_RP, "mean"),
                        میانگین_ساعت=(rc.COL_P, "mean"),
                    ).reset_index()
                    by_u = by_u[by_u["افراد"] >= 3].sort_values("میانگین_حضور", ascending=False).head(12)
                    by_u["میانگین_حضور"] = by_u["میانگین_حضور"].round(1)
                    by_u["میانگین_ساعت"] = by_u["میانگین_ساعت"].round(1)
                    lollipop_chart(
                        by_u, rc.COL_UNIT, "میانگین_حضور", "میانگین نرخ حضور (٪)", multi_color=True, fmt=".1f", height=320,
                        extra_tips=[("افراد", "تعداد افراد", ",.0f"), ("میانگین_ساعت", "میانگین ساعت حضور", ",.1f")],
                    )

# ---------------------------------------------------------------- ارزیابی و نتایج
PCT3 = [f"{c} (٪ انجام)" for c, _ in rc.EVAL_COLUMNS[:3]]
with tab_eval:
    with st.container(border=True):
        ec1, ec2 = st.columns([3, 1])
        has_status_col = rc.C_STATUS in d.columns
        if has_status_col:
            eval_scope = ec1.radio(
                "مبنای کلاس‌های مشمول ارزیابی و نتایج",
                ["فقط کلاس‌های پایان‌یافته (اختتام و پایان‌یافته)", "برگزارشده و در حال اجرا (بدون لغو و برنامه‌ریزی)", "همه وضعیت‌ها"],
                horizontal=True, key="eval_scope",
                help="کلاس‌های لغوشده، برنامه‌ریزی‌شده و در حال اجرا معمولاً هنوز ارزیابی و نمره نهایی ندارند؛ انتخاب «فقط پایان‌یافته» نرخ واقعی ارزیابی را نشان می‌دهد.",
            )
        else:
            eval_scope = "همه وضعیت‌ها"
        min_participants = int(ec2.number_input("حداقل فراگیر (واکنشی)", min_value=0, max_value=500, value=5, step=1,
                                                help="ارزیابی واکنشی فقط برای کلاس‌های دارای بیش از این تعداد فراگیر محاسبه می‌شود."))

    if has_status_col and eval_scope == "فقط کلاس‌های پایان‌یافته (اختتام و پایان‌یافته)":
        d_eval = d[d[rc.C_STATUS].isin(rc.ST_HELD)]
    elif has_status_col and eval_scope == "برگزارشده و در حال اجرا (بدون لغو و برنامه‌ریزی)":
        d_eval = d[~d[rc.C_STATUS].isin([rc.ST_CANCELLED, rc.ST_PLANNED])]
    else:
        d_eval = d

    n_all_cls = rc.class_level(d).shape[0]
    n_eval_cls = rc.class_level(d_eval).shape[0]
    if n_eval_cls < n_all_cls:
        st.caption(f"مبنای محاسبه: {n_eval_cls:,} کلاس از {n_all_cls:,} کلاس کل ({n_all_cls - n_eval_cls:,} کلاسِ لغوشده/برنامه‌ریزی/در حال اجرا از مخرج حذف شد تا درصدها دقیق باشند).")

    if d_eval.empty:
        st.info("کلاسی در وضعیت انتخاب‌شده پیدا نشد؛ مبنای کلاس‌ها را تغییر دهید.")
        ev = em = pd.DataFrame()
    else:
        ev = rc.evaluation_summary(d_eval, min_participants, sizes)
        em = rc.evaluation_by_method(d_eval, min_participants, sizes)
        rs = rc.result_status(d_eval)
        stats, hist = rc.score_stats(d_eval)

        # ۳ کارت حلقه‌ای مینیمال برای ارزیابی‌های فعال (واکنشی، یادگیری، اثربخشی)
        active_ev = ev[ev["ارزیابی"].isin([c for c, _ in rc.EVAL_COLUMNS[:3]])]
        ring_palette = {"ارزیابی واکنشی": ("#B04E2A", "#FDF6F2"), "ارزیابی یادگیری": ("#2A669E", "#E2EFF8"), "اثربخشی": ("#0F766E", "#F0FDF4")}
        ring_items = []
        for _, row_e in active_ev.iterrows():
            name_e = row_e["ارزیابی"]
            col_hex, bg_hex = ring_palette.get(name_e, ("#0F766E", "#DDF1EE"))
            app_pct = row_e.get("درصد تایید (از انجام‌شده)")
            app_n = int(row_e["تایید‌شده"]) if "تایید‌شده" in row_e and pd.notna(row_e["تایید‌شده"]) else 0
            badge = f"تاییدشده: {app_pct:.1f}٪ ({fmt_int(app_n)} کلاس)" if pd.notna(app_pct) else "تایید ثبت نشده"
            ring_items.append({
                "title": name_e,
                "subtitle": f"مشمول: {fmt_int(row_e['کلاس مشمول'])} کلاس" + (f" (بیش از {min_participants} فراگیر)" if name_e == rc.REACTION and min_participants > 0 else ""),
                "pct": float(row_e["درصد انجام"]),
                "detail": f"{fmt_int(row_e['انجام‌شده'])} کلاس انجام‌شده",
                "color": col_hex,
                "badge": badge,
                "badge_bg": bg_hex,
                "badge_fg": col_hex,
            })
        ring_card_row(ring_items)

        zero_ev = ev[(~ev["ارزیابی"].isin([c for c, _ in rc.EVAL_COLUMNS[:3]])) & (ev["انجام‌شده"] == 0)]["ارزیابی"].tolist()
        if zero_ev:
            st.caption("ارزیابی‌های «" + "» و «".join(zero_ev) + "» در این بازه هیچ مورد انجام‌شده‌ای (۰٪) ندارند.")

        et_sum, et_org, et_res = st.tabs(["روش آموزش و خلاصه", "تفکیک سازمانی و ایجادکننده", "نتایج و توزیع نمره‌ها"])
        with et_sum:
            with st.container(border=True):
                card_title("ماتریس درصد انجام ارزیابی‌ها به تفکیک روش آموزش", "آنلاین (مجازی)، آفلاین (غیرحضوری/چندرسانه‌ای)، حضوری و حین کار")
                if not em.empty:
                    pcols = [c for c in PCT3 if c in em.columns]
                    long_em = em[["روش آموزش"] + pcols].melt(id_vars="روش آموزش", var_name="نوع ارزیابی", value_name="درصد").dropna()
                    long_em["نوع ارزیابی"] = long_em["نوع ارزیابی"].str.replace(" (٪ انجام)", "", regex=False)
                    long_em["برچسب"] = long_em["درصد"].map(lambda v: f"{v:.1f}٪")
                    heatmap_matrix(
                        long_em, "روش آموزش", "نوع ارزیابی", "درصد", text_col="برچسب",
                        row_order=list(em["روش آموزش"]),
                        col_order=["ارزیابی واکنشی", "ارزیابی یادگیری", "اثربخشی"],
                        domain=(0, 100), low_color="#F3F8FC", mid_color="#97C7E7", high_color="#0C4A6E",
                    )
                table(em, pct_cols=PCT3)
            with st.expander("جدول کامل ۵ سطح ارزیابی"):
                table(ev, pct_cols=["درصد انجام", "درصد تایید (از انجام‌شده)"])
            with st.expander("فهرست کلاس‌های آنلاین و آفلاین"):
                table(rc.online_offline_classes(d_eval, min_participants, sizes))

        with et_org:
            unit_labels = {"معاونت فراگیران": "معاونت", "امور فراگیران": "امور"}
            options = [c for c in (rc.C_CREATOR, rc.C_ORGANIZER) if c in d_eval.columns] + [k for k, v in unit_labels.items() if v in d_eval.columns]
            if options:
                with st.container(border=True):
                    card_title("انجام ارزیابی‌ها به تفکیک", "ایجادکننده و واحد برگزارکننده (سطح کلاس) یا معاونت و امور فراگیران")
                    by = st.selectbox("تفکیک", options, label_visibility="collapsed", key="eval_by_sel")
                    if by in unit_labels:
                        unit_tbl = rc.evaluation_by_unit(d_eval, unit_labels[by], min_participants, sizes)
                        query = st.text_input("جستجوی نام واحد", placeholder="مثلاً: ذوب یا پشتیبانی", key="eval_unit_q")
                        if query.strip() and not unit_tbl.empty:
                            unit_tbl = unit_tbl[unit_tbl[unit_labels[by]].astype(str).str.contains(rc.normalize_text(query), regex=False, na=False)]
                        table(unit_tbl, pct_cols=PCT3)
                        st.caption("میانگین نمره فقط بر اساس نمره‌های معتبر ۰ تا ۲۰ محاسبه شده است.")
                    else:
                        table(rc.evaluation_by(d_eval, by, min_participants, sizes), pct_cols=PCT3)

        with et_res:
            left, right = st.columns([5, 6])
            with left:
                with st.container(border=True):
                    card_title("وضعیت نتیجه فراگیران", "در سطح فرد-کلاس (بدون ردیف‌های فاقد کد ملی)")
                    if not rs.empty:
                        pass_n = int(rs.loc[rs["وضعیت"].isin(["قبول با نمره", "قبول بدون نمره"]), "تعداد"].sum())
                        fail_n = int(rs.loc[rs["وضعیت"] == "مردود", "تعداد"].sum())
                        drop_n = int(rs.loc[rs["وضعیت"].str.contains("حذف دانشجو|انصراف", na=False), "تعداد"].sum())
                        final_den = pass_n + fail_n + drop_n
                        pass_pct = (pass_n / final_den * 100) if final_den else 0.0

                        def _grp_status(s):
                            if s in ("قبول با نمره", "قبول بدون نمره"):
                                return s
                            if s == "مردود":
                                return "مردود"
                            if "حذف دانشجو" in str(s) or "انصراف" in str(s):
                                return "حذف / انصراف فراگیر"
                            return "سایر / در انتظار"

                        rs_grp = rs.assign(دسته=rs["وضعیت"].map(_grp_status)).groupby("دسته")["تعداد"].sum().reset_index()
                        order_r = ["قبول با نمره", "قبول بدون نمره", "حذف / انصراف فراگیر", "مردود", "سایر / در انتظار"]
                        rs_grp["_o"] = rs_grp["دسته"].map({k: i for i, k in enumerate(order_r)}).fillna(99)
                        rs_grp = rs_grp.sort_values("_o").drop(columns="_o")
                        donut_chart(rs_grp, "دسته", "تعداد", "تعداد فرد-کلاس",
                                    colors=["#0F766E", "#2A669E", "#E08057", "#B04E2A", "#A1A1AA"],
                                    center_text=f"{pass_pct:.1f}٪", center_sub="نرخ قبولی", height=300)
                        with st.expander("جدول کامل وضعیت‌های نتیجه"):
                            table(rs, pct_cols=["درصد"])
                    else:
                        st.caption("ستون وضعیت نمره در داده نیست.")
            with right:
                with st.container(border=True):
                    card_title("توزیع نمره‌های معتبر (۰ تا ۲۰)", "نمره‌های خارج از بازه ۰ تا ۲۰ (مثلاً مقیاس ۱۰۰) از میانگین و نمودار کنار گذاشته شده‌اند")
                    if stats:
                        mini_strip([
                            ("میانگین معتبر", f"{stats['mean']:.2f}" if stats["mean"] is not None else "—"),
                            ("میانه", f"{stats['median']:.1f}" if stats["median"] is not None else "—"),
                            ("نمره ۱۶ به بالا", f"{stats['pct_16_plus']:.1f}٪"),
                            ("تعداد نمره معتبر", fmt_int(stats["valid_count"])),
                        ])
                        valid_hist = hist[hist["بازه نمره"] != "بالاتر از ۲۰ (مشکوک)"]
                        area_curve(valid_hist, "بازه نمره", "تعداد", "تعداد فراگیر", color="#2A669E", height=275)
                        bad_n = stats["over20"] + stats.get("under0", 0)
                        if bad_n:
                            st.caption(f"توجه: {bad_n:,} نمره خارج از بازه ۰ تا ۲۰ (عمدتاً ثبت‌شده در مقیاس ۱۰۰ مثل ۸۰ تا ۱۰۰) شناسایی و از میانگین حذف شد.")
                    else:
                        st.caption("ستون نمره در داده نیست.")

# ---------------------------------------------------------------- تقویم آموزشی
with tab_cal:
    _cal_filters = " · ".join([f"{start_date} تا {end_date}", basis_short, scope.split(" (")[0]]
                              + ([f"ایجادکنندگان: {len(creators)} از {len(creators_all)}"] if len(creators) < len(creators_all) else [])
                              + active_filters)
    cal_sheets = cv.render_semesters(d, rc.KIND_PARTICIPANTS, f"{uploaded.name}|{uploaded.size}", "p", int(start_date[:4]), mapping,
                                     filters_text=_cal_filters)

# ---------------------------------------------------------------- زمان ثبت و کیفیت داده
with tab_time:
    ct = rc.creation_timing(d, unauth_months)
    if ct.empty:
        st.info("برای این بخش ستون‌های تاریخ ایجاد/شروع/پایان و کد کلاس لازم است.")
    else:
        unauth_mask = rc.unauthorized_mask(d[rc.C_CREATED], d[rc.C_END], unauth_months)
        kpi_row([
            (f"کلاس غیرمجاز (بیش از {unauth_months} ماه پس از پایان)", fmt_int(d[unauth_mask][rc.C_CLASS].nunique()), "", "bad"),
            ("کلاس‌های تقویمی", "تب «تقویم»", "وضعیت و درصد تحقق در تب تقویم است", ""),
        ])
        counts = ct["دسته ایجاد"].value_counts().rename_axis("دسته").reset_index(name="تعداد")
        with st.container(border=True):
            card_title("زمان ایجاد کلاس نسبت به برگزاری", "هر کلاس یک بار شمرده می‌شود")
            bar(counts, "دسته", "تعداد", "تعداد کلاس")
        with st.container(border=True):
            card_title("ثبت پس از پایان کلاس، به تفکیک ایجادکننده", "")
            table(rc.creation_by_creator(ct), pct_cols=["درصد ثبت پس از پایان"])
        with st.expander("فهرست کلاس‌های غیرمجاز"):
            table(rc.class_detail(d, unauth_mask))
    with st.container(border=True):
        card_title("کیفیت داده", "مواردی که بهتر است بررسی شوند")
        table(rc.data_quality(d, removed_dups))

# ---------------------------------------------------------------- خروجی اکسل
unit_labels_xl = (("معاونت", "معاونت"), ("امور", "امور"))
with tab_xlsx:
    with st.container(border=True):
        card_title("گزارش اکسل چندشیتی", "همان خروجی برنامه دسکتاپ، به‌علاوه رتبه‌بندی افراد")
        c = st.columns(2)
        breakdown = c[0].selectbox("افزودن ستون به تفکیک", rc.BREAKDOWN_OPTIONS)
        grouping = c[1].radio("ردیف‌ها بر اساس", [rc.GROUP_PREFIX, rc.GROUP_FULL], horizontal=True)
        c = st.columns(5)
        x_course = c[0].checkbox("تعداد دوره‌ها")
        x_class = c[1].checkbox("تعداد کلاس‌ها")
        x_cal = c[2].checkbox("کلاس‌های تقویمی")
        x_unauth = c[3].checkbox("کلاس‌های غیرمجاز")
        x_people = c[4].checkbox("رتبه‌بندی افراد", value=True, help=f"{top_n} نفر برتر حضور و غیبت (با جزئیات هر فرد)، طبق تنظیمات تب «افراد»")
        c2 = st.columns(3)
        x_eval = c2[0].checkbox("شیت‌های ارزیابی", value=True, help="خلاصه، روش آموزش (آنلاین/آفلاین)، ایجادکننده، واحد برگزارکننده، معاونت و امور")
        x_calfile = c2[1].checkbox("شیت‌های تقویم آموزشی", value=True, help="فقط اگر در تب «تقویم» فایل تقویم بارگذاری شده باشد")
        x_mix = c2[2].checkbox("شیت‌های وضعیت کلاس و اساتید", value=True, help="وضعیت کلاس‌ها و بار کاری اساتید")

        notes = [("فیلترهای اضافی داشبورد", "؛ ".join(active_filters) if active_filters else "ندارد")]
        if x_people:
            notes.append(("رتبه‌بندی افراد", f"{top_n} نفر؛ حداقل {min_hours} ساعت برنامه‌ریزی‌شده؛ تساوی نرخ با ساعت بیشتر شکسته می‌شود"))
        params = {
            "creators": creators if len(creators) < len(creators_all) else None, "start_date": start_date, "end_date": end_date,
            "date_basis": basis, "scope": scope, "level_type": rc.LEVEL_ALL, "level_name": "", "level_contains": True,
            "breakdown": breakdown, "grouping": grouping,
            "total_personnel": float(total_personnel) if total_personnel > 0 else float("nan"),
            "unit_personnel": unit_map, "course_count": x_course, "class_count": x_class,
            "cal_classes": x_cal, "unauth_classes": x_unauth,
            "cal_created_year": cal_created, "cal_start_year": cal_start, "unauth_months": unauth_months,
            "drop_duplicates": False, "removed_dups_override": removed_dups, "excluded_hours_override": excluded_hours,
            "extra_notes": notes,
        }
        signature = hashlib.sha256(repr(sorted((k, str(v)) for k, v in params.items() if k != "unit_personnel")
                                       + [("unit_count", len(unit_map or {})), ("rows", len(d)), ("people", (x_people, top_n, min_hours, show_nid)),
                                          ("eval", (x_eval, min_participants, eval_scope)), ("mix", (x_mix,)), ("cal", (x_calfile, tuple((k_, len(v_)) for k_, v_ in cal_sheets.items())))]
                                       ).encode("utf-8")).hexdigest()

        if st.button("ساخت گزارش اکسل", type="primary"):
            result = rc.build_report(d, params, mapping)
            if not result["ok"]:
                st.warning(result["message"])
            else:
                sheets = result["sheets"]
                if x_people and not top_att.empty:
                    sheets[f"{top_n} نفر - بیشترین حضور"] = top_att
                    sheets[f"{top_n} نفر - بیشترین غیبت"] = top_abs
                    for sheet_name_, ids_ in (("جزئیات افراد - حضور", ids_att), ("جزئیات افراد - غیبت", ids_abs)):
                        details_ = rc.people_details_table(d, ids_)
                        if not details_.empty:
                            sheets[sheet_name_] = details_
                if x_eval:
                    eval_sheets = {"ارزیابی - خلاصه": ev, "ارزیابی - روش آموزش": em}
                    for label_, col_ in (("ایجادکننده", rc.C_CREATOR), ("واحد برگزارکننده", rc.C_ORGANIZER)):
                        if col_ in d_eval.columns:
                            eval_sheets[f"ارزیابی - {label_}"] = rc.evaluation_by(d_eval, col_, min_participants, sizes)
                    for label_, col_ in unit_labels_xl:
                        if col_ in d_eval.columns:
                            eval_sheets[f"ارزیابی - {label_}"] = rc.evaluation_by_unit(d_eval, col_, min_participants, sizes)
                    sheets.update({k_: v_ for k_, v_ in eval_sheets.items() if v_ is not None and not v_.empty})
                if x_mix:
                    mix_sheets = {"وضعیت کلاس‌ها": status_tbl, "اساتید": teachers}
                    sheets.update({k_: v_ for k_, v_ in mix_sheets.items() if v_ is not None and not v_.empty})
                if x_calfile and cal_sheets:
                    sheets.update(cal_sheets)
                buffer = io.BytesIO()
                rc.write_report_excel(buffer, sheets)
                st.session_state["xlsx"] = (signature, buffer.getvalue(), result["stats"], list(sheets))

        saved = st.session_state.get("xlsx")
        if saved and saved[0] == signature:
            s = saved[2]
            st.success(f"گزارش آماده است: {s['rows']:,} ردیف مبنا · {s['presence']:,} نفرساعت حضور · {s['absence']:,} نفرساعت غیبت")
            st.caption("شیت‌ها: " + " ، ".join(saved[3]))
            st.download_button("دانلود گزارش اکسل", data=saved[1], file_name="گزارش_تحلیلی_آموزش.xlsx", type="primary",
                               mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
        elif saved:
            st.info("فیلترها یا تنظیمات تغییر کرده است؛ دوباره «ساخت گزارش اکسل» را بزنید.")
    st.caption("هر جدول داخل داشبورد هم با نگه داشتن ماوس روی آن، دکمه دانلود CSV دارد.")
