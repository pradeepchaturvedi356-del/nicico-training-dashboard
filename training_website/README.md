# پورتال آموزش مجتمع مس سرچشمه (`training.nicico.ir`) — کدها، مستندات و مهارت‌ها

این پوشه شامل تمام فایل‌های مستقرشده روی سایت زنده **`https://training.nicico.ir/`** (Esprit Portal CMS `3.1.34.1743`)، مستندات معماری و کاربری، فایل مهارت قابل‌حمل برای مدل‌های هوش مصنوعی (`Claude Sonnet`، `Fable`، `Hydrogen` و ...)، و اسکریپت‌های کمکی بیلد و پیش‌نمایش است.

> **امنیت و حریم خصوصی:** هیچ رمز عبور، توکن نشست، فایل اکسل خام (`*.xlsx`)، داده فردی/کد ملی یا فایل اجرایی سنگین (`*.exe`) در این ریپازیتوری ذخیره نمی‌شود. کدهای ورود داشبورد تحلیلی نیز تنها به‌صورت **هش SHA-256 نمک‌دار** درون `dash_app.js` قرار دارند.

## ساختار پوشه

```text
training_website/
├── README.md                                  # همین راهنما (پیشنیازها و گردش‌کار Git)
├── cms_deploy/                                # منبع اصلی منطبق با نسخه زنده CMS
│   ├── copper_home.css                        # استایل یکپارچه Sky & Copper
│   ├── static_101_head.html                   # بلوک #101 (هدر و CSS + منوی شناور)
│   ├── static_103_nav.html                    # بلوک #103 (ناوبری کپسولی و مودال ورود دوتکه)
│   ├── static_108_footer.html                 # بلوک #108 (فوتر و فرم تماس)
│   ├── static_offline_app.html                # بلوک #143 (آموزش آفلاین، ۳۱ ویدیو / ۴ دوره)
│   ├── static_dashboard_app.html              # بلوک #144 (داشبورد کاربری فراگیر)
│   ├── static_reading_club.html               # بلوک #145 (صفحه کتابخوانی v2)
│   ├── static_analytics_dashboard.html        # بلوک #146 (سورس داشبورد تحلیلی v2.7)
│   ├── template_1090_home.html                # قالب صفحه اصلی (#1090)
│   ├── template_1118_inner.html               # قالب واحد صفحات داخلی (#1118)
│   ├── page_2839_calendar.html                # صفحه تقویم آموزشی (#2839)
│   ├── query_548_calendar_search.html         # موتور جست‌وجوی اکسل تقویم (#548)
│   ├── queries_deploy.json                    # کوئری‌های افزونه (533, 534, 539, 541, 548)
│   ├── analytics_bundles/                     # نسخه v2.7 داشبورد تحلیلی (dash_app.js + JSONها بدون PII)
│   ├── podcast_covers/                        # reading_app.js + ۲۱ جلد فارسی کتابخوانی
│   ├── course_covers/                         # ۱۸ کاور سه‌بعدی دوره‌ها
│   ├── register_config/                       # قالب‌های ورود/ثبت‌نام Sky & Copper
│   └── *.jpg                                  # تصاویر دپارتمان‌ها، بک‌گراند معدن و مدرس
├── docs/
│   ├── 01_CMS_Architecture_and_Upload_Guide_FA.md
│   ├── 02_New_Sections_Operations_Manual_FA.md
│   └── SKILL_NICICO_ESPRIT_PORTAL.md          # فایل مهارت قابل‌حمل برای ایجنت‌های AI
├── scripts/
│   ├── compile_dash_app.py                    # کامپایل static_analytics_dashboard.html -> dash_app.js + چک بهداشت
│   ├── preview_server.py                      # سرور پیش‌نمایش محلی
│   ├── serve_site.py
│   └── open_site.bat
└── redesign_preview/                          # صفحات HTML پیش‌نمایش آفلاین
```

## پیشنیازها برای کار روی سیستم جدید

- **Git** (برای `clone` / `pull` / `push`)
- **Python 3.12+**
  - برای ساخت بسته‌های JSON داشبورد از اکسل (`../streamlit_dashboard/build_cms_bundle.py`):
    ```bash
    pip install -r ../streamlit_dashboard/requirements.txt
    ```
  - برای کامپایل `dash_app.js` نیازی به کتابخانه خارجی نیست (فقط stdlib پایتون).
- **Node.js** (اختیاری اما توصیه‌شده برای تست نحو جاوااسکریپت با `node -c`).
- **PyInstaller** (اختیاری — فقط برای بازسازی `NICICO_Excel_To_JSON.exe`).

## دستورات پرکاربرد

### ۱) کامپایل و چک بهداشت `dash_app.js` پس از ویرایش `static_analytics_dashboard.html`
```bash
python training_website/scripts/compile_dash_app.py
node -c training_website/cms_deploy/analytics_bundles/dash_app.js
```

### ۲) بازسازی بسته‌های JSON داشبورد (از روی اکسل‌های لوکال خارج از Git)
```bash
python streamlit_dashboard/build_cms_bundle.py --excel "PATH/TO/Result.xlsx" --out "training_website/cms_deploy/analytics_bundles"
```

### ۳) گردش‌کار Git بین چند سیستم
```bash
# دریافت آخرین تغییرات روی سیستم جدید
git clone https://github.com/pradeepchaturvedi356-del/nicico-training-dashboard.git
cd nicico-training-dashboard

# قبل از شروع کار هر روز
git pull origin main

# پس از اعمال تغییرات
git add training_website streamlit_dashboard
git commit -m "Describe your change"
git push origin main
```

## شروع سریع برای مدل‌های هوش مصنوعی (Sonnet / Fable / Hydrogen)
پیش از هرگونه تغییر روی سایت زنده، فایل [SKILL_NICICO_ESPRIT_PORTAL.md](docs/SKILL_NICICO_ESPRIT_PORTAL.md) را مطالعه کنید. تمام شناسه‌های CMS، قوانین CSRF، محدودیت‌های Esprit Portal (`X-Frame-Options: DENY`، حذف `\"` در CodeMirror، خرابی ایموجی ۴بایتی، اجرای `[esprit:...]` درون کامنت JS و بازنویسی `src=`) و نسخه زنده فعلی (`?v=140509`) در آن ثبت شده‌اند.
