---
name: nicico-esprit-portal-maintainer
description: Portable project handoff and CMS engineering skill for https://training.nicico.ir/ (Esprit Portal CMS 3.1.34.1743). Activate when resuming UI/UX work, CMS deployments, auth/dashboard integrations, or media/query updates on training.nicico.ir with any AI model (Claude Sonnet, Fable, Gemini/Hydrogen, GPT).
---

# NICICO Sarcheshmeh Training Portal (`training.nicico.ir`) — Handoff & CMS Skill

Use this skill to immediately orient a fresh AI session (Sonnet, Fable, Hydrogen, etc.) on the exact architecture, completed work, live CMS IDs, local workspace files, verified server/resource constraints, auth/verification findings, and critical Esprit Portal CMS pitfalls for **`https://training.nicico.ir/`**.

---

## 1. Current Project State & Workspace Map

### Target Live Environment
- **Public URL:** `https://training.nicico.ir/`
- **Admin Panel:** `https://training.nicico.ir/admin/` (Esprit Portal Admin `3.1.34.1743`; uses dynamic `?csrf=XXXXXXXX` query token per login session, ~30-minute ASP.NET session timeout redirecting to `/admin/login.aspx?er=0-5&z=2&0-5`).
- **Virtual Classroom / External LMS:** `https://vclass.webazno.ir`
- **Public User LDAP:** Configured in `registerconfig.aspx` (`ldap = "192.168.20.3"`, `ldap_query = 0`), hidden from default `#cuAuthModal` tab UI to keep guest/learner flow uncluttered.

### Local Repository Structure (`e:\hasanzadeh\training_nicico_copy\`)
- `cms_deploy/` — **Source of truth** matching live CMS blocks/templates:
  - `copper_home.css` (`5,272` lines) + `static_101_head.html` (`5,281` lines; wraps CSS inside `#101`)
  - `static_103_nav.html` (`786` lines; `#103` pill navbar, mobile drawer, `[esprit:loginstatus]`, Square Split-Card `#cuAuthModal` using same-origin `fetch('/login')`)
  - `static_108_footer.html` (`53` lines; `#108` footer + `[esprit:form:255]`)
  - `static_offline_app.html` (`855` lines; `#143` Offline Courses player app, 4 courses / 31 `.mp4` / 4 `.docx`)
  - `static_dashboard_app.html` (`356` lines; `#144` Learner Dashboard workspace powered by `[esprit:login-box]`)
  - `static_analytics_dashboard.html` + `analytics_bundles/dash_app.js` (`#146` / Page `#3584` `/dashamoozesh`: 100% Web/CMS 1405 Executive Analytics Dashboard, zero PII, 4-role Access Code Modal, 1402–1405 YTD comparison, 2-semester 1405 Calendar Realization, browser `.xlsx` matcher)
  - `static_reading_club.html` + `podcast_covers/reading_app.js` + `21` Persian `pod-*.jpg` covers (`/کتابخوانی`: 3D book-jacket cards with ambient blur, full-width Podcast/Book tabs, Books vs Handouts separation, 8-card pagination)
  - `template_1090_home.html` (`429` lines; Homepage Template `#1090`)
  - `template_1118_inner.html` (`42` lines; Unified Inner Page Template `#1118`)
  - `page_2839_calendar.html` (`145` lines; 8-department PDF cards on `/تقویم-آموزشی`)
  - `query_548_calendar_search.html` (`584` lines; dependency-free `.xlsx` ZIP/XML browser parser & filter)
  - `queries_deploy.json` — SQL + HTML templates for Queries `533`, `534`, `539`, `541`, `548`
  - `register_config/` — Full set of Sky & Copper HTML templates (`ed1`..`ed10` + `ed11`/`ed12`) prepared for Esprit `registerconfig.aspx`
  - `course_covers/` & `dept-*.jpg` & `sarcheshmeh-mine-bg.jpg` & `dr-khorasani.jpg` — Deployed visual assets
- `docs/` — Persian CMS architecture/operations manuals + this portable skill file (`01_CMS_Architecture_and_Upload_Guide_FA.md`, `02_New_Sections_Operations_Manual_FA.md`, `SKILL_NICICO_ESPRIT_PORTAL.md`).
- `redesign_preview/` — Safe offline preview (`preview_server.py` on `127.0.0.1:18091`, `index.html`, `inner.html`, `offline.html`, `dashboard_preview.html` supporting `?demo=user`).
- `cms_backups/` — Read-only JSON/CSS snapshots of original Esprit templates, queries, and static blocks.
- `site/` — Mirrored static copy of public pages.

---

## 2. Live CMS Component Registry (Verified Deployed State)

