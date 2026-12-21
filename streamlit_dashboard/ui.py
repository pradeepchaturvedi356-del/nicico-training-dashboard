# -*- coding: utf-8 -*-
"""ui.py - اجزای مشترک رابط داشبورد با هویت بصری رسمی وبسایت training.nicico.ir

سیستم طراحی «آسمان و مس» (Sky & Copper Glassmorphism) مجتمع مس سرچشمه رفسنجان:
  - فونت رسمی: Dana (بارگذاری مستقیم از training.nicico.ir با پشتیبان Vazirmatn و Tahoma)
  - پالت رنگی مس: #FDF6F2 تا #612C1D با رنگ اصلی #B04E2A و #C8643C و #923D22
  - پالت رنگی آسمان و معدن: #F3F8FC، #E2EFF8، #C4DFF1، #2A669E، #0C4A6E
  - متن ذغالی با کنتراست بالا (#18181B) و کارت‌های شیشه‌ای روشن با حاشیه آبی-آسمانی
"""
import base64
import html
import os

import pandas as pd
import streamlit as st


def _load_logo_uri():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "nicico_logo_copper.png")
    try:
        with open(path, "rb") as f:
            return "data:image/png;base64," + base64.b64encode(f.read()).decode("ascii")
    except OSError:
        return "https://training.nicico.ir/uploads/42/2023/May/28/traoning_logo_1.png"


LOGO_DATA_URI = _load_logo_uri()

# ----------------------------------------------------------------------------
# پالت و توکن‌های رسمی training.nicico.ir (Sky & Copper)
# ----------------------------------------------------------------------------
COPPER_50, COPPER_100, COPPER_200 = "#FDF6F2", "#FAE8DE", "#F4CEBA"
COPPER_400, COPPER_500, COPPER_600 = "#E08057", "#C8643C", "#B04E2A"
COPPER_700, COPPER_800, COPPER_900 = "#923D22", "#763320", "#612C1D"

SKY_50, SKY_100, SKY_200, SKY_300 = "#F3F8FC", "#E2EFF8", "#C4DFF1", "#97C7E7"
SKY_600, SKY_700, SKY_900 = "#2A669E", "#0369A1", "#0C4A6E"

ACCENT, GOOD, BAD = COPPER_600, "#0F766E", "#B42318"
INK, MUTED, LINE = "#18181B", "#71717A", "#DCEBF7"
BAR_DARK, BAR_PEAK = SKY_900, COPPER_600
GRID_COLOR = "#E4EFFA"

PALETTE = [
    "#B04E2A", "#0C4A6E", "#2A669E", "#C8643C", "#0369A1", "#0F766E",
    "#923D22", "#66A6DA", "#E08057", "#612C1D", "#0284C7", "#D97706",
    "#3F3F46", "#075985", "#763320", "#14B8A6",
]

FONT = '"dana", "Vazirmatn", Tahoma, system-ui, sans-serif'
TITR = '"dana", "Vazirmatn", Tahoma, system-ui, sans-serif'
CHART_FONT = "dana, Tahoma"

# آیکون‌های خطی SVG مینیمال برای کارت‌های آمار و ارقام
SVG_ICONS = {
    "clock": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><polyline points="12 7 12 12 15.5 14"/></svg>',
    "user_x": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><line x1="17" y1="8" x2="22" y2="13"/><line x1="22" y1="8" x2="17" y2="13"/></svg>',
    "check_circle": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>',
    "trending": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 6 13.5 15.5 8.5 10.5 1 18"/><polyline points="17 6 23 6 23 12"/></svg>',
    "users": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
    "layers": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>',
    "building": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4"/><path d="M8 6h.01M16 6h.01M12 6h.01M8 10h.01M16 10h.01M12 10h.01M8 14h.01M16 14h.01M12 14h.01"/></svg>',
    "trophy": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/></svg>',
    "chart_bar": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>',
    "target": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>',
    "grad": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>',
    "briefcase": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/></svg>',
    "globe": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>',
    "award": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/></svg>',
    "calendar": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>',
    "alert": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>',
}


def _pick_kpi_icon(label, tone, explicit=None):
    if explicit and explicit in SVG_ICONS:
        return SVG_ICONS[explicit]
    t = str(label or "")
    if "غیبت" in t:
        return SVG_ICONS["user_x"]
    if "لغو" in t or "غیرمجاز" in t or "برگزارنشده" in t:
        return SVG_ICONS["alert"]
    if "حضور کامل" in t or "درصد حضور" in t or "نرخ حضور" in t or "تطابق" in t or "تحقق" in t:
        return SVG_ICONS["check_circle"]
    if "سرانه" in t or "میانگین" in t or "میانه" in t:
        return SVG_ICONS["trending"]
    if "رتبه اول" in t or "برترین" in t:
        return SVG_ICONS["trophy"]
    if "تمرکز" in t or "پوشش" in t:
        return SVG_ICONS["target"]
    if "داخلی" in t:
        return SVG_ICONS["briefcase"]
    if "بیرونی" in t:
        return SVG_ICONS["globe"]
    if "استاد" in t or "اساتید" in t:
        return SVG_ICONS["grad"]
    if "معاونت" in t or "مجتمع" in t or "امور" in t or "واحد" in t:
        return SVG_ICONS["building"]
    if "فراگیر" in t or "افراد" in t or "ثبت‌نام" in t:
        return SVG_ICONS["users"]
    if "تقویم" in t or "برنامه‌ریزی" in t:
        return SVG_ICONS["calendar"]
    if "نفرساعت" in t or "ساعت" in t:
        return SVG_ICONS["clock"]
    if "کلاس" in t or "دوره" in t or "بار تدریس" in t:
        return SVG_ICONS["layers"]
    if tone == "good":
        return SVG_ICONS["check_circle"]
    if tone == "bad":
        return SVG_ICONS["alert"]
    return SVG_ICONS["chart_bar"]


