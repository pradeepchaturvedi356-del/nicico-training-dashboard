/* NICICO Sarcheshmeh Reading Club & Podcast Library (CMS Bundle) */
(function () {
  if (!document.getElementById('cuReadingUpgradeStyle')) {
    var st = document.createElement('style');
    st.id = 'cuReadingUpgradeStyle';
    st.textContent = "\n/* Upgraded Podcast Cards with Authentic Book Covers & 3D Jacket Stage */\n.cu-rd-cover.has-art {\n  min-height: 222px;\n  padding: 12px 14px;\n  justify-content: space-between;\n  background: #0f172a;\n}\n.cu-rd-cover.has-art .cu-rd-cover-spine {\n  display: none;\n}\n.cu-rd-cover-bg {\n  position: absolute;\n  inset: -16px;\n  width: calc(100% + 32px);\n  height: calc(100% + 32px);\n  object-fit: cover;\n  filter: blur(18px) saturate(1.3) brightness(0.55);\n  transform: scale(1.12);\n  pointer-events: none;\n  z-index: 0;\n}\n.cu-rd-cover-scrim {\n  position: absolute;\n  inset: 0;\n  background: linear-gradient(180deg, rgba(15, 23, 42, 0.45) 0%, rgba(15, 23, 42, 0.15) 48%, rgba(15, 23, 42, 0.68) 100%);\n  pointer-events: none;\n  z-index: 1;\n}\n.cu-rd-book-stage {\n  position: relative;\n  z-index: 2;\n  display: flex;\n  align-items: center;\n  justify-content: center;\n  padding: 6px 0;\n}\n.cu-rd-book-3d {\n  position: relative;\n  width: 106px;\n  height: 150px;\n  border-radius: 7px 11px 11px 7px;\n  overflow: hidden;\n  background: rgba(255, 255, 255, 0.1);\n  box-shadow: -8px 14px 26px rgba(2, 6, 23, 0.55), 0 0 0 1px rgba(255, 255, 255, 0.25);\n  transition: transform 0.28s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.28s ease;\n}\n.cu-rd-card:hover .cu-rd-book-3d {\n  transform: translateY(-4px) scale(1.045);\n  box-shadow: -10px 18px 32px rgba(2, 6, 23, 0.65), 0 0 0 1.5px rgba(255, 255, 255, 0.42);\n}\n.cu-rd-book-img {\n  width: 100%;\n  height: 100%;\n  object-fit: cover;\n  display: block;\n}\n.cu-rd-book-spine-sheen {\n  position: absolute;\n  top: 0;\n  bottom: 0;\n  right: 0;\n  width: 10px;\n  background: linear-gradient(90deg, rgba(0,0,0,0), rgba(0,0,0,0.22) 55%, rgba(255,255,255,0.28) 85%, rgba(0,0,0,0.18));\n  pointer-events: none;\n}\n.cu-rd-audio-pill {\n  position: absolute;\n  left: 6px;\n  bottom: 6px;\n  width: 28px;\n  height: 28px;\n  border-radius: 999px;\n  background: rgba(15, 23, 42, 0.82);\n  backdrop-filter: blur(6px);\n  -webkit-backdrop-filter: blur(6px);\n  border: 1px solid rgba(255, 255, 255, 0.32);\n  color: #fdba74;\n  display: inline-flex;\n  align-items: center;\n  justify-content: center;\n  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.32);\n}\n.cu-rd-audio-pill svg {\n  width: 14px;\n  height: 14px;\n}\n.cu-rd-cover.has-art .cu-rd-cover-cat {\n  background: rgba(15, 23, 42, 0.52);\n  backdrop-filter: blur(6px);\n  -webkit-backdrop-filter: blur(6px);\n  border: 1px solid rgba(255, 255, 255, 0.18);\n  padding: 3px 9px;\n  border-radius: 999px;\n  font-size: 10px;\n}\n.cu-rd-row-icon.has-art {\n  padding: 0;\n  overflow: hidden;\n  width: 58px;\n  height: 78px;\n  border-radius: 11px;\n  background: #0f172a !important;\n  box-shadow: 0 6px 14px rgba(15, 23, 42, 0.16);\n}\n.cu-rd-row-thumb {\n  width: 100%;\n  height: 100%;\n  object-fit: cover;\n  display: block;\n}\n.cu-rd-modal-hero-row {\n  display: flex;\n  align-items: center;\n  gap: 14px;\n  margin-top: 8px;\n}\n.cu-rd-modal-thumb {\n  width: 68px;\n  height: 96px;\n  border-radius: 9px;\n  object-fit: cover;\n  flex-shrink: 0;\n  box-shadow: 0 10px 22px rgba(0, 0, 0, 0.34), 0 0 0 1px rgba(255, 255, 255, 0.28);\n}\n\n.cu-rd-main-tabs {\n  display: flex;\n  flex-wrap: wrap;\n  gap: 10px;\n  margin-top: 12px;\n}\n.cu-rd-main-tab {\n  display: inline-flex;\n  align-items: center;\n  gap: 8px;\n  padding: 10px 22px;\n  border-radius: 999px;\n  border: 1.5px solid #d5e4f2;\n  background: #ffffff;\n  color: #1e293b;\n  font-family: inherit;\n  font-size: 13.5px;\n  font-weight: 900;\n  cursor: pointer;\n  transition: all 0.2s ease;\n  box-shadow: 0 4px 12px rgba(15, 23, 42, 0.04);\n}\n.cu-rd-main-tab:hover {\n  border-color: #b04e2a;\n  color: #923d22;\n}\n.cu-rd-main-tab.is-active {\n  background: linear-gradient(135deg, #c8643c, #923d22);\n  border-color: transparent;\n  color: #ffffff;\n  box-shadow: 0 10px 22px rgba(146, 61, 34, 0.25);\n}\n.cu-rd-main-tab-cnt {\n  padding: 2px 9px;\n  border-radius: 999px;\n  font-size: 11px;\n  font-weight: 800;\n  background: rgba(15, 23, 42, 0.08);\n  color: inherit;\n}\n.cu-rd-main-tab.is-active .cu-rd-main-tab-cnt {\n  background: rgba(255, 255, 255, 0.22);\n  color: #ffffff;\n}\n\n/* Full-Width Separated 2-Tab Switcher & Pagination */\n.cu-rd-fulltabs {\n  display: grid;\n  grid-template-columns: repeat(2, minmax(0, 1fr));\n  gap: 14px;\n  margin: 18px 0 22px;\n}\n.cu-rd-fulltab {\n  position: relative;\n  display: flex;\n  align-items: center;\n  justify-content: space-between;\n  gap: 14px;\n  padding: 16px 22px;\n  border-radius: 22px;\n  border: 1.5px solid #dce9f5;\n  background: #ffffff;\n  color: #0f172a;\n  font-family: inherit;\n  text-align: right;\n  cursor: pointer;\n  transition: all 0.24s cubic-bezier(0.22, 1, 0.36, 1);\n  box-shadow: 0 8px 24px rgba(15, 23, 42, 0.045);\n}\n.cu-rd-fulltab:hover {\n  transform: translateY(-2px);\n  border-color: #c8643c;\n  box-shadow: 0 14px 28px rgba(146, 61, 34, 0.1);\n}\n.cu-rd-fulltab.is-active {\n  background: linear-gradient(135deg, #0f172a 0%, #1e293b 52%, #7c351e 100%);\n  border-color: transparent;\n  color: #ffffff;\n  box-shadow: 0 16px 34px rgba(15, 23, 42, 0.18);\n}\n.cu-rd-fulltab-main {\n  display: flex;\n  align-items: center;\n  gap: 14px;\n}\n.cu-rd-fulltab-ico {\n  width: 48px;\n  height: 48px;\n  border-radius: 16px;\n  background: #f1f6fc;\n  color: #b04e2a;\n  display: inline-flex;\n  align-items: center;\n  justify-content: center;\n  flex-shrink: 0;\n  transition: all 0.22s ease;\n}\n.cu-rd-fulltab.is-active .cu-rd-fulltab-ico {\n  background: rgba(255, 255, 255, 0.15);\n  color: #fdba74;\n  border: 1px solid rgba(255, 255, 255, 0.22);\n}\n.cu-rd-fulltab-title {\n  font-size: 16px;\n  font-weight: 900;\n  line-height: 1.4;\n}\n.cu-rd-fulltab-sub {\n  font-size: 11.5px;\n  font-weight: 600;\n  color: #64748b;\n  margin-top: 2px;\n}\n.cu-rd-fulltab.is-active .cu-rd-fulltab-sub {\n  color: #cbd5e1;\n}\n.cu-rd-fulltab-pill {\n  padding: 6px 14px;\n  border-radius: 999px;\n  font-size: 12px;\n  font-weight: 900;\n  background: #fdf3ec;\n  color: #923d22;\n  white-space: nowrap;\n}\n.cu-rd-fulltab.is-active .cu-rd-fulltab-pill {\n  background: rgba(224, 128, 87, 0.26);\n  border: 1px solid rgba(253, 186, 116, 0.45);\n  color: #ffedd5;\n}\n.cu-rd-pager {\n  display: flex;\n  flex-wrap: wrap;\n  align-items: center;\n  justify-content: center;\n  gap: 8px;\n  margin: 26px 0 8px;\n  padding: 14px 16px;\n  background: #ffffff;\n  border: 1px solid #e2edf7;\n  border-radius: 20px;\n  box-shadow: 0 8px 24px rgba(15, 23, 42, 0.04);\n}\n.cu-rd-pg-btn {\n  min-width: 38px;\n  height: 38px;\n  padding: 0 12px;\n  border-radius: 12px;\n  border: 1px solid #d5e4f2;\n  background: #f8fbff;\n  color: #1e293b;\n  font-family: inherit;\n  font-size: 12.5px;\n  font-weight: 800;\n  cursor: pointer;\n  transition: all 0.18s ease;\n}\n.cu-rd-pg-btn:hover:not(:disabled) {\n  border-color: #b04e2a;\n  color: #923d22;\n  background: #fff8f4;\n}\n.cu-rd-pg-btn.is-active {\n  background: linear-gradient(135deg, #c8643c, #923d22);\n  border-color: transparent;\n  color: #ffffff;\n  box-shadow: 0 6px 16px rgba(146, 61, 34, 0.25);\n}\n.cu-rd-pg-btn:disabled {\n  opacity: 0.42;\n  cursor: not-allowed;\n}\n.cu-rd-pg-info {\n  font-size: 11.5px;\n  font-weight: 700;\n  color: #64748b;\n  margin-right: 8px;\n}\n@media (max-width: 680px) {\n  .cu-rd-fulltabs { grid-template-columns: 1fr; }\n  .cu-rd-fulltab { padding: 14px 16px; }\n}\n\n/* High-Contrast Redesigned Contest Banner & Primary Buttons */\n.cu-rd-contest-strip {\n  background: linear-gradient(135deg, #fffaf6 0%, #fef3eb 100%) !important;\n  border: 1.5px solid #f0cbb5 !important;\n  border-radius: 18px !important;\n  padding: 13px 18px !important;\n  box-shadow: 0 8px 20px rgba(176, 78, 42, 0.07);\n}\n.cu-rd-contest-btn.is-primary,\n.cu-rd-contest-btn.is-primary:link,\n.cu-rd-contest-btn.is-primary:visited {\n  display: inline-flex !important;\n  align-items: center;\n  gap: 8px;\n  padding: 10px 20px !important;\n  border-radius: 999px !important;\n  background: linear-gradient(135deg, #c8643c 0%, #923d22 100%) !important;\n  color: #ffffff !important;\n  font-size: 12.5px !important;\n  font-weight: 900 !important;\n  text-decoration: none !important;\n  border: 0 !important;\n  box-shadow: 0 8px 20px rgba(146, 61, 34, 0.28) !important;\n  transition: transform 0.2s ease, box-shadow 0.2s ease !important;\n}\n.cu-rd-contest-btn.is-primary:hover {\n  transform: translateY(-2px);\n  box-shadow: 0 12px 26px rgba(146, 61, 34, 0.38) !important;\n  color: #ffffff !important;\n}\na.cu-rd-btn-primary,\na.cu-rd-btn-primary:link,\na.cu-rd-btn-primary:visited,\nbutton.cu-rd-btn-primary {\n  background: linear-gradient(135deg, #c8643c 0%, #923d22 100%) !important;\n  color: #ffffff !important;\n  text-decoration: none !important;\n}\na.cu-rd-btn-primary:hover,\nbutton.cu-rd-btn-primary:hover {\n  color: #ffffff !important;\n}\n";
    document.head.appendChild(st);
  }
})();