### Templates (`templates.aspx`)
- `1090`: `صفحه اصلی سایت آموزش` (Homepage)
- `1118`: `قالب داخلی آموزش` (Inner template used site-wide, including `/login` `#3171`, `/تقویم-آموزشی`, `/آموزش-آفلاین`, `/داشبورد-کاربری`, `/ویرایش-پروفایل`, `/سوابق-ثبت-نام`)
- *(Note: Legacy template `1145` `قالب داخلی جدید آموزش` was old Tailwind and was replaced on `#3171`.)*

### Static Blocks (`statics.aspx`)
- `101`: `هدر سایت آموزش` (**Deployed live**: `5,281` lines including `#cuAuthModal` split-card & `#cu-dash-hero` CSS, verified HTTP 200)
- `103`: `منو سایت آموزش` (**Deployed live**: `786` lines verified on `https://training.nicico.ir/` with `.cu-auth-visual`, `.cu-nav`, and `#es-signup-user` present — Square Split-Card `#cuAuthModal` (`860px`, half `sarcheshmeh-mine-bg.jpg` + educational quote, half 2-tab `ورود` / `ثبت‌نام`, inline recovery & `confirmcode` panels). Replaces `<iframe>` because Esprit enforces `X-Frame-Options: DENY` site-wide!)
- `108`: `فوتر سایت آموزش` (`Contact` info + `[esprit:form:255]`)
- `143`: `آموزش آفلاین` (Rendered via `[esprit:static:143]` inside Page `3578`)
- `144`: `داشبورد کاربری فراگیر` (Rendered via `[esprit:static:144]` inside Page `3579`; uses `[esprit:login-box]` + inline SVGs + 3 interactive tabs)
- `145`: `کتابخوانی` (7-line loader for `/uploads/42/podcast_covers/reading_app.js?v=140502`, rendered inside Page `3583` `/کتابخوانی`)
- `146`: `داشبورد تحلیلی آمار آموزش` (7-line loader for `/uploads/42/analytics_bundles/dash_app.js?v=140509`, rendered inside Page `3584` `/dashamoozesh` — **v2.7 live verified**)

### Pages (`pages.aspx`)
- `2839`: `/تقویم-آموزشی` (`8` dept PDF cards + `[esprit:query:548]` live Excel search + `[esprit:query:539]` archive)
- `3171`: `/login` (Template `#1118`; Esprit Page Type `ویرایش پروفایل` when logged in / built-in Auth when logged out; also acts as Same-Origin POST target for `#cuAuthModal` via `fetch('/login')`)
- `3578`: `/آموزش-آفلاین` (Template `#1118`, `[esprit:static:143]`)
- `3579`: `/داشبورد-کاربری` (Template `#1118`, `[esprit:static:144]`)
- `3580`: `/پروفایل-کاربری` (Template `#1118`, Page Type `نمایش پروفایل` — returns `404` anonymously without user ID/session; DO NOT link nav items directly to `/پروفایل-کاربری`)
- `3581`: `/ویرایش-پروفایل` (Template `#1118`, Page Type `ویرایش پروفایل` — returns HTTP `200`, safe primary profile link)
- `3582`: `/سوابق-ثبت-نام` (Template `#1118`, Page Type `نمایش رکوردهای ثبت شده در فرم` — returns HTTP `200`)
- `3584`: `/dashamoozesh` (Template `#1118`, `<div id="cuAnalyticsRoot" data-auth="modal" data-base="/uploads/42/analytics_bundles/">` + `[esprit:static:146]`; **v2.7 / `?v=140509`**: Web & zero-scroll TV mode (`1280×800`), custom glass `.cu-an-dd` dropdowns, `ایجاد کنندگان` 2-tab switcher (Sarcheshmeh 29 users default / Other), `تاریخ جلسه` range picker with bitmask-deduplicated class counts, dynamic `by_audience` dual-semester 1405 calendar (`calendar_sem2_1405.xlsx` from sheet `گزارش کلی`), exact 100% parity with `streamlit_dashboard` (`emp` default, session ceiling `<= today_jalali()`, class-level `rc.evaluation_summary`, `rc.teacher_summary` -> `71.8%` external); 3 salted-SHA256 role codes `<ADMIN_CODE>` / `<EDU_CODE>` / `<HSE_CODE>` kept offline outside Git; bundles built via `streamlit_dashboard/build_cms_bundle.py` / `NICICO_Excel_To_JSON.exe`, JS compiled via `training_website/scripts/compile_dash_app.py`)
- `3583`: `/کتابخوانی` (Template `#1118`, `[esprit:static:145]`; Reading Club & Podcast Library using `reading_app.js` + 21 Persian `pod-*.jpg` covers in `/uploads/42/podcast_covers/`; full-width `پادکست` / `کتاب` tabs, Books vs Handouts split, 8-card pagination)