BASE_CSS = """
<style>
@font-face {
    font-family: "dana";
    src: url("https://training.nicico.ir/uploads/42/html/assets/fonts/dana-medium.ttf") format("truetype");
    font-weight: 100 900;
    font-display: swap;
}
@import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;600;700;800;900&display=swap');

:root {
    --cu-copper-50: #FDF6F2;
    --cu-copper-100: #FAE8DE;
    --cu-copper-200: #F4CEBA;
    --cu-copper-400: #E08057;
    --cu-copper-500: #C8643C;
    --cu-copper-600: #B04E2A;
    --cu-copper-700: #923D22;
    --cu-copper-800: #763320;
    --cu-copper-900: #612C1D;
    --cu-sky-50: #F3F8FC;
    --cu-sky-100: #E2EFF8;
    --cu-sky-200: #C4DFF1;
    --cu-sky-300: #97C7E7;
    --cu-sky-600: #2A669E;
    --cu-sky-700: #0369A1;
    --cu-sky-900: #0C4A6E;
    --cu-ink: #18181B;
    --cu-soft: #3F3F46;
    --cu-muted: #71717A;
    --cu-border: #DCEBF7;
    --cu-border-glass: rgba(186, 220, 245, 0.72);
    --cu-card: rgba(255, 255, 255, 0.94);
    --cu-shadow: 0 10px 28px rgba(24, 39, 75, 0.065);
    --cu-shadow-md: 0 16px 36px rgba(24, 39, 75, 0.10);
    --cu-shadow-copper: 0 10px 24px rgba(176, 78, 42, 0.26);
    --cu-grad-copper: linear-gradient(135deg, #C8643C 0%, #B04E2A 58%, #923D22 100%);
    --cu-grad-sky-hero: linear-gradient(135deg, rgba(42, 102, 158, 0.84) 0%, rgba(102, 166, 218, 0.62) 48%, rgba(226, 239, 248, 0.92) 82%, rgba(253, 246, 242, 0.96) 100%);
    --cu-grad-icon: linear-gradient(135deg, #EAF4FC 0%, #FDF3EC 100%);
    color-scheme: light;
}

::selection { background: var(--cu-copper-200); color: var(--cu-copper-900); }

.stApp {
    background-color: var(--cu-sky-50);
    background-image:
        radial-gradient(680px circle at 92% 4%, rgba(151, 199, 231, 0.34), transparent 62%),
        radial-gradient(560px circle at 6% 96%, rgba(244, 206, 186, 0.30), transparent 60%);
    background-attachment: fixed;
    color: var(--cu-ink);
    font-family: __FONT__;
    -webkit-font-smoothing: antialiased;
    accent-color: var(--cu-copper-600);
}
.stApp p, .stApp label, .stApp li, .stApp h1, .stApp h2, .stApp h3, .stApp h4,
.stApp button, .stApp input, .stApp select, .stApp textarea,
.stApp [data-testid="stMarkdownContainer"] { font-family: __FONT__; }
.stApp [data-testid="stMain"] p, .stApp [data-testid="stMain"] label, .stApp [data-testid="stMain"] li { color: var(--cu-ink); }
.block-container { padding-top: 1.25rem; padding-bottom: 3rem; max-width: 1420px; }
header[data-testid="stHeader"] { background: transparent; }
#MainMenu, footer { visibility: hidden; }
:focus-visible { outline: 2px solid var(--cu-copper-600); outline-offset: 2px; box-shadow: 0 0 0 4px rgba(176, 78, 42, .20); }
a { color: var(--cu-copper-700); } a:hover { color: var(--cu-copper-600); }

/* ===== کنترل‌های Streamlit با هویت مس (#B04E2A) ===== */
[data-baseweb="tag"] {
    background-color: var(--cu-copper-600) !important;
    color: #FFFFFF !important;
    border-radius: 999px !important;
}
[data-baseweb="tag"] * { color: #FFFFFF !important; }
[data-testid="stCheckbox"] [data-baseweb="checkbox"] > span:first-of-type { border-color: var(--cu-copper-600) !important; }
[data-testid="stCheckbox"] [data-baseweb="checkbox"]:has(input:checked) > span:first-of-type {
    background-color: var(--cu-copper-600) !important;
    border-color: var(--cu-copper-600) !important;
}
[data-testid="stRadio"] [data-baseweb="radio"] > div:first-child { border-color: #97C7E7 !important; }
[data-testid="stRadio"] [data-baseweb="radio"]:has(input:checked) > div:first-child {
    border-color: var(--cu-copper-600) !important;
    background-color: var(--cu-copper-600) !important;
}
[data-testid="stSlider"] [role="slider"] {
    background-color: var(--cu-copper-600) !important;
    border-color: var(--cu-copper-600) !important;
    box-shadow: 0 0 0 3px rgba(176, 78, 42, .18) !important;
}
[data-testid="stSlider"] [data-testid="stSliderThumbValue"] { color: var(--cu-copper-700) !important; font-weight: 800 !important; }
[data-testid="stSlider"] div[data-baseweb="slider"] > div > div > div { background-color: var(--cu-copper-600) !important; }
[data-testid="stNumberInput"] button:hover { background-color: var(--cu-copper-600) !important; color: #FFFFFF !important; }

/* ===== نوار کناری سفید-آسمانی (Sky Sidebar - بدون لگ و بدون اسکرول‌بار) ===== */
[data-testid="stSidebar"] { background: transparent; border: 0; }
[data-testid="stSidebar"] > div:first-child {
    background: rgba(255, 255, 255, 0.97);
    border-radius: 28px;
    margin: 14px;
    height: calc(100vh - 28px);
    overflow: hidden auto;
    position: relative;
    box-shadow: var(--cu-shadow-md);
    border: 1px solid var(--cu-border-glass);
}
/* حذف نوار پیمایش (اسکرول‌بار) در نوار کناری با حفظ امکان اسکرول */
[data-testid="stSidebar"],
[data-testid="stSidebar"] > div:first-child,
[data-testid="stSidebar"] [data-testid="stSidebarContent"],
[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {
    scrollbar-width: none !important;
    -ms-overflow-style: none !important;
}
[data-testid="stSidebar"]::-webkit-scrollbar,
[data-testid="stSidebar"] > div:first-child::-webkit-scrollbar,
[data-testid="stSidebar"] [data-testid="stSidebarContent"]::-webkit-scrollbar,
[data-testid="stSidebar"] [data-testid="stSidebarUserContent"]::-webkit-scrollbar {
    display: none !important;
    width: 0 !important;
    height: 0 !important;
}
/* حذف کامل فلش و نوار بالای لوگو در نوار کناری */
[data-testid="stSidebarHeader"],
[data-testid="stSidebarCollapseButton"],
[data-testid="collapsedControl"] {
    display: none !important;
    height: 0 !important;
    min-height: 0 !important;
    padding: 0 !important;
    margin: 0 !important;
}
[data-testid="stSidebar"] [data-testid="stSidebarContent"],
[data-testid="stSidebar"] [data-testid="stSidebarUserContent"],
[data-testid="stSidebar"] .block-container { padding-top: .75rem !important; background: transparent; }
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p { color: var(--cu-ink); font-weight: 600; }
[data-testid="stSidebar"] [data-testid="stCaptionContainer"],
[data-testid="stSidebar"] [data-testid="stFileUploaderFile"] *,
[data-testid="stSidebar"] [data-testid="stFileUploaderDropzoneInstructions"] * { color: var(--cu-soft); }

/* دکمهٔ لوگوی مجتمع مس سرچشمه (بدون کادر در حالت عادی، هاور و کلیک) */
.st-key-brand_toggle_btn { margin-bottom: .35rem; }
.st-key-brand_toggle_btn button {
    display: flex !important;
    flex-direction: column !important;
    align-items: center !important;
    justify-content: center !important;
    gap: .42rem !important;
    padding: .4rem .3rem .45rem !important;
    min-height: 114px !important;
    border-radius: 0 !important;
    background: transparent !important;
    border: 0 !important;
    box-shadow: none !important;
    outline: none !important;
    text-align: center !important;
}
.st-key-brand_toggle_btn button:hover,
.st-key-brand_toggle_btn button:focus,
.st-key-brand_toggle_btn button:focus-visible,
.st-key-brand_toggle_btn button:active {
    background: transparent !important;
    border: 0 !important;
    box-shadow: none !important;
    outline: none !important;
}
.st-key-brand_toggle_btn button::before {
    content: "";
    width: 76px;
    height: 76px;
    flex-shrink: 0;
    background: url("__LOGO_URI__") center/contain no-repeat;
    filter: drop-shadow(0 4px 10px rgba(176, 78, 42, .20));
    transition: transform .15s ease;
}
.st-key-brand_toggle_btn button:hover::before {
    transform: scale(1.04);
}
.st-key-brand_toggle_btn button p {
    font-size: .82rem !important;
    font-weight: 800 !important;
    color: var(--cu-ink) !important;
    line-height: 1.5 !important;
    margin: 0 !important;
    text-align: center !important;
    white-space: pre-line !important;
}
.st-key-brand_toggle_btn button p::after {
    content: "\\A امور آموزش و توسعه شایستگی";
    font-size: .71rem;
    font-weight: 700;
    color: var(--cu-copper-700);
}

/* دکمه‌های آیکونی نوار جمع‌شده (مینی‌ریل) */
[class*="st-key-rail_btn_"] button {
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    width: 46px !important;
    height: 44px !important;
    min-height: 44px !important;
    margin: 0 auto !important;
    padding: 0 !important;
    border-radius: 14px !important;
    border: 1px solid var(--cu-border) !important;
    background: linear-gradient(155deg, rgba(243, 248, 252, .95) 0%, #FFFFFF 55%, rgba(253, 246, 242, .95) 100%) !important;
    color: var(--cu-copper-600) !important;
    box-shadow: 0 3px 10px rgba(12, 74, 110, .055) !important;
    transition: all .16s ease !important;
}
[class*="st-key-rail_btn_"] button:hover {
    border-color: var(--cu-copper-500) !important;
    background: var(--cu-grad-copper) !important;
    color: #FFFFFF !important;
    box-shadow: 0 6px 16px rgba(176, 78, 42, .26) !important;
    transform: translateY(-1px);
}
[class*="st-key-rail_btn_"] button [data-testid="stIconMaterial"],
[class*="st-key-rail_btn_"] button .stIconMaterial {
    font-size: 1.32rem !important;
    color: var(--cu-copper-600) !important;
    margin: 0 !important;
}
[class*="st-key-rail_btn_"] button:hover [data-testid="stIconMaterial"],
[class*="st-key-rail_btn_"] button:hover .stIconMaterial {
    color: #FFFFFF !important;
}
[class*="st-key-rail_btn_"] button p { display: none !important; }

/* نشان رسمی مجتمع مس سرچشمه رفسنجان در نوار کناری (.cu-brand) */
.brand {
    display: flex; align-items: center; gap: .68rem;
    padding: .5rem .7rem; margin-bottom: .55rem;
    background: linear-gradient(135deg, rgba(243, 248, 252, .95), rgba(253, 246, 242, .95));
    border: 1px solid var(--cu-border);
    border-radius: 999px;
    box-shadow: 0 4px 14px rgba(15, 23, 42, .05);
}
.brand-ico {
    width: 42px; height: 42px; border-radius: 50%;
    background: #FFFFFF;
    border: 1px solid var(--cu-copper-200);
    box-shadow: 0 4px 12px rgba(176, 78, 42, .16);
    display: flex; align-items: center; justify-content: center; flex-shrink: 0; overflow: hidden;
}
.brand-ico img { width: 34px; height: 34px; object-fit: contain; border-radius: 50%; }
.brand-name { display: block; font-weight: 800; font-size: .86rem; color: var(--cu-ink); line-height: 1.45; }
.brand-sub { display: block; font-size: .72rem; font-weight: 600; color: var(--cu-copper-700); }
.stApp .brand .brand-name { color: var(--cu-ink); }
.stApp .brand .brand-sub { color: var(--cu-copper-700); }

.side-title {
    font-size: .76rem; font-weight: 800; color: var(--cu-copper-700);
    margin: .9rem 0 .4rem;
    display: flex; align-items: center; gap: .42rem;
}
.side-title::before {
    content: ""; width: 7px; height: 7px; border-radius: 50%;
    background: var(--cu-copper-500); display: inline-block;
    box-shadow: 0 0 8px rgba(200, 100, 60, .5);
}

/* ===== منوهای آبشاری تمیز با خط جداکننده، آیکون ثابت و فلش چرخان در نوار کناری ===== */
.st-key-sb_menus_shell,
.st-key-sb_menus_shell > div,
.st-key-sb_menus_shell [data-testid="stVerticalBlock"],
.st-key-sb_full_top, .st-key-sb_full_filters, .st-key-sb_full_about {
    gap: 0 !important;
    row-gap: 0 !important;
}
.st-key-sb_menus_shell [data-testid="stElementContainer"] {
    margin: 0 !important;
    padding: 0 !important;
}
[data-testid="stSidebar"] [data-testid="stExpander"] {
    background: transparent !important;
    border: 0 !important;
    border-bottom: 1px solid var(--cu-border) !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    margin: 0 !important;
    padding: .14rem 0 !important;
    overflow: visible;
}
.st-key-sb_full_about [data-testid="stExpander"] {
    border-bottom: 0 !important;
}
[data-testid="stSidebar"] [data-testid="stExpander"] details {
    border: 0 !important;
    background: transparent !important;
}
[data-testid="stSidebar"] [data-testid="stExpander"] summary {
    display: flex !important;
    align-items: center !important;
    gap: .55rem !important;
    padding: .56rem .48rem !important;
    border-radius: 12px !important;
    font-size: .82rem !important;
    font-weight: 800 !important;
    color: var(--cu-ink) !important;
    transition: background .12s ease, color .12s ease !important;
}
[data-testid="stSidebar"] [data-testid="stExpander"] summary:hover {
    background: var(--cu-sky-50) !important;
}
[data-testid="stSidebar"] [data-testid="stExpander"]:has(details[open]) summary {
    background: var(--cu-copper-50) !important;
    color: var(--cu-copper-700) !important;
}
[data-testid="stSidebar"] [data-testid="stExpander"] summary * { color: inherit !important; font-weight: 800; }
/* مخفی‌کردن کامل آیکون/فلش پیش‌فرض Streamlit تا روی هاور هرگز تغییر نکند */
[data-testid="stSidebar"] [data-testid="stExpander"] [data-testid="stExpanderToggleIcon"],
[data-testid="stSidebar"] [data-testid="stExpander"] summary svg,
[data-testid="stSidebar"] [data-testid="stExpander"] summary [data-testid="stIconMaterial"] {
    display: none !important;
}
/* آیکون ثابت هر منو در سمت راست (روی هاور تغییر نمی‌کند) */
[class*="st-key-sb_exp_"] [data-testid="stExpander"] summary::before {
    content: "";
    width: 18px;
    height: 18px;
    flex-shrink: 0;
    background-position: center;
    background-repeat: no-repeat;
    background-size: 18px 18px;
}
.st-key-sb_exp_file summary::before {
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23B04E2A' stroke-width='2.1' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4'/%3E%3Cpolyline points='17 8 12 3 7 8'/%3E%3Cline x1='12' y1='3' x2='12' y2='15'/%3E%3C/svg%3E");
}
.st-key-sb_exp_time summary::before {
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23B04E2A' stroke-width='2.1' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='3' y='4' width='18' height='18' rx='2'/%3E%3Cline x1='16' y1='2' x2='16' y2='6'/%3E%3Cline x1='8' y1='2' x2='8' y2='6'/%3E%3Cline x1='3' y1='10' x2='21' y2='10'/%3E%3C/svg%3E");
}
.st-key-sb_exp_sort summary::before {
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23B04E2A' stroke-width='2.1' stroke-linecap='round' stroke-linejoin='round'%3E%3Cline x1='4' y1='6' x2='20' y2='6'/%3E%3Cline x1='4' y1='12' x2='15' y2='12'/%3E%3Cline x1='4' y1='18' x2='10' y2='18'/%3E%3C/svg%3E");
}
.st-key-sb_exp_creators summary::before {
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23B04E2A' stroke-width='2.1' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2'/%3E%3Ccircle cx='8.5' cy='7' r='4'/%3E%3Cpolyline points='17 11 19 13 23 9'/%3E%3C/svg%3E");
}
.st-key-sb_exp_scope summary::before {
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23B04E2A' stroke-width='2.1' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2'/%3E%3Ccircle cx='9' cy='7' r='4'/%3E%3Cpath d='M23 21v-2a4 4 0 0 0-3-3.87'/%3E%3Cpath d='M16 3.13a4 4 0 0 1 0 7.75'/%3E%3C/svg%3E");
}
.st-key-sb_exp_org summary::before {
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23B04E2A' stroke-width='2.1' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='4' y='2' width='16' height='20' rx='2'/%3E%3Cpath d='M9 22v-4h6v4'/%3E%3Cpath d='M8 6h.01M16 6h.01M12 6h.01M8 10h.01M16 10h.01M12 10h.01M8 14h.01M16 14h.01M12 14h.01'/%3E%3C/svg%3E");
}
.st-key-sb_exp_adv summary::before {
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23B04E2A' stroke-width='2.1' stroke-linecap='round' stroke-linejoin='round'%3E%3Cline x1='4' y1='21' x2='4' y2='14'/%3E%3Cline x1='4' y1='10' x2='4' y2='3'/%3E%3Cline x1='12' y1='21' x2='12' y2='12'/%3E%3Cline x1='12' y1='8' x2='12' y2='3'/%3E%3Cline x1='20' y1='21' x2='20' y2='16'/%3E%3Cline x1='20' y1='12' x2='20' y2='3'/%3E%3Cline x1='1' y1='14' x2='7' y2='14'/%3E%3Cline x1='9' y1='8' x2='15' y2='8'/%3E%3Cline x1='17' y1='16' x2='23' y2='16'/%3E%3C/svg%3E");
}
.st-key-sb_exp_pers summary::before {
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23B04E2A' stroke-width='2.1' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='3' y='4' width='18' height='16' rx='2'/%3E%3Ccircle cx='9' cy='10' r='2'/%3E%3Cpath d='M15 8h2M15 12h2M7 16h10'/%3E%3C/svg%3E");
}
.st-key-sb_exp_about summary::before {
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23B04E2A' stroke-width='2.1' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cline x1='12' y1='16' x2='12' y2='12'/%3E%3Cline x1='12' y1='8' x2='12.01' y2='8'/%3E%3C/svg%3E");
}
/* فلش چرخان در سمت چپ (بسته: چپ / باز: رو به پایین) */
[data-testid="stSidebar"] [data-testid="stExpander"] summary::after {
    content: "";
    width: 7px;
    height: 7px;
    margin-inline-start: auto;
    margin-inline-end: .25rem;
    border-left: 2px solid var(--cu-muted);
    border-bottom: 2px solid var(--cu-muted);
    transform: rotate(45deg);
    transition: transform .15s ease, border-color .15s ease;
    flex-shrink: 0;
}
[data-testid="stSidebar"] [data-testid="stExpander"] details[open] > summary::after {
    border-color: var(--cu-copper-600);
    transform: rotate(-45deg) translateY(-2px);
}
[data-testid="stSidebar"] [data-testid="stExpander"] [data-testid="stExpanderDetails"] {
    padding: .42rem .3rem .65rem !important;
    border-top: 0 !important;
}
[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] {
    background: var(--cu-sky-50);
    border: 1px solid var(--cu-border);
    border-radius: 14px;
}
.about-box {
    background: linear-gradient(145deg, var(--cu-sky-50) 0%, #FFFFFF 55%, var(--cu-copper-50) 100%);
    border: 1px solid var(--cu-border);
    border-radius: 14px;
    padding: .75rem .82rem;
    font-size: .76rem;
    font-weight: 600;
    line-height: 1.85;
    color: var(--cu-soft);
}
[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] button {
    background: var(--cu-ink);
    color: #FFFFFF;
    border-radius: 999px;
    border: 0;
    box-shadow: 0 4px 12px rgba(24, 24, 27, .18);
    font-weight: 700;
}
[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] button:hover { background: var(--cu-copper-600); }
[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] button * { color: #FFFFFF; }

/* ===== باکس مدرن آپلود فایل اکسل در نوار کناری ===== */
.st-key-upload_box_wrap {
    background: linear-gradient(155deg, #F3F8FC 0%, #FFFFFF 52%, #FDF6F2 100%);
    border: 1.5px dashed var(--cu-sky-300);
    border-radius: 22px;
    padding: .8rem .78rem .7rem;
    box-shadow: 0 8px 22px rgba(12, 74, 110, 0.065);
    transition: border-color .2s ease, box-shadow .2s ease, transform .2s ease;
    margin-bottom: .35rem;
}
.st-key-upload_box_wrap:hover {
    border-color: var(--cu-copper-500);
    box-shadow: 0 10px 26px rgba(176, 78, 42, 0.13);
}
.upload-head {
    display: flex; align-items: center; gap: .6rem;
    margin-bottom: .25rem;
}
.upload-head-ico {
    width: 38px; height: 38px; border-radius: 13px; flex-shrink: 0;
    background: var(--cu-grad-copper);
    color: #FFFFFF;
    display: flex; align-items: center; justify-content: center;
    box-shadow: 0 6px 14px rgba(176, 78, 42, .26);
}
.upload-head-meta { flex: 1; min-width: 0; }
.upload-head-title {
    display: block; font-size: .84rem; font-weight: 800; color: var(--cu-ink); line-height: 1.35;
}
.upload-head-sub {
    display: block; font-size: .7rem; font-weight: 600; color: var(--cu-muted); line-height: 1.35;
}
.upload-head-ext {
    font-size: .64rem; font-weight: 800; letter-spacing: .02em; direction: ltr;
    padding: .16rem .48rem; border-radius: 999px;
    background: var(--cu-sky-100); color: var(--cu-sky-900); border: 1px solid var(--cu-sky-200);
}
.st-key-main_file_upload [data-testid="stFileUploaderDropzone"] {
    background: rgba(255, 255, 255, 0.78) !important;
    border: 1px solid var(--cu-border) !important;
    border-radius: 15px !important;
    padding: .65rem .6rem !important;
}
.st-key-main_file_upload [data-testid="stFileUploaderDropzone"] button {
    background: var(--cu-grad-copper) !important;
    color: #FFFFFF !important;
    border-radius: 999px !important;
    box-shadow: 0 5px 14px rgba(176, 78, 42, .25) !important;
    font-size: .76rem !important;
    padding: .3rem .95rem !important;
}
.st-key-main_file_upload [data-testid="stFileUploaderDropzone"] button:hover {
    filter: brightness(1.06);
}
.st-key-main_file_upload [data-testid="stFileUploaderFile"] {
    background: #FFFFFF !important;
    border: 1px solid var(--cu-copper-200) !important;
    border-radius: 14px !important;
    padding: .35rem .55rem !important;
    margin-top: .35rem !important;
    box-shadow: 0 3px 10px rgba(176, 78, 42, .08) !important;
}

/* ===== کارت‌های دراز و باریک مبنای تاریخ (یک گزینه در هر ردیف) ===== */
.st-key-basis_cards_wrap {
    display: flex; flex-direction: column; gap: .32rem;
    margin-bottom: .35rem;
}
[class*="st-key-basis_card_"] button {
    display: flex !important;
    flex-direction: row !important;
    align-items: center !important;
    justify-content: flex-start !important;
    gap: .55rem !important;
    min-height: 40px !important;
    padding: .42rem .82rem !important;
    border-radius: 13px !important;
    border: 1px solid var(--cu-border) !important;
    background: linear-gradient(135deg, #FFFFFF 0%, var(--cu-sky-50) 100%) !important;
    color: var(--cu-ink) !important;
    box-shadow: 0 2px 8px rgba(24, 39, 75, .045) !important;
    transition: transform .15s ease, box-shadow .15s ease, border-color .15s ease, background .15s ease !important;
}
[class*="st-key-basis_card_"] button:hover {
    transform: translateX(-2px);
    border-color: var(--cu-copper-400) !important;
    background: var(--cu-copper-50) !important;
    box-shadow: 0 5px 14px rgba(176, 78, 42, .11) !important;
}
[class*="st-key-basis_card_"] button [data-testid="stIconMaterial"],
[class*="st-key-basis_card_"] button .stIconMaterial {
    font-size: 1.15rem !important;
    color: var(--cu-copper-600) !important;
    margin: 0 !important;
}
[class*="st-key-basis_card_"] button p {
    font-size: .8rem !important;
    font-weight: 700 !important;
    margin: 0 !important;
    line-height: 1.3 !important;
    text-align: right !important;
    white-space: nowrap !important;
}
[class*="st-key-basis_card_"] button[kind="primary"],
[class*="st-key-basis_card_"] button[data-testid="stBaseButton-primary"] {
    background: var(--cu-grad-copper) !important;
    border: 1px solid rgba(255, 255, 255, .28) !important;
    color: #FFFFFF !important;
    box-shadow: 0 6px 15px rgba(176, 78, 42, .26) !important;
}
[class*="st-key-basis_card_"] button[kind="primary"] *,
[class*="st-key-basis_card_"] button[data-testid="stBaseButton-primary"] *,
[class*="st-key-basis_card_"] button[kind="primary"] [data-testid="stIconMaterial"],
[class*="st-key-basis_card_"] button[data-testid="stBaseButton-primary"] [data-testid="stIconMaterial"] {
    color: #FFFFFF !important;
}

/* ===== انتخابگر مدرن شرکت‌کنندگان (کارت‌های دراز و باریک، هر ردیف یکی) ===== */
.st-key-scope_cards_wrap {
    background: var(--cu-sky-50);
    border: 1px solid var(--cu-border);
    border-radius: 17px;
    padding: .45rem .45rem .38rem;
    margin-top: .25rem;
}
.scope-label {
    font-size: .74rem; font-weight: 700; color: var(--cu-soft);
    margin: .05rem .3rem .25rem;
    display: flex; align-items: center; justify-content: space-between;
}
.scope-sub {
    font-size: .69rem; font-weight: 600; color: var(--cu-sky-700);
    margin: .22rem .3rem .05rem;
    text-align: right;
}
[class*="st-key-scope_pill_"] button {
    display: flex !important;
    flex-direction: row !important;
    align-items: center !important;
    justify-content: flex-start !important;
    gap: .55rem !important;
    min-height: 38px !important;
    padding: .38rem .78rem !important;
    border-radius: 12px !important;
    border: 1px solid var(--cu-border) !important;
    background: rgba(255, 255, 255, .86) !important;
    color: var(--cu-soft) !important;
    box-shadow: 0 1px 4px rgba(24, 39, 75, .035) !important;
    transition: all .15s ease !important;
}
[class*="st-key-scope_pill_"] button:hover {
    transform: translateX(-2px);
    background: #FFFFFF !important;
    border-color: var(--cu-sky-300) !important;
    color: var(--cu-ink) !important;
}
[class*="st-key-scope_pill_"] button [data-testid="stIconMaterial"],
[class*="st-key-scope_pill_"] button .stIconMaterial {
    font-size: 1.1rem !important;
    color: var(--cu-sky-600) !important;
    margin: 0 !important;
}
[class*="st-key-scope_pill_"] button p {
    font-size: .79rem !important;
    font-weight: 700 !important;
    margin: 0 !important;
    line-height: 1.3 !important;
    text-align: right !important;
    white-space: nowrap !important;
}
[class*="st-key-scope_pill_"] button[kind="primary"],
[class*="st-key-scope_pill_"] button[data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, #2A669E 0%, #0C4A6E 100%) !important;
    border: 1px solid rgba(255, 255, 255, .24) !important;
    color: #FFFFFF !important;
    box-shadow: 0 5px 14px rgba(12, 74, 110, .24) !important;
}
[class*="st-key-scope_pill_"] button[kind="primary"] *,
[class*="st-key-scope_pill_"] button[data-testid="stBaseButton-primary"] *,
[class*="st-key-scope_pill_"] button[kind="primary"] [data-testid="stIconMaterial"],
[class*="st-key-scope_pill_"] button[data-testid="stBaseButton-primary"] [data-testid="stIconMaterial"] {
    color: #FFFFFF !important;
}

/* ===== دو تب انتخاب حوزه در بخش «ایجاد کنندگان» (حوزه سرچشمه / دیگر حوزه‌ها) ===== */
.st-key-creator_tabs_wrap {
    background: var(--cu-sky-50);
    border: 1px solid var(--cu-border);
    border-radius: 15px;
    padding: .28rem;
    margin-bottom: .45rem;
}
.st-key-creator_tabs_wrap [data-testid="stHorizontalBlock"] {
    gap: .28rem !important;
}
[class*="st-key-creator_tab_"] button {
    min-height: 36px !important;
    padding: .28rem .4rem !important;
    border-radius: 11px !important;
    border: 1px solid transparent !important;
    background: transparent !important;
    color: var(--cu-soft) !important;
    box-shadow: none !important;
    transition: all .15s ease !important;
}
[class*="st-key-creator_tab_"] button:hover {
    background: rgba(255, 255, 255, .9) !important;
    color: var(--cu-copper-700) !important;
    border-color: var(--cu-copper-200) !important;
}
[class*="st-key-creator_tab_"] button p {
    font-size: .75rem !important;
    font-weight: 700 !important;
    margin: 0 !important;
    white-space: nowrap !important;
}
[class*="st-key-creator_tab_"] button[kind="primary"],
[class*="st-key-creator_tab_"] button[data-testid="stBaseButton-primary"] {
    background: var(--cu-grad-copper) !important;
    border: 1px solid rgba(255, 255, 255, .25) !important;
    color: #FFFFFF !important;
    box-shadow: 0 4px 11px rgba(176, 78, 42, .25) !important;
}
[class*="st-key-creator_tab_"] button[kind="primary"] *,
[class*="st-key-creator_tab_"] button[data-testid="stBaseButton-primary"] * {
    color: #FFFFFF !important;
}
.st-key-creator_all_btn button {
    min-height: 32px !important;
    padding: .2rem .6rem !important;
    border-radius: 10px !important;
    font-size: .74rem !important;
    margin-top: .2rem !important;
}
[data-testid="stSidebar"] [data-baseweb="input"],
[data-testid="stSidebar"] [data-baseweb="select"] > div,
[data-testid="stSidebar"] [data-baseweb="base-input"] {
    background: #FFFFFF;
    border-radius: 13px;
    border: 1px solid var(--cu-border);
}
[data-testid="stSidebar"] [data-baseweb="select"] *,
[data-testid="stSidebar"] input { color: var(--cu-ink); }

/* ===== سربرگ «آسمان و مس» (الهام‌گرفته از .cu-hero-sky و عکس معدن سرچشمه) ===== */
.hero {
    background:
        linear-gradient(255deg, rgba(12, 74, 110, 0.90) 0%, rgba(42, 102, 158, 0.80) 48%, rgba(102, 166, 218, 0.58) 100%),
        url("https://training.nicico.ir/uploads/42/html/assets/images/sarcheshmeh-mine-bg.jpg") center/cover no-repeat;
    color: #FFFFFF;
    border-radius: 30px;
    padding: 1.65rem 1.95rem;
    margin-bottom: 1.1rem;
    position: relative;
    overflow: hidden;
    box-shadow: var(--cu-shadow-md);
    border: 1px solid rgba(255, 255, 255, 0.85);
}
.hero > * { position: relative; }
.hero-badge {
    display: inline-flex; align-items: center; gap: .45rem;
    background: rgba(255, 255, 255, 0.84);
    backdrop-filter: blur(10px);
    border: 1px solid #FFFFFF;
    border-radius: 999px;
    padding: .22rem .85rem;
    font-size: .74rem; font-weight: 700; color: var(--cu-copper-800);
    margin-bottom: .55rem;
}
.hero-badge::before {
    content: ""; width: 7px; height: 7px; border-radius: 50%;
    background: var(--cu-copper-500); box-shadow: 0 0 0 3px rgba(200, 100, 60, .22);
}
.stApp .hero h1, .hero h1 {
    font-family: __TITR__; font-size: 1.9rem; font-weight: 900;
    margin: 0; padding: 0; line-height: 1.5; color: #FFFFFF;
    text-shadow: 0 2px 14px rgba(15, 35, 60, .35);
}
.stApp .hero p, .hero p {
    color: rgba(255, 255, 255, .94);
    margin: .2rem 0 0; font-size: .88rem; font-weight: 500;
    text-shadow: 0 1px 8px rgba(15, 35, 60, .25);
}
.chips { display: flex; flex-wrap: wrap; gap: .5rem; margin-top: 1rem; }
.chip {
    background: var(--cu-grad-copper);
    color: #FFFFFF;
    border-radius: 999px;
    padding: .28rem .95rem;
    font-size: .78rem; font-weight: 700;
    box-shadow: 0 4px 12px rgba(176, 78, 42, .30);
    border: 1px solid rgba(255, 255, 255, .22);
}
.chip.muted {
    background: rgba(255, 255, 255, 0.88);
    backdrop-filter: blur(8px);
    color: var(--cu-ink);
    font-weight: 600;
    border: 1px solid #FFFFFF;
    box-shadow: 0 4px 12px rgba(15, 23, 42, .06);
}
.chip.warn {
    background: var(--cu-copper-50);
    color: var(--cu-copper-700);
    border: 1px solid var(--cu-copper-200);
    font-weight: 700;
}

/* ===== کارت‌های شاخص شیشه‌ای (.cu-glass-card و .cu-glass-copper) ===== */
.kpi {
    background: var(--cu-card);
    backdrop-filter: blur(12px);
    border-radius: 24px;
    padding: 1.15rem 1.25rem 1.05rem;
    margin-bottom: .9rem;
    position: relative;
    overflow: hidden;
    min-height: 136px;
    box-shadow: var(--cu-shadow);
    border: 1px solid var(--cu-border-glass);
    transition: transform .18s ease, box-shadow .18s ease, border-color .18s ease;
}
.kpi:hover { transform: translateY(-2px); box-shadow: var(--cu-shadow-md); border-color: rgba(200, 100, 60, .42); }
.kpi-ico {
    width: 42px; height: 42px; border-radius: 14px;
    display: flex; align-items: center; justify-content: center;
    margin-bottom: .6rem;
    background: var(--cu-grad-icon);
    border: 1px solid var(--cu-border);
    color: var(--cu-copper-600);
}
.kpi-label { color: var(--cu-muted); font-size: .82rem; font-weight: 600; }
.kpi-value {
    font-family: __TITR__; font-size: clamp(1.3rem, 2.05vw, 2.05rem);
    font-weight: 900; line-height: 1.35; margin-top: .08rem;
    font-variant-numeric: tabular-nums; white-space: nowrap; color: var(--cu-ink);
}
.kpi-hint { color: var(--cu-sky-700); font-size: .76rem; font-weight: 600; min-height: 1rem; margin-top: .14rem; }

.kpi.good .kpi-ico { background: var(--cu-sky-100); border-color: var(--cu-sky-200); color: var(--cu-sky-700); }
.kpi.good .kpi-value { color: #0F766E; }
.kpi.bad .kpi-ico { background: var(--cu-copper-100); border-color: var(--cu-copper-200); color: #B42318; }
.kpi.bad .kpi-value { color: #B42318; }
.kpi.bad .kpi-hint { color: var(--cu-copper-700); }

/* کارت شاخص اصلی شیشه‌ای مسی (.cu-glass-copper) */
.kpi.accent {
    background: linear-gradient(135deg, rgba(200, 100, 60, 0.95) 0%, rgba(176, 78, 42, 0.96) 52%, rgba(122, 51, 30, 0.97) 100%);
    box-shadow: var(--cu-shadow-copper);
    border: 1px solid rgba(255, 255, 255, .28);
}
.kpi.accent::before {
    content: ""; position: absolute; top: -55px; inset-inline-start: -35px;
    width: 165px; height: 165px; border-radius: 50%;
    background: rgba(255, 255, 255, .16); filter: blur(24px);
}
.kpi.accent > * { position: relative; }
.kpi.accent .kpi-label { color: rgba(255, 255, 255, .90); }
.kpi.accent .kpi-value { color: #FFFFFF; }
.kpi.accent .kpi-hint { color: var(--cu-copper-100); font-weight: 600; }
.kpi.accent .kpi-ico { background: rgba(255, 255, 255, .20); border-color: rgba(255, 255, 255, .28); color: #FFFFFF; }

/* ===== کارت‌های محتوا (.cu-course-card / .cu-dash-card-box) ===== */
div[data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stMain"] [data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .card-title) {
    border-radius: 26px !important;
    border: 1px solid var(--cu-border-glass) !important;
    background: var(--cu-card) !important;
    backdrop-filter: blur(10px);
    box-shadow: var(--cu-shadow) !important;
    padding: 1.05rem 1.25rem !important;
    margin-bottom: .5rem;
}
.card-title { font-size: 1.04rem; font-weight: 800; color: var(--cu-ink); margin: .08rem 0 0; }
.card-desc { color: var(--cu-muted); font-size: .81rem; margin: .12rem 0 1.05rem; }
[data-testid="stVegaLiteChart"] { padding-top: .35rem; }

/* ===== میله‌های پیشرفت افقی مسی-آسمانی ===== */
.hbars { display: flex; flex-direction: column; gap: .92rem; padding: .2rem 0 .45rem; }
.hb-top { display: flex; justify-content: space-between; align-items: baseline; gap: 1rem; font-size: .88rem; }
.hb-label { color: var(--cu-ink); font-weight: 600; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.hb-val { font-weight: 800; color: var(--cu-copper-700); font-variant-numeric: tabular-nums; direction: ltr; }
.hb-track { height: 9px; background: var(--cu-sky-100); border-radius: 999px; margin-top: .36rem; overflow: hidden; }
.hb-fill { height: 100%; background: var(--cu-grad-copper); border-radius: 999px; }

/* ===== نوار تب‌ها به سبک .cu-nav-pill (کپسول شیشه‌ای سفید + تب فعال مسی #B04E2A) ===== */
[data-testid="stTabs"] [role="tablist"],
div[data-baseweb="tab-list"] {
    gap: .22rem !important;
    border: 1px solid #FFFFFF !important;
    flex-wrap: wrap !important;
    background: rgba(255, 255, 255, 0.88) !important;
    backdrop-filter: blur(12px) !important;
    border-radius: 22px !important;
    padding: .38rem .45rem !important;
    margin-bottom: .95rem !important;
    box-shadow: 0 4px 16px rgba(15, 23, 42, .06) !important;
}
[data-testid="stTabs"] [data-testid="stTab"],
[data-testid="stTabs"] [role="tab"],
button[data-baseweb="tab"] {
    height: 36px !important;
    padding: 0 .78rem !important;
    font-size: .82rem !important;
    font-weight: 700 !important;
    border-radius: 999px !important;
    background: transparent !important;
    color: var(--cu-soft) !important;
    border: 0 !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    cursor: pointer !important;
    transition: all .16s ease !important;
}
[data-testid="stTabs"] [data-testid="stTab"]:hover,
[data-testid="stTabs"] [role="tab"]:hover,
button[data-baseweb="tab"]:hover {
    background: var(--cu-copper-50) !important;
    color: var(--cu-copper-700) !important;
}
[data-testid="stTabs"] [data-testid="stTab"][aria-selected="true"],
[data-testid="stTabs"] [role="tab"][aria-selected="true"],
button[data-baseweb="tab"][aria-selected="true"] {
    background: var(--cu-grad-copper) !important;
    color: #FFFFFF !important;
    box-shadow: 0 4px 12px rgba(176, 78, 42, .28) !important;
}
[data-testid="stTabs"] [data-testid="stTab"][aria-selected="true"] *,
[data-testid="stTabs"] [role="tab"][aria-selected="true"] *,
button[data-baseweb="tab"][aria-selected="true"] * { color: #FFFFFF !important; }
[data-testid="stTabs"] [data-testid="stTab"] > div:last-child:empty,
div[data-baseweb="tab-highlight"], div[data-baseweb="tab-border"] { display: none !important; }

/* ===== دکمه‌ها، ورودی‌ها، اکاردئون‌ها و جداول مدرن ===== */
.stButton > button, .stDownloadButton > button {
    border-radius: 999px;
    font-weight: 700;
    padding: .5rem 1.45rem;
    background: #FFFFFF;
    color: var(--cu-ink);
    border: 1px solid var(--cu-border);
    box-shadow: 0 4px 12px rgba(15, 23, 42, .05);
    transition: all .16s ease;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    border-color: var(--cu-copper-400);
    background: var(--cu-copper-50);
    color: var(--cu-copper-700);
}
.stDownloadButton > button { background: var(--cu-sky-100); color: var(--cu-sky-900); border-color: var(--cu-sky-200); }
.stButton > button[kind="primary"], .stDownloadButton > button[kind="primary"] {
    background: var(--cu-grad-copper);
    border: 0;
    color: #FFFFFF;
    box-shadow: 0 8px 18px rgba(176, 78, 42, .28);
}
.stButton > button[kind="primary"]:hover, .stDownloadButton > button[kind="primary"]:hover {
    filter: brightness(1.05);
    color: #FFFFFF;
}

[data-testid="stMain"] [data-baseweb="select"] > div,
[data-testid="stMain"] [data-baseweb="input"],
[data-testid="stMain"] [data-baseweb="base-input"] {
    background: var(--cu-sky-50);
    border-radius: 14px;
    border: 1px solid var(--cu-border);
}
[data-testid="stMain"] [data-testid="stExpander"] {
    border-radius: 20px;
    border: 1px solid var(--cu-border);
    background: #FFFFFF;
    box-shadow: 0 4px 14px rgba(15, 23, 42, .04);
    margin-top: .45rem;
}
[data-testid="stMain"] [data-testid="stFileUploaderDropzone"] {
    background: var(--cu-sky-50);
    border: 1.5px dashed var(--cu-sky-300);
    border-radius: 20px;
}
[data-testid="stMain"] [data-testid="stFileUploaderDropzone"] button {
    background: var(--cu-ink);
    color: #FFFFFF;
    border-radius: 999px;
    border: 0;
    font-weight: 700;
}
[data-testid="stMain"] [data-testid="stFileUploaderDropzone"] button:hover { background: var(--cu-copper-600); }
[data-testid="stMain"] [data-testid="stFileUploaderDropzone"] button * { color: #FFFFFF; }

/* طراحی مدرن جدول‌ها هماهنگ با آسمان و مس */
[data-testid="stDataFrame"] {
    border-radius: 20px !important;
    overflow: hidden !important;
    border: 1px solid var(--cu-border-glass) !important;
    box-shadow: 0 6px 20px rgba(24, 39, 75, 0.055) !important;
    background: #FFFFFF !important;
    margin-top: .25rem;
}
[data-testid="stDataFrame"] > div { border-radius: 20px !important; }
[data-testid="stDataFrame"] [role="columnheader"],
[data-testid="stDataFrame"] th {
    background-color: var(--cu-sky-50) !important;
    color: var(--cu-copper-700) !important;
    font-weight: 800 !important;
}
[data-testid="stAlert"] { border-radius: 18px; border: 1px solid var(--cu-border); }

/* ===== حالت اولیه ===== */
.empty {
    background: var(--cu-card);
    border-radius: 28px;
    padding: 2rem 2.3rem;
    box-shadow: var(--cu-shadow);
    border: 1px solid var(--cu-border-glass);
}
.empty h3 { margin: 0 0 .6rem; font-size: 1.2rem; font-weight: 800; color: var(--cu-ink); }
.empty ol { color: var(--cu-soft); line-height: 2.15; margin: 0; padding-inline-start: 1.2rem; }

/* ===== کارت‌های حلقه‌ای شیشه‌ای ===== */
.ring-card {
    background: var(--cu-card);
    border-radius: 24px;
    padding: 1.15rem 1.3rem;
    border: 1px solid var(--cu-border-glass);
    box-shadow: var(--cu-shadow);
    display: flex; align-items: center; gap: 1.15rem;
    min-height: 128px; margin-bottom: .85rem;
}
.ring-wrap { position: relative; width: 90px; height: 90px; flex-shrink: 0; display: flex; align-items: center; justify-content: center; }
.ring-wrap svg { transform: rotate(-90deg); width: 90px; height: 90px; }
.ring-center {
    position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center;
    font-family: __TITR__; font-size: 1.04rem; font-weight: 800; color: var(--cu-ink); direction: ltr;
}
.ring-meta { flex: 1; min-width: 0; }
.ring-title { font-size: .96rem; font-weight: 800; color: var(--cu-ink); line-height: 1.45; }
.ring-sub { font-size: .78rem; color: var(--cu-muted); margin-top: .14rem; }
.ring-detail { font-size: .8rem; color: var(--cu-soft); margin-top: .42rem; font-weight: 700; }
.ring-badge { display: inline-block; margin-top: .45rem; padding: .18rem .72rem; border-radius: 999px; font-size: .73rem; font-weight: 700; }

/* ===== کارت‌های سکو (برترین‌ها) ===== */
.pod-card {
    background: var(--cu-card);
    border-radius: 24px;
    padding: 1.05rem 1.2rem;
    border: 1px solid var(--cu-border-glass);
    border-top: 4px solid var(--cu-copper-600);
    box-shadow: var(--cu-shadow);
    margin-bottom: .85rem; position: relative;
}
.pod-top { display: flex; align-items: center; justify-content: space-between; gap: .5rem; margin-bottom: .5rem; }
.pod-rank {
    font-size: .75rem; font-weight: 800; padding: .18rem .68rem; border-radius: 999px;
    background: var(--cu-copper-50); color: var(--cu-copper-700); border: 1px solid var(--cu-copper-200);
}
.pod-tag { font-size: .72rem; font-weight: 700; padding: .16rem .62rem; border-radius: 999px; }
.pod-name { font-size: .98rem; font-weight: 800; color: var(--cu-ink); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.pod-val { font-family: __TITR__; font-size: 1.55rem; font-weight: 900; line-height: 1.35; margin: .25rem 0 .1rem; font-variant-numeric: tabular-nums; }
.pod-sub { font-size: .75rem; color: var(--cu-muted); display: flex; flex-wrap: wrap; gap: .5rem; margin-top: .45rem; }
.pod-sub span { background: var(--cu-sky-50); padding: .16rem .58rem; border-radius: 9px; color: var(--cu-soft); font-weight: 600; border: 1px solid var(--cu-border); }

/* ===== نوار آمار فشرده ===== */
.mini-strip { display: flex; flex-wrap: wrap; gap: .55rem; margin: .35rem 0 .9rem; }
.mini-pill {
    background: var(--cu-sky-50);
    border: 1px solid var(--cu-border);
    border-radius: 12px;
    padding: .42rem .85rem;
    font-size: .8rem; color: var(--cu-soft);
}
.mini-pill strong { color: var(--cu-copper-700); font-weight: 800; margin-inline-start: .25rem; }
</style>
""".replace("__FONT__", FONT).replace("__TITR__", TITR).replace("__LOGO_URI__", LOGO_DATA_URI)