(function () {
  var root = document.getElementById("cuReadingApp");
  if (!root) return;

  var isLocal =
    location.protocol === "file:" ||
    location.hostname === "127.0.0.1" ||
    location.hostname === "localhost";

  function fixUrl(u) {
    if (!u) return "";
    u = String(u).trim();
    u = u.replace(/^\/+(https?:\/\/)/i, "$1");
    u = u.replace(/^https?:\/\/training\.nicico\.com\//i, "/");
    u = u.replace(/^https?:\/\/training\.nicico\.ir\/+(https?:\/\/)/i, "$1");
    u = u.replace(/^\/+uploads\//i, "/uploads/");
    if (/^https?:\/\//i.test(u)) return u;
    if (isLocal) return u.charAt(0) === "/" ? u : "/" + u;
    return u.charAt(0) === "/" ? location.origin + u : location.origin + "/" + u;
  }


  function podcastCoverUrl(item) {
    if (!item || item.kind !== "podcast") return "";
    var rel = (isLocal ? "/podcast_covers/" : "/uploads/42/podcast_covers/") + item.id + ".jpg";
    return fixUrl(rel);
  }


  function isHandout(item) {
    if (!item || item.kind === "podcast") return false;
    var id = String(item.id || "");
    return id.indexOf("book-ind-") === 0 || id.indexOf("book-hse-") === 0;
  }

  function hydratePodcastCovers() {
    root.querySelectorAll("[data-cu-cover]").forEach(function (img) {
      var u = img.getAttribute("data-cu-cover");
      if (u && img.getAttribute("data-cu-bound") !== "1") {
        img.setAttribute("data-cu-bound", "1");
        img.addEventListener("error", function () { img.style.display = "none"; });
        img.setAttribute("src", u);
      }
    });
  }

  /* ========================================================================
     مدیریت پادکست‌ها و کتاب‌های صفحه کتابخوانی
     برای افزودن پادکست جدید، یک آبجکت به آرایه PODCASTS و برای کتاب جدید،
     یک آبجکت به آرایه BOOKS اضافه کنید.
     ======================================================================== */
  var PODCASTS = [
  {
    "id": "pod-nvc",
    "kind": "podcast",
    "title": "ارتباط بدون خشونت",
    "author": "مارشال روزنبرگ",
    "category": "روانشناسی و ارتباطات",
    "theme": "teal",
    "featured": true,
    "summary": "زبان زندگی و هنر گفت‌وگوی همدلانه برای حل تعارض‌های کاری و خانوادگی، بیان نیازها بدون قضاوت و ساخت روابط سالم و اثرگذار.",
    "parts": [
      {
        "label": "ارتباط بدون خشونت قسمت اول",
        "url": "uploads/42/2025/Nov/18/%D8%A7%D8%B1%D8%AA%D8%A8%D8%A7%D8%B7%20%D8%A8%D8%AF%D9%88%D9%86%20%D8%AE%D8%B4%D9%88%D9%86%D8%AA.part1.rar",
        "mb": 90.0
      },
      {
        "label": "ارتباط بدون خشونت قسمت دوم",
        "url": "uploads/42/2025/Nov/18/%D8%A7%D8%B1%D8%AA%D8%A8%D8%A7%D8%B7%20%D8%A8%D8%AF%D9%88%D9%86%20%D8%AE%D8%B4%D9%88%D9%86%D8%AA.part2.rar",
        "mb": 80.4
      }
    ]
  },
  {
    "id": "pod-feedback",
    "kind": "podcast",
    "title": "از بازخوردت متشکرم",
    "author": "داگلاس استون و شیلا هین",
    "category": "روانشناسی و ارتباطات",
    "theme": "sky",
    "featured": false,
    "summary": "هنر و علم دریافت بازخورد سازنده در محیط کار؛ چگونه انتقادها و ارزیابی‌ها را به فرصت یادگیری و رشد حرفه‌ای تبدیل کنیم.",
    "parts": [
      {
        "label": "از بازخوردت متشکرم قسمت اول",
        "url": "uploads/42/2025/Nov/18/%D8%A7%D8%B2%20%D8%A8%D8%A7%D8%B2%D8%AE%D9%88%D8%B1%D8%AF%D8%AA%20%D9%85%D8%AA%D8%B4%DA%A9%D8%B1%D9%85.part1.rar",
        "mb": 0
      },
      {
        "label": "از بازخوردت متشکرم قسمت دوم",
        "url": "uploads/42/2025/Nov/18/%D8%A7%D8%B2%20%D8%A8%D8%A7%D8%B2%D8%AE%D9%88%D8%B1%D8%AF%D8%AA%20%D9%85%D8%AA%D8%B4%DA%A9%D8%B1%D9%85.part2.rar",
        "mb": 88.6
      }
    ]
  },
  {
    "id": "pod-good-to-great",
    "kind": "podcast",
    "title": "از خوب به عالی",
    "author": "جیم کالینز",
    "category": "مدیریت و رهبری",
    "theme": "copper",
    "featured": true,
    "summary": "تحلیل علمی عواملی که سازمان‌های معمولی را به سازمان‌های تراز اول تبدیل می‌کند؛ از رهبری سطح ۵ تا اصل جوجه‌تیغی و فرهنگ انضباط.",
    "parts": [
      {
        "label": "از خوب به عالی قسمت اول",
        "url": "uploads/42/2025/Nov/18/%D8%A7%D8%B2%20%D8%AE%D9%88%D8%A8%20%D8%A8%D9%87%20%D8%B9%D8%A7%D9%84%DB%8C.part1.rar",
        "mb": 70.0
      },
      {
        "label": "از خوب به عالی قسمت دوم",
        "url": "uploads/42/2025/Nov/18/%D8%A7%D8%B2%20%D8%AE%D9%88%D8%A8%20%D8%A8%D9%87%20%D8%B9%D8%A7%D9%84%DB%8C.part2.rar",
        "mb": 33.3
      }
    ]
  },
  {
    "id": "pod-marriage",
    "kind": "podcast",
    "title": "ازدواج بدون شکست",
    "author": "ویلیام گلسر و کارلین گلسر",
    "category": "خانواده، فلسفه و ادبیات",
    "theme": "amber",
    "featured": false,
    "summary": "کاربست نظریه انتخاب در زندگی مشترک؛ راهکارهای عملی برای تقویت صمیمیت، احترام متقابل و کنار گذاشتن عادت‌های مخرب ارتباطی.",
    "parts": [
      {
        "label": "ازدواج بدون شکست",
        "url": "uploads/42/2025/Nov/18/%D8%A7%D8%B2%D8%AF%D9%88%D8%A7%D8%AC%20%D8%A8%D8%AF%D9%88%D9%86%20%D8%B4%DA%A9%D8%B3%D8%AA.rar",
        "mb": 62.5
      }
    ]
  },
  {
    "id": "pod-toxic-people",
    "kind": "podcast",
    "title": "آدم‌های سمی",
    "author": "لیلیان گلاس",
    "category": "روانشناسی و ارتباطات",
    "theme": "indigo",
    "featured": false,
    "summary": "شناخت الگوهای رفتاری آسیب‌زا در روابط روزمره و محیط کار و یادگیری ۱۰ تکنیک عملی برای محافظت از آرامش روانی خود.",
    "parts": [
      {
        "label": "آدم های سمی قسمت اول",
        "url": "uploads/42/2025/Nov/18/%D8%A2%D8%AF%D9%85%20%D9%87%D8%A7%DB%8C%20%D8%B3%D9%85%DB%8C.part1.rar",
        "mb": 80.0
      },
      {
        "label": "آدم های سمی قسمت دوم",
        "url": "uploads/42/2025/Nov/18/%D8%A2%D8%AF%D9%85%20%D9%87%D8%A7%DB%8C%20%D8%B3%D9%85%DB%8C.part2.rar",
        "mb": 80.0
      },
      {
        "label": "آدم های سمی قسمت سوم",
        "url": "uploads/42/2025/Nov/18/%D8%A2%D8%AF%D9%85%20%D9%87%D8%A7%DB%8C%20%D8%B3%D9%85%DB%8C.part3.rar",
        "mb": 80.0
      },
      {
        "label": "آدم های سمی قسمت چهارم",
        "url": "uploads/42/2025/Nov/18/%D8%A2%D8%AF%D9%85%20%D9%87%D8%A7%DB%8C%20%D8%B3%D9%85%DB%8C.part4.rar",
        "mb": 80.0
      },
      {
        "label": "آدم های سمی قسمت پنجم",
        "url": "uploads/42/2025/Nov/18/%D8%A2%D8%AF%D9%85%20%D9%87%D8%A7%DB%8C%20%D8%B3%D9%85%DB%8C.part5.rar",
        "mb": 53.1
      }
    ]
  },
  {
    "id": "pod-beyond-mgmt",
    "kind": "podcast",
    "title": "آنسوی مدیریت",
    "author": "پادکست تخصصی مدیریت",
    "category": "مدیریت و رهبری",
    "theme": "slate",
    "featured": false,
    "summary": "نگاهی عمیق به چالش‌های مدیریت مدرن، گذار از سرپرستی سنتی به رهبری الهام‌بخش و هم‌افزایی تیم‌های کاری.",
    "parts": [
      {
        "label": "آنسوی مدیریت قسمت اول",
        "url": "uploads/42/2025/Nov/18/%D8%A2%D9%86%D8%B3%D9%88%DB%8C%20%D9%85%D8%AF%DB%8C%D8%B1%DB%8C%D8%AA.part1.rar",
        "mb": 70.0
      },
      {
        "label": "آنسوی مدیریت قسمت دوم",
        "url": "uploads/42/2025/Nov/18/%D8%A2%D9%86%D8%B3%D9%88%DB%8C%20%D9%85%D8%AF%DB%8C%D8%B1%DB%8C%D8%AA.part2.rar",
        "mb": 0
      }
    ]
  },
  {
    "id": "pod-philosophy",
    "kind": "podcast",
    "title": "تسلی‌بخشی‌های فلسفه",
    "author": "آلن دوباتن",
    "category": "خانواده، فلسفه و ادبیات",
    "theme": "indigo",
    "featured": true,
    "summary": "بهره‌گیری از اندیشه شش فیلسوف بزرگ برای مواجهه هوشمندانه با ناکامی، اضطراب، عدم محبوبیت و دشواری‌های زندگی روزمره.",
    "parts": [
      {
        "label": "تسلی بخشی های فلسفه",
        "url": "uploads/42/2025/Nov/18/%D8%AA%D8%B3%D9%84%DB%8C%20%D8%A8%D8%AE%D8%B4%DB%8C%20%D9%87%D8%A7%DB%8C%20%D9%81%D9%84%D8%B3%D9%81%D9%87.rar",
        "mb": 40.7
      }
    ]
  },
  {
    "id": "pod-fifth-discipline",
    "kind": "podcast",
    "title": "پنجمین فرمان",
    "author": "پیتر سنگه",
    "category": "مدیریت و رهبری",
    "theme": "copper",
    "featured": true,
    "summary": "اثر کلاسیک تفکر سیستمی و خلق سازمان یادگیرنده؛ چگونه تیم‌های صنعتی با یادگیری مستمر بهره‌وری و نوآوری را پایدار می‌کنند.",
    "parts": [
      {
        "label": "پنجمین فرمان قسمت اول",
        "url": "uploads/42/2025/Nov/18/%D9%BE%D9%86%D8%AC%D9%85%DB%8C%D9%86%20%D9%81%D8%B1%D9%85%D8%A7%D9%86.part1.rar",
        "mb": 90.0
      },
      {
        "label": "پنجمین فرمان قسمت دوم",
        "url": "uploads/42/2025/Nov/18/%D9%BE%D9%86%D8%AC%D9%85%DB%8C%D9%86%20%D9%81%D8%B1%D9%85%D8%A7%D9%86.part2.rar",
        "mb": 90.0
      },
      {
        "label": "پنجمین فرمان قسمت سوم",
        "url": "uploads/42/2025/Nov/18/%D9%BE%D9%86%D8%AC%D9%85%DB%8C%D9%86%20%D9%81%D8%B1%D9%85%D8%A7%D9%86.part3.rar",
        "mb": 90.0
      },
      {
        "label": "پنجمین فرمان قسمت چهارم",
        "url": "uploads/42/2025/Nov/18/%D9%BE%D9%86%D8%AC%D9%85%DB%8C%D9%86%20%D9%81%D8%B1%D9%85%D8%A7%D9%86.part4.rar",
        "mb": 90.0
      },
      {
        "label": "پنجمین فرمان قسمت پنجم",
        "url": "uploads/42/2025/Nov/18/%D9%BE%D9%86%D8%AC%D9%85%DB%8C%D9%86%20%D9%81%D8%B1%D9%85%D8%A7%D9%86.part5.rar",
        "mb": 90.0
      },
      {
        "label": "پنجمین فرمان قسمت ششم",
        "url": "uploads/42/2025/Nov/18/%D9%BE%D9%86%D8%AC%D9%85%DB%8C%D9%86%20%D9%81%D8%B1%D9%85%D8%A7%D9%86.part6.rar",
        "mb": 43.3
      }
    ]
  },
  {
    "id": "pod-no-stopping",
    "kind": "podcast",
    "title": "توقف ممنوع",
    "author": "مجموعه توسعه فردی",
    "category": "توسعه فردی و بهره‌وری",
    "theme": "amber",
    "featured": false,
    "summary": "اصول پایداری در مسیر هدف، غلبه بر تعلل و حفظ انگیزه در پروژه‌های بلندمدت فردی و سازمانی.",
    "parts": [
      {
        "label": "توقف ممنوع",
        "url": "uploads/42/2025/Nov/18/%D8%AA%D9%88%D9%82%D9%81%20%D9%85%D9%85%D9%86%D9%88%D8%B9_1.rar",
        "mb": 21.9
      }
    ]
  },
  {
    "id": "pod-km",
    "kind": "podcast",
    "title": "مدیریت دانش",
    "author": "پادکست سازمانی مدیریت دانش",
    "category": "مدیریت و رهبری",
    "theme": "sky",
    "featured": false,
    "summary": "اصول ثبت، اشتراک‌گذاری و نگهداشت دانش ضمنی و تجربیات ارزشمند کارکنان برای ارتقای سرمایه فکری سازمان.",
    "parts": [
      {
        "label": "مدیریت دانش",
        "url": "uploads/42/2025/Dec/09/%D9%85%D8%AF%DB%8C%D8%B1%DB%8C%D8%AA%20%D8%AF%D8%A7%D9%86%D8%B4.rar",
        "mb": 23.8
      }
    ]
  },
  {
    "id": "pod-deep-work",
    "kind": "podcast",
    "title": "کار عمیق",
    "author": "کال نیوپورت",
    "category": "توسعه فردی و بهره‌وری",
    "theme": "sky",
    "featured": true,
    "summary": "قواعد تمرکز عمیق در دنیای پرحواس‌پرتی امروز؛ چگونه کارهای تخصصی باارزش را در زمان کمتر و با کیفیت بالاتر به انجام برسانیم.",
    "parts": [
      {
        "label": "کارعمیق قسمت اول",
        "url": "uploads/42/2025/Dec/09/%DA%A9%D8%A7%D8%B1%20%D8%B9%D9%85%DB%8C%D9%82.part1.rar",
        "mb": 60.0
      },
      {
        "label": "کار عمیق قسمت دوم",
        "url": "uploads/42/2025/Dec/09/%DA%A9%D8%A7%D8%B1%20%D8%B9%D9%85%DB%8C%D9%82.part2.rar",
        "mb": 56.0
      }
    ]
  },
  {
    "id": "pod-true-north",
    "kind": "podcast",
    "title": "کشف شمال حقیقی",
    "author": "بیل جورج",
    "category": "مدیریت و رهبری",
    "theme": "teal",
    "featured": false,
    "summary": "راهنمای تبدیل شدن به رهبری اصیل و ارزش‌محور بر پایه خودشناسی، قطب‌نمای اخلاقی و تجربه رهبران موفق جهان.",
    "parts": [
      {
        "label": "کشف شمال حقیقی قسمت اول",
        "url": "uploads/42/2025/Dec/09/%DA%A9%D8%B4%D9%81%20%D8%B4%D9%85%D8%A7%D9%84%20%D8%AD%D9%82%DB%8C%D9%82%DB%8C.part1.rar",
        "mb": 80.0
      },
      {
        "label": "کشف شمال حقیقی قسمت دوم",
        "url": "uploads/42/2025/Dec/09/%DA%A9%D8%B4%D9%81%20%D8%B4%D9%85%D8%A7%D9%84%20%D8%AD%D9%82%DB%8C%D9%82%DB%8C.part2.rar",
        "mb": 72.8
      }
    ]
  },
  {
    "id": "pod-boundaries",
    "kind": "podcast",
    "title": "حد و مرز تعیین کنید، به آرامش برسید",
    "author": "ندرا گلاور تواب",
    "category": "روانشناسی و ارتباطات",
    "theme": "teal",
    "featured": false,
    "summary": "راهنمای عملی برای گفتن نه محترمانه، تعریف مرزهای سالم در کار و خانواده و پیشگیری از فرسودگی شغلی و عاطفی.",
    "parts": [
      {
        "label": "حد و مرز تعیین کنید به آرامش برسید قسمت اول",
        "url": "uploads/42/2025/Dec/09/%D8%AD%D8%AF%20%D9%88%20%D9%85%D8%B1%D8%B2%20%D8%AA%D8%B9%DB%8C%DB%8C%D9%86%20%DA%A9%D9%86%DB%8C%D8%AF%20%D8%A8%D9%87%20%D8%A2%D8%B1%D8%A7%D9%85%D8%B4%20%D8%A8%D8%B1%D8%B3%DB%8C%D8%AF.part1.rar",
        "mb": 60.0
      },
      {
        "label": "حد و مرز تعیین کنید به آرامش برسید قسمت دوم",
        "url": "uploads/42/2025/Dec/09/%D8%AD%D8%AF%20%D9%88%20%D9%85%D8%B1%D8%B2%20%D8%AA%D8%B9%DB%8C%DB%8C%D9%86%20%DA%A9%D9%86%DB%8C%D8%AF%20%D8%A8%D9%87%20%D8%A2%D8%B1%D8%A7%D9%85%D8%B4%20%D8%A8%D8%B1%D8%B3%DB%8C%D8%AF.part2.rar",
        "mb": 51.0
      }
    ]
  },
  {
    "id": "pod-atomic-habits",
    "kind": "podcast",
    "title": "خرده عادت‌ها",
    "author": "جیمز کلیر",
    "category": "توسعه فردی و بهره‌وری",
    "theme": "copper",
    "featured": true,
    "summary": "قدرت تغییرات یک‌درصدی روزانه؛ سیستمی علمی و کاربردی برای ساخت عادت‌های مثبت پایدار و کنار گذاشتن عادت‌های ناکارآمد.",
    "parts": [
      {
        "label": "خرده عادت ها",
        "url": "uploads/42/2025/Dec/09/%D8%AE%D8%B1%D8%AF%D9%87%20%D8%B9%D8%A7%D8%AF%D8%AA%20%D9%87%D8%A7.rar",
        "mb": 64.1
      }
    ]
  },
  {
    "id": "pod-managers-toolbox",
    "kind": "podcast",
    "title": "جعبه ابزار مدیران امروزی",
    "author": "مجموعه مدیریت کاربردی",
    "category": "مدیریت و رهبری",
    "theme": "slate",
    "featured": false,
    "summary": "ابزارها و تکنیک‌های روزمره مدیریت، تصمیم‌گیری، جلسه‌داری مؤثر و هدایت تیم‌های عملیاتی در سازمان‌های پیشرو.",
    "parts": [
      {
        "label": "جعبه ابزار مدیران امروزی",
        "url": "uploads/42/2025/Dec/09/%D8%AC%D8%B9%D8%A8%D9%87%20%D8%A7%D8%A8%D8%B2%D8%A7%D8%B1%20%D9%85%D8%AF%DB%8C%D8%B1%D8%A7%D9%86%20%D8%A7%D9%85%D8%B1%D9%88%D8%B2%DB%8C.rar",
        "mb": 90.7
      }
    ]
  },
  {
    "id": "pod-lost-virtue",
    "kind": "podcast",
    "title": "فضیلت گمشده",
    "author": "مجموعه اخلاق و فرهنگ",
    "category": "توسعه فردی و بهره‌وری",
    "theme": "amber",
    "featured": false,
    "summary": "بازخوانی ارزش‌های اخلاقی، مسئولیت‌پذیری فردی و نقش فضایل انسانی در تعالی زندگی شخصی و اجتماعی.",
    "parts": [
      {
        "label": "فضیلت گمشده قسمت اول",
        "url": "uploads/42/2025/Dec/09/%D9%81%D8%B6%DB%8C%D9%84%D8%AA%20%DA%AF%D9%85%D8%B4%D8%AF%D9%87.part1.rar",
        "mb": 90.0
      },
      {
        "label": "فضیلت گمشده قسمت دوم",
        "url": "uploads/42/2025/Dec/09/%D9%81%D8%B6%DB%8C%D9%84%D8%AA%20%DA%AF%D9%85%D8%B4%D8%AF%D9%87.part2.rar",
        "mb": 90.0
      },
      {
        "label": "فضیلت گمشده قسمت سوم",
        "url": "uploads/42/2025/Dec/09/%D9%81%D8%B6%DB%8C%D9%84%D8%AA%20%DA%AF%D9%85%D8%B4%D8%AF%D9%87.part3.rar",
        "mb": 72.7
      }
    ]
  },
  {
    "id": "pod-deceptive-mind",
    "kind": "podcast",
    "title": "ذهن فریبکار من",
    "author": "مجموعه روانشناسی شناختی",
    "category": "روانشناسی و ارتباطات",
    "theme": "indigo",
    "featured": false,
    "summary": "شناخت خطاهای شناختی و سوگیری‌های ذهنی که بی‌آنکه متوجه شویم بر قضاوت‌ها و تصمیم‌های روزانه ما اثر می‌گذارند.",
    "parts": [
      {
        "label": "ذهن فریبکار من قسمت اول",
        "url": "uploads/42/2025/Dec/09/%D8%B0%D9%87%D9%86%20%D9%81%D8%B1%DB%8C%D8%A8%DA%A9%D8%A7%D8%B1%20%D9%85%D9%86.part1.rar",
        "mb": 80.0
      },
      {
        "label": "ذهن فریبکار من قسمت دوم",
        "url": "uploads/42/2025/Dec/09/%D8%B0%D9%87%D9%86%20%D9%81%D8%B1%DB%8C%D8%A8%DA%A9%D8%A7%D8%B1%20%D9%85%D9%86.part2.rar",
        "mb": 80.0
      },
      {
        "label": "ذهن فریبکار من قسمت سوم",
        "url": "uploads/42/2025/Dec/09/%D8%B0%D9%87%D9%86%20%D9%81%D8%B1%DB%8C%D8%A8%DA%A9%D8%A7%D8%B1%20%D9%85%D9%86.part3.rar",
        "mb": 53.0
      }
    ]
  },
  {
    "id": "pod-kiss-god-moon",
    "kind": "podcast",
    "title": "روی ماه خداوند را ببوس",
    "author": "مصطفی مستور",
    "category": "خانواده، فلسفه و ادبیات",
    "theme": "sky",
    "featured": true,
    "summary": "رمانی خواندنی و تأمل‌برانگیز از ادبیات معاصر ایران درباره ایمان، شک، جست‌وجوی معنا و گفت‌وگوهای عمیق انسانی.",
    "parts": [
      {
        "label": "روی ماه خداوند را ببوس قسمت اول",
        "url": "uploads/42/2025/Dec/09/%D8%B1%D9%88%DB%8C%20%D9%85%D8%A7%D9%87%20%D8%AE%D8%AF%D8%A7%D9%88%D9%86%D8%AF%20%D8%B1%D8%A7%20%D8%A8%D8%A8%D9%88%D8%B3.part1.rar",
        "mb": 60.0
      },
      {
        "label": "روی ماه خداوند را ببوس قسمت دوم",
        "url": "uploads/42/2025/Dec/09/%D8%B1%D9%88%DB%8C%20%D9%85%D8%A7%D9%87%20%D8%AE%D8%AF%D8%A7%D9%88%D9%86%D8%AF%20%D8%B1%D8%A7%20%D8%A8%D8%A8%D9%88%D8%B3.part2.rar",
        "mb": 56.0
      }
    ]
  },
  {
    "id": "pod-pearl-shell",
    "kind": "podcast",
    "title": "زندگی در صدف خویش گوهر ساختن است",
    "author": "مجموعه خودشناسی و فرهنگ",
    "category": "خانواده، فلسفه و ادبیات",
    "theme": "copper",
    "featured": false,
    "summary": "تأملاتی الهام‌بخش درباره پرورش درونی، تاب‌آوری در برابر چالش‌ها و شکوفایی ظرفیت‌های نهفته انسان.",
    "parts": [
      {
        "label": "زندگی در صدف خویش گوهر ساختن است قسمت اول",
        "url": "uploads/42/2025/Dec/09/%D8%B2%D9%86%D8%AF%DA%AF%DB%8C%20%D8%AF%D8%B1%20%D8%B5%D8%AF%D9%81%20%D8%AE%D9%88%DB%8C%D8%B4%20%DA%AF%D9%88%D9%87%D8%B1%20%D8%B3%D8%A7%D8%AE%D8%AA%D9%86%20%D8%A7%D8%B3%D8%AA.part1.rar",
        "mb": 85.0
      },
      {
        "label": "زندگی در صدف خویش گوهر ساختن است قسمت دوم",
        "url": "uploads/42/2025/Dec/09/%D8%B2%D9%86%D8%AF%DA%AF%DB%8C%20%D8%AF%D8%B1%20%D8%B5%D8%AF%D9%81%20%D8%AE%D9%88%DB%8C%D8%B4%20%DA%AF%D9%88%D9%87%D8%B1%20%D8%B3%D8%A7%D8%AE%D8%AA%D9%86%20%D8%A7%D8%B3%D8%AA.part2.rar",
        "mb": 71.6
      }
    ]
  },
  {
    "id": "pod-gardener-carpenter",
    "kind": "podcast",
    "title": "علیه تربیت فرزند",
    "author": "آلیسون گوپنیک",
    "category": "خانواده، فلسفه و ادبیات",
    "theme": "teal",
    "featured": false,
    "summary": "دیدگاهی نو در فرزندپروری: چگونه به جای قالب‌ریزی سخت‌گیرانه، فضای امن و پویا برای رشد خلاقانه کودکان فراهم کنیم.",
    "parts": [
      {
        "label": "علیه تربیت فرزند",
        "url": "uploads/42/2025/Dec/09/%D8%B9%D9%84%DB%8C%D9%87%20%D8%AA%D8%B1%D8%A8%DB%8C%D8%AA%20%D9%81%D8%B1%D8%B2%D9%86%D8%AF.rar",
        "mb": 76.0
      }
    ]
  },
  {
    "id": "pod-extended-mind",
    "kind": "podcast",
    "title": "ذهن توسعه‌یافته",
    "author": "آنی مورفی پل",
    "category": "توسعه فردی و بهره‌وری",
    "theme": "indigo",
    "featured": false,
    "summary": "قدرت تفکر فراتر از مغز؛ چگونه از بدن، محیط فیزیکی و تعامل با دیگران برای یادگیری عمیق‌تر و تصمیم‌گیری هوشمندانه‌تر بهره ببریم.",
    "parts": [
      {
        "label": "ذهن توسعه یافته",
        "url": "uploads/42/2025/Dec/09/%D8%B0%D9%87%D9%86%20%D8%AA%D9%88%D8%B3%D8%B9%D9%87%20%DB%8C%D8%A7%D9%81%D8%AA%D9%87.rar",
        "mb": 79.7
      }
    ]
  }
];

  var BOOKS = [
  {
    "id": "book-silver-exp",
    "kind": "book",
    "title": "کتابچه تجربه نقره‌ای (نسخه نهایی ویرایش‌شده)",
    "author": "واحد مدیریت دانش و توسعه شایستگی",
    "category": "مدیریت دانش و تجربه نقره‌ای",
    "theme": "copper",
    "format": "DOCX",
    "mb": 23.8,
    "featured": true,
    "summary": "مجموعه مستندشده و ویرایش‌شده تجارب ارزشمند متخصصان و پیشکسوتان مجتمع مس سرچشمه در قالب طرح ملی تجربه نقره‌ای.",
    "url": "uploads/42/2026/Nov/14/%DA%A9%D8%AA%D8%A7%D8%A8%DA%86%D9%87%20%D8%AA%D8%AC%D8%B1%D8%A8%D9%87%20%D9%86%D9%82%D8%B1%D9%87%D8%A7%DB%8C%20-%20%D9%86%D8%B3%D8%AE%D9%87%20%D9%86%D9%87%D8%A7%DB%8C%DB%8C%20%D9%88%DB%8C%D8%B1%D8%A7%DB%8C%D8%B4%D8%B4%D8%AF%D9%87.docx"
  },
  {
    "id": "book-cu-1",
    "kind": "book",
    "title": "فهرست منابع و کتاب‌های دفترچه تخصصی",
    "author": "امور آموزش مجتمع مس سرچشمه",
    "category": "تخصصی مس و متالورژی",
    "theme": "copper",
    "format": "XLSX",
    "mb": 0,
    "featured": true,
    "summary": "فهرست جامع منابع و کتاب‌های معرفی‌شده برای آزمون‌های تخصصی و ارتقای شغلی.",
    "url": "uploads/42/2023/Aug/13/%D9%85%D9%86%D8%A7%D8%A8%D8%B9%20%D9%88%20%DA%A9%D8%AA%D8%A7%D8%A8%20%D9%87%D8%A7%DB%8C%20%D9%85%D8%B9%D8%B1%D9%81%DB%8C%20%D8%B4%D8%AF%D9%87%DB%8C%20%D8%AF%D9%81%D8%AA%D8%B1%DA%86%D9%87%20%D8%AA%D8%AE%D8%B5%D8%B5%DB%8C.xlsx"
  },
  {
    "id": "book-cu-2",
    "kind": "book",
    "title": "کتابچه تخصصی آزمون — جلد ۱",
    "author": "امور آموزش مجتمع مس سرچشمه",
    "category": "تخصصی مس و متالورژی",
    "theme": "sky",
    "format": "PDF",
    "mb": 2.8,
    "featured": false,
    "summary": "مجموعه مباحث تخصصی و منابع استاندارد آزمون سنجش علمی (جلد اول).",
    "url": "uploads/42/2023/Aug/13/%DA%A9%D8%AA%D8%A7%D8%A8%DA%86%D9%87%201.pdf"
  },
  {
    "id": "book-cu-3",
    "kind": "book",
    "title": "کتابچه تخصصی آزمون — جلد ۲",
    "author": "امور آموزش مجتمع مس سرچشمه",
    "category": "تخصصی مس و متالورژی",
    "theme": "copper",
    "format": "PDF",
    "mb": 6.2,
    "featured": false,
    "summary": "مجموعه مباحث تخصصی و منابع استاندارد آزمون سنجش علمی (جلد دوم).",
    "url": "uploads/42/2023/Aug/13/%DA%A9%D8%AA%D8%A7%D8%A8%DA%86%D9%87%202.pdf"
  },
  {
    "id": "book-cu-4",
    "kind": "book",
    "title": "کتابچه تخصصی آزمون — جلد ۳",
    "author": "امور آموزش مجتمع مس سرچشمه",
    "category": "تخصصی مس و متالورژی",
    "theme": "sky",
    "format": "PDF",
    "mb": 16.5,
    "featured": false,
    "summary": "مجموعه مباحث تخصصی و منابع استاندارد آزمون سنجش علمی (جلد سوم).",
    "url": "uploads/42/2023/Aug/13/%DA%A9%D8%AA%D8%A7%D8%A8%DA%86%D9%87%203.pdf"
  },
  {
    "id": "book-cu-5",
    "kind": "book",
    "title": "کتابچه تخصصی آزمون — جلد ۴",
    "author": "امور آموزش مجتمع مس سرچشمه",
    "category": "تخصصی مس و متالورژی",
    "theme": "copper",
    "format": "PDF",
    "mb": 6.0,
    "featured": false,
    "summary": "مجموعه مباحث تخصصی و منابع استاندارد آزمون سنجش علمی (جلد چهارم).",
    "url": "uploads/42/2023/Aug/13/%DA%A9%D8%AA%D8%A7%D8%A8%DA%86%D9%87%204.pdf"
  },
  {
    "id": "book-cu-6",
    "kind": "book",
    "title": "آشنایی با امور پالایشگاه و ریخته‌گری‌ها",
    "author": "مجتمع مس سرچشمه",
    "category": "تخصصی مس و متالورژی",
    "theme": "sky",
    "format": "PDF",
    "mb": 20.9,
    "featured": true,
    "summary": "مرجع تخصصی فرآیندهای پالایش الکترولیتی مس، آند و ریخته‌گری کاتد.",
    "url": "uploads/42/2023/Aug/13/%D8%A7%D9%85%D9%88%D8%B1-%D9%BE%D8%A7%D9%84%D8%A7%DB%8C%D8%B4%DA%AF%D8%A7%D9%87-%D9%88-%D8%B1%DB%8C%D8%AE%D8%AA%D9%87-%DA%AF%D8%B1%DB%8C-%D9%87%D8%A7.pdf"
  },
  {
    "id": "book-cu-7",
    "kind": "book",
    "title": "کتاب کنترل فرآیند کارخانه‌های فرآوری (نسخه ۷)",
    "author": "دکتر صمد بنیسی",
    "category": "تخصصی مس و متالورژی",
    "theme": "copper",
    "format": "PDF",
    "mb": 11.6,
    "featured": true,
    "summary": "کتاب جامع اصول کنترل فرآیند، ابزار دقیق و بهینه‌سازی مدارهای فرآوری مواد معدنی.",
    "url": "uploads/42/2023/Aug/13/10-Process-control-Book-V7-Banisi-2019-09-19.pdf"
  },
  {
    "id": "book-cu-8",
    "kind": "book",
    "title": "راهنمای ممیزی مدارهای آسیاب‌کنی — بخش ۱",
    "author": "دکتر صمد بنیسی",
    "category": "تخصصی مس و متالورژی",
    "theme": "sky",
    "format": "PDF",
    "mb": 6.7,
    "featured": false,
    "summary": "دستورالعمل ممیزی، نمونه‌برداری و ارزیابی عملکرد آسیاهای معدنی (بخش اول).",
    "url": "uploads/42/2023/Aug/13/2-Grinding-p1-Audit-Manual-Banisi-E-F-s%20(1).pdf"
  },
  {
    "id": "book-cu-9",
    "kind": "book",
    "title": "راهنمای ممیزی مدارهای فلوتاسیون — بخش ۱",
    "author": "دکتر صمد بنیسی",
    "category": "تخصصی مس و متالورژی",
    "theme": "copper",
    "format": "PDF",
    "mb": 10.0,
    "featured": false,
    "summary": "راهنمای علمی بررسی و بهینه‌سازی سلول‌ها و مدارهای فلوتاسیون مس (بخش اول).",
    "url": "uploads/42/2023/Aug/13/3-Flotation-P1-Audit-Manual-banisi-S-E-F.pdf"
  },
  {
    "id": "book-cu-10",
    "kind": "book",
    "title": "راهنمای ممیزی تیکنرهای مس و مولیبدن",
    "author": "دکتر صمد بنیسی",
    "category": "تخصصی مس و متالورژی",
    "theme": "sky",
    "format": "PDF",
    "mb": 4.0,
    "featured": false,
    "summary": "اصول ممیزی و بهره‌برداری بهینه از تیکنرهای کنسانتره مس و مولیبدن.",
    "url": "uploads/42/2023/Aug/13/4-Cu-Mo-Thickeners-Audit-Manual-Banisi-E-F-s.pdf"
  },
  {
    "id": "book-cu-11",
    "kind": "book",
    "title": "راهنمای ممیزی مدارهای آسیاب‌کنی — بخش ۲",
    "author": "دکتر صمد بنیسی",
    "category": "تخصصی مس و متالورژی",
    "theme": "copper",
    "format": "PDF",
    "mb": 13.5,
    "featured": false,
    "summary": "ادامه راهنمای تخصصی تحلیل و عیب‌یابی مدارهای خردایش و آسیاب‌کنی.",
    "url": "uploads/42/2023/Aug/13/6-Grinding-p2-Audit-Manual-Banisi-E-F-s.pdf"
  },
  {
    "id": "book-cu-12",
    "kind": "book",
    "title": "Flotation P2 Audit Manual banisi S E F",
    "author": "امور آموزش مجتمع مس سرچشمه",
    "category": "تخصصی مس و متالورژی",
    "theme": "sky",
    "format": "PDF",
    "mb": 12.6,
    "featured": false,
    "summary": "منبع آموزشی و تخصصی بارگذاری‌شده در سامانه آموزش.",
    "url": "uploads/42/2023/Aug/13/7-Flotation-P2-Audit-Manual-banisi-E-F-s.pdf"
  },
  {
    "id": "book-cu-13",
    "kind": "book",
    "title": "راهنمای ممیزی تیکنرهای باطله",
    "author": "دکتر صمد بنیسی",
    "category": "تخصصی مس و متالورژی",
    "theme": "copper",
    "format": "PDF",
    "mb": 3.9,
    "featured": false,
    "summary": "مرجع ممیزی سیستم‌های آبگیری و بازیابی آب در تیکنرهای باطله کارخانه تغلیظ.",
    "url": "uploads/42/2023/Aug/13/8-Tail-Thicker-Audit-Manual-banisi-E-F-s.pdf"
  },
  {
    "id": "book-cu-14",
    "kind": "book",
    "title": "کتاب فرآیند ذوب — فصل ۱: سنگ‌شکن‌ها و بلندینگ",
    "author": "امور ذوب مجتمع مس سرچشمه",
    "category": "تخصصی مس و متالورژی",
    "theme": "sky",
    "format": "PDF",
    "mb": 5.5,
    "featured": false,
    "summary": "آشنایی با تجهیزات خردایش، اختلاط کنسانتره و آماده‌سازی خوراک کارخانه ذوب.",
    "url": "uploads/42/2023/Aug/13/%D9%81%D8%B5%D9%84-%D8%A7%D9%88%D9%84-%D8%B3%D9%86%DA%AF_%D8%B4%DA%A9%D9%86_%D9%87%D8%A7-%D9%88-%D8%A8%D9%84%D9%86%D8%AF%DB%8C%D9%86%DA%AF.pdf"
  },
  {
    "id": "book-cu-15",
    "kind": "book",
    "title": "کتاب فرآیند ذوب — فصل ۲: خشک‌کن بخار (استیم درایر)",
    "author": "امور ذوب مجتمع مس سرچشمه",
    "category": "تخصصی مس و متالورژی",
    "theme": "copper",
    "format": "PDF",
    "mb": 5.1,
    "featured": false,
    "summary": "اصول عملکرد، بهره‌برداری و کنترل سیستم استیم درایر در خط ذوب مس.",
    "url": "uploads/42/2023/Aug/13/%D9%81%D8%B5%D9%84-%D8%AF%D9%88%D9%85-%D8%A7%D8%B3%D8%AA%DB%8C%D9%85-%D8%AF%D8%B1%D8%A7%DB%8C%D8%B1.pdf"
  },
  {
    "id": "book-cu-16",
    "kind": "book",
    "title": "کتاب فرآیند ذوب — فصل ۳: کوره فلش",
    "author": "امور ذوب مجتمع مس سرچشمه",
    "category": "تخصصی مس و متالورژی",
    "theme": "sky",
    "format": "PDF",
    "mb": 15.5,
    "featured": true,
    "summary": "تشریح کامل ساختار، واکنش‌های متالورژیکی و بهره‌برداری از کوره ذوب فلش.",
    "url": "uploads/42/2023/Aug/13/%D9%81%D8%B5%D9%84-%D8%B3%D9%88%D9%85-%DA%A9%D9%88%D8%B1%D9%87-%D9%81%D9%84%D8%B4.pdf"
  },
  {
    "id": "book-cu-17",
    "kind": "book",
    "title": "کتاب فرآیند ذوب — فصل ۴: کنورتر",
    "author": "امور ذوب مجتمع مس سرچشمه",
    "category": "تخصصی مس و متالورژی",
    "theme": "copper",
    "format": "PDF",
    "mb": 7.0,
    "featured": false,
    "summary": "اصول تبدیل مات مس به مس بلیستر و مدیریت عملیات کوره‌های کنورتر.",
    "url": "uploads/42/2023/Aug/13/%D9%81%D8%B5%D9%84-%DA%86%D9%87%D8%A7%D8%B1%D9%85-%DA%A9%D9%86%D9%88%D8%B1%D8%AA%D8%B1.pdf"
  },
  {
    "id": "book-cu-18",
    "kind": "book",
    "title": "کتاب فرآیند ذوب — فصل ۵: کوره‌های آند و ریخته‌گری",
    "author": "امور ذوب مجتمع مس سرچشمه",
    "category": "تخصصی مس و متالورژی",
    "theme": "sky",
    "format": "PDF",
    "mb": 9.5,
    "featured": false,
    "summary": "مراحل تصفیه حرارتی مس و عملیات ریخته‌گری آندهای مس در واحد ذوب.",
    "url": "uploads/42/2023/Aug/13/%D9%81%D8%B5%D9%84-%D9%BE%D9%86%D8%AC%D9%85-%DA%A9%D9%88%D8%B1%D9%87_%D9%87%D8%A7%DB%8C-%D8%A2%D9%86%D8%AF-%D9%88-%D8%B1%DB%8C%D8%AE%D8%AA%D9%87-%DA%AF%D8%B1%DB%8C.pdf"
  },
  {
    "id": "book-cu-19",
    "kind": "book",
    "title": "کتاب فرآیند ذوب — فصل ۶: بویلر بازیاب حرارت",
    "author": "امور ذوب مجتمع مس سرچشمه",
    "category": "تخصصی مس و متالورژی",
    "theme": "copper",
    "format": "PDF",
    "mb": 6.4,
    "featured": false,
    "summary": "آشنایی با سیستم بویلر بازیاب حرارت گازهای خروجی کوره فلش و تولید بخار.",
    "url": "uploads/42/2023/Aug/13/%D9%81%D8%B5%D9%84-%D8%B4%D8%B4%D9%85-%D8%A8%D9%88%DB%8C%D9%84%D8%B1-%D8%A8%D8%A7%D8%B2%DB%8C%D8%A7%D8%A8-%D8%AD%D8%B1%D8%A7%D8%B1%D8%AA-%DA%AF%D8%A7%D8%B2-%DA%A9%D9%88%D8%B1%D9%87-%D9%81%D9%84%D8%B4.pdf"
  },
  {
    "id": "book-cu-20",
    "kind": "book",
    "title": "کتاب فرآیند ذوب — فصل ۷: فیلترهای الکترواستاتیکی",
    "author": "امور ذوب مجتمع مس سرچشمه",
    "category": "تخصصی مس و متالورژی",
    "theme": "sky",
    "format": "PDF",
    "mb": 9.3,
    "featured": false,
    "summary": "عملکرد سیستم غبارگیری الکترواستاتیکی و حفاظت محیط زیست در کارخانه ذوب.",
    "url": "uploads/42/2023/Aug/13/%D9%81%D8%B5%D9%84-%D9%87%D9%81%D8%AA%D9%85-%D9%81%DB%8C%D9%84%D8%AA%D8%B1%D9%87%D8%A7%DB%8C-%D8%A7%D9%84%DA%A9%D8%AA%D8%B1%D9%88%D8%A7%D8%B3%D8%AA%D8%A7%D8%AA%DB%8C%DA%A9%DB%8C.pdf"
  },
  {
    "id": "book-cu-21",
    "kind": "book",
    "title": "آشنایی با فرآیندها، تجهیزات و شرح خدمات امور لیچینگ",
    "author": "امور لیچینگ مجتمع مس سرچشمه",
    "category": "تخصصی مس و متالورژی",
    "theme": "copper",
    "format": "PDF",
    "mb": 15.5,
    "featured": true,
    "summary": "مرجع آموزشی فرآیندهای هیدرومتالورژی، لیچینگ، استخراج حلالی و الکترووینینگ.",
    "url": "uploads/42/2023/Aug/14/liching.pdf"
  },
  {
    "id": "book-cu-22",
    "kind": "book",
    "title": "کتاب جامع فرآوری مس (Copper Processing)",
    "author": "مرجع بین‌المللی متالورژی مس",
    "category": "تخصصی مس و متالورژی",
    "theme": "sky",
    "format": "PDF",
    "mb": 8.5,
    "featured": true,
    "summary": "کتاب مرجع انگلیسی درباره زنجیره کامل فرآوری، تغلیظ و استخراج مس.",
    "url": "uploads/42/2023/Aug/13/Copper-Processing.pdf"
  },
  {
    "id": "book-ind-1",
    "kind": "book",
    "title": "علوم رفتاری",
    "author": "واحد آموزش صنایع، مالی و اداری",
    "category": "مدیریت، صنایع و مهارت‌های نرم",
    "theme": "teal",
    "format": "PDF",
    "mb": 1.1,
    "featured": true,
    "summary": "جزوه و کتابچه آموزشی «علوم رفتاری» ویژه ارتقای مهارت‌های سرپرستی، ارتباطی و بهره‌وری کارکنان.",
    "url": "uploads/42/2025/Jan/13/%D8%B9%D9%84%D9%88%D9%85%20%D8%B1%D9%81%D8%AA%D8%A7%D8%B1%DB%8C.pdf"
  },
  {
    "id": "book-ind-2",
    "kind": "book",
    "title": "گزارش نویسی جرم و حادثه",
    "author": "واحد آموزش صنایع، مالی و اداری",
    "category": "مدیریت، صنایع و مهارت‌های نرم",
    "theme": "indigo",
    "format": "PDF",
    "mb": 0.5,
    "featured": false,
    "summary": "جزوه و کتابچه آموزشی «گزارش نویسی جرم و حادثه» ویژه ارتقای مهارت‌های سرپرستی، ارتباطی و بهره‌وری کارکنان.",
    "url": "uploads/42/2025/Jan/13/%DA%AF%D8%B2%D8%A7%D8%B1%D8%B4%20%D9%86%D9%88%DB%8C%D8%B3%DB%8C%20%D8%AC%D8%B1%D9%85%20%D9%88%20%D8%AD%D8%A7%D8%AF%D8%AB%D9%87.pdf"
  },
  {
    "id": "book-ind-3",
    "kind": "book",
    "title": "نقشه خوانی",
    "author": "واحد آموزش صنایع، مالی و اداری",
    "category": "مدیریت، صنایع و مهارت‌های نرم",
    "theme": "teal",
    "format": "PDF",
    "mb": 1.5,
    "featured": false,
    "summary": "جزوه و کتابچه آموزشی «نقشه خوانی» ویژه ارتقای مهارت‌های سرپرستی، ارتباطی و بهره‌وری کارکنان.",
    "url": "uploads/42/2025/Jan/13/%D9%86%D9%82%D8%B4%D9%87%20%D8%AE%D9%88%D8%A7%D9%86%DB%8C.pdf"
  },
  {
    "id": "book-ind-4",
    "kind": "book",
    "title": "مدیریت استرس",
    "author": "واحد آموزش صنایع، مالی و اداری",
    "category": "مدیریت، صنایع و مهارت‌های نرم",
    "theme": "indigo",
    "format": "PDF",
    "mb": 1.2,
    "featured": true,
    "summary": "جزوه و کتابچه آموزشی «مدیریت استرس» ویژه ارتقای مهارت‌های سرپرستی، ارتباطی و بهره‌وری کارکنان.",
    "url": "uploads/42/2025/Jan/20/%D9%85%D8%AF%DB%8C%D8%B1%DB%8C%D8%AA%20%D8%A7%D8%B3%D8%AA%D8%B1%D8%B3.pdf"
  },
  {
    "id": "book-ind-5",
    "kind": "book",
    "title": "تفویض اختیار",
    "author": "واحد آموزش صنایع، مالی و اداری",
    "category": "مدیریت، صنایع و مهارت‌های نرم",
    "theme": "teal",
    "format": "ZIP",
    "mb": 1.7,
    "featured": false,
    "summary": "جزوه و کتابچه آموزشی «تفویض اختیار» ویژه ارتقای مهارت‌های سرپرستی، ارتباطی و بهره‌وری کارکنان.",
    "url": "uploads/42/2025/Jan/13/%D8%AC%D8%B2%D9%88%D9%87%20%D8%AA%D9%81%D9%88%DB%8C%D8%B6%20%D8%A7%D8%AE%D8%AA%DB%8C%D8%A7%D8%B1.zip"
  },
  {
    "id": "book-ind-6",
    "kind": "book",
    "title": "آشنایی با تکنیک ها و ابزارهای مدیریت دانش",
    "author": "واحد آموزش صنایع، مالی و اداری",
    "category": "مدیریت، صنایع و مهارت‌های نرم",
    "theme": "indigo",
    "format": "ZIP",
    "mb": 2.3,
    "featured": false,
    "summary": "جزوه و کتابچه آموزشی «آشنایی با تکنیک ها و ابزارهای مدیریت دانش» ویژه ارتقای مهارت‌های سرپرستی، ارتباطی و بهره‌وری کارکنان.",
    "url": "uploads/42/2025/Jan/13/%D8%AC%D8%B2%D9%88%D9%87%20%D8%A2%D8%B4%D9%86%D8%A7%DB%8C%DB%8C%20%D8%A8%D8%A7%20%D8%AA%DA%A9%D9%86%DB%8C%DA%A9%20%D9%87%D8%A7%20%D9%88%20%D8%A7%D8%A8%D8%B2.zip"
  },
  {
    "id": "book-ind-7",
    "kind": "book",
    "title": "مهارت کنترل خشم",
    "author": "واحد آموزش صنایع، مالی و اداری",
    "category": "مدیریت، صنایع و مهارت‌های نرم",
    "theme": "teal",
    "format": "ZIP",
    "mb": 0.3,
    "featured": false,
    "summary": "جزوه و کتابچه آموزشی «مهارت کنترل خشم» ویژه ارتقای مهارت‌های سرپرستی، ارتباطی و بهره‌وری کارکنان.",
    "url": "uploads/42/2025/Jan/13/%D9%85%D9%87%D8%A7%D8%B1%D8%AA%20%DA%A9%D9%86%D8%AA%D8%B1%D9%84%20%D8%AE.zip"
  },
  {
    "id": "book-ind-8",
    "kind": "book",
    "title": "تفکر انتقادی",
    "author": "واحد آموزش صنایع، مالی و اداری",
    "category": "مدیریت، صنایع و مهارت‌های نرم",
    "theme": "indigo",
    "format": "ZIP",
    "mb": 0.1,
    "featured": false,
    "summary": "جزوه و کتابچه آموزشی «تفکر انتقادی» ویژه ارتقای مهارت‌های سرپرستی، ارتباطی و بهره‌وری کارکنان.",
    "url": "uploads/42/2025/Jan/13/__%D9%BE%D8%A7%D9%88%D8%B1%D9%BE%D9%88%DB%8C%D9%86%D8%AA%20%D8%AA%D9%81%DA%A9%D8%B1%20%D8%A7%D9%86%D8%AA%D9%82%D8%A7%D8%AF%DB%8C%201_%20(1).zip"
  },
  {
    "id": "book-ind-9",
    "kind": "book",
    "title": "توسعه مهارت های فردی در محیط",
    "author": "واحد آموزش صنایع، مالی و اداری",
    "category": "مدیریت، صنایع و مهارت‌های نرم",
    "theme": "teal",
    "format": "ZIP",
    "mb": 2.7,
    "featured": false,
    "summary": "جزوه و کتابچه آموزشی «توسعه مهارت های فردی در محیط» ویژه ارتقای مهارت‌های سرپرستی، ارتباطی و بهره‌وری کارکنان.",
    "url": "uploads/42/2025/Jan/13/%D8%AC%D8%B2%D9%88%D9%87%20%D8%AA%D9%88%D8%B3%D8%B9%D9%87%20%D9%85%D9%87%D8%A7%D8%B1%D8%AA%20%D9%87%D8%A7%DB%8C%20%D9%81%D8%B1%D8%AF%DB%8C%20%D8%AF%D8%B1.zip"
  },
  {
    "id": "book-ind-10",
    "kind": "book",
    "title": "کار تیمی",
    "author": "واحد آموزش صنایع، مالی و اداری",
    "category": "مدیریت، صنایع و مهارت‌های نرم",
    "theme": "indigo",
    "format": "PDF",
    "mb": 3.5,
    "featured": true,
    "summary": "جزوه و کتابچه آموزشی «کار تیمی» ویژه ارتقای مهارت‌های سرپرستی، ارتباطی و بهره‌وری کارکنان.",
    "url": "uploads/42/2025/Jan/18/%D9%81%D8%A7%DB%8C%D9%84%20%D8%A7%D8%B1%D8%A7%D8%A6%D9%87%20%DA%A9%D8%A7%D8%B1%20%D8%AA%DB%8C%D9%85%DB%8C.pdf"
  },
  {
    "id": "book-ind-11",
    "kind": "book",
    "title": "فن بیان و توسعه مهارت های ارتباط بین فردی",
    "author": "واحد آموزش صنایع، مالی و اداری",
    "category": "مدیریت، صنایع و مهارت‌های نرم",
    "theme": "teal",
    "format": "PDF",
    "mb": 6.1,
    "featured": true,
    "summary": "جزوه و کتابچه آموزشی «فن بیان و توسعه مهارت های ارتباط بین فردی» ویژه ارتقای مهارت‌های سرپرستی، ارتباطی و بهره‌وری کارکنان.",
    "url": "uploads/42/2025/Jan/13/%D8%AF%D9%88%D8%B1%D9%87_%D8%AC%D8%A7%D9%85%D8%B9_%D9%81%D9%86_%D8%A8.pdf"
  },
  {
    "id": "book-ind-12",
    "kind": "book",
    "title": "حفاظت گفتار",
    "author": "واحد آموزش صنایع، مالی و اداری",
    "category": "مدیریت، صنایع و مهارت‌های نرم",
    "theme": "indigo",
    "format": "PDF",
    "mb": 1.2,
    "featured": false,
    "summary": "جزوه و کتابچه آموزشی «حفاظت گفتار» ویژه ارتقای مهارت‌های سرپرستی، ارتباطی و بهره‌وری کارکنان.",
    "url": "uploads/42/2025/Jan/18/%D8%AD%D9%81%D8%A7%D8%B8%D8%AA%20%DA%AF%D9%81%D8%AA%D8%A7%D8%B1.pdf"
  },
  {
    "id": "book-ind-13",
    "kind": "book",
    "title": "جزوه اصول سرپرستی",
    "author": "واحد آموزش صنایع، مالی و اداری",
    "category": "مدیریت، صنایع و مهارت‌های نرم",
    "theme": "teal",
    "format": "PDF",
    "mb": 1.7,
    "featured": true,
    "summary": "جزوه و کتابچه آموزشی «جزوه اصول سرپرستی» ویژه ارتقای مهارت‌های سرپرستی، ارتباطی و بهره‌وری کارکنان.",
    "url": "uploads/42/2025/Jan/18/%D8%AC%D8%B2%D9%88%D9%87%20%D8%A7%D8%B5%D9%88%D9%84%20%D8%B3%D8%B1%D9%BE%D8%B1%D8%B3%D8%AA%DB%8C.pdf"
  },
  {
    "id": "book-ind-14",
    "kind": "book",
    "title": "راهنمای مکاتبات اداری",
    "author": "واحد آموزش صنایع، مالی و اداری",
    "category": "مدیریت، صنایع و مهارت‌های نرم",
    "theme": "indigo",
    "format": "PDF",
    "mb": 7.8,
    "featured": false,
    "summary": "جزوه و کتابچه آموزشی «راهنمای مکاتبات اداری» ویژه ارتقای مهارت‌های سرپرستی، ارتباطی و بهره‌وری کارکنان.",
    "url": "uploads/42/2025/Jan/18/%D8%B1%D8%A7%D9%87%D9%86%D9%85%D8%A7%DB%8C%20%D9%85%DA%A9%D8%A7%D8%AA%D8%A8%D8%A7%D8%AA%20%D8%A7%D8%AF%D8%A7%D8%B1%DB%8C.pdf"
  },
  {
    "id": "book-ind-15",
    "kind": "book",
    "title": "جزوه نظام آراستگی محیط کار (5S)",
    "author": "واحد آموزش صنایع، مالی و اداری",
    "category": "مدیریت، صنایع و مهارت‌های نرم",
    "theme": "teal",
    "format": "PDF",
    "mb": 6.8,
    "featured": true,
    "summary": "جزوه و کتابچه آموزشی «جزوه نظام آراستگی محیط کار (5S)» ویژه ارتقای مهارت‌های سرپرستی، ارتباطی و بهره‌وری کارکنان.",
    "url": "uploads/42/2025/Jan/18/%D8%AC%D8%B2%D9%88%D9%87%205S.pdf"
  },
  {
    "id": "book-ind-16",
    "kind": "book",
    "title": "مهارت ارتباط موثر",
    "author": "واحد آموزش صنایع، مالی و اداری",
    "category": "مدیریت، صنایع و مهارت‌های نرم",
    "theme": "indigo",
    "format": "PDF",
    "mb": 5.1,
    "featured": true,
    "summary": "جزوه و کتابچه آموزشی «مهارت ارتباط موثر» ویژه ارتقای مهارت‌های سرپرستی، ارتباطی و بهره‌وری کارکنان.",
    "url": "uploads/42/2025/Jan/20/%D9%85%D9%87%D8%A7%D8%B1%D8%AA%20%D8%A7%D8%B1%D8%AA%D8%A8%D8%A7%D8%B7%20%D9%85%D9%88%D8%AB%D8%B1_1.pdf"
  },
  {
    "id": "book-hse-1",
    "kind": "book",
    "title": "ارگونومی کاربردی",
    "author": "واحد آموزش ایمنی و بهداشت (HSE)",
    "category": "ایمنی و بهداشت (HSE)",
    "theme": "amber",
    "format": "PDF",
    "mb": 7.4,
    "featured": true,
    "summary": "مرجع کاربردی ایمنی و بهداشت صنعتی «ارگونومی کاربردی» جهت مطالعه کارکنان، سرپرستان و پیمانکاران مجتمع.",
    "url": "uploads/42/2024/Oct/23/%D8%A7%D8%B1%DA%AF%D9%88%D9%86%D9%88%D9%85%DB%8C%20%DA%A9%D8%A7%D8%B1%D8%A8%D8%B1%D8%AF%DB%8C.pdf"
  },
  {
    "id": "book-hse-2",
    "kind": "book",
    "title": "دوره آموزشی ایمنی معادن روباز",
    "author": "واحد آموزش ایمنی و بهداشت (HSE)",
    "category": "ایمنی و بهداشت (HSE)",
    "theme": "slate",
    "format": "PDF",
    "mb": 9.7,
    "featured": true,
    "summary": "مرجع کاربردی ایمنی و بهداشت صنعتی «دوره آموزشی ایمنی معادن روباز» جهت مطالعه کارکنان، سرپرستان و پیمانکاران مجتمع.",
    "url": "uploads/42/2024/Oct/23/%D8%AF%D9%88%D8%B1%D9%87%20%D8%A2%D9%85%D9%88%D8%B2%D8%B4%DB%8C%20%D8%A7%DB%8C%D9%85%D9%86%DB%8C%20%D9%85%D8%B9%D8%A7%D8%AF%D9%86%20%D8%B1%D9%88%D8%A8%D8%A7%D8%B2%201403.pdf"
  },
  {
    "id": "book-hse-3",
    "kind": "book",
    "title": "دوره ایمنی تعمیرات مکانیک",
    "author": "واحد آموزش ایمنی و بهداشت (HSE)",
    "category": "ایمنی و بهداشت (HSE)",
    "theme": "amber",
    "format": "PDF",
    "mb": 17.7,
    "featured": false,
    "summary": "مرجع کاربردی ایمنی و بهداشت صنعتی «دوره ایمنی تعمیرات مکانیک» جهت مطالعه کارکنان، سرپرستان و پیمانکاران مجتمع.",
    "url": "uploads/42/2024/Oct/23/%D8%AF%D9%88%D8%B1%D9%87%20%D8%A7%DB%8C%D9%85%D9%86%DB%8C%20%D8%AA%D8%B9%D9%85%DB%8C%D8%B1%D8%A7%D8%AA%20%D9%85%DA%A9%D8%A7%D9%86%DB%8C%DA%A9%20%D8%A8%D9%87%D8%A7%D8%B1%20403.pdf"
  },
  {
    "id": "book-hse-4",
    "kind": "book",
    "title": "دوره ایمنی محورهای در گردش",
    "author": "واحد آموزش ایمنی و بهداشت (HSE)",
    "category": "ایمنی و بهداشت (HSE)",
    "theme": "slate",
    "format": "PDF",
    "mb": 8.0,
    "featured": false,
    "summary": "مرجع کاربردی ایمنی و بهداشت صنعتی «دوره ایمنی محورهای در گردش» جهت مطالعه کارکنان، سرپرستان و پیمانکاران مجتمع.",
    "url": "uploads/42/2024/Oct/23/%D8%AF%D9%88%D8%B1%D9%87_%D8%A7%DB%8C%D9%85%D9%86%DB%8C_%D9%85%D8%AD%D9%88%D8%B1%D9%87%D8%A7%DB%8C_%D8%AF%D8%B1_%DA%AF%D8%B1%D8%AF%D8%B4_%D9%BE%D8%A7%DB%8C%DB%8C%D8%B2_1403.pdf"
  },
  {
    "id": "book-hse-5",
    "kind": "book",
    "title": "دوره ایمنی کار با اسید سولفوریک",
    "author": "واحد آموزش ایمنی و بهداشت (HSE)",
    "category": "ایمنی و بهداشت (HSE)",
    "theme": "amber",
    "format": "PDF",
    "mb": 3.5,
    "featured": false,
    "summary": "مرجع کاربردی ایمنی و بهداشت صنعتی «دوره ایمنی کار با اسید سولفوریک» جهت مطالعه کارکنان، سرپرستان و پیمانکاران مجتمع.",
    "url": "uploads/42/2024/Oct/23/%D8%AF%D9%88%D8%B1%D9%87_%D8%A7%DB%8C%D9%85%D9%86%DB%8C_%DA%A9%D8%A7%D8%B1_%D8%A8%D8%A7_%D8%A7%D8%B3%DB%8C%D8%AF_%D8%B3%D9%88%D9%84%D9%81%D9%88%D8%B1%DB%8C%DA%A9_%D8%AA%D8%A7%D8%A8%D8%B3%D8%AA%D8%A7%D9%86_1403.pdf"
  },
  {
    "id": "book-hse-6",
    "kind": "book",
    "title": "دوره ایمنی ماشین آلات سنگین",
    "author": "واحد آموزش ایمنی و بهداشت (HSE)",
    "category": "ایمنی و بهداشت (HSE)",
    "theme": "slate",
    "format": "PDF",
    "mb": 10.1,
    "featured": false,
    "summary": "مرجع کاربردی ایمنی و بهداشت صنعتی «دوره ایمنی ماشین آلات سنگین» جهت مطالعه کارکنان، سرپرستان و پیمانکاران مجتمع.",
    "url": "uploads/42/2024/Oct/23/%D8%AF%D9%88%D8%B1%D9%87%20%D8%A7%DB%8C%D9%85%D9%86%DB%8C%20%D9%85%D8%A7%D8%B4%DB%8C%D9%86%20%D8%A2%D9%84%D8%A7%D8%AA%20%D8%B3%D9%86%DA%AF%DB%8C%D9%86%201403%20(1).pdf"
  },
  {
    "id": "book-hse-7",
    "kind": "book",
    "title": "دوره جرثقیلهای سقفی و تجهیزات باربرداری",
    "author": "واحد آموزش ایمنی و بهداشت (HSE)",
    "category": "ایمنی و بهداشت (HSE)",
    "theme": "amber",
    "format": "PDF",
    "mb": 11.5,
    "featured": false,
    "summary": "مرجع کاربردی ایمنی و بهداشت صنعتی «دوره جرثقیلهای سقفی و تجهیزات باربرداری» جهت مطالعه کارکنان، سرپرستان و پیمانکاران مجتمع.",
    "url": "uploads/42/2024/Oct/23/%D8%AF%D9%88%D8%B1%D9%87_%D8%AC%D8%B1%D8%AB%D9%82%DB%8C%D9%84%D9%87%D8%A7%DB%8C_%D8%B3%D9%82%D9%81%DB%8C_%D9%88_%D8%AA%D8%AC%D9%87%DB%8C%D8%B2%D8%A7%D8%AA_%D8%A8%D8%A7%D8%B1%D8%A8%D8%B1%D8%AF%D8%A7%D8%B1%DB%8C_%D8%AA%D8%A7%D8%A8%D8%B3%D8%AA%D8%A7%D9%86_1403.pdf"
  },
  {
    "id": "book-hse-8",
    "kind": "book",
    "title": "ایمنی تعمیرات نوار نقاله ها",
    "author": "واحد آموزش ایمنی و بهداشت (HSE)",
    "category": "ایمنی و بهداشت (HSE)",
    "theme": "slate",
    "format": "PDF",
    "mb": 6.4,
    "featured": false,
    "summary": "مرجع کاربردی ایمنی و بهداشت صنعتی «ایمنی تعمیرات نوار نقاله ها» جهت مطالعه کارکنان، سرپرستان و پیمانکاران مجتمع.",
    "url": "uploads/42/2024/Oct/23/%D8%A7%DB%8C%D9%85%D9%86%DB%8C_%D8%AA%D8%B9%D9%85%DB%8C%D8%B1%D8%A7%D8%AA_%D9%86%D9%88%D8%A7%D8%B1_%D9%86%D9%82%D8%A7%D9%84%D9%87_%D9%87%D8%A7_%D9%BE%D8%A7%DB%8C%DB%8C%D8%B2_1403.pdf"
  },
  {
    "id": "book-hse-9",
    "kind": "book",
    "title": "دوره ایمنی مراقبتکاران تغلیظ",
    "author": "واحد آموزش ایمنی و بهداشت (HSE)",
    "category": "ایمنی و بهداشت (HSE)",
    "theme": "amber",
    "format": "PDF",
    "mb": 19.7,
    "featured": false,
    "summary": "مرجع کاربردی ایمنی و بهداشت صنعتی «دوره ایمنی مراقبتکاران تغلیظ» جهت مطالعه کارکنان، سرپرستان و پیمانکاران مجتمع.",
    "url": "uploads/42/2024/Oct/23/%D8%AF%D9%88%D8%B1%D9%87%20%D8%A7%DB%8C%D9%85%D9%86%DB%8C%20%D9%85%D8%B1%D8%A7%D9%82%D8%A8%D8%AA%DA%A9%D8%A7%D8%B1%D8%A7%D9%86%20%D8%AA%D8%BA%D9%84%DB%8C%D8%B8%201402.pdf"
  },
  {
    "id": "book-hse-10",
    "kind": "book",
    "title": "دوره ایمنی تخصصی ذوب",
    "author": "واحد آموزش ایمنی و بهداشت (HSE)",
    "category": "ایمنی و بهداشت (HSE)",
    "theme": "slate",
    "format": "PDF",
    "mb": 8.4,
    "featured": false,
    "summary": "مرجع کاربردی ایمنی و بهداشت صنعتی «دوره ایمنی تخصصی ذوب» جهت مطالعه کارکنان، سرپرستان و پیمانکاران مجتمع.",
    "url": "uploads/42/2024/Oct/23/%D8%AF%D9%88%D8%B1%D9%87%20%D8%A7%DB%8C%D9%85%D9%86%DB%8C%20%D8%AA%D8%AE%D8%B5%D8%B5%DB%8C%20%D8%B0%D9%88%D8%A8%20%D9%85%D9%87%D8%B1%201403.pdf"
  },
  {
    "id": "book-hse-11",
    "kind": "book",
    "title": "دوره آموزشی ایمنی عمومی بدو استخدام",
    "author": "واحد آموزش ایمنی و بهداشت (HSE)",
    "category": "ایمنی و بهداشت (HSE)",
    "theme": "amber",
    "format": "PDF",
    "mb": 27.7,
    "featured": true,
    "summary": "مرجع کاربردی ایمنی و بهداشت صنعتی «دوره آموزشی ایمنی عمومی بدو استخدام» جهت مطالعه کارکنان، سرپرستان و پیمانکاران مجتمع.",
    "url": "uploads/42/2024/Oct/23/%D8%AF%D9%88%D8%B1%D9%87%20%D8%A2%D9%85%D9%88%D8%B2%D8%B4%DB%8C%20%D8%A7%DB%8C%D9%85%D9%86%DB%8C%20%D8%B9%D9%85%D9%88%D9%85%DB%8C%20%D8%A8%D8%AF%D9%88%20%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85.pdf"
  },
  {
    "id": "book-hse-12",
    "kind": "book",
    "title": "دوره آموزشی ایمنی کار در ارتفاع حفاظت در برابر سقوط",
    "author": "واحد آموزش ایمنی و بهداشت (HSE)",
    "category": "ایمنی و بهداشت (HSE)",
    "theme": "slate",
    "format": "PDF",
    "mb": 30.3,
    "featured": true,
    "summary": "مرجع کاربردی ایمنی و بهداشت صنعتی «دوره آموزشی ایمنی کار در ارتفاع حفاظت در برابر سقوط» جهت مطالعه کارکنان، سرپرستان و پیمانکاران مجتمع.",
    "url": "uploads/42/2024/Oct/23/%D8%AF%D9%88%D8%B1%D9%87%20%D8%A2%D9%85%D9%88%D8%B2%D8%B4%DB%8C%20%D8%A7%DB%8C%D9%85%D9%86%DB%8C%20%DA%A9%D8%A7%D8%B1%20%D8%AF%D8%B1%20%D8%A7%D8%B1%D8%AA%D9%81%D8%A7%D8%B9%20%D8%AD%D9%81%D8%A7%D8%B8%D8%AA%20%D8%AF%D8%B1%20%D8%A8%D8%B1%D8%A7%D8%A8%D8%B1%20%D8%B3%D9%82%D9%88%D8%B7.pdf"
  }
];

  var ALL_ITEMS = PODCASTS.concat(BOOKS);
  var BOOKMARK_KEY = "cu_reading_bookmarks_v1";

  function loadBookmarks() {
    try {
      var raw = localStorage.getItem(BOOKMARK_KEY);
      var arr = raw ? JSON.parse(raw) : [];
      return Array.isArray(arr) ? arr : [];
    } catch (e) {
      return [];
    }
  }

  function saveBookmarks(list) {
    try {
      localStorage.setItem(BOOKMARK_KEY, JSON.stringify(list));
    } catch (e) {}
  }

    var PAGE_SIZE = 8;

  var state = {
    tab: "podcast",
    category: "all",
    query: "",
    sort: "featured",
    view: "grid",
    page: 1,
    activeId: null,
    bookmarks: loadBookmarks()
  };

  function toFa(n) {
    return String(n).replace(/[0-9]/g, function (d) {
      return "۰۱۲۳۴۵۶۷۸۹"[Number(d)];
    });
  }

  function formatMb(mb) {
    if (!mb || mb <= 0) return "مستقیم از سرور";
    if (mb >= 1024) {
      return toFa((mb / 1024).toFixed(2)) + " گیگابایت";
    }
    return toFa(Number(mb).toFixed(mb < 10 ? 1 : 0)) + " مگابایت";
  }

  function totalMb(item) {
    if (item.kind === "podcast") {
      return (item.parts || []).reduce(function (acc, p) {
        return acc + (Number(p.mb) || 0);
      }, 0);
    }
    return Number(item.mb) || 0;
  }

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function isBookmarked(id) {
    return state.bookmarks.indexOf(id) !== -1;
  }

  function toggleBookmark(id) {
    var idx = state.bookmarks.indexOf(id);
    if (idx === -1) {
      state.bookmarks.push(id);
    } else {
      state.bookmarks.splice(idx, 1);
    }
    saveBookmarks(state.bookmarks);
  }

  function getTotalFiles() {
    var podFiles = PODCASTS.reduce(function (s, p) {
      return s + (p.parts ? p.parts.length : 0);
    }, 0);
    return podFiles + BOOKS.length;
  }

  function getScopedItems() {
    return state.tab === "book" ? BOOKS : PODCASTS;
  }

  function getCategories(items) {
    var seen = {};
    var cats = ["all"];
    items.forEach(function (it) {
      if (it.category && !seen[it.category]) {
        seen[it.category] = true;
        cats.push(it.category);
      }
    });
    return cats;
  }

  function svgHeadphones() {
    return '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 18v-6a9 9 0 0 1 18 0v6"/><path d="M21 19a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3zM3 19a2 2 0 0 0 2 2h1a2 2 0 0 0 2-2v-3a2 2 0 0 0-2-2H3z"/></svg>';
  }

  function svgBook() {
    return '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>';
  }

  function svgDownload() {
    return '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>';
  }

  function svgSearch() {
    return '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>';
  }

  function svgStar(filled) {
    if (filled) {
      return '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" stroke="currentColor" stroke-width="1.6"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>';
    }
    return '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>';
  }

  function svgWave() {
    return '<svg class="cu-rd-cover-wave" viewBox="0 0 160 40" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><line x1="12" y1="24" x2="12" y2="16"/><line x1="24" y1="30" x2="24" y2="10"/><line x1="36" y1="34" x2="36" y2="6"/><line x1="48" y1="26" x2="48" y2="14"/><line x1="60" y1="32" x2="60" y2="8"/><line x1="72" y1="22" x2="72" y2="18"/><line x1="84" y1="36" x2="84" y2="4"/><line x1="96" y1="28" x2="96" y2="12"/><line x1="108" y1="33" x2="108" y2="7"/><line x1="120" y1="24" x2="120" y2="16"/><line x1="132" y1="30" x2="132" y2="10"/><line x1="144" y1="22" x2="144" y2="18"/></svg>';
  }

  function sortItems(list) {
    var copy = list.slice();
    if (state.sort === "alpha") {
      copy.sort(function (a, b) {
        return a.title.localeCompare(b.title, "fa");
      });
    } else if (state.sort === "parts") {
      copy.sort(function (a, b) {
        var pa = a.kind === "podcast" ? (a.parts ? a.parts.length : 1) : 1;
        var pb = b.kind === "podcast" ? (b.parts ? b.parts.length : 1) : 1;
        return pb - pa || totalMb(b) - totalMb(a);
      });
    } else if (state.sort === "size") {
      copy.sort(function (a, b) {
        return (totalMb(a) || 9999) - (totalMb(b) || 9999);
      });
    } else {
      copy.sort(function (a, b) {
        var fa = a.featured ? 1 : 0;
        var fb = b.featured ? 1 : 0;
        if (fb !== fa) return fb - fa;
        if (a.kind !== b.kind) return a.kind === "podcast" ? -1 : 1;
        return 0;
      });
    }
    return copy;
  }

  function renderCard(item) {
    var saved = isBookmarked(item.id);
    var isPod = item.kind === "podcast";
    var partCount = isPod ? (item.parts ? item.parts.length : 1) : 1;
    var mb = totalMb(item);
    var handout = isHandout(item);
    var badgeText = isPod
      ? "پادکست صوتی • " + toFa(partCount) + (partCount > 1 ? " پارت" : " فایل")
      : (handout ? "جزوه آموزشی • " : "کتاب تخصصی • ") + esc(item.format || "PDF");
    var themeCls = "is-theme-" + esc(item.theme || "sky");
    var kindLabel = isPod ? "پادکست کتابخوانی" : (handout ? "جزوه آموزشی" : "کتاب و راهنما");
    var featTag = item.featured ? '<span class="cu-rd-feat-dot">برگزیده</span>' : "";

    var footHtml = "";
    if (isPod) {
      footHtml =
        '<div class="cu-rd-card-foot">' +
        '<span class="cu-rd-size-tag">' + esc(formatMb(mb)) + '</span>' +
        '<button type="button" class="cu-rd-btn-primary" data-open-item="' + esc(item.id) + '">' +
        (partCount > 1 ? "دریافت " + toFa(partCount) + " قسمت ←" : "مشاهده و دانلود ←") +
        '</button>' +
        '</div>';
    } else {
      var u = fixUrl(item.url);
      var readBtn =
        item.format === "PDF"
          ? '<a class="cu-rd-btn-ghost" href="' + esc(u) + '" target="_blank" rel="noopener">مطالعه آنلاین</a>'
          : '<button type="button" class="cu-rd-btn-ghost" data-open-item="' + esc(item.id) + '">جزئیات</button>';
      footHtml =
        '<div class="cu-rd-card-foot">' +
        readBtn +
        '<a class="cu-rd-btn-primary" href="' + esc(u) + '" download target="_blank" rel="noopener">' +
        svgDownload() +
        '<span>دانلود (' + esc(formatMb(mb)) + ')</span>' +
        '</a>' +
        '</div>';
    }

    if (state.view === "list") {
      return (
        '<article class="cu-rd-row ' + themeCls + '">' +
        (isPod
          ? '<div class="cu-rd-row-icon has-art" data-open-item="' + esc(item.id) + '"><img class="cu-rd-row-thumb" data-cu-cover="' + esc(podcastCoverUrl(item)) + '" alt="' + esc(item.title) + '" loading="lazy" /></div>'
          : '<div class="cu-rd-row-icon" data-open-item="' + esc(item.id) + '">' + svgBook() + '</div>') +
        '<div class="cu-rd-row-main">' +
        '<div class="cu-rd-row-meta">' +
        '<span class="cu-rd-pill-kind ' + (isPod ? "is-pod" : "is-book") + '">' + kindLabel + '</span>' +
        '<span class="cu-rd-pill-cat">' + esc(item.category) + '</span>' +
        '<span class="cu-rd-pill-fmt">' + badgeText + '</span>' +
        featTag +
        '</div>' +
        '<h3 class="cu-rd-row-title" data-open-item="' + esc(item.id) + '">' + esc(item.title) + '</h3>' +
        '<p class="cu-rd-row-sub">' + esc(item.author) + ' — ' + esc(item.summary) + '</p>' +
        '</div>' +
        '<div class="cu-rd-row-actions">' +
        '<button type="button" class="cu-rd-save-btn' + (saved ? " is-saved" : "") + '" data-save-id="' + esc(item.id) + '" aria-label="نشان کردن" title="افزودن به نشان‌شده‌ها">' +
        svgStar(saved) +
        '</button>' +
        (isPod
          ? '<button type="button" class="cu-rd-btn-primary" data-open-item="' + esc(item.id) + '">دریافت فایل‌ها ←</button>'
          : '<a class="cu-rd-btn-primary" href="' + esc(fixUrl(item.url)) + '" download target="_blank" rel="noopener">' + svgDownload() + '<span>دانلود</span></a>') +
        '</div>' +
        '</article>'
      );
    }

    var podCover = isPod ? podcastCoverUrl(item) : "";
    var coverInner = isPod
      ? '<div class="cu-rd-cover has-art" data-open-item="' + esc(item.id) + '">' +
        '<img class="cu-rd-cover-bg" data-cu-cover="' + esc(podCover) + '" alt="" aria-hidden="true" loading="lazy" />' +
        '<div class="cu-rd-cover-scrim" aria-hidden="true"></div>' +
        '<div class="cu-rd-cover-top">' +
        '<span class="cu-rd-cover-badge">' + badgeText + '</span>' +
        '<button type="button" class="cu-rd-save-btn' + (saved ? " is-saved" : "") + '" data-save-id="' + esc(item.id) + '" aria-label="نشان کردن" title="افزودن به نشان‌شده‌ها">' +
        svgStar(saved) +
        '</button>' +
        '</div>' +
        '<div class="cu-rd-book-stage">' +
        '<div class="cu-rd-book-3d">' +
        '<img class="cu-rd-book-img" data-cu-cover="' + esc(podCover) + '" alt="' + esc(item.title) + '" loading="lazy" />' +
        '<span class="cu-rd-book-spine-sheen" aria-hidden="true"></span>' +
        '<span class="cu-rd-audio-pill" aria-hidden="true">' + svgHeadphones() + '</span>' +
        '</div>' +
        '</div>' +
        '<div class="cu-rd-cover-bottom">' +
        '<span class="cu-rd-cover-cat">' + esc(item.category) + '</span>' +
        featTag +
        '</div>' +
        '</div>'
      : '<div class="cu-rd-cover" data-open-item="' + esc(item.id) + '">' +
        '<div class="cu-rd-cover-spine" aria-hidden="true"></div>' +
        '<div class="cu-rd-cover-top">' +
        '<span class="cu-rd-cover-badge">' + badgeText + '</span>' +
        '<button type="button" class="cu-rd-save-btn' + (saved ? " is-saved" : "") + '" data-save-id="' + esc(item.id) + '" aria-label="نشان کردن" title="افزودن به نشان‌شده‌ها">' +
        svgStar(saved) +
        '</button>' +
        '</div>' +
        '<div class="cu-rd-cover-center">' +
        '<div class="cu-rd-cover-emblem">' + svgBook() + '</div>' +
        '<div class="cu-rd-cover-caption">' + esc(item.title) + '</div>' +
        '<div class="cu-rd-cover-rule"></div>' +
        '</div>' +
        '<div class="cu-rd-cover-bottom">' +
        '<span class="cu-rd-cover-cat">' + esc(item.category) + '</span>' +
        featTag +
        '</div>' +
        '</div>';

    return (
      '<article class="cu-rd-card ' + themeCls + '">' +
      coverInner +
      '<div class="cu-rd-body">' +
      '<h3 class="cu-rd-card-title" data-open-item="' + esc(item.id) + '">' + esc(item.title) + '</h3>' +
      '<div class="cu-rd-card-author">' + esc(item.author) + '</div>' +
      '<p class="cu-rd-card-desc">' + esc(item.summary) + '</p>' +
      footHtml +
      '</div>' +
      '</article>'
    );
  }

  function renderModal(item) {
    if (!item) return "";
    var isPod = item.kind === "podcast";
    var saved = isBookmarked(item.id);
    var mb = totalMb(item);
    var partsHtml = "";
    var tipHtml = "";

    if (isPod) {
      var parts = item.parts || [];
      if (parts.length > 1) {
        tipHtml =
          '<div class="cu-rd-modal-tip">' +
          '<strong>راهنمای فایل‌های چندقسمتی:</strong> برای استخراج صحیح فایل‌های صوتی (MP3)، هر ' +
          toFa(parts.length) +
          ' قسمت را در یک پوشه دانلود کرده و سپس روی قسمت اول گزینه Extract Here را بزنید.' +
          '</div>';
      }
      partsHtml =
        '<div class="cu-rd-parts-list">' +
        parts
          .map(function (pt, i) {
            var u = fixUrl(pt.url);
            return (
              '<a class="cu-rd-part-item" href="' + esc(u) + '" download target="_blank" rel="noopener">' +
              '<span class="cu-rd-part-num">' + toFa(i + 1) + '</span>' +
              '<span class="cu-rd-part-info">' +
              '<span class="cu-rd-part-name">' + esc(pt.label) + '</span>' +
              '<span class="cu-rd-part-meta">فرمت فشرده RAR (صوتی MP3) • ' + esc(formatMb(pt.mb)) + '</span>' +
              '</span>' +
              '<span class="cu-rd-part-dl">' + svgDownload() + '<span>دانلود</span></span>' +
              '</a>'
            );
          })
          .join("") +
        '</div>';
    } else {
      var uBook = fixUrl(item.url);
      partsHtml =
        '<div class="cu-rd-modal-book-actions">' +
        (item.format === "PDF"
          ? '<a class="cu-rd-btn-ghost is-lg" href="' + esc(uBook) + '" target="_blank" rel="noopener">باز کردن و مطالعه آنلاین PDF ↗</a>'
          : "") +
        '<a class="cu-rd-btn-primary is-lg" href="' + esc(uBook) + '" download target="_blank" rel="noopener">' +
        svgDownload() +
        '<span>دانلود مستقیم فایل ' + esc(item.format || "PDF") + ' (' + esc(formatMb(mb)) + ')</span>' +
        '</a>' +
        '</div>';
    }

    return (
      '<div class="cu-rd-modal-backdrop" id="cuRdModalBackdrop" role="dialog" aria-modal="true" aria-labelledby="cuRdModalTitle">' +
      '<div class="cu-rd-modal-card">' +
      '<div class="cu-rd-modal-head is-theme-' + esc(item.theme || "sky") + '">' +
      '<div class="cu-rd-modal-head-top">' +
      '<span class="cu-rd-cover-badge">' + (isPod ? "پادکست کتابخوانی" : "کتاب و منبع تخصصی") + ' • ' + esc(item.category) + '</span>' +
      '<div class="cu-rd-modal-head-btns">' +
      '<button type="button" class="cu-rd-save-btn' + (saved ? " is-saved" : "") + '" data-save-id="' + esc(item.id) + '" title="نشان کردن">' + svgStar(saved) + '</button>' +
      '<button type="button" class="cu-rd-modal-close" id="cuRdModalClose" aria-label="بستن">×</button>' +
      '</div>' +
      '</div>' +
      (isPod
        ? '<div class="cu-rd-modal-hero-row"><img class="cu-rd-modal-thumb" data-cu-cover="' + esc(podcastCoverUrl(item)) + '" alt="' + esc(item.title) + '" /><div><h3 id="cuRdModalTitle" class="cu-rd-modal-title">' + esc(item.title) + '</h3><div class="cu-rd-modal-author">' + esc(item.author) + ' • حجم کل: ' + esc(formatMb(mb)) + '</div></div></div>'
        : '<h3 id="cuRdModalTitle" class="cu-rd-modal-title">' + esc(item.title) + '</h3><div class="cu-rd-modal-author">' + esc(item.author) + ' • حجم کل: ' + esc(formatMb(mb)) + '</div>') +
      '</div>' +
      '<div class="cu-rd-modal-body">' +
      '<p class="cu-rd-modal-desc">' + esc(item.summary) + '</p>' +
      tipHtml +
      partsHtml +
      '</div>' +
      '</div>' +
      '</div>'
    );
  }

  function renderPagination(totalItems, totalPages) {
    if (totalPages <= 1) return "";
    var btns = "";
    btns += '<button type="button" class="cu-rd-pg-btn" data-rd-page="' + (state.page - 1) + '"' + (state.page <= 1 ? " disabled" : "") + '>قبلی</button>';
    for (var p = 1; p <= totalPages; p++) {
      btns += '<button type="button" class="cu-rd-pg-btn' + (p === state.page ? " is-active" : "") + '" data-rd-page="' + p + '">' + toFa(p) + '</button>';
    }
    btns += '<button type="button" class="cu-rd-pg-btn" data-rd-page="' + (state.page + 1) + '"' + (state.page >= totalPages ? " disabled" : "") + '>بعدی</button>';
    btns += '<span class="cu-rd-pg-info">صفحه ' + toFa(state.page) + ' از ' + toFa(totalPages) + ' (' + toFa(totalItems) + ' مورد)</span>';
    return '<nav class="cu-rd-pager" aria-label="صفحه‌بندی کتابخانه">' + btns + '</nav>';
  }

  function render() {
    var scoped = getScopedItems();
    var q = state.query.trim().toLowerCase();
    var filtered = scoped.filter(function (it) {
      if (!q) return true;
      var hay = (it.title + " " + it.author + " " + it.category + " " + it.summary).toLowerCase();
      return hay.indexOf(q) !== -1;
    });

    filtered = sortItems(filtered);

    var totalPages = Math.max(1, Math.ceil(filtered.length / PAGE_SIZE));
    if (state.page > totalPages) state.page = totalPages;
    if (state.page < 1) state.page = 1;
    var startIdx = (state.page - 1) * PAGE_SIZE;
    var pageItems = filtered.slice(startIdx, startIdx + PAGE_SIZE);

    var fullTabsHtml =
      '<div class="cu-rd-fulltabs" role="tablist" aria-label="انتخاب بخش کتابخانه">' +
      '<button type="button" role="tab" aria-selected="' + (state.tab !== "book" ? "true" : "false") + '" class="cu-rd-fulltab' + (state.tab !== "book" ? " is-active" : "") + '" data-rd-tab="podcast">' +
      '<div class="cu-rd-fulltab-main">' +
      '<span class="cu-rd-fulltab-ico">' + svgHeadphones() + '</span>' +
      '<div>' +
      '<div class="cu-rd-fulltab-title">پادکست‌های کتابخوانی</div>' +
      '<div class="cu-rd-fulltab-sub">کتاب‌های صوتی و خلاصه آثار برگزیده</div>' +
      '</div>' +
      '</div>' +
      '<span class="cu-rd-fulltab-pill">' + toFa(PODCASTS.length) + ' پادکست</span>' +
      '</button>' +
      '<button type="button" role="tab" aria-selected="' + (state.tab === "book" ? "true" : "false") + '" class="cu-rd-fulltab' + (state.tab === "book" ? " is-active" : "") + '" data-rd-tab="book">' +
      '<div class="cu-rd-fulltab-main">' +
      '<span class="cu-rd-fulltab-ico">' + svgBook() + '</span>' +
      '<div>' +
      '<div class="cu-rd-fulltab-title">کتاب‌ها و جزوات آموزشی</div>' +
      '<div class="cu-rd-fulltab-sub">منابع تخصصی مس، راهنماهای ممیزی و جزوات دوره‌ها</div>' +
      '</div>' +
      '</div>' +
      '<span class="cu-rd-fulltab-pill">' + toFa(BOOKS.length) + ' عنوان</span>' +
      '</button>' +
      '</div>';

    var contentHtml = "";
    if (!filtered.length) {
      contentHtml = '<div class="cu-cal-empty">موردی با این عبارت جست‌وجو پیدا نشد؛ عبارت جست‌وجو را تغییر دهید.</div>';
    } else if (state.tab !== "book") {
      contentHtml =
        '<section class="cu-rd-section">' +
        '<div class="cu-rd-sec-head">' +
        '<div>' +
        '<span class="cu-rd-sec-kicker">گوش دادن در مسیر کار و زمان آزاد</span>' +
        '<h3 class="cu-rd-sec-title">پادکست‌های کتابخوانی</h3>' +
        '</div>' +
        '</div>' +
        '<div class="cu-rd-grid">' +
        pageItems.map(renderCard).join("") +
        '</div>' +
        '</section>' +
        renderPagination(filtered.length, totalPages);
    } else {
      var pureBooks = pageItems.filter(function (x) { return !isHandout(x); });
      var handoutSubset = pageItems.filter(isHandout);
      if (pureBooks.length) {
        contentHtml +=
          '<section class="cu-rd-section">' +
          '<div class="cu-rd-sec-head">' +
          '<div>' +
          '<span class="cu-rd-sec-kicker">منابع مرجع، کتاب‌های تخصصی مس، متالورژی و راهنماهای ممیزی</span>' +
          '<h3 class="cu-rd-sec-title">کتاب‌ها و راهنماهای تخصصی</h3>' +
          '</div>' +
          '</div>' +
          '<div class="cu-rd-grid">' +
          pureBooks.map(renderCard).join("") +
          '</div>' +
          '</section>';
      }
      if (handoutSubset.length) {
        contentHtml +=
          '<section class="cu-rd-section">' +
          '<div class="cu-rd-sec-head">' +
          '<div>' +
          '<span class="cu-rd-sec-kicker">بسته‌های آموزشی، مهارت‌های نرم، مدیریت و ایمنی صنعتی (HSE)</span>' +
          '<h3 class="cu-rd-sec-title">جزوات و بسته‌های آموزشی دوره‌ها</h3>' +
          '</div>' +
          '</div>' +
          '<div class="cu-rd-grid">' +
          handoutSubset.map(renderCard).join("") +
          '</div>' +
          '</section>';
      }
      contentHtml += renderPagination(filtered.length, totalPages);
    }

    var activeItem = state.activeId
      ? ALL_ITEMS.find(function (x) { return x.id === state.activeId; })
      : null;

    root.innerHTML =
      '<div class="cu-rd-hero">' +
      '<div class="cu-rd-hero-top">' +
      '<div>' +
      '<span class="cu-off-kicker">● باشگاه کتابخوانی و کتابخانه صوتی دیجیتال</span>' +
      '<h2 class="cu-off-title">پادکست‌ها و کتاب‌های آموزشی مجتمع مس سرچشمه</h2>' +
      '<p class="cu-off-sub">مجموعه یکپارچه کتاب‌های صوتی، پادکست‌های برگزیده توسعه فردی و مدیریت، و کتابچه‌های تخصصی مس، متالورژی، صنایع و ایمنی — آماده مطالعه آنلاین و دریافت مستقیم.</p>' +
      '</div>' +
      '</div>' +
      '<div class="cu-rd-contest-strip">' +
      '<div class="cu-rd-contest-text">' +
      '<span class="cu-rd-contest-badge">مسابقات کتابخوانی</span>' +
      '<span>برای شرکت در آزمون‌ها و مسابقات کتابخوانی مجتمع مس سرچشمه، از لینک رسمی زیر اقدام کنید.</span>' +
      '</div>' +
      '<div class="cu-rd-contest-links">' +
      '<a href="/ketabkhani" class="cu-rd-contest-btn is-primary">ثبت‌نام مسابقه کتابخوانی ←</a>' +
      '</div>' +
      '</div>' +
      '<div class="cu-rd-tabs-bar">' +
      '<div class="cu-rd-search" style="width:100%;max-width:100%;">' +
      svgSearch() +
      '<input id="cuRdSearchInput" type="search" value="' + esc(state.query) + '" placeholder="جست‌وجوی نام کتاب، نویسنده یا موضوع..." aria-label="جست‌وجو در کتابخانه" />' +
      '</div>' +
      '</div>' +
      '</div>' +
      fullTabsHtml +
      contentHtml +
      renderModal(activeItem);

    bindEvents();
    hydratePodcastCovers();
  }

  function bindEvents() {
    root.querySelectorAll("[data-rd-tab]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.tab = btn.getAttribute("data-rd-tab") || "podcast";
        state.page = 1;
        render();
      });
    });

    root.querySelectorAll("[data-rd-view]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.view = btn.getAttribute("data-rd-view") || "grid";
        render();
      });
    });

    var searchInp = document.getElementById("cuRdSearchInput");
    if (searchInp) {
      searchInp.addEventListener("input", function () {
        state.query = searchInp.value || "";
        state.page = 1;
        var pos = searchInp.selectionStart || state.query.length;
        render();
        var next = document.getElementById("cuRdSearchInput");
        if (next) {
          next.focus();
          try {
            next.setSelectionRange(pos, pos);
          } catch (e) {}
        }
      });
    }

    var resetBtn = document.getElementById("cuRdResetFilters");
    if (resetBtn) {
      resetBtn.addEventListener("click", function () {
        state.query = "";
        state.category = "all";
        render();
      });
    }


    root.querySelectorAll("[data-rd-page]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var nextPg = parseInt(btn.getAttribute("data-rd-page") || "1", 10);
        if (!isNaN(nextPg) && nextPg >= 1) {
          state.page = nextPg;
          render();
          var tabsEl = root.querySelector(".cu-rd-fulltabs");
          if (tabsEl) tabsEl.scrollIntoView({ behavior: "smooth", block: "start" });
        }
      });
    });

    root.querySelectorAll("[data-save-id]").forEach(function (btn) {
      btn.addEventListener("click", function (e) {
        e.stopPropagation();
        var id = btn.getAttribute("data-save-id");
        if (id) {
          toggleBookmark(id);
          render();
        }
      });
    });

    root.querySelectorAll("[data-open-item]").forEach(function (el) {
      el.addEventListener("click", function (e) {
        if (e.target && e.target.closest("[data-save-id]")) return;
        var id = el.getAttribute("data-open-item");
        if (id) {
          state.activeId = id;
          render();
        }
      });
    });

    var closeBtn = document.getElementById("cuRdModalClose");
    var backdrop = document.getElementById("cuRdModalBackdrop");
    if (closeBtn) {
      closeBtn.addEventListener("click", function () {
        state.activeId = null;
        render();
      });
    }
    if (backdrop) {
      backdrop.addEventListener("click", function (e) {
        if (e.target === backdrop) {
          state.activeId = null;
          render();
        }
      });
    }
  }

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && state.activeId) {
      state.activeId = null;
      render();
    }
  });

  render();
})();