### Auth, OTP Verification & Infrastructure Findings (`registerconfig.aspx`, `smsconfig.aspx`, `sitessettings.aspx`, `filemanager.aspx`)
- **Active Esprit shortcodes (`/admin/assets/js/htmlTemplateCode.js`):**
  - `[esprit:loginstatus]` -> Renders `registerconfig.aspx` Editor index `2` (`دکمه ورود جهت لاگین`, signed out) or Editor index `1` (`نمایش اطلاعات کاربر بعد از لاگین`, signed in; supports `{U}`, `{username}`, `{firstname}`, `{lastname}`, `{logout_Btn}`).
  - `[esprit:login-box]` -> Renders Editor index `10` (signed out) or Editor index `11` (signed in).
  - **Deployed `registerconfig.aspx` indices:** `1`, `2`, `10`, `11` are deployed live. CAPTCHA-bearing editors (`0`, `3`, `4`, `7`, `8`, `9`, `13`) remain vanilla on server and are styled via `#es-content .es-blank-page` in `#101`; redesigned templates exist in `cms_deploy/register_config/`.
- **Why Signup `confirmcode` OTP is NOT arriving by Email or SMS (Verified):**
  1. In `registerconfig.aspx`, all 4 OTP/2FA checkboxes (`ورود با کد یکبارمصرف (OTP)`, mandatory 2FA, `کد دو مرحله ای و تایید با پیامک ارسال شود`, `کد دو مرحله ای و تایید با ایمیل ارسال شود`) are currently **`false` (OFF)**, while POST `/login` with `espritaction=signup` still renders Editor #8 (`confirmcode`).
  2. In `smsconfig.aspx`, gateway type is `legacy` pointing to an obsolete endpoint `http://37.130.202.188/class/sms/webservice/send_url.php?...from=0098100020400`, and loading `smsconfig.aspx` throws `خطای سیستم! خطای غیر منتظره ای رخ داده است.` — no SMS is sent to `tellphon`.
  3. In `sitessettings.aspx`, SMTP host `mail.nicico.com:587` and user `portal@nicico.com` (with filled password) exist, **but `Sender Email Address` is empty**, and Email verification toggle in `registerconfig.aspx` is `false`.
  - **To fix email confirmation:** Fill `Sender Email Address` (e.g. `portal@nicico.com`) + verify SSL toggle in `sitessettings.aspx`, and turn ON `کد دو مرحله ای و تایید با ایمیل ارسال شود` in `registerconfig.aspx` (note: also make Email `required` in signup if Email confirmation becomes active).