RTL_CSS = """
<style>
html, body, .stApp { direction: rtl; }
.stApp [data-testid="stMarkdownContainer"], .stApp label, .stApp p { text-align: right; }
[data-testid="stDataFrame"], [data-testid="stVegaLiteChart"], input { direction: ltr; }
input { text-align: left; }
</style>
"""

SIDEBAR_MINI_CSS = """
<style>
[data-testid="stSidebar"] {
    width: 96px !important;
    min-width: 96px !important;
    max-width: 96px !important;
}
[data-testid="stSidebar"] > div:first-child {
    width: 72px !important;
    min-width: 72px !important;
    max-width: 72px !important;
    margin: 14px 12px !important;
    border-radius: 24px !important;
}
[data-testid="stSidebar"] [data-testid="stSidebarContent"],
[data-testid="stSidebar"] [data-testid="stSidebarUserContent"],
[data-testid="stSidebar"] .block-container {
    padding-left: .28rem !important;
    padding-right: .28rem !important;
}
[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] {
    display: none !important;
}
.st-key-sb_menus_shell, .st-key-sb_full_top, .st-key-sb_full_filters, .st-key-sb_full_about {
    display: none !important;
}
.st-key-brand_toggle_btn button {
    justify-content: center !important;
    width: 54px !important;
    height: 54px !important;
    min-height: 54px !important;
    margin: 0 auto !important;
    padding: 0 !important;
    border-radius: 0 !important;
    background: transparent !important;
    border: 0 !important;
    box-shadow: none !important;
    outline: none !important;
}
.st-key-brand_toggle_btn button::before {
    width: 42px !important;
    height: 42px !important;
}
.st-key-brand_toggle_btn button [data-testid="stMarkdownContainer"],
.st-key-brand_toggle_btn button p {
    display: none !important;
}
</style>
"""

BRAND_HTML = (
    '<div class="brand"><div class="brand-ico">'
    f'<img src="{LOGO_DATA_URI}" alt="لوگوی آموزش مس سرچشمه" '
    'onerror="this.style.display=\'none\'">'
    '</div>'
    '<div><span class="brand-name">مجتمع مس سرچشمه رفسنجان</span><span class="brand-sub">امور آموزش و توسعه شایستگی</span></div></div>'
)


# ----------------------------------------------------------------------------
# اجزای رابط
# ----------------------------------------------------------------------------
def esc(x):
    return html.escape(str(x))


def side_title(text):
    st.markdown(f'<div class="side-title">{esc(text)}</div>', unsafe_allow_html=True)


def upload_box_header():
    ico = (
        '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/>'
        '<polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>'
    )
    st.markdown(
        f'<div class="upload-head"><div class="upload-head-ico">{ico}</div>'
        '<div class="upload-head-meta">'
        '<span class="upload-head-title">بارگذاری فایل اکسل</span>'
        '<span class="upload-head-sub">ریز حضور یا گزارش کلاس‌ها</span>'
        '</div><span class="upload-head-ext">XLSX</span></div>',
        unsafe_allow_html=True,
    )


def card_title(title, desc=""):
    st.markdown(f'<div class="card-title">{esc(title)}</div><div class="card-desc">{esc(desc)}</div>', unsafe_allow_html=True)