- **Server Storage, Upload Limits & Video Streaming (`filemanager.aspx`, `public_config.aspx`, `backup.aspx`):**
  - Esprit Admin exposes **NO CPU, RAM, IIS, or free-disk/quota telemetry** anywhere (`Creation Time` in footer is `~221-739 ms`; `FileManagerHandler.ashx` returns `{t, n, d, s, p}` only with folder sizes `0`; `backup.aspx` shows 3 `.bak` paths under `C:\websites\spritportal.com\db` all reporting size `0`).
  - `/uploads` is shared across NICICO subsites (`106` items including `1..45`, `amoozesh`, `assetsTrain`, and site `42`'s `/uploads/42`); files up to `65.44 MB` (images) and `43.58 MB` (`.mp4`) already live in `/uploads`.
  - Client uploaders: `esprit.FileManager.js` (`FineUploader` -> `engine/file_upload.ashx`, optional MB check + HTTP `413` handling) and `page.class.js` `RealUploader` (`chunkSize: 2147483647`, `maxFileSize: 2147483647`, `engine/espritajax_upload.ashx`). True per-request upload limits & disk free space are controlled in **IIS / `web.config`**, outside CMS UI.
  - Video Streaming (`video_stream_channels.aspx`, `videos_stream.aspx`): `0` channels, `0` videos, and ArvanCloud API key/URL in `public_config.aspx` are both empty.

---

## 3. Non-Negotiable Esprit Portal Pitfalls (Mandatory Skills Rules)

1. **`X-Frame-Options: DENY` blocks internal `<iframe>` modals:**
   - Never embed `/login` or other portal routes in `<iframe>`. Use Same-Origin `fetch()` + `DOMParser` + `credentials: 'same-origin'` as implemented in `static_103_nav.html`.
2. **Esprit strips `\"` backslashes in CodeMirror JS on save:**
   - Never write `\"` or `\'` inside `<script>` blocks stored in `staticsdetail.aspx` or `addonquerydetail.aspx`. Use `'single outer quotes'` with `"double inner HTML attributes"`. Always run a backslash check in JS blocks + `node -c` before CMS paste.
3. **Database/Save corrupts 4-byte UTF-8 emojis into `\uFFFD`:**
   - Never put 4-byte emojis (`🎓`, `📋`, `👤`, etc.) inside CodeMirror static blocks or `registerconfig.aspx`. Always use ASCII-clean inline `<svg>` elements or BMP characters (`←`, `↗`, `▾`, `×`, `✎`, `●`).
4. **Esprit evaluates `[esprit:...]` shortcodes EVEN inside JS `//` comments:**
   - Never mention any `[esprit:...]` tag literally inside a `<script>` comment or plain JS string — Esprit injects multiline HTML mid-script causing `Uncaught SyntaxError: Unexpected token '<'`. Split string checks via `"[" + "esprit:"`.
5. **Esprit rewrites `src="` literals inside JS strings (`src="https://..."` -> `src="/https://..."`):**
   - Never embed `src="` inside HTML-building strings inside Static Block JS. Use `data-cu-u` + `hydrateMedia()`, `fixUrl()`, or `el.setAttribute("src", url)`.
6. **TinyMCE (`pages.aspx`) vs CodeMirror (`staticsdetail.aspx`):**
   - `pages.aspx` strips `<svg>` and interactive `<script>` tags. Always build rich UI widgets/apps inside a **Static Block (`staticsdetail.aspx`)** and embed only `[esprit:static:<ID>]` in `pages.aspx`.
7. **Dangerous Admin & Public Routes / Session Hygiene:**
   - **CRITICAL CSRF RULE:** NEVER call `page.goto()` directly to `/admin/dashboard.aspx`, `/admin/filemanager.aspx`, or `/admin/staticsdetail.aspx` without preserving the in-page `?csrf=` token! Always navigate via in-page links/buttons from an already logged-in admin tab.
   - **NEVER visit `/admin/lms_config.aspx`** — throws `lms system license error!` and invalidates the admin session.
   - **Avoid `/admin/smsconfig.aspx` unless intentionally configuring SMS** — throws unexpected system error (`خطای سیستم! خطای غیر منتظره ای رخ داده است.`) and subsequent admin requests may be logged out (`login.aspx?er=0-5&z=2&0-5`).
   - **NEVER probe guessed `.aspx` admin routes** (e.g., `dashboardslist.aspx`) — invalid `.aspx` probes trigger `login.aspx?er=0-5&z=2&0-5` session invalidation! Always extract exact `href` values from loaded DOM/sidebar (`workflowsettings.aspx` or early DOM HUD).
   - **CAPTCHA / Bot-Check Rule:** Never use automated browser tools to interact with `/login`, click `ورود / ثبت‌نام` on live site (or deploy CAPTCHA-bearing forms via browser automation — `#103` must be pasted/verified manually by human admin when editing `/inc/ajax.ashx?action=captcha` logic), scroll `#contact` footer (`[esprit:form:255]`) into view during verification, or put the literal `captcha` substring inside browser `script` arguments.

---

## 4. Standard Deployment & Verification Workflow

1. **Edit locally first:** Modify CSS in `cms_deploy/copper_home.css` and HTML/JS in `cms_deploy/static_*.html`, then validate syntax (`node -c`), check `0` non-BMP chars, `0` backslashes in JS, and `0` `src=` in JS strings.
2. **Sync local preview:** Copy updated CSS/HTML into `redesign_preview/` and verify via `preview_server.py` (`127.0.0.1:18091`) at desktop `1440x900` and mobile `390x844` (use `?demo=user` for authenticated dashboard preview).
3. **Deploy to Esprit CodeMirror safely:**
   - For files > 45 KB (like `static_101_head.html`), split into ~30 KB chunks (`p1..p4`), focus `.CodeMirror`, clear via `Control+A` + `Backspace`, insert sequentially with `keyboard.insertText` (separating Save click if approaching script timeout), click `ذخیره`, verify `espritajax.ashx` HTTP 200 `{"status":"success"}`, and reload CodeMirror to confirm trailing lines persisted intact.
   - For blocks referencing live CAPTCHA handlers (like `#103`), stage the validated file cleanly in `cms_deploy/` and hand it to the human admin to paste and save in `staticsdetail.aspx`.
4. **Live Public Audit:** Verify HTTP 200, zero new console JS errors on top fold, zero `document.body.innerText.includes('\uFFFD')`, zero horizontal overflow (`scrollWidth <= innerWidth`) on `1440x900` and `390x844`, and visual screenshot inspection.