def kpi_row(items):
    """items: فهرست (برچسب، مقدار، توضیح کوتاه، تُن) یا (برچسب، مقدار، توضیح کوتاه، تُن، نام آیکون)."""
    for col, item in zip(st.columns(len(items)), items):
        label, value, hint, tone = item[:4]
        icon_name = item[4] if len(item) > 4 else None
        svg = _pick_kpi_icon(label, tone, icon_name)
        col.markdown(
            f'<div class="kpi {tone}"><div class="kpi-ico">{svg}</div><div class="kpi-label">{esc(label)}</div>'
            f'<div class="kpi-value">{esc(value)}</div><div class="kpi-hint">{esc(hint)}</div></div>',
            unsafe_allow_html=True,
        )


def hero(subtitle, chips=(), filename=None, sheet=None):
    chips_html = "".join(f'<span class="chip {kind}">{esc(text)}</span>' for text, kind in chips)
    if filename:
        subtitle_html = f'فایل: <bdi dir="ltr">{esc(filename)}</bdi>' + (f' · شیت «{esc(sheet)}»' if sheet else "")
    else:
        subtitle_html = esc(subtitle)
    st.markdown(
        f'<div class="hero">'
        f'<div class="hero-badge">امور آموزش و توسعه شایستگی · مجتمع مس سرچشمه</div>'
        f'<h1>داشبورد تحلیل آموزش</h1><p>{subtitle_html}</p>'
        f'<div class="chips">{chips_html}</div></div>',
        unsafe_allow_html=True,
    )


def show_chart(chart):
    try:
        chart = chart.properties(background="transparent").configure(background="transparent")
    except Exception:  # noqa: BLE001
        pass
    for kwargs in ({"use_container_width": True, "theme": None}, {"theme": None}, {}):
        try:
            st.altair_chart(chart, **kwargs)
            return
        except TypeError:
            continue


def _fmt_value(v, fmt):
    try:
        return format(float(v), fmt)
    except (TypeError, ValueError):
        return str(v)


def bar(frame, label, value, title, horizontal=True, sort_by_value=True, fmt=",.0f", color=None):
    """نمودار میله‌ای هماهنگ با آسمان و مس."""
    if frame is None or frame.empty:
        st.caption("داده‌ای برای نمایش نیست.")
        return
    data = frame[[label, value]].rename(columns={label: "label", value: "value"}).copy()
    data["value"] = data["value"].astype(float)
    if horizontal:
        if sort_by_value:
            data = data.sort_values("value", ascending=False)
        vmax = float(data["value"].max() or 0) or 1.0
        fill_style = f"background:{color}" if color else "background:linear-gradient(90deg,#923D22,#C8643C,#E08057)"
        rows = []
        for lab, val in zip(data["label"], data["value"]):
            w = max(2.0, min(100.0, val / vmax * 100.0)) if val > 0 else 0.0
            rows.append(f'<div title="{esc(title)}: {esc(_fmt_value(val, fmt))}"><div class="hb-top"><span class="hb-label">{esc(lab)}</span>'
                        f'<span class="hb-val">{esc(_fmt_value(val, fmt))}</span></div>'
                        f'<div class="hb-track"><div class="hb-fill" style="width:{w:.1f}%;{fill_style}"></div></div></div>')
        st.markdown('<div class="hbars">' + "".join(rows) + "</div>", unsafe_allow_html=True)
        return
    try:
        import altair as alt
        vmax = (float(data["value"].max() or 0) * 1.18) or 1.0
        peak = float(data["value"].max())
        tip = [alt.Tooltip("label:N", title="مورد"), alt.Tooltip("value:Q", title=title, format=fmt)]
        order = "-y" if sort_by_value else None
        base = alt.Chart(data).encode(
            x=alt.X("label:N", sort=order, title=None, axis=alt.Axis(labelAngle=-28, labelLimit=220)),
            y=alt.Y("value:Q", title=None, scale=alt.Scale(domain=[0, vmax]), axis=None))
        bars = base.mark_bar(cornerRadiusTopLeft=10, cornerRadiusTopRight=10, size=34).encode(
            color=alt.condition(alt.datum.value >= peak, alt.value(BAR_PEAK), alt.value(BAR_DARK)), tooltip=tip)
        labels = base.mark_text(align="center", baseline="bottom", dy=-5, fontSize=11, fontWeight="bold", color=MUTED, font=CHART_FONT) \
            .encode(text=alt.Text("value:Q", format=fmt))
        chart = ((bars + labels).properties(height=300)
                 .configure_view(strokeWidth=0)
                 .configure_axis(grid=False, domain=False, ticks=False, labelColor=INK, labelFont=CHART_FONT, labelFontSize=12))
        show_chart(chart)
    except Exception:  # noqa: BLE001
        st.bar_chart(frame.set_index(label)[value])


def _table_column_config(frame, pct_cols):
    cfg = {}
    pct_set = set(pct_cols or ())
    for col in frame.columns:
        if col in pct_set:
            cfg[col] = st.column_config.ProgressColumn(col, format="%.1f%%", min_value=0, max_value=100)
        elif pd.api.types.is_numeric_dtype(frame[col]):
            if "سرانه" in str(col) or "میانگین نمره" in str(col):
                cfg[col] = st.column_config.NumberColumn(col, format="%.2f")
            elif "نمره" in str(col) or "درصد" in str(col) or "(٪)" in str(col):
                cfg[col] = st.column_config.NumberColumn(col, format="%.1f")
            elif "کد" not in str(col) and "شماره" not in str(col) and "سال" not in str(col):
                s = frame[col].dropna()
                is_whole = (len(s) > 0) and bool((s % 1 == 0).all())
                cfg[col] = st.column_config.NumberColumn(col, format="localized" if is_whole else "%.1f")
    return cfg


def _show_df(frame, cfg, extra_kwargs=None):
    kw = dict(hide_index=True, column_config=cfg)
    if extra_kwargs:
        kw.update(extra_kwargs)
    for width_kw in ({"width": "stretch"}, {"use_container_width": True}, {}):
        try:
            return st.dataframe(frame, **kw, **width_kw)
        except TypeError:
            continue
    return st.dataframe(frame, **kw)


def table(frame, pct_cols=()):
    if frame is None or frame.empty:
        st.caption("داده‌ای برای نمایش نیست.")
        return
    cfg = _table_column_config(frame, pct_cols)
    _show_df(frame, cfg)


def fmt_int(x):
    return f"{int(x):,}"


def table_select(frame, pct_cols=(), key=None):
    if frame is None or frame.empty:
        st.caption("داده‌ای برای نمایش نیست.")
        return False, None
    cfg = _table_column_config(frame, pct_cols)
    try:
        event = _show_df(frame, cfg, {"on_select": "rerun", "selection_mode": "single-row", "key": key})
    except TypeError:
        _show_df(frame, cfg)
        return False, None
    selection = getattr(event, "selection", None)
    if selection is None and isinstance(event, dict):
        selection = event.get("selection")
    rows = getattr(selection, "rows", None)
    if rows is None and isinstance(selection, dict):
        rows = selection.get("rows")
    rows = list(rows or [])
    return True, (int(rows[0]) if rows else None)


# ----------------------------------------------------------------------------
# نمودارها و کارت‌های مدرن با فونت Dana و پالت آسمان و مس
# ----------------------------------------------------------------------------
def ring_card_row(items):
    if not items:
        return
    r = 36
    circ = 2 * 3.14159265 * r
    for col, it in zip(st.columns(len(items)), items):
        pct = it.get("pct")
        has_pct = pct is not None and pct == pct
        clamped = max(0.0, min(100.0, float(pct))) if has_pct else 0.0
        dash = circ * (1.0 - clamped / 100.0)
        color = it.get("color") or COPPER_600
        pct_txt = f"{clamped:.1f}٪" if has_pct else "—"
        badge_html = ""
        if it.get("badge"):
            bg = it.get("badge_bg") or COPPER_50
            fg = it.get("badge_fg") or color
            badge_html = f'<div class="ring-badge" style="background:{bg};color:{fg}">{esc(it["badge"])}</div>'
        col.markdown(
            f'<div class="ring-card">'
            f'<div class="ring-wrap">'
            f'<svg viewBox="0 0 90 90"><circle cx="45" cy="45" r="{r}" fill="none" stroke="#E2EFF8" stroke-width="8"/>'
            f'<circle cx="45" cy="45" r="{r}" fill="none" stroke="{color}" stroke-width="8" stroke-linecap="round" '
            f'stroke-dasharray="{circ:.2f}" stroke-dashoffset="{dash:.2f}"/></svg>'
            f'<div class="ring-center" style="color:{color}">{esc(pct_txt)}</div></div>'
            f'<div class="ring-meta">'
            f'<div class="ring-title">{esc(it.get("title", ""))}</div>'
            f'<div class="ring-sub">{esc(it.get("subtitle", ""))}</div>'
            f'<div class="ring-detail">{esc(it.get("detail", ""))}</div>'
            f'{badge_html}</div></div>',
            unsafe_allow_html=True,
        )


def podium_row(items):
    if not items:
        return
    for col, it in zip(st.columns(len(items)), items):
        accent = it.get("accent") or COPPER_600
        tag_html = ""
        if it.get("tag"):
            tbg = it.get("tag_bg") or COPPER_50
            tfg = it.get("tag_fg") or accent
            tag_html = f'<span class="pod-tag" style="background:{tbg};color:{tfg}">{esc(it["tag"])}</span>'
        subs = "".join(f'<span>{esc(s)}</span>' for s in (it.get("subs") or []))
        col.markdown(
            f'<div class="pod-card" style="border-top-color:{accent}">'
            f'<div class="pod-top"><span class="pod-rank">{esc(it.get("rank", ""))}</span>{tag_html}</div>'
            f'<div class="pod-name" title="{esc(it.get("name", ""))}">{esc(it.get("name", ""))}</div>'
            f'<div class="pod-val" style="color:{accent}">{esc(it.get("value", ""))}</div>'
            f'<div class="ring-sub">{esc(it.get("value_label", ""))}</div>'
            f'<div class="pod-sub">{subs}</div></div>',
            unsafe_allow_html=True,
        )


def mini_strip(items):
    if not items:
        return
    html_items = "".join(f'<div class="mini-pill">{esc(k)}: <strong>{esc(v)}</strong></div>' for k, v in items)
    st.markdown(f'<div class="mini-strip">{html_items}</div>', unsafe_allow_html=True)


def lollipop_chart(frame, label, value, title, color_col=None, multi_color=False, fmt=",.0f",
                   height=None, extra_tips=(), colors=None):
    if frame is None or frame.empty:
        st.caption("داده‌ای برای نمایش نیست.")
        return
    try:
        import altair as alt
        data = frame.copy()
        data["_val"] = data[value].astype(float)
        data = data.dropna(subset=["_val"])
        if data.empty:
            st.caption("داده‌ای برای نمایش نیست.")
            return
        order = list(data[label])
        vmax = float(data["_val"].max() or 0) * 1.18 or 1.0
        h = height or max(260, min(560, len(data) * 34 + 40))
        pal = colors or PALETTE
        tips = [alt.Tooltip(f"{label}:N", title="عنوان"), alt.Tooltip("_val:Q", title=title, format=fmt)]
        for col_name, col_title, col_fmt in extra_tips:
            if col_name in data.columns:
                tips.append(alt.Tooltip(f"{col_name}:Q" if col_fmt else f"{col_name}:N", title=col_title, **({"format": col_fmt} if col_fmt else {})))

        if color_col and color_col in data.columns:
            cats = list(dict.fromkeys(data[color_col].fillna("سایر").astype(str)))
            c_enc = alt.Color(f"{color_col}:N", scale=alt.Scale(domain=cats, range=[pal[i % len(pal)] for i in range(len(cats))]),
                              legend=alt.Legend(title=None, orient="top", labelFont=CHART_FONT))
        elif multi_color:
            c_enc = alt.Color(f"{label}:N", sort=order,
                              scale=alt.Scale(domain=order, range=[pal[i % len(pal)] for i in range(len(order))]),
                              legend=None)
        else:
            c_enc = alt.value(pal[0])

        y_enc = alt.Y(f"{label}:N", sort=order, title=None, axis=alt.Axis(labelLimit=230, labelPadding=10))
        x_enc = alt.X("_val:Q", title=title, scale=alt.Scale(domain=[0, vmax]), axis=alt.Axis(gridColor=GRID_COLOR))
        base = alt.Chart(data)
        stems = base.mark_bar(height=6, cornerRadiusEnd=3, opacity=0.38).encode(
            y=y_enc, x=x_enc, color=c_enc, tooltip=tips)
        dots = base.mark_circle(size=230, opacity=1, stroke="#FFFFFF", strokeWidth=2.2).encode(
            y=y_enc, x=x_enc, color=c_enc, tooltip=tips)
        labels = base.mark_text(align="left", baseline="middle", dx=12, fontSize=11, fontWeight="bold", font=CHART_FONT, color=INK).encode(
            y=y_enc, x=x_enc, text=alt.Text("_val:Q", format=fmt))
        chart = ((stems + dots + labels).properties(height=h, padding={"left": 14, "right": 14, "top": 6, "bottom": 6})
                 .configure_view(strokeWidth=0)
                 .configure_axis(domain=False, ticks=False, labelColor=INK, titleColor=MUTED, labelFont=CHART_FONT, titleFont=CHART_FONT, labelFontSize=11.5))
        show_chart(chart)
    except Exception:  # noqa: BLE001
        bar(frame, label, value, title, fmt=fmt)


def donut_chart(frame, label, value, title, colors=None, center_text="", center_sub="", height=310, fmt=",.0f"):
    if frame is None or frame.empty:
        st.caption("داده‌ای برای نمایش نیست.")
        return
    try:
        import altair as alt
        data = frame[[label, value]].copy()
        data["_val"] = data[value].astype(float)
        data = data[data["_val"] > 0]
        if data.empty:
            st.caption("داده‌ای برای نمایش نیست.")
            return
        total = float(data["_val"].sum())
        data["_pct"] = (data["_val"] / total * 100).round(1)
        order = list(data[label])
        pal = colors or PALETTE
        color = alt.Color(f"{label}:N", sort=order,
                          scale=alt.Scale(domain=order, range=[pal[i % len(pal)] for i in range(len(order))]),
                          legend=alt.Legend(title=None, orient="bottom", columns=2, labelLimit=200, labelFont=CHART_FONT, labelFontSize=11))
        arc = alt.Chart(data).mark_arc(innerRadius=64, outerRadius=108, cornerRadius=8, padAngle=0.03).encode(
            theta=alt.Theta("_val:Q", stack=True),
            color=color,
            tooltip=[alt.Tooltip(f"{label}:N", title="دسته"),
                     alt.Tooltip("_val:Q", title=title, format=fmt),
                     alt.Tooltip("_pct:Q", title="سهم (٪)", format=".1f")])
        layers = [arc]
        if center_text:
            c_df = pd.DataFrame([{"t": str(center_text), "s": str(center_sub)}])
            layers.append(alt.Chart(c_df).mark_text(dy=-6 if center_sub else 0, fontSize=18, fontWeight="bold", color=INK, font=CHART_FONT).encode(text="t:N"))
            if center_sub:
                layers.append(alt.Chart(c_df).mark_text(dy=14, fontSize=11, color=MUTED, font=CHART_FONT).encode(text="s:N"))
        chart = alt.layer(*layers).properties(height=height).configure_view(strokeWidth=0)
        show_chart(chart)
    except Exception:  # noqa: BLE001
        bar(frame, label, value, title, fmt=fmt)


def stacked_compare_bar(frame, label, col_a, col_b, name_a, name_b, color_a=SKY_900, color_b=COPPER_600, height=320):
    if frame is None or frame.empty:
        st.caption("داده‌ای برای نمایش نیست.")
        return
    try:
        import altair as alt
        data = frame[[label, col_a, col_b]].copy()
        data[col_a] = pd.to_numeric(data[col_a], errors="coerce").fillna(0)
        data[col_b] = pd.to_numeric(data[col_b], errors="coerce").fillna(0)
        order = list(data[label])
        long = data.melt(id_vars=label, value_vars=[col_a, col_b], var_name="_raw", value_name="مقدار")
        long["نوع"] = long["_raw"].map({col_a: name_a, col_b: name_b})
        long["_ord"] = long["_raw"].map({col_a: 0, col_b: 1})
        chart = (alt.Chart(long).mark_bar(cornerRadiusTopRight=5, cornerRadiusBottomRight=5, height=18).encode(
            y=alt.Y(f"{label}:N", sort=order, title=None, axis=alt.Axis(labelLimit=200, labelPadding=8)),
            x=alt.X("مقدار:Q", title="ساعت", stack="zero", axis=alt.Axis(gridColor=GRID_COLOR, format=",.0f")),
            color=alt.Color("نوع:N", scale=alt.Scale(domain=[name_a, name_b], range=[color_a, color_b]),
                            legend=alt.Legend(title=None, orient="top", labelFont=CHART_FONT)),
            order=alt.Order("_ord:Q"),
            tooltip=[alt.Tooltip(f"{label}:N", title="عنوان"), alt.Tooltip("نوع:N"), alt.Tooltip("مقدار:Q", format=",.0f")],
        ).properties(height=max(240, len(order) * 32 + 40) if height is None else height,
                     padding={"left": 10, "right": 10, "top": 6, "bottom": 6})
         .configure_view(strokeWidth=0)
         .configure_axis(domain=False, ticks=False, labelColor=INK, titleColor=MUTED, labelFont=CHART_FONT, titleFont=CHART_FONT, labelFontSize=11))
        show_chart(chart)
    except Exception:  # noqa: BLE001
        st.caption("امکان رسم نمودار مقایسه‌ای نبود.")


def heatmap_matrix(frame, row_col, col_col, val_col, text_col=None, row_order=None, col_order=None,
                   height=None, domain=(0, 100), low_color=SKY_50, mid_color=SKY_300, high_color=SKY_900,
                   val_fmt=".1f"):
    if frame is None or frame.empty:
        st.caption("داده‌ای برای نمایش نیست.")
        return
    try:
        import altair as alt
        data = frame.copy()
        data["_v"] = pd.to_numeric(data[val_col], errors="coerce")
        data = data.dropna(subset=["_v"])
        if data.empty:
            st.caption("داده‌ای برای نمایش نیست.")
            return
        r_ord = row_order or list(dict.fromkeys(data[row_col]))
        c_ord = col_order or list(dict.fromkeys(data[col_col]))
        lo, hi = domain
        mid_thresh = lo + (hi - lo) * 0.52
        h = height or max(230, len(r_ord) * 40 + 55)
        base = alt.Chart(data).encode(
            x=alt.X(f"{col_col}:N", sort=c_ord, title=None, axis=alt.Axis(orient="top", labelAngle=0, labelLimit=140, labelFontWeight="bold")),
            y=alt.Y(f"{row_col}:N", sort=r_ord, title=None, axis=alt.Axis(labelLimit=190, labelPadding=10)),
        )
        tiles = base.mark_rect(cornerRadius=8, stroke="#FFFFFF", strokeWidth=3).encode(
            color=alt.Color("_v:Q", scale=alt.Scale(domain=[lo, (lo + hi) / 2, hi], range=[low_color, mid_color, high_color]), legend=None),
            tooltip=[
                alt.Tooltip(f"{row_col}:N", title="مورد"),
                alt.Tooltip(f"{col_col}:N", title="شاخص"),
                alt.Tooltip(f"{text_col}:N", title="مقدار") if text_col else alt.Tooltip("_v:Q", title="مقدار", format=val_fmt),
            ],
        )
        txt_enc = alt.Text(f"{text_col}:N") if text_col else alt.Text("_v:Q", format=val_fmt)
        labels = base.mark_text(fontSize=11.5, fontWeight="bold", font=CHART_FONT).encode(
            text=txt_enc,
            color=alt.condition(alt.datum["_v"] >= mid_thresh, alt.value("#FFFFFF"), alt.value(INK)),
        )
        chart = ((tiles + labels).properties(height=h, padding={"left": 14, "right": 10, "top": 8, "bottom": 6})
                 .configure_view(strokeWidth=0)
                 .configure_axis(domain=False, ticks=False, grid=False, labelColor=INK, labelFont=CHART_FONT, labelFontSize=11.5))
        show_chart(chart)
    except Exception:  # noqa: BLE001
        st.caption("امکان رسم نقشه حرارتی نبود.")


def cohort_stacked_bar(frame, group_col, tier_col, val_col, group_order, tier_order, colors, height=320):
    if frame is None or frame.empty:
        st.caption("داده‌ای برای نمایش نیست.")
        return
    try:
        import altair as alt
        data = frame.copy()
        totals = data.groupby(group_col)[val_col].transform("sum")
        data["سهم (٪)"] = (data[val_col] / totals * 100).round(1)
        data["_o"] = data[tier_col].map({t: i for i, t in enumerate(tier_order)}).fillna(99)
        chart = (alt.Chart(data).mark_bar(cornerRadius=4, height=24).encode(
            y=alt.Y(f"{group_col}:N", sort=group_order, title=None, axis=alt.Axis(labelLimit=160, labelPadding=8)),
            x=alt.X(f"{val_col}:Q", stack="normalize", title="سهم افراد (٪)", axis=alt.Axis(format=".0%", gridColor=GRID_COLOR)),
            color=alt.Color(f"{tier_col}:N", sort=tier_order, scale=alt.Scale(domain=tier_order, range=colors),
                            legend=alt.Legend(title=None, orient="top", columns=2, labelFont=CHART_FONT)),
            order=alt.Order("_o:Q"),
            tooltip=[
                alt.Tooltip(f"{group_col}:N", title="بازه ساعت"),
                alt.Tooltip(f"{tier_col}:N", title="وضعیت حضور"),
                alt.Tooltip(f"{val_col}:Q", title="تعداد افراد", format=",.0f"),
                alt.Tooltip("سهم (٪):Q", title="سهم در گروه (٪)", format=".1f"),
            ],
        ).properties(height=height, padding={"left": 10, "right": 10, "top": 6, "bottom": 6})
         .configure_view(strokeWidth=0)
         .configure_axis(domain=False, ticks=False, labelColor=INK, titleColor=MUTED, labelFont=CHART_FONT, titleFont=CHART_FONT, labelFontSize=11))
        show_chart(chart)
    except Exception:  # noqa: BLE001
        st.caption("امکان رسم نمودار ترکیب کوهورت نبود.")


def area_curve(frame, x, y, title, color=COPPER_600, height=295, fmt=",.0f"):
    if frame is None or frame.empty:
        st.caption("داده‌ای برای نمایش نیست.")
        return
    try:
        import altair as alt
        data = frame[[x, y]].copy()
        data["_val"] = data[y].astype(float)
        order = list(data[x])
        vmax = float(data["_val"].max() or 0) * 1.22 or 1.0
        base = alt.Chart(data).encode(
            x=alt.X(f"{x}:N", sort=order, title=None, axis=alt.Axis(labelAngle=-22, labelLimit=180)),
            y=alt.Y("_val:Q", title=None, scale=alt.Scale(domain=[0, vmax]), axis=alt.Axis(gridColor=GRID_COLOR)))
        grad = alt.Gradient(gradient="linear", stops=[
            alt.GradientStop(color=color, offset=0),
            alt.GradientStop(color="#FFFFFF", offset=1),
        ], x1=1, x2=1, y1=0, y2=1)
        area = base.mark_area(interpolate="monotone", fillOpacity=0.28, color=grad, line={"color": color, "strokeWidth": 3})
        pts = base.mark_circle(size=90, color=color, stroke="#FFFFFF", strokeWidth=2.2).encode(
            tooltip=[alt.Tooltip(f"{x}:N", title="مورد"), alt.Tooltip("_val:Q", title=title, format=fmt)])
        lbl = base.mark_text(dy=-13, fontSize=10, fontWeight="bold", color=INK, font=CHART_FONT).encode(
            text=alt.Text("_val:Q", format=fmt))
        chart = ((area + pts + lbl).properties(height=height)
                 .configure_view(strokeWidth=0)
                 .configure_axis(domain=False, ticks=False, labelColor=INK, labelFont=CHART_FONT, labelFontSize=11.5))
        show_chart(chart)
    except Exception:  # noqa: BLE001
        bar(frame, x, y, title, horizontal=False, sort_by_value=False, fmt=fmt)
