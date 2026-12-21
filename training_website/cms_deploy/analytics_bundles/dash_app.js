/* NICICO Sarcheshmeh Training Analytics Dashboard 1405 v2.7 (Exact Local Parity: Employees Default + Class-Level Evals + Teacher Summary + Session Ceiling) */
(function () {
  if (!document.getElementById("cuAnalyticsStyle")) {
    var st = document.createElement("style");
    st.id = "cuAnalyticsStyle";
    st.textContent = "\n.cu-an-wrap {\n  --an-ink: #18181b;\n  --an-muted: #71717a;\n  --an-copper: #b04e2a;\n  --an-copper-50: #fdf6f2;\n  --an-copper-100: #fae8de;\n  --an-copper-200: #f4ceba;\n  --an-copper-400: #e08057;\n  --an-copper-500: #c8643c;\n  --an-copper-700: #923d22;\n  --an-copper-900: #612c1d;\n  --an-sky-50: #f3f8fc;\n  --an-sky-100: #e2eff8;\n  --an-sky-200: #c4dff1;\n  --an-sky-600: #2a669e;\n  --an-sky-700: #0369a1;\n  --an-sky-900: #0c4a6e;\n  --an-teal: #0f766e;\n  --an-teal-soft: #e6f7f5;\n  --an-amber: #b45309;\n  --an-amber-soft: #fef6e4;\n  --an-red: #b42318;\n  --an-red-soft: #fef2f2;\n  --an-border: #dcebf7;\n  --an-card: rgba(255, 255, 255, 0.96);\n  direction: rtl;\n  text-align: right;\n  font-family: \"dana\", Tahoma, system-ui, sans-serif;\n  color: var(--an-ink);\n  max-width: 1380px;\n  margin: 0 auto;\n  padding: 6px 0 38px;\n}\n.cu-an-wrap * { box-sizing: border-box; }\n\n/* Website mode on /dashamoozesh: hide inner breadcrumb + title banner so dashboard rises right under NAV */\nbody.cu-dash-page .cu-inner-header-content { display: none !important; }\nbody.cu-dash-page header.cu-inner-sky {\n  padding: 14px 24px 16px !important;\n  min-height: 0 !important;\n}\nbody.cu-dash-page .cu-hero-wrap { min-height: 0 !important; }\nbody.cu-dash-page .cu-inner-main { padding: 14px 0 36px !important; }\n\n/* Hero (Clean Sky & Copper Glassmorphism v2.2 — Logo + Title + Icon Actions) */\n.cu-an-hero {\n  position: relative;\n  overflow: hidden;\n  border-radius: 24px;\n  padding: 16px 22px;\n  background: linear-gradient(135deg, #0c4a6e 0%, #163a5c 48%, #612c1d 100%);\n  color: #ffffff;\n  box-shadow: 0 18px 42px rgba(12, 74, 110, 0.16);\n  margin-bottom: 14px;\n}\n.cu-an-hero::after {\n  content: \"\";\n  position: absolute;\n  top: -85px;\n  left: -65px;\n  width: 260px;\n  height: 260px;\n  border-radius: 50%;\n  background: radial-gradient(circle, rgba(224, 128, 87, 0.36) 0%, rgba(224, 128, 87, 0) 70%);\n  pointer-events: none;\n}\n.cu-an-hero-top {\n  position: relative;\n  z-index: 2;\n  display: flex;\n  flex-wrap: nowrap;\n  align-items: center;\n  justify-content: space-between;\n  gap: 14px;\n}\n.cu-an-hero-brand {\n  display: flex;\n  align-items: center;\n  gap: 12px;\n  min-width: 0;\n}\n.cu-an-hero-logo {\n  width: 46px;\n  height: 46px;\n  border-radius: 14px;\n  background: rgba(255, 255, 255, 0.96);\n  padding: 5px;\n  object-fit: contain;\n  flex-shrink: 0;\n  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);\n}\n.cu-an-hero h1 {\n  margin: 0;\n  font-size: 19px;\n  font-weight: 900;\n  color: #ffffff;\n  line-height: 1.35;\n  white-space: nowrap;\n  overflow: hidden;\n  text-overflow: ellipsis;\n}\n.cu-an-hero-actions {\n  display: inline-flex;\n  align-items: center;\n  gap: 7px;\n  flex-shrink: 0;\n}\n.cu-an-ico-btn {\n  width: 36px;\n  height: 36px;\n  border-radius: 999px;\n  border: 1px solid rgba(255, 255, 255, 0.24);\n  background: rgba(255, 255, 255, 0.13);\n  color: #ffffff;\n  display: inline-flex;\n  align-items: center;\n  justify-content: center;\n  cursor: pointer;\n  padding: 0;\n  transition: all 0.2s ease;\n  backdrop-filter: blur(8px);\n  -webkit-backdrop-filter: blur(8px);\n}\n.cu-an-ico-btn:hover { background: rgba(255, 255, 255, 0.26); transform: translateY(-1px); }\n.cu-an-ico-btn.is-csv { background: rgba(200, 100, 60, 0.85); border-color: rgba(255, 237, 213, 0.35); }\n.cu-an-ico-btn.is-csv:hover { background: linear-gradient(135deg, #c8643c, #923d22); }\n.cu-an-ico-btn.is-logout { background: rgba(254, 202, 202, 0.18); border-color: rgba(254, 202, 202, 0.42); color: #fee2e2; }\n.cu-an-ico-btn.is-logout:hover { background: #b42318; border-color: transparent; color: #ffffff; }\n.cu-an-btn {\n  display: inline-flex;\n  align-items: center;\n  gap: 7px;\n  padding: 9px 15px;\n  border-radius: 999px;\n  font-family: inherit;\n  font-size: 12px;\n  font-weight: 800;\n  cursor: pointer;\n  border: 1px solid rgba(255, 255, 255, 0.24);\n  background: rgba(255, 255, 255, 0.12);\n  color: #ffffff;\n  transition: all 0.2s ease;\n}\n.cu-an-btn:hover { background: rgba(255, 255, 255, 0.22); transform: translateY(-1px); }\n.cu-an-btn.is-copper { background: linear-gradient(135deg, #c8643c, #923d22); border-color: transparent; }\n.cu-an-btn.is-light { background: #ffffff; color: var(--an-ink); border-color: var(--an-border); }\n.cu-an-btn.is-light:hover { border-color: var(--an-copper); color: var(--an-copper); }\n\n/* Segmented Pills */\n.cu-an-seg {\n  display: inline-flex;\n  flex-wrap: wrap;\n  gap: 4px;\n  padding: 4px;\n  border-radius: 999px;\n  background: var(--an-sky-50);\n  border: 1px solid var(--an-border);\n}\n.cu-an-seg-btn {\n  border: 0;\n  background: transparent;\n  color: #475569;\n  font-family: inherit;\n  font-size: 11.5px;\n  font-weight: 800;\n  padding: 5px 12px;\n  border-radius: 999px;\n  cursor: pointer;\n  transition: all 0.18s ease;\n}\n.cu-an-seg-btn:hover { color: var(--an-ink); }\n.cu-an-seg-btn.is-on {\n  background: linear-gradient(135deg, #c8643c, #923d22);\n  color: #ffffff;\n  box-shadow: 0 4px 10px rgba(146, 61, 34, 0.24);\n}\n\n/* Admin Toolbar */\n.cu-an-admin-bar {\n  display: none;\n  background: linear-gradient(135deg, #fff9f5 0%, #f1f7fd 100%);\n  border: 1px solid #f0d7c7;\n  border-radius: 22px;\n  padding: 15px 20px;\n  margin-bottom: 16px;\n  box-shadow: 0 8px 24px rgba(146, 61, 34, 0.06);\n}\n.cu-an-admin-bar.is-visible { display: block; }\n.cu-an-admin-row { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px; }\n.cu-an-admin-title { display: flex; align-items: center; gap: 8px; font-size: 13px; font-weight: 900; color: #923d22; }\n.cu-an-admin-controls { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }\n.cu-an-file-label {\n  display: inline-flex; align-items: center; gap: 7px; padding: 8px 14px; border-radius: 999px;\n  background: linear-gradient(135deg, #b04e2a, #923d22); color: #ffffff; font-size: 11.5px; font-weight: 800; cursor: pointer;\n}\n.cu-an-file-label.is-teal { background: linear-gradient(135deg, #0f766e, #115e59); }\n.cu-an-file-label input { display: none; }\n.cu-an-admin-note { margin-top: 9px; font-size: 11.5px; color: #475569; line-height: 1.7; }\n.cu-an-admin-note code { background: #ffffff; border: 1px solid #e2e8f0; padding: 2px 7px; border-radius: 7px; font-size: 11px; direction: ltr; display: inline-block; }\n\n/* Badge styles retained for TV calendar pills */\n.cu-an-badge {\n  display: inline-flex; align-items: center; gap: 5px; padding: 3px 10px; border-radius: 999px;\n  font-size: 10.5px; font-weight: 800; background: rgba(255, 255, 255, 0.14); color: #f8fafc;\n  border: 1px solid rgba(255, 255, 255, 0.2);\n}\n.cu-an-badge.is-cutoff { background: rgba(45, 212, 191, 0.22); border-color: rgba(94, 234, 212, 0.45); color: #ccfbf1; }\n\n/* Icon-Only Mode Switcher inside Hero Card (Web vs TV) */\n.cu-an-mode-tabs {\n  display: inline-flex;\n  align-items: center;\n  gap: 3px;\n  padding: 3px;\n  border-radius: 999px;\n  background: rgba(255, 255, 255, 0.14);\n  border: 1px solid rgba(255, 255, 255, 0.24);\n  backdrop-filter: blur(8px);\n  -webkit-backdrop-filter: blur(8px);\n}\n.cu-an-mode-btn {\n  width: 34px;\n  height: 30px;\n  border: 0;\n  border-radius: 999px;\n  background: transparent;\n  color: rgba(255, 255, 255, 0.78);\n  display: inline-flex;\n  align-items: center;\n  justify-content: center;\n  cursor: pointer;\n  padding: 0;\n  transition: all 0.2s ease;\n}\n.cu-an-mode-btn:hover { color: #ffffff; background: rgba(255, 255, 255, 0.14); }\n.cu-an-mode-btn.is-on {\n  background: #ffffff;\n  color: #0c4a6e;\n  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);\n}\n\n/* Redesigned Filter Bar (Custom Sky & Copper Glass Popover Dropdowns — ZERO native <select>) */\n.cu-an-filters {\n  position: sticky;\n  top: 76px;\n  z-index: 60;\n  background: linear-gradient(135deg, rgba(255, 255, 255, 0.96) 0%, rgba(243, 248, 252, 0.96) 100%);\n  backdrop-filter: blur(14px);\n  -webkit-backdrop-filter: blur(14px);\n  border: 1px solid #cde0f0;\n  border-radius: 20px;\n  padding: 9px 11px;\n  margin-bottom: 16px;\n  box-shadow: 0 10px 26px rgba(12, 74, 110, 0.065);\n  display: flex;\n  flex-wrap: nowrap;\n  align-items: center;\n  gap: 9px;\n  overflow: visible;\n}\n.cu-an-filters-fields {\n  display: grid;\n  grid-template-columns: minmax(194px, 1.32fr) minmax(132px, 1.02fr) minmax(98px, 0.8fr) repeat(3, minmax(0, 1fr));\n  gap: 7px;\n  flex: 1 1 auto;\n  min-width: 0;\n  overflow: visible;\n}\n.cu-an-date-pop {\n  width: 296px !important;\n  max-width: 92vw !important;\n  max-height: none !important;\n  padding: 12px !important;\n  overflow: visible !important;\n}\n.cu-an-date-presets {\n  display: flex;\n  flex-wrap: wrap;\n  gap: 5px;\n  margin-bottom: 10px;\n}\n.cu-an-dp-chip {\n  border: 1px solid #d5e6f4;\n  background: #f3f8fc;\n  color: #0c4a6e;\n  font-family: inherit;\n  font-size: 10.5px;\n  font-weight: 800;\n  padding: 4px 9px;\n  border-radius: 999px;\n  cursor: pointer;\n  transition: all 0.14s ease;\n}\n.cu-an-dp-chip:hover { border-color: #b04e2a; color: #923d22; background: #fff5ee; }\n.cu-an-dp-chip.is-on {\n  background: linear-gradient(135deg, #c8643c 0%, #923d22 100%);\n  border-color: transparent;\n  color: #ffffff;\n}\n.cu-an-dp-grid {\n  display: grid;\n  grid-template-columns: repeat(2, minmax(0, 1fr));\n  gap: 8px;\n  margin-bottom: 10px;\n}\n.cu-an-dp-lbl {\n  display: block;\n  font-size: 10px;\n  font-weight: 800;\n  color: #475569;\n  margin-bottom: 4px;\n}\n#es-content .es-blank-page .cu-an-date-pop .cu-an-dp-inp,\n.cu-an-date-pop .cu-an-dp-inp {\n  width: 100% !important;\n  height: 36px !important;\n  border-radius: 10px !important;\n  border: 1.5px solid #cde0f0 !important;\n  background: #f8fbff !important;\n  padding: 0 8px !important;\n  margin: 0 !important;\n  font-family: inherit !important;\n  font-size: 12px !important;\n  font-weight: 800 !important;\n  color: #0c4a6e !important;\n  direction: ltr !important;\n  text-align: center !important;\n  outline: none !important;\n  box-shadow: none !important;\n}\n#es-content .es-blank-page .cu-an-date-pop .cu-an-dp-inp:focus,\n.cu-an-date-pop .cu-an-dp-inp:focus {\n  border-color: #b04e2a !important;\n  background: #ffffff !important;\n  box-shadow: 0 0 0 3px rgba(176, 78, 42, 0.12) !important;\n}\n.cu-an-dp-hint {\n  font-size: 10px;\n  color: #64748b;\n  margin-bottom: 9px;\n  text-align: center;\n  font-variant-numeric: tabular-nums;\n}\n.cu-an-dp-err {\n  display: none;\n  font-size: 10.5px;\n  font-weight: 800;\n  color: #b42318;\n  background: #fef2f2;\n  border: 1px solid #fecaca;\n  border-radius: 8px;\n  padding: 5px 8px;\n  margin-bottom: 8px;\n  text-align: center;\n}\n.cu-an-dp-err.is-show { display: block; }\n.cu-an-dp-actions {\n  display: grid;\n  grid-template-columns: 1fr auto;\n  gap: 7px;\n}\n.cu-an-dp-apply {\n  height: 34px;\n  border: 0;\n  border-radius: 10px;\n  background: linear-gradient(135deg, #c8643c 0%, #923d22 100%);\n  color: #ffffff;\n  font-family: inherit;\n  font-size: 11.5px;\n  font-weight: 800;\n  cursor: pointer;\n}\n.cu-an-dp-clear {\n  height: 34px;\n  padding: 0 11px;\n  border: 1px solid #d5e6f4;\n  border-radius: 10px;\n  background: #ffffff;\n  color: #475569;\n  font-family: inherit;\n  font-size: 11px;\n  font-weight: 800;\n  cursor: pointer;\n}\n.cu-an-dp-clear:hover { border-color: #b04e2a; color: #923d22; }\n@media (max-width: 1360px) {\n  .cu-an-freset-txt { display: none; }\n  .cu-an-freset { padding: 0 10px; }\n  .cu-an-dd-btn { padding: 5px 7px 5px 8px; gap: 6px; }\n  .cu-an-ficon { width: 27px; height: 27px; border-radius: 8px; }\n  .cu-an-dd-val { font-size: 11px; }\n}\n.cu-an-cr-box {\n  display: flex;\n  align-items: center;\n  gap: 8px;\n  padding: 5px 9px;\n  border-radius: 14px;\n  background: #ffffff;\n  border: 1.5px solid #d5e6f4;\n  min-width: 0;\n  transition: border-color 0.18s ease, background 0.18s ease;\n}\n.cu-an-cr-box.is-other {\n  background: linear-gradient(135deg, #fffaf6 0%, #fdf3eb 100%);\n  border-color: #e08057;\n}\n.cu-an-cr-box .cu-an-ficon {\n  background: linear-gradient(135deg, #c8643c 0%, #923d22 100%);\n  color: #ffffff;\n}\n.cu-an-cr-box.is-other .cu-an-ficon {\n  background: linear-gradient(135deg, #0c4a6e 0%, #2a669e 100%);\n}\n.cu-an-cr-body {\n  display: flex;\n  flex-direction: column;\n  min-width: 0;\n  flex: 1 1 auto;\n  gap: 2px;\n}\n.cu-an-cr-tabs {\n  display: grid;\n  grid-template-columns: repeat(2, minmax(0, 1fr));\n  gap: 3px;\n  padding: 2px;\n  border-radius: 9px;\n  background: var(--an-sky-50);\n  border: 1px solid #d5e6f4;\n}\n.cu-an-cr-btn {\n  border: 0;\n  background: transparent;\n  color: #475569;\n  font-family: inherit;\n  font-size: 10.5px;\n  font-weight: 800;\n  padding: 3px 6px;\n  border-radius: 7px;\n  cursor: pointer;\n  white-space: nowrap;\n  overflow: hidden;\n  text-overflow: ellipsis;\n  transition: all 0.16s ease;\n  line-height: 1.35;\n}\n.cu-an-cr-btn:hover { color: #0c4a6e; background: rgba(255, 255, 255, 0.7); }\n.cu-an-cr-btn.is-on {\n  background: linear-gradient(135deg, #c8643c 0%, #923d22 100%);\n  color: #ffffff;\n  box-shadow: 0 3px 8px rgba(146, 61, 34, 0.22);\n}\n.cu-an-cr-box.is-other .cu-an-cr-btn.is-on {\n  background: linear-gradient(135deg, #0c4a6e 0%, #2a669e 100%);\n  box-shadow: 0 3px 8px rgba(12, 74, 110, 0.22);\n}\n.cu-an-cal-note {\n  margin-bottom: 12px;\n  padding: 8px 13px;\n  border-radius: 12px;\n  background: #fef6e4;\n  border: 1px solid #f5d8a1;\n  color: #92400e;\n  font-size: 11.5px;\n  font-weight: 700;\n}\n.cu-an-dd {\n  position: relative;\n  min-width: 0;\n}\n.cu-an-dd-btn {\n  width: 100%;\n  display: flex;\n  align-items: center;\n  gap: 9px;\n  padding: 6px 10px 6px 11px;\n  border-radius: 14px;\n  background: #ffffff;\n  border: 1.5px solid #d5e6f4;\n  min-width: 0;\n  font-family: inherit;\n  text-align: right;\n  cursor: pointer;\n  outline: none;\n  transition: border-color 0.18s ease, box-shadow 0.18s ease, background 0.18s ease;\n}\n.cu-an-dd-btn:hover { border-color: #7eb0d8; background: #fbfdff; }\n.cu-an-dd.is-open .cu-an-dd-btn {\n  border-color: var(--an-copper);\n  box-shadow: 0 0 0 3px rgba(176, 78, 42, 0.12);\n  background: #ffffff;\n}\n.cu-an-dd.is-active .cu-an-dd-btn {\n  background: linear-gradient(135deg, #fffaf6 0%, #fdf3eb 100%);\n  border-color: #e08057;\n}\n.cu-an-dd.is-locked .cu-an-dd-btn {\n  cursor: default;\n  background: #f0f9f7;\n  border-color: #b7ebe4;\n}\n.cu-an-ficon {\n  width: 30px;\n  height: 30px;\n  border-radius: 10px;\n  background: var(--an-sky-100);\n  color: var(--an-sky-900);\n  display: inline-flex;\n  align-items: center;\n  justify-content: center;\n  flex-shrink: 0;\n  transition: all 0.18s ease;\n}\n.cu-an-dd.is-active .cu-an-ficon {\n  background: linear-gradient(135deg, #c8643c 0%, #923d22 100%);\n  color: #ffffff;\n}\n.cu-an-dd.is-locked .cu-an-ficon {\n  background: #e6f7f5;\n  color: #0f766e;\n}\n.cu-an-fbody {\n  display: flex;\n  flex-direction: column;\n  min-width: 0;\n  flex: 1 1 auto;\n}\n.cu-an-dd-lbl {\n  display: block;\n  font-size: 9.5px;\n  font-weight: 800;\n  color: #64748b;\n  line-height: 1.25;\n  margin-bottom: 1px;\n  white-space: nowrap;\n}\n.cu-an-dd.is-active .cu-an-dd-lbl { color: #923d22; }\n.cu-an-dd-val {\n  display: block;\n  font-size: 12px;\n  font-weight: 800;\n  color: #0c4a6e;\n  line-height: 1.3;\n  white-space: nowrap;\n  overflow: hidden;\n  text-overflow: ellipsis;\n}\n.cu-an-dd.is-active .cu-an-dd-val { color: #7c2d12; }\n.cu-an-dd.is-locked .cu-an-dd-val { color: #0f766e; }\n.cu-an-dd-chev {\n  color: #475569;\n  flex-shrink: 0;\n  display: inline-flex;\n  align-items: center;\n  justify-content: center;\n  transition: transform 0.2s ease, color 0.18s ease;\n}\n.cu-an-dd.is-open .cu-an-dd-chev {\n  transform: rotate(180deg);\n  color: var(--an-copper);\n}\n.cu-an-dd.is-active .cu-an-dd-chev { color: #923d22; }\n.cu-an-dd-menu {\n  display: none;\n  position: absolute;\n  top: calc(100% + 7px);\n  right: 0;\n  min-width: 100%;\n  width: max-content;\n  max-width: 310px;\n  max-height: 290px;\n  overflow-y: auto;\n  z-index: 9999;\n  padding: 6px;\n  border-radius: 16px;\n  background: rgba(255, 255, 255, 0.99);\n  border: 1.5px solid #c9dff1;\n  box-shadow: 0 18px 42px rgba(12, 74, 110, 0.18), 0 4px 12px rgba(15, 23, 42, 0.06);\n  backdrop-filter: blur(16px);\n  -webkit-backdrop-filter: blur(16px);\n}\n.cu-an-dd.is-open .cu-an-dd-menu { display: block; animation: cuDdIn 0.14s ease-out; }\n@keyframes cuDdIn {\n  from { opacity: 0; transform: translateY(-5px); }\n  to { opacity: 1; transform: translateY(0); }\n}\n.cu-an-dd-menu::-webkit-scrollbar { width: 6px; }\n.cu-an-dd-menu::-webkit-scrollbar-track { background: transparent; }\n.cu-an-dd-menu::-webkit-scrollbar-thumb { background: #c4dff1; border-radius: 999px; }\n.cu-an-dd-opt {\n  width: 100%;\n  border: 0;\n  background: transparent;\n  color: #1e293b;\n  font-family: inherit;\n  font-size: 12px;\n  font-weight: 700;\n  text-align: right;\n  padding: 8px 10px;\n  border-radius: 11px;\n  display: flex;\n  align-items: center;\n  justify-content: space-between;\n  gap: 10px;\n  cursor: pointer;\n  transition: background 0.14s ease, color 0.14s ease;\n}\n.cu-an-dd-opt:hover { background: #f1f7fd; color: #0c4a6e; }\n.cu-an-dd-opt.is-selected {\n  background: linear-gradient(135deg, #fff5ee 0%, #fae8de 100%);\n  color: #923d22;\n  font-weight: 800;\n}\n.cu-an-dd-chk {\n  width: 16px;\n  height: 16px;\n  color: #b04e2a;\n  display: inline-flex;\n  align-items: center;\n  justify-content: center;\n  flex-shrink: 0;\n}\n.cu-an-freset {\n  height: 44px;\n  padding: 0 13px;\n  border-radius: 14px;\n  border: 1.5px solid #d5e6f4;\n  background: #ffffff;\n  color: #475569;\n  font-family: inherit;\n  font-size: 11.5px;\n  font-weight: 800;\n  display: inline-flex;\n  align-items: center;\n  gap: 6px;\n  cursor: pointer;\n  white-space: nowrap;\n  flex-shrink: 0;\n  transition: all 0.18s ease;\n}\n.cu-an-freset:hover { border-color: var(--an-copper); color: var(--an-copper); background: #fff9f5; }\n.cu-an-freset.has-filters {\n  border-color: #e08057;\n  background: var(--an-copper-50);\n  color: var(--an-copper-700);\n}\n#es-content .es-blank-page .cu-an-admin-bar .cu-an-select,\n.cu-an-admin-bar .cu-an-select {\n  height: 36px !important;\n  border-radius: 12px !important;\n  border: 1px solid #cde0f0 !important;\n  background: #f8fbff !important;\n  padding: 0 10px !important;\n  margin: 0 !important;\n  appearance: auto !important;\n  -webkit-appearance: auto !important;\n  width: 270px !important;\n}\n\n/* Redesigned Dual-Semester Calendar Ring Cards (mirrors ui.py ring_card_row) */\n.cu-an-cal-ring-row {\n  display: grid;\n  grid-template-columns: repeat(2, minmax(0, 1fr));\n  gap: 14px;\n  margin-bottom: 14px;\n}\n.cu-an-cal-ring-card {\n  background: #ffffff;\n  border: 1px solid #d7e7f5;\n  border-radius: 22px;\n  padding: 15px 18px;\n  box-shadow: 0 8px 22px rgba(12, 74, 110, 0.05);\n  display: flex;\n  align-items: center;\n  gap: 15px;\n  min-width: 0;\n}\n.cu-an-cal-ring-wrap {\n  position: relative;\n  width: 88px;\n  height: 88px;\n  flex-shrink: 0;\n  display: flex;\n  align-items: center;\n  justify-content: center;\n}\n.cu-an-cal-ring-wrap svg { transform: rotate(-90deg); width: 88px; height: 88px; }\n.cu-an-cal-ring-center {\n  position: absolute;\n  inset: 0;\n  display: flex;\n  align-items: center;\n  justify-content: center;\n  font-size: 16px;\n  font-weight: 900;\n  direction: ltr;\n  font-variant-numeric: tabular-nums;\n}\n.cu-an-cal-ring-meta { flex: 1; min-width: 0; }\n.cu-an-cal-ring-title { font-size: 13.5px; font-weight: 900; color: var(--an-ink); line-height: 1.4; }\n.cu-an-cal-ring-sub { font-size: 11px; color: var(--an-muted); margin-top: 2px; }\n.cu-an-cal-ring-detail { font-size: 11.5px; color: #334155; font-weight: 700; margin-top: 5px; }\n.cu-an-cal-ring-badge {\n  display: inline-block;\n  margin-top: 6px;\n  padding: 3px 10px;\n  border-radius: 999px;\n  font-size: 10.5px;\n  font-weight: 800;\n}\n.cu-an-cal-mix-row {\n  display: grid;\n  grid-template-columns: repeat(2, minmax(0, 1fr));\n  gap: 14px;\n  margin-bottom: 14px;\n}\n.cu-an-cal-kpi5 {\n  display: grid;\n  grid-template-columns: repeat(5, minmax(0, 1fr));\n  gap: 10px;\n  margin-bottom: 14px;\n}\n.cu-an-cal-kpi5 .cu-an-cal-oc.is-accent {\n  background: linear-gradient(135deg, #0c4a6e 0%, #612c1d 100%);\n  border-color: transparent;\n  color: #ffffff;\n}\n.cu-an-cal-kpi5 .cu-an-cal-oc.is-accent .cu-an-cal-oc-top,\n.cu-an-cal-kpi5 .cu-an-cal-oc.is-accent .cu-an-cal-oc-sub { color: #e2e8f0; }\n.cu-an-cal-kpi5 .cu-an-cal-oc.is-accent .cu-an-cal-oc-val { color: #ffffff; }\n\n/* KPI Grid */\n.cu-an-kpi-grid { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 13px; margin-bottom: 18px; }\n.cu-an-kpi {\n  background: var(--an-card);\n  border: 1px solid var(--an-border);\n  border-radius: 22px;\n  padding: 16px 16px 14px;\n  box-shadow: 0 8px 24px rgba(12, 74, 110, 0.05);\n  display: flex; flex-direction: column; justify-content: space-between; min-height: 132px;\n  position: relative; overflow: hidden;\n  transition: transform 0.2s ease, box-shadow 0.2s ease;\n}\n.cu-an-kpi:hover { transform: translateY(-2px); box-shadow: 0 14px 30px rgba(12, 74, 110, 0.09); }\n.cu-an-kpi.is-accent {\n  background: linear-gradient(135deg, #0c4a6e 0%, #612c1d 100%);\n  border-color: transparent; color: #ffffff;\n}\n.cu-an-kpi-head { display: flex; align-items: center; justify-content: space-between; gap: 8px; }\n.cu-an-kpi-ico {\n  width: 36px; height: 36px; border-radius: 12px; display: inline-flex; align-items: center; justify-content: center;\n  background: var(--an-sky-100); color: var(--an-sky-900); flex-shrink: 0;\n}\n.cu-an-kpi.is-accent .cu-an-kpi-ico { background: rgba(255, 255, 255, 0.16); color: #fdba74; }\n.cu-an-kpi.is-teal .cu-an-kpi-ico { background: var(--an-teal-soft); color: var(--an-teal); }\n.cu-an-kpi.is-copper .cu-an-kpi-ico { background: var(--an-copper-50); color: var(--an-copper); }\n.cu-an-kpi.is-amber .cu-an-kpi-ico { background: var(--an-amber-soft); color: var(--an-amber); }\n.cu-an-kpi-delta {\n  font-size: 10.5px; font-weight: 800; padding: 3px 8px; border-radius: 999px;\n  background: rgba(15, 118, 110, 0.12); color: #0f766e; direction: ltr;\n}\n.cu-an-kpi.is-accent .cu-an-kpi-delta { background: rgba(94, 234, 212, 0.18); color: #5eead4; }\n.cu-an-kpi-delta.is-down { background: rgba(180, 35, 24, 0.12); color: #b42318; }\n.cu-an-kpi.is-accent .cu-an-kpi-delta.is-down { background: rgba(254, 202, 202, 0.22); color: #fecaca; }\n.cu-an-kpi-lbl { font-size: 11.5px; font-weight: 700; color: var(--an-muted); margin-top: 10px; }\n.cu-an-kpi.is-accent .cu-an-kpi-lbl { color: #dbeafe; }\n.cu-an-kpi-val { font-size: 21px; font-weight: 900; line-height: 1.3; margin-top: 3px; font-variant-numeric: tabular-nums; }\n.cu-an-kpi-sub { font-size: 10.5px; color: #64748b; margin-top: 3px; }\n.cu-an-kpi.is-accent .cu-an-kpi-sub { color: #e2e8f0; }\n\n/* Podium Row (GitHub v2 ui.py) */\n.cu-an-podium {\n  display: grid;\n  grid-template-columns: repeat(3, minmax(0, 1fr));\n  gap: 12px;\n  margin-bottom: 14px;\n}\n.cu-an-pod-card {\n  border-radius: 18px;\n  padding: 13px 14px;\n  border: 1px solid var(--an-border);\n  background: var(--an-sky-50);\n  position: relative;\n}\n.cu-an-pod-card.is-r1 {\n  background: linear-gradient(135deg, #fff8f2 0%, #fae8de 100%);\n  border-color: #f4ceba;\n}\n.cu-an-pod-card.is-r2 {\n  background: linear-gradient(135deg, #f3f8fc 0%, #e2eff8 100%);\n  border-color: #c4dff1;\n}\n.cu-an-pod-card.is-r3 {\n  background: linear-gradient(135deg, #f0fdfa 0%, #e6f7f5 100%);\n  border-color: #b7ebe4;\n}\n.cu-an-pod-rank {\n  display: inline-flex; align-items: center; justify-content: center;\n  padding: 2px 9px; border-radius: 999px; font-size: 10.5px; font-weight: 900;\n  background: #ffffff; color: var(--an-copper-700); border: 1px solid rgba(0, 0, 0, 0.06);\n}\n.cu-an-pod-card.is-r2 .cu-an-pod-rank { color: var(--an-sky-900); }\n.cu-an-pod-card.is-r3 .cu-an-pod-rank { color: var(--an-teal); }\n.cu-an-pod-name { font-size: 12.5px; font-weight: 900; color: var(--an-ink); margin-top: 7px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }\n.cu-an-pod-val { font-size: 15px; font-weight: 900; color: var(--an-copper-700); margin-top: 2px; font-variant-numeric: tabular-nums; }\n.cu-an-pod-card.is-r2 .cu-an-pod-val { color: var(--an-sky-900); }\n.cu-an-pod-card.is-r3 .cu-an-pod-val { color: var(--an-teal); }\n.cu-an-pod-sub { font-size: 10.5px; color: #64748b; margin-top: 2px; }\n\n/* Bento Cards */\n.cu-an-grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; margin-bottom: 16px; }\n.cu-an-grid-3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; margin-bottom: 16px; }\n.cu-an-grid-asym { display: grid; grid-template-columns: 1.35fr 1fr; gap: 16px; margin-bottom: 16px; }\n.cu-an-card {\n  background: var(--an-card);\n  border: 1px solid var(--an-border);\n  border-radius: 24px;\n  padding: 20px 22px;\n  box-shadow: 0 10px 30px rgba(12, 74, 110, 0.045);\n}\n.cu-an-card.is-cal-feature {\n  margin-bottom: 16px;\n  background: linear-gradient(180deg, #ffffff 0%, #f4f9fd 100%);\n  border: 1px solid #c4dff1;\n  box-shadow: 0 14px 36px rgba(12, 74, 110, 0.07);\n}\n.cu-an-card-head { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 14px; }\n.cu-an-card-title { margin: 0; font-size: 15px; font-weight: 900; color: var(--an-ink); }\n.cu-an-card-desc { margin: 3px 0 0; font-size: 11.5px; color: var(--an-muted); }\n.cu-an-pill-mini { font-size: 11px; font-weight: 800; padding: 4px 10px; border-radius: 999px; background: var(--an-sky-100); color: var(--an-sky-900); }\n.cu-an-pill-link {\n  font-size: 11px; font-weight: 800; padding: 5px 11px; border-radius: 999px;\n  background: var(--an-copper-50); color: var(--an-copper); text-decoration: none; border: 1px solid #f4ceba;\n}\n\n/* Calendar + Semester v2 */\n.cu-an-cal-top { display: grid; grid-template-columns: 235px 1fr; gap: 16px; align-items: stretch; margin-bottom: 14px; }\n.cu-an-cal-gauge {\n  background: linear-gradient(145deg, #0c4a6e 0%, #163a5c 58%, #0f766e 100%);\n  border-radius: 20px; padding: 16px 14px; color: #ffffff; text-align: center;\n  display: flex; flex-direction: column; align-items: center; justify-content: center;\n}\n.cu-an-cal-gauge-sub { font-size: 11px; color: #dbeafe; margin-top: 6px; line-height: 1.55; }\n.cu-an-cal-outcomes { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; }\n.cu-an-cal-oc {\n  background: #ffffff; border: 1px solid var(--an-border); border-radius: 16px; padding: 12px 14px;\n  display: flex; flex-direction: column; justify-content: space-between;\n}\n.cu-an-cal-oc-top { display: flex; align-items: center; justify-content: space-between; gap: 6px; font-size: 11.5px; font-weight: 800; color: #334155; }\n.cu-an-cal-oc-val { font-size: 20px; font-weight: 900; margin-top: 6px; font-variant-numeric: tabular-nums; }\n.cu-an-cal-oc-sub { font-size: 10.5px; color: var(--an-muted); margin-top: 3px; }\n.cu-an-sem-strip {\n  display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; margin-bottom: 14px;\n}\n.cu-an-sem-box {\n  background: #ffffff; border: 1px solid #d5e6f4; border-radius: 18px; padding: 14px 16px;\n}\n.cu-an-sem-head { display: flex; align-items: center; justify-content: space-between; gap: 8px; margin-bottom: 8px; }\n.cu-an-sem-title { font-size: 12.5px; font-weight: 900; color: var(--an-sky-900); }\n.cu-an-sem-kpis { display: flex; flex-wrap: wrap; gap: 12px; font-size: 11.5px; color: #334155; }\n.cu-an-sem-bar { height: 10px; border-radius: 999px; background: #e2eff8; overflow: hidden; margin-top: 8px; display: flex; }\n.cu-an-cal-body { display: grid; grid-template-columns: 1.35fr 1fr; gap: 16px; }\n.cu-an-cal-subbox { background: #ffffff; border: 1px solid var(--an-border); border-radius: 18px; padding: 14px 16px; }\n.cu-an-cal-subbox h4 { margin: 0 0 10px; font-size: 13px; font-weight: 900; color: var(--an-ink); }\n.cu-an-cal-details { margin-top: 14px; background: #ffffff; border: 1px solid var(--an-border); border-radius: 16px; padding: 10px 14px; }\n.cu-an-cal-details summary { cursor: pointer; font-size: 12px; font-weight: 800; color: #923d22; outline: none; }\n\n/* Charts */\n.cu-an-svg-box { width: 100%; overflow-x: auto; }\n.cu-an-svg-box svg { width: 100%; height: auto; display: block; }\n.cu-an-legend { display: flex; flex-wrap: wrap; gap: 12px; margin-bottom: 10px; font-size: 11.5px; font-weight: 800; }\n.cu-an-leg-item { display: inline-flex; align-items: center; gap: 6px; }\n.cu-an-leg-dot { width: 10px; height: 10px; border-radius: 50%; display: inline-block; }\n\n/* Stacked Compare Bars (Presence vs Absence) */\n.cu-an-hbars { display: flex; flex-direction: column; gap: 11px; }\n.cu-an-hbar-top { display: flex; align-items: baseline; justify-content: space-between; gap: 10px; font-size: 12px; }\n.cu-an-hbar-name { font-weight: 700; color: #1e293b; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }\n.cu-an-hbar-meta { display: inline-flex; align-items: center; gap: 8px; flex-shrink: 0; font-size: 11.5px; font-weight: 800; color: var(--an-ink); font-variant-numeric: tabular-nums; }\n.cu-an-hbar-sub { font-size: 10.5px; font-weight: 700; color: var(--an-muted); }\n.cu-an-hbar-track { height: 10px; border-radius: 999px; background: #edf4fb; margin-top: 5px; overflow: hidden; display: flex; }\n.cu-an-hbar-fill { height: 100%; background: linear-gradient(90deg, #b04e2a, #e08057); transition: width 0.35s ease; }\n.cu-an-hbar-fill.is-sky { background: linear-gradient(90deg, #0c4a6e, #2a669e); }\n.cu-an-hbar-fill.is-teal { background: linear-gradient(90deg, #0f766e, #2dd4bf); }\n.cu-an-hbar-fill.is-abs { background: #f5b99b; }\n\n/* Donut Chart Card */\n.cu-an-donut-wrap { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; justify-content: center; }\n.cu-an-donut-leg { display: flex; flex-direction: column; gap: 6px; min-width: 140px; flex: 1; }\n.cu-an-donut-row { display: flex; align-items: center; justify-content: space-between; gap: 8px; font-size: 11.5px; border-bottom: 1px dashed #e5eff8; padding-bottom: 4px; }\n.cu-an-donut-row:last-child { border-bottom: 0; }\n\n/* Heatmap Matrix */\n.cu-an-hm-tbl { width: 100%; border-collapse: separate; border-spacing: 4px; font-size: 11.5px; }\n.cu-an-hm-tbl th { font-weight: 800; color: #334155; padding: 6px 8px; text-align: center; background: #f3f8fc; border-radius: 10px; }\n.cu-an-hm-tbl th.is-row { text-align: right; min-width: 110px; }\n.cu-an-hm-cell { text-align: center; font-weight: 900; padding: 8px 6px; border-radius: 10px; font-variant-numeric: tabular-nums; }\n\n/* Rings for Evaluations */\n.cu-an-rings { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; margin-bottom: 14px; }\n.cu-an-ring-card { background: #f8fbff; border: 1px solid var(--an-border); border-radius: 18px; padding: 12px 10px; text-align: center; }\n.cu-an-ring-lbl { font-size: 11px; font-weight: 800; color: #334155; margin-top: 6px; }\n\n/* Table */\n.cu-an-search {\n  width: 240px; max-width: 100%; height: 36px; border-radius: 999px; border: 1px solid #d5e4f2;\n  background: #f8fbff; padding: 0 14px; font-family: inherit; font-size: 12px; outline: none;\n}\n.cu-an-search:focus { border-color: var(--an-copper); background: #ffffff; }\n.cu-an-tbl-wrap { overflow-x: auto; }\n.cu-an-tbl { width: 100%; border-collapse: collapse; font-size: 12px; }\n.cu-an-tbl th { text-align: right; padding: 9px 10px; background: #f3f8fd; color: #334155; font-weight: 800; border-bottom: 1px solid #dce9f5; white-space: nowrap; }\n.cu-an-tbl td { padding: 9px 10px; border-bottom: 1px solid #f1f5f9; color: #1e293b; vertical-align: middle; }\n.cu-an-tbl tr:hover td { background: #fbfdff; }\n.cu-an-tag { display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 10.5px; font-weight: 800; background: var(--an-copper-50); color: var(--an-copper); white-space: nowrap; }\n.cu-an-tag.is-red { background: var(--an-red-soft); color: var(--an-red); }\n.cu-an-tag.is-amber { background: var(--an-amber-soft); color: var(--an-amber); }\n.cu-an-yoy-tbl { width: 100%; border-collapse: collapse; font-size: 11.5px; margin-top: 10px; }\n.cu-an-yoy-tbl th, .cu-an-yoy-tbl td { padding: 7px 8px; border-bottom: 1px solid #eef4fa; text-align: center; }\n.cu-an-yoy-tbl th { background: #f8fbff; color: #475569; font-weight: 800; }\n\n/* Quality Strip */\n.cu-an-qual-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; margin-top: 8px; }\n.cu-an-qual-box { background: #fdf9f6; border: 1px solid #f3dfd2; border-radius: 16px; padding: 12px 14px; }\n.cu-an-qual-val { font-size: 18px; font-weight: 900; color: #923d22; }\n.cu-an-qual-lbl { font-size: 11px; font-weight: 700; color: #475569; margin-top: 3px; }\n\n/* Deputy Calendar Card */\n.cu-an-depcal-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; }\n.cu-an-depcal-box { background: #f8fbff; border: 1px solid var(--an-border); border-radius: 18px; padding: 14px; }\n.cu-an-depcal-box.is-hi { background: var(--an-teal-soft); border-color: #b7ebe4; }\n\n/* Modal Login Gate (/dashamoozesh) */\n.cu-an-auth-stage { min-height: 68vh; display: flex; align-items: center; justify-content: center; padding: 28px 14px; }\n.cu-an-auth-modal { width: 100%; max-width: 460px; background: #ffffff; border: 1px solid #d5e5f4; border-radius: 26px; overflow: hidden; box-shadow: 0 24px 64px rgba(12, 74, 110, 0.16); }\n.cu-an-auth-head { padding: 24px 26px 20px; background: linear-gradient(135deg, #0c4a6e 0%, #163a5c 52%, #7c351e 100%); color: #ffffff; text-align: center; }\n.cu-an-auth-logo { width: 58px; height: 58px; margin: 0 auto 10px; border-radius: 18px; background: rgba(255, 255, 255, 0.95); padding: 6px; object-fit: contain; display: block; box-shadow: 0 10px 22px rgba(0,0,0,0.2); }\n.cu-an-auth-head h2 { margin: 0; font-size: 18px; font-weight: 900; color: #ffffff; }\n.cu-an-auth-head p { margin: 6px 0 0; font-size: 12px; color: #dbeafe; line-height: 1.65; }\n.cu-an-auth-body { padding: 22px 26px 26px; }\n.cu-an-auth-field { margin-bottom: 14px; }\n.cu-an-auth-field label { display: block; font-size: 12px; font-weight: 800; color: #334155; margin-bottom: 6px; }\n.cu-an-auth-inp-wrap { position: relative; }\n.cu-an-auth-inp {\n  width: 100%; height: 44px; border-radius: 14px; border: 1.5px solid #d5e4f2; background: #f8fbff; padding: 0 14px;\n  font-family: inherit; font-size: 13.5px; font-weight: 700; color: #0f172a; direction: ltr; text-align: left; outline: none;\n}\n.cu-an-auth-inp:focus { border-color: #b04e2a; background: #ffffff; box-shadow: 0 0 0 4px rgba(176, 78, 42, 0.12); }\n.cu-an-auth-eye { position: absolute; right: 10px; top: 50%; transform: translateY(-50%); border: 0; background: transparent; color: #64748b; cursor: pointer; padding: 4px; display: inline-flex; align-items: center; }\n.cu-an-auth-err { display: none; margin-bottom: 12px; padding: 10px 12px; border-radius: 12px; background: #fef2f2; border: 1px solid #fecaca; color: #b91c1c; font-size: 12px; font-weight: 800; }\n.cu-an-auth-err.is-show { display: block; }\n.cu-an-auth-submit {\n  width: 100%; height: 46px; border: 0; border-radius: 14px; background: linear-gradient(135deg, #c8643c, #923d22);\n  color: #ffffff; font-family: inherit; font-size: 13.5px; font-weight: 900; cursor: pointer;\n  box-shadow: 0 10px 24px rgba(146, 61, 34, 0.25); transition: transform 0.18s ease, box-shadow 0.18s ease;\n}\n.cu-an-auth-submit:hover { transform: translateY(-1px); box-shadow: 0 14px 28px rgba(146, 61, 34, 0.32); }\n.cu-an-auth-foot { margin-top: 14px; text-align: center; font-size: 11px; color: #64748b; line-height: 1.6; }\n\n/* =====================================================================\n   TV WALLBOARD MODE (Single-Screen Zero-Scroll)\n   ===================================================================== */\nhtml.cu-tv-mode,\nbody.cu-tv-mode {\n  margin: 0 !important;\n  padding: 0 !important;\n  height: 100vh !important;\n  max-height: 100vh !important;\n  overflow: hidden !important;\n  background: linear-gradient(135deg, #ebf3fa 0%, #f7fbff 50%, #fcf4ee 100%) !important;\n}\nbody.cu-tv-mode .cu-hero-wrap,\nbody.cu-tv-mode header.cu-inner-sky,\nbody.cu-tv-mode nav.cu-nav,\nbody.cu-tv-mode footer#contact,\nbody.cu-tv-mode .cu-footer-atmosphere,\nbody.cu-tv-mode .cu-nav-spacer,\nbody.cu-tv-mode .cu-an-admin-bar {\n  display: none !important;\n}\nbody.cu-tv-mode .cu-an-hero.is-tv-slim {\n  flex: 0 0 auto !important;\n  margin: 0 !important;\n  padding: 7px 14px !important;\n  border-radius: 16px !important;\n  box-shadow: 0 8px 20px rgba(12, 74, 110, 0.14) !important;\n}\nbody.cu-tv-mode .cu-an-hero.is-tv-slim .cu-an-hero-logo { width: 32px !important; height: 32px !important; border-radius: 10px !important; padding: 3px !important; }\nbody.cu-tv-mode .cu-an-hero.is-tv-slim h1 { font-size: 14px !important; }\nbody.cu-tv-mode .cu-an-hero.is-tv-slim .cu-an-ico-btn { width: 30px !important; height: 30px !important; }\nbody.cu-tv-mode .cu-an-hero.is-tv-slim .cu-an-mode-btn { width: 30px !important; height: 26px !important; }\nbody.cu-tv-mode .cu-an-hero.is-tv-slim .cu-an-mode-tabs { padding: 2px !important; }\nbody.cu-tv-mode .cu-inner-main {\n  margin: 0 !important;\n  padding: 0 !important;\n  height: 100vh !important;\n  min-height: 0 !important;\n  overflow: hidden !important;\n  background: transparent !important;\n}\nbody.cu-tv-mode .cu-container {\n  max-width: none !important;\n  width: 100% !important;\n  height: 100vh !important;\n  margin: 0 !important;\n  padding: 0 !important;\n}\nbody.cu-tv-mode .cu-inner-card,\nbody.cu-tv-mode #es-content,\nbody.cu-tv-mode #es-content-top {\n  background: transparent !important;\n  border: 0 !important;\n  border-radius: 0 !important;\n  box-shadow: none !important;\n  margin: 0 !important;\n  padding: 0 !important;\n  height: 100% !important;\n}\nbody.cu-tv-mode .cu-an-wrap {\n  max-width: none !important;\n  width: 100% !important;\n  height: 100vh !important;\n  margin: 0 !important;\n  padding: 8px 14px 10px !important;\n  display: flex !important;\n  flex-direction: column !important;\n  gap: 8px !important;\n  overflow: hidden !important;\n}\nbody.cu-tv-mode .cu-an-filters {\n  position: relative !important;\n  top: 0 !important;\n  z-index: 80 !important;\n  flex: 0 0 auto !important;\n  margin: 0 !important;\n  padding: 6px 10px !important;\n  border-radius: 16px !important;\n  gap: 8px !important;\n  overflow: visible !important;\n}\nbody.cu-tv-mode .cu-an-dd-btn {\n  padding: 4px 8px 4px 9px !important;\n  border-radius: 12px !important;\n}\nbody.cu-tv-mode .cu-an-cr-box {\n  padding: 3px 7px !important;\n  border-radius: 12px !important;\n  gap: 6px !important;\n}\nbody.cu-tv-mode .cu-an-cr-btn {\n  font-size: 10px !important;\n  padding: 2px 5px !important;\n}\nbody.cu-tv-mode .cu-an-ficon { width: 26px !important; height: 26px !important; border-radius: 8px !important; }\nbody.cu-tv-mode .cu-an-dd-val { font-size: 11.5px !important; }\nbody.cu-tv-mode .cu-an-freset { height: 36px !important; padding: 0 10px !important; border-radius: 11px !important; }\nbody.cu-tv-mode .cu-an-freset-txt { display: none !important; }\n\nbody.cu-tv-mode .cu-an-kpi-grid {\n  flex: 0 0 auto !important;\n  margin: 0 !important;\n  gap: 10px !important;\n  grid-template-columns: repeat(6, minmax(0, 1fr)) !important;\n}\nbody.cu-tv-mode .cu-an-kpi {\n  min-height: 0 !important;\n  padding: 10px 13px !important;\n  border-radius: 18px !important;\n  flex-direction: row !important;\n  align-items: center !important;\n  gap: 10px !important;\n}\nbody.cu-tv-mode .cu-an-kpi-head { flex-direction: column !important; align-items: center !important; gap: 4px !important; }\nbody.cu-tv-mode .cu-an-kpi-ico { width: 34px !important; height: 34px !important; border-radius: 11px !important; }\nbody.cu-tv-mode .cu-an-kpi-body { min-width: 0 !important; flex: 1 1 auto !important; }\nbody.cu-tv-mode .cu-an-kpi-lbl { margin-top: 0 !important; font-size: 10.5px !important; white-space: nowrap !important; overflow: hidden !important; text-overflow: ellipsis !important; }\nbody.cu-tv-mode .cu-an-kpi-val { font-size: 19px !important; margin-top: 1px !important; line-height: 1.2 !important; }\nbody.cu-tv-mode .cu-an-kpi-sub { font-size: 9.5px !important; margin-top: 1px !important; white-space: nowrap !important; overflow: hidden !important; text-overflow: ellipsis !important; }\nbody.cu-tv-mode .cu-an-kpi-delta { font-size: 9.5px !important; padding: 2px 6px !important; }\n\n.cu-an-tv-grid {\n  flex: 1 1 0;\n  min-height: 0;\n  display: flex;\n  flex-direction: column;\n  gap: 10px;\n  overflow: hidden;\n}\n.cu-an-tv-row-a {\n  flex: 1.12 1 0;\n  min-height: 0;\n  display: grid;\n  grid-template-columns: 1.22fr 1.12fr 0.9fr;\n  gap: 10px;\n}\n.cu-an-tv-row-b {\n  flex: 1 1 0;\n  min-height: 0;\n  display: grid;\n  grid-template-columns: repeat(3, minmax(0, 1fr));\n  gap: 10px;\n}\n.cu-an-tv-card {\n  background: rgba(255, 255, 255, 0.96);\n  border: 1px solid #d5e6f4;\n  border-radius: 20px;\n  padding: 12px 15px;\n  box-shadow: 0 8px 24px rgba(12, 74, 110, 0.055);\n  display: flex;\n  flex-direction: column;\n  min-height: 0;\n  min-width: 0;\n  overflow: hidden;\n}\n.cu-an-tv-card.is-cal {\n  background: linear-gradient(155deg, #0c4a6e 0%, #163a5c 58%, #0f766e 100%);\n  border-color: transparent;\n  color: #ffffff;\n}\n.cu-an-tv-chead {\n  display: flex;\n  align-items: center;\n  justify-content: space-between;\n  gap: 8px;\n  margin-bottom: 6px;\n  flex: 0 0 auto;\n}\n.cu-an-tv-ctitle {\n  margin: 0;\n  font-size: 12.5px;\n  font-weight: 900;\n  color: var(--an-ink);\n  white-space: nowrap;\n  overflow: hidden;\n  text-overflow: ellipsis;\n}\n.cu-an-tv-card.is-cal .cu-an-tv-ctitle { color: #ffffff; }\n.cu-an-tv-cbody {\n  flex: 1 1 0;\n  min-height: 0;\n  display: flex;\n  flex-direction: column;\n  justify-content: center;\n  overflow: hidden;\n}\n.cu-an-tv-cbody .cu-an-svg-box {\n  flex: 1 1 0;\n  min-height: 0;\n  overflow: hidden;\n  display: flex;\n  align-items: center;\n  justify-content: center;\n}\n.cu-an-tv-cbody .cu-an-svg-box svg {\n  width: 100%;\n  height: 100%;\n  max-height: 100%;\n}\n.cu-an-tv-cbody .cu-an-legend { margin-bottom: 4px; gap: 9px; font-size: 10px; flex: 0 0 auto; }\n.cu-an-tv-cbody .cu-an-hbars { gap: 7px; justify-content: space-evenly; height: 100%; }\n.cu-an-tv-cbody .cu-an-hbar-top { font-size: 11px; }\n.cu-an-tv-cbody .cu-an-hbar-meta { font-size: 10.5px; }\n.cu-an-tv-cbody .cu-an-hbar-sub { font-size: 9.5px; }\n.cu-an-tv-cbody .cu-an-hbar-track { height: 8px; margin-top: 3px; }\n.cu-an-tv-cal-main {\n  display: flex;\n  align-items: center;\n  gap: 12px;\n  flex: 1 1 0;\n  min-height: 0;\n}\n.cu-an-tv-cal-stats {\n  flex: 1 1 auto;\n  min-width: 0;\n  display: grid;\n  grid-template-columns: repeat(2, minmax(0, 1fr));\n  gap: 6px;\n}\n.cu-an-tv-cal-stat {\n  background: rgba(255, 255, 255, 0.12);\n  border: 1px solid rgba(255, 255, 255, 0.18);\n  border-radius: 12px;\n  padding: 6px 8px;\n}\n.cu-an-tv-cal-stat b { display: block; font-size: 15px; font-weight: 900; color: #ffffff; font-variant-numeric: tabular-nums; }\n.cu-an-tv-cal-stat span { display: block; font-size: 9.5px; color: #dbeafe; margin-top: 1px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }\n.cu-an-tv-cal-sems {\n  display: grid;\n  grid-template-columns: repeat(2, minmax(0, 1fr));\n  gap: 8px;\n  margin-top: 8px;\n  flex: 0 0 auto;\n}\n.cu-an-tv-sem {\n  background: rgba(255, 255, 255, 0.1);\n  border-radius: 11px;\n  padding: 6px 9px;\n}\n.cu-an-tv-sem-t { display: flex; justify-content: space-between; font-size: 9.5px; color: #e2e8f0; font-weight: 700; margin-bottom: 4px; }\n.cu-an-tv-sem-bar { height: 6px; border-radius: 999px; background: rgba(255, 255, 255, 0.2); overflow: hidden; display: flex; }\n.cu-an-tv-rings-wrap {\n  display: flex;\n  flex-direction: column;\n  gap: 8px;\n  height: 100%;\n  justify-content: space-between;\n}\n.cu-an-tv-rings-wrap .cu-an-rings { margin-bottom: 0; gap: 8px; }\n.cu-an-tv-rings-wrap .cu-an-ring-card { padding: 7px 6px; border-radius: 14px; }\n.cu-an-tv-rings-wrap .cu-an-ring-card svg { width: 58px; height: 58px; }\n.cu-an-tv-rings-wrap .cu-an-ring-lbl { font-size: 10px; margin-top: 3px; }\n.cu-an-tv-donut-mini .cu-an-donut-wrap { gap: 10px; justify-content: space-between; flex-wrap: nowrap; }\n.cu-an-tv-donut-mini .cu-an-donut-wrap svg { width: 92px; height: 92px; }\n.cu-an-tv-donut-mini .cu-an-donut-leg { min-width: 0; gap: 3px; }\n.cu-an-tv-donut-mini .cu-an-donut-row { font-size: 10px; padding-bottom: 2px; }\n\n/* Loading / Error */\n.cu-an-state { text-align: center; padding: 48px 20px; background: #ffffff; border: 1px solid var(--an-border); border-radius: 24px; color: var(--an-muted); font-size: 13.5px; font-weight: 700; }\n\n@media (max-width: 1180px) {\n  .cu-an-kpi-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); }\n  .cu-an-grid-3 { grid-template-columns: repeat(2, minmax(0, 1fr)); }\n  .cu-an-cal-top { grid-template-columns: 1fr; }\n  .cu-an-filters { flex-wrap: wrap; }\n  .cu-an-filters-fields { grid-template-columns: repeat(2, minmax(0, 1fr)); }\n  .cu-an-cr-box { grid-column: 1 / -1; }\n  html.cu-tv-mode, body.cu-tv-mode, body.cu-tv-mode .cu-inner-main, body.cu-tv-mode .cu-container, body.cu-tv-mode .cu-an-wrap {\n    height: auto !important; max-height: none !important; overflow-y: auto !important;\n  }\n  .cu-an-tv-row-a, .cu-an-tv-row-b { grid-template-columns: 1fr; }\n}\n@media (max-width: 900px) {\n  .cu-an-grid-2, .cu-an-grid-3, .cu-an-grid-asym, .cu-an-cal-body, .cu-an-sem-strip, .cu-an-podium, .cu-an-cal-ring-row, .cu-an-cal-mix-row { grid-template-columns: 1fr; }\n  .cu-an-cal-kpi5 { grid-template-columns: repeat(2, minmax(0, 1fr)); }\n  .cu-an-cal-outcomes { grid-template-columns: repeat(2, minmax(0, 1fr)); }\n  .cu-an-depcal-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }\n  .cu-an-filters { position: static; }\n}\n@media (max-width: 600px) {\n  .cu-an-kpi-grid, .cu-an-cal-outcomes, .cu-an-depcal-grid, .cu-an-qual-grid, .cu-an-filters-fields { grid-template-columns: 1fr; }\n  .cu-an-hero { padding: 20px 18px; }\n  .cu-an-hero h1 { font-size: 18px; }\n}\n@media print {\n  .cu-an-filters, .cu-an-admin-bar, .cu-an-hero-actions, .cu-an-topbar { display: none !important; }\n  .cu-an-card, .cu-an-kpi { box-shadow: none !important; break-inside: avoid; }\n}\n";
    (document.head || document.documentElement).appendChild(st);
  }
})();

(function () {
  var app = document.getElementById("cuAnalyticsApp");
  if (!app) return;
  if (document.body) document.body.classList.add("cu-dash-page");

  var DQ = String.fromCharCode(34);
  var SQ = String.fromCharCode(39);

  var cfgEl = document.getElementById("cuAnalyticsRoot");
  var params = new URLSearchParams(window.location.search || "");
  var authMode = ((cfgEl && cfgEl.getAttribute("data-auth")) || params.get("auth") || "").toLowerCase() === "modal";
  var SESSION_KEY = "cu_dashamoozesh_code_v2";
  var AUTH_SALT = "nicico-dash-code-v1";
  var AUTH_ACCOUNTS = [
    { h: "27a6fe64c45a48fb7ca6d7d072347d94de4ced403e44a0f951aab77d0b5675fb", role: "admin", bundle: "bundle_full.json", label: "ادمین آموزش" },
    { h: "5612b7c08b3f0bbdf38a9f20fdf87eacff674f7ffe2e27d52e727e4e092631ea", role: "manager", bundle: "bundle_full.json", label: "کاربر عادی آموزش" },
    { h: "ebdd901a057f2684813a35ab157b5bf87ca787c197203ff6db7906b71bde3498", role: "hse", bundle: "bundle_hse.json", label: "مدیر HSE (دوره‌های ایمنی)" }
  ];

  var role = (params.get("role") || (cfgEl && cfgEl.getAttribute("data-role")) || "manager").toLowerCase();
  var baseDir = (cfgEl && cfgEl.getAttribute("data-base")) || "/uploads/42/analytics_bundles/";
  if (baseDir.charAt(baseDir.length - 1) !== "/") baseDir += "/";
  var bundleFile = params.get("bundle") || (cfgEl && cfgEl.getAttribute("data-bundle")) || "bundle_full.json";
  var activeAccountLabel = "";
  var LOGO_URL = baseDir + "nicico_logo_copper.png";

  var ROLE_LABELS = {
    admin: "ادمین آموزش",
    manager: "کاربر عادی آموزش",
    hse: "مدیر HSE (دوره‌های ایمنی)"
  };

  var GROUP_MAP_PREFIX = {
    "CO": "کامپیوتر", "EL": "برق", "EN": "زبان", "FI": "مالی و بازرگانی",
    "GE": "عمومی", "IN": "ابزار دقیق", "MA": "مدیریت", "ME": "مکانیک",
    "MI": "معدن", "MT": "متالورژی", "PR": "فراوری", "SA": "ایمنی", "TR": "آموزش"
  };

  var MONTH_NAMES = ["فروردین","اردیبهشت","خرداد","تیر","مرداد","شهریور","مهر","آبان","آذر","دی","بهمن","اسفند"];
  var PALETTE = ["#b04e2a","#0c4a6e","#2a669e","#c8643c","#0f766e","#e08057","#d97706","#64748b"];
  var YEAR_COLORS = ["#94a3b8","#0f766e","#0284c7","#b04e2a","#7c3aed"];

  var state = {
    bundle: null,
    manifest: null,
    creator: "sarcheshmeh",
    dateFrom: "",
    dateTo: "",
    month: "all",
    group: "all",
    org: "all",
    audience: "emp",
    courseQuery: "",
    yoyMode: "auto",
    calScope: "all",
    customCalScope: null,
    viewMode: "web"
  };

  function hasDateFilter() {
    return !!(state.dateFrom || state.dateTo);
  }

  function shiftJalaliBack(dateStr, days) {
    var dObj = activeBundle() && activeBundle().daily;
    if (!dObj || !dObj.dates || !dObj.dates.length) return dateStr;
    var arr = dObj.dates;
    var endIdx = arr.length - 1;
    var startIdx = Math.max(0, endIdx - days + 1);
    return arr[startIdx] || arr[0];
  }

  function hasCreatorScopes() {
    return !!(state.bundle && state.bundle.creator_scopes && state.bundle.creator_scopes.other);
  }

  function activeBundle() {
    var root = state.bundle;
    if (!root) return null;
    if (state.creator === "other" && root.creator_scopes && root.creator_scopes.other) {
      return root.creator_scopes.other;
    }
    return root;
  }

  function applyViewModeClass() {
    var isTv = state.viewMode === "tv";
    document.documentElement.classList.toggle("cu-tv-mode", isTv);
    if (document.body) document.body.classList.toggle("cu-tv-mode", isTv);
  }

  function buildModeToggleHtml() {
    var isTv = state.viewMode === "tv";
    return '<div class="cu-an-mode-tabs" role="tablist" aria-label="حالت نمایش">' +
      '<button type="button" role="tab" aria-selected="' + (!isTv ? "true" : "false") + '" class="cu-an-mode-btn' + (!isTv ? " is-on" : "") + '" data-view-mode="web" title="نمایش وبسایت" aria-label="نمایش وبسایت">' +
      '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="2.5"/><line x1="3" y1="9" x2="21" y2="9"/><circle cx="7" cy="6.5" r="0.8" fill="currentColor" stroke="none"/><circle cx="10" cy="6.5" r="0.8" fill="currentColor" stroke="none"/></svg>' +
      "</button>" +
      '<button type="button" role="tab" aria-selected="' + (isTv ? "true" : "false") + '" class="cu-an-mode-btn' + (isTv ? " is-on" : "") + '" data-view-mode="tv" title="نمایش تلویزیونی تمام‌صفحه" aria-label="نمایش تلویزیونی">' +
      '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="13" rx="2.5"/><line x1="8" y1="20" x2="16" y2="20"/><line x1="12" y1="17" x2="12" y2="20"/></svg>' +
      "</button></div>";
  }

  function buildHeroBarHtml(b, isTv) {
    var titleText = role === "hse"
      ? "داشبورد تحلیلی دوره‌های ایمنی (HSE) " + b.meta.active_year
      : "داشبورد تحلیلی آمار و عملکرد آموزش " + b.meta.active_year;
    var icoCsv = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>';
    var icoOut = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" y1="12" x2="9" y2="12"/></svg>';
    return '<div class="cu-an-hero' + (isTv ? " is-tv-slim" : "") + '"><div class="cu-an-hero-top">' +
      '<div class="cu-an-hero-brand">' +
      '<img class="cu-an-hero-logo" data-cu-logo="' + esc(LOGO_URL) + '" alt="لوگوی مجتمع مس سرچشمه" />' +
      "<h1>" + esc(titleText) + "</h1></div>" +
      '<div class="cu-an-hero-actions">' +
      buildModeToggleHtml() +
      '<button type="button" class="cu-an-ico-btn is-csv" id="cuAnCsvBtn" title="خروجی CSV" aria-label="خروجی CSV">' + icoCsv + "</button>" +
      (authMode ? '<button type="button" class="cu-an-ico-btn is-logout" id="cuAnLogoutBtn" title="خروج از حساب" aria-label="خروج از حساب">' + icoOut + "</button>" : "") +
      "</div></div></div>";
  }

  function buildCustomDropdownHtml(key, label, iconSvg, items, selectedVal, locked) {
    var active = selectedVal !== "all" && !locked;
    var curLabel = "";
    for (var i = 0; i < items.length; i++) {
      if (String(items[i].v) === String(selectedVal)) { curLabel = items[i].t; break; }
    }
    if (!curLabel && items.length) curLabel = items[0].t;
    var chkSvg = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>';
    var chevSvg = locked ? "" : '<span class="cu-an-dd-chev"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"/></svg></span>';
    var menuHtml = "";
    if (!locked) {
      menuHtml = '<div class="cu-an-dd-menu" role="listbox">';
      items.forEach(function (it) {
        var sel = String(it.v) === String(selectedVal);
        menuHtml += '<button type="button" role="option" aria-selected="' + (sel ? "true" : "false") + '" class="cu-an-dd-opt' + (sel ? " is-selected" : "") + '" data-dd-key="' + esc(key) + '" data-dd-val="' + esc(it.v) + '">' +
          "<span>" + esc(it.t) + "</span>" +
          (sel ? '<span class="cu-an-dd-chk">' + chkSvg + "</span>" : "") +
          "</button>";
      });
      menuHtml += "</div>";
    }
    return '<div class="cu-an-dd' + (active ? " is-active" : "") + (locked ? " is-locked" : "") + '" data-dd-wrap="' + esc(key) + '">' +
      '<button type="button" class="cu-an-dd-btn"' + (locked ? " disabled" : ' data-dd-toggle="' + esc(key) + '" aria-haspopup="listbox" aria-expanded="false"') + '>' +
      '<span class="cu-an-ficon">' + iconSvg + "</span>" +
      '<div class="cu-an-fbody"><span class="cu-an-dd-lbl">' + esc(label) + '</span><span class="cu-an-dd-val">' + esc(curLabel) + "</span></div>" +
      chevSvg + "</button>" + menuHtml + "</div>";
  }

  function buildCreatorTabsHtml() {
    if (!hasCreatorScopes()) return "";
    var cm = (state.bundle && state.bundle.creator_meta) || {};
    var scCnt = (cm.sarcheshmeh && cm.sarcheshmeh.user_count) ? fmtInt(cm.sarcheshmeh.user_count) : "۲۹";
    var otCnt = (cm.other && cm.other.user_count) ? fmtInt(cm.other.user_count) : "";
    var isSc = state.creator !== "other";
    var icoUsr = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>';
    var scTitle = "حوزه سرچشمه (" + scCnt + " ایجادکننده)";
    var otTitle = otCnt ? ("دیگر حوزه‌ها (" + otCnt + " ایجادکننده)") : "سایر ایجادکنندگان";
    return '<div class="cu-an-cr-box' + (!isSc ? " is-other" : "") + '" role="group" aria-label="ایجاد کنندگان">' +
      '<span class="cu-an-ficon">' + icoUsr + "</span>" +
      '<div class="cu-an-cr-body">' +
      '<span class="cu-an-dd-lbl">ایجاد کنندگان</span>' +
      '<div class="cu-an-cr-tabs" role="tablist">' +
      '<button type="button" role="tab" aria-selected="' + (isSc ? "true" : "false") + '" class="cu-an-cr-btn' + (isSc ? " is-on" : "") + '" data-creator-scope="sarcheshmeh" title="' + esc(scTitle) + '">حوزه سرچشمه</button>' +
      '<button type="button" role="tab" aria-selected="' + (!isSc ? "true" : "false") + '" class="cu-an-cr-btn' + (!isSc ? " is-on" : "") + '" data-creator-scope="other" title="' + esc(otTitle) + '">دیگر حوزه‌ها</button>' +
      "</div></div></div>";
  }

  function buildDateRangeDropdownHtml(b) {
    var dl = b.daily;
    if (!dl || !dl.dates || !dl.dates.length) return "";
    var active = hasDateFilter();
    var minD = dl.min || dl.dates[0];
    var maxD = dl.max || dl.dates[dl.dates.length - 1];
    var valText = "همه تاریخ‌ها";
    if (state.dateFrom && state.dateTo) {
      valText = state.dateFrom.slice(5) + " تا " + state.dateTo.slice(5);
    } else if (state.dateFrom) {
      valText = "از " + state.dateFrom.slice(5);
    } else if (state.dateTo) {
      valText = "تا " + state.dateTo.slice(5);
    }
    var icoRng = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2.5"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/><rect x="7" y="14" width="4" height="3" rx="0.5" fill="currentColor" stroke="none"/><rect x="13" y="14" width="4" height="3" rx="0.5" fill="currentColor" stroke="none"/></svg>';
    var chevSvg = '<span class="cu-an-dd-chev"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"/></svg></span>';
    var yr = String(b.meta.active_year || "1405");
    var presets = [
      { id: "all", t: "کل بازه" },
      { id: "sem1", t: "نیمسال اول" },
      { id: "sem2", t: "نیمسال دوم" },
      { id: "last30", t: "۳۰ روز فعال" },
      { id: "last7", t: "۷ روز فعال" }
    ];
    var pHtml = '<div class="cu-an-date-presets">';
    presets.forEach(function (pr) {
      var isOn = false;
      if (pr.id === "all" && !active) isOn = true;
      if (pr.id === "sem1" && state.dateFrom === yr + "/01/01" && state.dateTo === yr + "/06/31") isOn = true;
      if (pr.id === "sem2" && state.dateFrom === yr + "/07/01" && state.dateTo === maxD) isOn = true;
      pHtml += '<button type="button" class="cu-an-dp-chip' + (isOn ? " is-on" : "") + '" data-date-preset="' + pr.id + '">' + esc(pr.t) + "</button>";
    });
    pHtml += "</div>";
    var popHtml = '<div class="cu-an-dd-menu cu-an-date-pop" role="dialog" aria-label="فیلتر بازه تاریخ جلسه">' +
      pHtml +
      '<div class="cu-an-dp-grid">' +
      '<div><label class="cu-an-dp-lbl" for="cuDpFrom">از تاریخ</label><input type="text" id="cuDpFrom" class="cu-an-dp-inp" maxlength="10" placeholder="' + esc(minD) + '" value="' + esc(state.dateFrom || minD) + '" /></div>' +
      '<div><label class="cu-an-dp-lbl" for="cuDpTo">تا تاریخ</label><input type="text" id="cuDpTo" class="cu-an-dp-inp" maxlength="10" placeholder="' + esc(maxD) + '" value="' + esc(state.dateTo || maxD) + '" /></div>' +
      "</div>" +
      '<div class="cu-an-dp-hint">بازه موجود: ' + esc(minD) + " تا " + esc(maxD) + " (فرمت شمسی)</div>" +
      '<div class="cu-an-dp-err" id="cuDpErr"></div>' +
      '<div class="cu-an-dp-actions">' +
      '<button type="button" class="cu-an-dp-apply" id="cuDpApply">اعمال بازه تاریخ</button>' +
      '<button type="button" class="cu-an-dp-clear" id="cuDpClear">پاک</button>' +
      "</div></div>";
    return '<div class="cu-an-dd' + (active ? " is-active" : "") + '" data-dd-wrap="dateRange">' +
      '<button type="button" class="cu-an-dd-btn" data-dd-toggle="dateRange" aria-haspopup="dialog" aria-expanded="false" title="فیلتر بازه تاریخ جلسه">' +
      '<span class="cu-an-ficon">' + icoRng + "</span>" +
      '<div class="cu-an-fbody"><span class="cu-an-dd-lbl">تاریخ جلسه</span><span class="cu-an-dd-val">' + esc(valText) + "</span></div>" +
      chevSvg + "</button>" + popHtml + "</div>";
  }

  function buildFiltersBarHtml(b) {
    var hasF = isFiltered() || state.creator !== "sarcheshmeh";
    var icoCal = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2.5"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>';
    var icoGrp = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>';
    var icoOrg = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="3" width="16" height="18" rx="2"/><line x1="9" y1="8" x2="9.01" y2="8"/><line x1="15" y1="8" x2="15.01" y2="8"/><line x1="9" y1="13" x2="9.01" y2="13"/><line x1="15" y1="13" x2="15.01" y2="13"/><path d="M9 21v-4h6v4"/></svg>';
    var icoAud = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>';
    var icoRst = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polyline points="1 4 1 10 7 10"/><path d="M3.51 15a9 9 0 1 0 2.13-9.36L1 10"/></svg>';

    var monthItems = [{ v: "all", t: "همه ماه‌های سال" }];
    for (var mi = 0; mi < 12; mi++) monthItems.push({ v: String(mi + 1), t: MONTH_NAMES[mi] });

    var groupItems = role === "hse" ? [{ v: "all", t: "ایمنی (HSE)" }] : [{ v: "all", t: "همه گروه‌های آموزشی" }];
    if (role !== "hse") {
      (b.cube.groups || []).forEach(function (g) { groupItems.push({ v: g, t: g }); });
    }

    var orgItems = [{ v: "all", t: "همه " + b.org_units.primary_label + "‌ها" }];
    (b.cube.orgs || []).forEach(function (o) { orgItems.push({ v: o, t: o }); });

    var audItems = [
      { v: "emp", t: "فقط کارکنان" },
      { v: "all", t: "همه شرکت‌کنندگان" },
      { v: "non", t: "فقط غیر کارکنان" }
    ];

    return '<div class="cu-an-filters">' +
      '<div class="cu-an-filters-fields">' +
      buildCreatorTabsHtml() +
      buildDateRangeDropdownHtml(b) +
      buildCustomDropdownHtml("month", "ماه", icoCal, monthItems, state.month, false) +
      buildCustomDropdownHtml("group", "گروه آموزشی", icoGrp, groupItems, state.group, role === "hse") +
      buildCustomDropdownHtml("org", b.org_units.primary_label, icoOrg, orgItems, state.org, false) +
      buildCustomDropdownHtml("audience", "شرکت‌کنندگان", icoAud, audItems, state.audience, false) +
      "</div>" +
      '<button type="button" class="cu-an-freset' + (hasF ? " has-filters" : "") + '" id="cuAnResetBtn" title="پاک‌کردن فیلترها" aria-label="پاک‌کردن فیلترها">' + icoRst + '<span class="cu-an-freset-txt">پاک‌کردن</span></button>' +
      "</div>";
  }

  function buildKpiGridHtml(b, v) {
    var yoyBasisSub = b.kpis.yoy_basis ? " (" + esc(b.kpis.yoy_basis) + ")" : "";
    var activeDateSub = hasDateFilter()
      ? ("بازه جلسه: " + esc(state.dateFrom || b.daily.min) + " تا " + esc(state.dateTo || b.daily.max))
      : ("سال " + b.meta.active_year + (!v.filtered ? yoyBasisSub : ""));
    return '<div class="cu-an-kpi-grid">' +
      '<div class="cu-an-kpi is-accent"><div class="cu-an-kpi-head"><span class="cu-an-kpi-ico"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><circle cx="12" cy="12" r="9"/><polyline points="12 7 12 12 15.5 14"/></svg></span>' + (!v.filtered ? fmtDelta(b.kpis.yoy_presence_pct, b.kpis.yoy_basis) : '<span class="cu-an-kpi-delta">' + (hasDateFilter() ? "فیلتر تاریخ" : "فیلتر فعال") + '</span>') + '</div><div class="cu-an-kpi-body"><div class="cu-an-kpi-lbl">مجموع نفرساعت حضور</div><div class="cu-an-kpi-val">' + fmtInt(v.presence) + '</div><div class="cu-an-kpi-sub">' + activeDateSub + "</div></div></div>" +
      '<div class="cu-an-kpi is-teal"><div class="cu-an-kpi-head"><span class="cu-an-kpi-ico"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><polyline points="20 6 9 17 4 12"/></svg></span></div><div class="cu-an-kpi-body"><div class="cu-an-kpi-lbl">درصد حضور مؤثر</div><div class="cu-an-kpi-val">' + fmtDec(v.attendance_pct) + '%</div><div class="cu-an-kpi-sub">نسبت حضور به کل ساعت</div></div></div>' +
      '<div class="cu-an-kpi"><div class="cu-an-kpi-head"><span class="cu-an-kpi-ico"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/></svg></span></div><div class="cu-an-kpi-body"><div class="cu-an-kpi-lbl">فراگیر یکتا</div><div class="cu-an-kpi-val">' + (v.learners !== null ? fmtInt(v.learners) : "تجمیعی") + '</div><div class="cu-an-kpi-sub">' + (v.learners !== null ? "کل سال (بدون هویت)" : "در نمای کل دقیق است") + "</div></div></div>" +
      '<div class="cu-an-kpi"><div class="cu-an-kpi-head"><span class="cu-an-kpi-ico"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg></span>' + (!v.filtered ? fmtDelta(b.kpis.yoy_classes_pct, b.kpis.yoy_basis) : "") + '</div><div class="cu-an-kpi-body"><div class="cu-an-kpi-lbl">تعداد کلاس‌ها</div><div class="cu-an-kpi-val">' + fmtInt(v.classes) + '</div><div class="cu-an-kpi-sub">' + (v.courses !== null ? fmtInt(v.courses) + " عنوان دوره" : "مجموع در فیلتر") + "</div></div></div>" +
      '<div class="cu-an-kpi is-amber"><div class="cu-an-kpi-head"><span class="cu-an-kpi-ico"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg></span></div><div class="cu-an-kpi-body"><div class="cu-an-kpi-lbl">میانگین نمره آزمون</div><div class="cu-an-kpi-val">' + fmtDec(v.avg_score) + '</div><div class="cu-an-kpi-sub">از ' + fmtInt(v.scored_count) + " نمره ثبت‌شده</div></div></div>" +
      '<div class="cu-an-kpi is-copper"><div class="cu-an-kpi-head"><span class="cu-an-kpi-ico"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><circle cx="12" cy="12" r="10"/><line x1="15" y1="9" x2="9" y2="15"/><line x1="9" y1="9" x2="15" y2="15"/></svg></span></div><div class="cu-an-kpi-body"><div class="cu-an-kpi-lbl">نفرساعت غیبت</div><div class="cu-an-kpi-val">' + fmtInt(v.absence) + '</div><div class="cu-an-kpi-sub">' + fmtInt(v.cancelled_classes) + " کلاس لغوشده</div></div></div></div>";
  }

  function getActiveCalendarView(b) {
    var cal = b && b.calendar;
    if (!cal || !cal.scopes) return null;
    if (state.audience !== "all" && cal.by_audience && cal.by_audience[state.audience] && cal.by_audience[state.audience].scopes) {
      return {
        scopes: cal.by_audience[state.audience].scopes,
        semester_analysis: cal.by_audience[state.audience].semester_analysis || {},
        audLabel: state.audience === "emp" ? "فقط کارکنان" : "فقط غیرکارکنان"
      };
    }
    return {
      scopes: cal.scopes,
      semester_analysis: cal.semester_analysis || {},
      audLabel: "همه شرکت‌کنندگان"
    };
  }

  function buildTvCalCardHtml(b) {
    if (role === "external" && b.deputy_calendar) {
      var dc = b.deputy_calendar;
      return '<div class="cu-an-tv-card is-cal">' +
        '<div class="cu-an-tv-chead"><h3 class="cu-an-tv-ctitle">سهم در تقویم رسمی ' + dc.year + '</h3><span class="cu-an-badge is-cutoff">' + fmtDec(dc.calendar_share_pct) + "%</span></div>" +
        '<div class="cu-an-tv-cal-main">' + buildHeroGaugeSvg(dc.calendar_share_pct) +
        '<div class="cu-an-tv-cal-stats">' +
        '<div class="cu-an-tv-cal-stat"><b>' + fmtInt(dc.in_calendar.classes) + '</b><span>منطبق با تقویم</span></div>' +
        '<div class="cu-an-tv-cal-stat"><b>' + fmtInt(dc.outside_calendar.classes) + '</b><span>خارج از تقویم</span></div>' +
        '<div class="cu-an-tv-cal-stat"><b>' + fmtInt(dc.sem1.classes) + '</b><span>نیمسال اول</span></div>' +
        '<div class="cu-an-tv-cal-stat"><b>' + fmtInt(dc.sem2.classes) + '</b><span>نیمسال دوم</span></div>' +
        "</div></div></div>";
    }
    var cal = b.calendar;
    var cv = getActiveCalendarView(b);
    if (!cal || !cv) {
      return '<div class="cu-an-tv-card"><div class="cu-an-tv-chead"><h3 class="cu-an-tv-ctitle">وضعیت کلاس‌ها</h3></div><div class="cu-an-tv-cbody cu-an-tv-donut-mini">' + buildDonutSvg(b.mix.class_status, "classes", "کلاس") + "</div></div>";
    }
    var sc = cv.scopes.all || cv.scopes.sem1 || cv.scopes.sem2;
    var kp = sc.kpis;
    var mainPct = kp.has_created ? kp.cal_strict_pct : kp.pct;
    var mainReal = kp.has_created ? kp.cal_strict_realized : kp.realized;
    var mainDue = kp.has_created ? kp.cal_strict_due : kp.due;
    var sa = cv.semester_analysis || {};
    var semsHtml = "";
    if (sa.sem1 || sa.sem2) {
      semsHtml = '<div class="cu-an-tv-cal-sems">';
      ["sem1", "sem2"].forEach(function (k, idx) {
        var s = sa[k];
        if (!s) return;
        var sp = s.strict_pct !== undefined ? s.strict_pct : (s.cal_share_pct || 0);
        var cw = Math.max(2, Math.min(100, sp));
        semsHtml += '<div class="cu-an-tv-sem"><div class="cu-an-tv-sem-t"><span>نیمسال ' + (idx === 0 ? "اول" : "دوم") + '</span><b>' + fmtDec(sp) + '% تطابق</b></div>' +
          '<div class="cu-an-tv-sem-bar"><div style="width:' + cw.toFixed(1) + '%;background:' + (idx === 0 ? "#e08057" : "#2dd4bf") + ';"></div></div></div>';
      });
      semsHtml += "</div>";
    }
    return '<div class="cu-an-tv-card is-cal">' +
      '<div class="cu-an-tv-chead"><h3 class="cu-an-tv-ctitle">تطابق تقویم آموزشی ' + cal.year + '</h3><span class="cu-an-badge is-cutoff">تا ' + esc(cal.cutoff_label) + "</span></div>" +
      '<div class="cu-an-tv-cal-main">' + buildHeroGaugeSvg(mainPct) +
      '<div class="cu-an-tv-cal-stats">' +
      '<div class="cu-an-tv-cal-stat"><b>' + fmtInt(mainReal) + '</b><span>محقق از ' + fmtInt(mainDue) + '</span></div>' +
      '<div class="cu-an-tv-cal-stat"><b>' + fmtDec(kp.pct) + '%</b><span>تحقق کل با موردی</span></div>' +
      '<div class="cu-an-tv-cal-stat"><b>' + fmtInt(kp.cancelled) + '</b><span>لغوشده</span></div>' +
      '<div class="cu-an-tv-cal-stat"><b>' + fmtInt(kp.out_classes) + '</b><span>خارج از تقویم</span></div>' +
      "</div></div>" + semsHtml + "</div>";
  }

  function buildTvGridHtml(b, v, activeYearly, yMode, yoyToggleHtml, legendHtml, mLabels, mValues) {
    return '<div class="cu-an-tv-grid">' +
      '<div class="cu-an-tv-row-a">' +
      '<div class="cu-an-tv-card"><div class="cu-an-tv-chead"><h3 class="cu-an-tv-ctitle">روند ماهانه نفرساعت حضور (' + b.meta.active_year + ')</h3><span class="cu-an-pill-mini">منحنی مساحت</span></div><div class="cu-an-tv-cbody"><div class="cu-an-svg-box">' + buildAreaCurveSvg(mLabels, mValues, "#2a669e", "cuGradTrendTv", " نفرساعت") + "</div></div></div>" +
      '<div class="cu-an-tv-card"><div class="cu-an-tv-chead"><h3 class="cu-an-tv-ctitle">مقایسه سال ' + b.meta.active_year + ' با سال‌های قبل</h3>' + yoyToggleHtml + '</div><div class="cu-an-tv-cbody">' + legendHtml + '<div class="cu-an-svg-box">' + buildYearlyLineSvg(activeYearly) + "</div></div></div>" +
      buildTvCalCardHtml(b) +
      "</div>" +
      '<div class="cu-an-tv-row-b">' +
      '<div class="cu-an-tv-card"><div class="cu-an-tv-chead"><h3 class="cu-an-tv-ctitle">برترین گروه‌های آموزشی</h3><span class="cu-an-pill-mini">' + Math.min(5, v.groups.length) + ' گروه برتر</span></div><div class="cu-an-tv-cbody">' + buildStackedCompareBars(v.groups.slice(0, 5), "") + "</div></div>" +
      '<div class="cu-an-tv-card"><div class="cu-an-tv-chead"><h3 class="cu-an-tv-ctitle">برترین ' + esc(b.org_units.primary_label) + '‌ها</h3><span class="cu-an-pill-mini">' + Math.min(5, v.orgs.length) + ' واحد برتر</span></div><div class="cu-an-tv-cbody">' + buildStackedCompareBars(v.orgs.slice(0, 5), "is-sky") + "</div></div>" +
      '<div class="cu-an-tv-card"><div class="cu-an-tv-chead"><h3 class="cu-an-tv-ctitle">ارزیابی‌ها و روش‌های آموزش</h3><span class="cu-an-pill-mini">خلاصه کیفیت</span></div><div class="cu-an-tv-cbody"><div class="cu-an-tv-rings-wrap">' +
      '<div class="cu-an-rings">' + buildRing(v.evaluations.reaction_pct, "#2a669e", "واکنشی") + buildRing(v.evaluations.learning_pct, "#0f766e", "یادگیری") + buildRing(v.evaluations.effectiveness_pct, "#b04e2a", "اثربخشی") + "</div>" +
      '<div class="cu-an-tv-donut-mini">' + buildDonutSvg(v.mix.methods, "classes", "کلاس") + "</div>" +
      "</div></div></div>" +
      "</div></div>";
  }

  function esc(s) {
    return String(s === undefined || s === null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .split(DQ).join("&quot;");
  }

  function hydrateLogos() {
    app.querySelectorAll("[data-cu-logo]").forEach(function (img) {
      if (img.getAttribute("data-cu-bound") !== "1") {
        img.setAttribute("data-cu-bound", "1");
        img.addEventListener("error", function () { img.style.display = "none"; });
        img.setAttribute("src", img.getAttribute("data-cu-logo"));
      }
    });
  }

  function fmtInt(n) { return Math.round(Number(n) || 0).toLocaleString("fa-IR"); }
  function fmtDec(n) { return (Number(n) || 0).toLocaleString("fa-IR", { maximumFractionDigits: 1 }); }

  function fmtDelta(v, titleHint) {
    if (v === null || v === undefined || isNaN(v)) return "";
    var sign = v >= 0 ? "+" : "";
    var cls = v < 0 ? "cu-an-kpi-delta is-down" : "cu-an-kpi-delta";
    var ttl = titleHint ? " title=" + DQ + esc(titleHint) + DQ : "";
    return "<span class=" + DQ + cls + DQ + ttl + ">" + sign + fmtDec(v) + "%</span>";
  }

  function activeYoyMode(b) {
    if (state.yoyMode !== "auto") return state.yoyMode;
    return (b.meta && b.meta.is_partial_year && b.yearly_ytd && b.yearly_ytd.length) ? "ytd" : "full";
  }

  function isFiltered() {
    return hasDateFilter() || state.month !== "all" || state.group !== "all" || state.org !== "all" || state.audience !== "all";
  }

  function computeFilteredView(b) {
    var audSum = (state.audience !== "all" && b.audience_summary && b.audience_summary[state.audience]) ? b.audience_summary[state.audience] : null;
    var activeEvals = audSum ? audSum.evaluations : b.evaluations;
    var activeEvalMat = audSum ? audSum.eval_matrix : b.eval_matrix;
    var activeScoreDist = audSum ? audSum.score_dist : b.score_dist;
    var activeMix = audSum ? Object.assign({}, b.mix, audSum.mix) : b.mix;
    var activeCourses = audSum ? audSum.top_courses : b.top_courses;
    var activeKpis = audSum ? audSum.kpis : b.kpis;

    if (!isFiltered() || !b.cube || !b.cube.rows || !b.cube.rows.length) {
      return {
        filtered: false,
        presence: b.kpis.presence_hours,
        absence: b.kpis.absence_hours,
        attendance_pct: b.kpis.attendance_pct,
        learners: b.kpis.unique_learners,
        classes: b.kpis.total_classes,
        courses: b.kpis.total_courses,
        avg_score: b.kpis.avg_score,
        scored_count: b.kpis.scored_count,
        cancelled_classes: b.kpis.cancelled_classes,
        monthly: b.monthly,
        groups: b.groups,
        orgs: b.org_units.primary,
        evaluations: b.evaluations,
        eval_matrix: b.eval_matrix,
        score_dist: b.score_dist,
        mix: b.mix,
        top_courses: b.top_courses
      };
    }

    var onlyAud = !hasDateFilter() && state.month === "all" && state.group === "all" && state.org === "all" && state.audience !== "all";
    var cube = b.cube;
    var mF = state.month === "all" ? -1 : parseInt(state.month, 10);
    var gF = state.group === "all" ? -1 : cube.groups.indexOf(state.group);
    var oF = state.org === "all" ? -1 : cube.orgs.indexOf(state.org);
    var aF = state.audience === "emp" ? 1 : (state.audience === "non" ? 0 : -1);

    var pres = 0, abse = 0, clsSum = 0;
    var byMonth = [];
    for (var mi = 0; mi < 12; mi++) byMonth.push({ month: mi + 1, name: MONTH_NAMES[mi], presence: 0, absence: 0, classes: 0 });
    var byGroup = {};
    var byOrg = {};

    function mapToSorted(obj) {
      return Object.keys(obj).map(function (k) {
        var it = obj[k];
        var t = it.presence + it.absence;
        it.attendance_pct = t > 0 ? Math.round((it.presence / t) * 1000) / 10 : 0;
        return it;
      }).sort(function (a, b2) { return b2.presence - a.presence; }).slice(0, 15);
    }

    // مسیر دقیق فیلتر بازه «تاریخ جلسه» با مکعب روزانه + bitmask کلاس‌های یکتا
    if (hasDateFilter() && b.daily && b.daily.dates && b.daily.dates.length) {
      var dl = b.daily;
      var dArr = dl.dates;
      var loStr = state.dateFrom || dl.min || dArr[0];
      var hiStr = state.dateTo || dl.max || dArr[dArr.length - 1];
      var loIdx = dArr.length, hiIdx = -1;
      var dMonth = [];
      for (var di = 0; di < dArr.length; di++) {
        var ds = dArr[di];
        dMonth.push(parseInt(ds.slice(5, 7), 10) || 0);
        if (ds >= loStr && di < loIdx) loIdx = di;
        if (ds <= hiStr) hiIdx = di;
      }
      if (loIdx <= hiIdx) {
        for (var rdi = 0; rdi < dl.rows.length; rdi++) {
          var dr = dl.rows[rdi];
          var dIdx = dr[0];
          if (dIdx < loIdx || dIdx > hiIdx) continue;
          var dm = dMonth[dIdx];
          if (mF !== -1 && dm !== mF) continue;
          if (gF !== -1 && dr[1] !== gF) continue;
          if (oF !== -1 && dr[2] !== oF) continue;
          if (aF !== -1 && dr[3] !== aF) continue;
          var dp = dr[4], da = dr[5];
          pres += dp; abse += da;
          if (dm >= 1 && dm <= 12) {
            byMonth[dm - 1].presence += dp;
            byMonth[dm - 1].absence += da;
          }
          var dgn = cube.groups[dr[1]] || "سایر";
          if (!byGroup[dgn]) byGroup[dgn] = { name: dgn, presence: 0, absence: 0, classes: 0 };
          byGroup[dgn].presence += dp; byGroup[dgn].absence += da;
          var don = cube.orgs[dr[2]] || "سایر";
          if (!byOrg[don]) byOrg[don] = { name: don, presence: 0, absence: 0, classes: 0 };
          byOrg[don].presence += dp; byOrg[don].absence += da;
        }
        // شمارش دقیق کلاس‌های یکتا بدون شمارش تکراری کلاس‌های چندروزه
        var oBit = oF !== -1 ? (1 << oF) : 0;
        var aBit = aF !== -1 ? (1 << aF) : 0;
        for (var ci = 0; ci < (dl.cls || []).length; ci++) {
          var cr = dl.cls[ci];
          if (cr[1] < loIdx || cr[0] > hiIdx) continue;
          if (gF !== -1 && cr[2] !== gF) continue;
          if (oBit && !(cr[3] & oBit)) continue;
          if (aBit && !(cr[4] & aBit)) continue;
          if (mF !== -1) {
            var mStart = dMonth[cr[0]], mEnd = dMonth[cr[1]];
            if (mF < mStart || mF > mEnd) continue;
          }
          clsSum++;
          var cgn = cube.groups[cr[2]] || "سایر";
          if (byGroup[cgn]) byGroup[cgn].classes++;
        }
      }
      var dtot = pres + abse;
      return {
        filtered: true,
        presence: Math.round(pres * 10) / 10,
        absence: Math.round(abse * 10) / 10,
        attendance_pct: dtot > 0 ? Math.round((pres / dtot) * 1000) / 10 : 0,
        learners: null,
        classes: clsSum,
        courses: null,
        avg_score: activeKpis.avg_score,
        scored_count: activeKpis.scored_count,
        cancelled_classes: activeKpis.cancelled_classes,
        monthly: byMonth,
        groups: mapToSorted(byGroup),
        orgs: mapToSorted(byOrg),
        evaluations: activeEvals,
        eval_matrix: activeEvalMat,
        score_dist: activeScoreDist,
        mix: activeMix,
        top_courses: activeCourses
      };
    }

    for (var i = 0; i < cube.rows.length; i++) {
      var r = cube.rows[i];
      if (mF !== -1 && r[0] !== mF) continue;
      if (gF !== -1 && r[1] !== gF) continue;
      if (oF !== -1 && r[2] !== oF) continue;
      if (aF !== -1 && r[3] !== aF) continue;
      var p = r[4], a = r[5], c = r[6];
      pres += p; abse += a; clsSum += c;
      if (r[0] >= 1 && r[0] <= 12) {
        byMonth[r[0] - 1].presence += p;
        byMonth[r[0] - 1].absence += a;
        byMonth[r[0] - 1].classes += c;
      }
      var gn = cube.groups[r[1]] || "سایر";
      if (!byGroup[gn]) byGroup[gn] = { name: gn, presence: 0, absence: 0, classes: 0 };
      byGroup[gn].presence += p; byGroup[gn].absence += a; byGroup[gn].classes += c;

      var on = cube.orgs[r[2]] || "سایر";
      if (!byOrg[on]) byOrg[on] = { name: on, presence: 0, absence: 0, classes: 0 };
      byOrg[on].presence += p; byOrg[on].absence += a; byOrg[on].classes += c;
    }

    var tot = pres + abse;
    return {
      filtered: true,
      presence: onlyAud && audSum ? activeKpis.presence_hours : Math.round(pres * 10) / 10,
      absence: onlyAud && audSum ? activeKpis.absence_hours : Math.round(abse * 10) / 10,
      attendance_pct: onlyAud && audSum ? activeKpis.attendance_pct : (tot > 0 ? Math.round((pres / tot) * 1000) / 10 : 0),
      learners: onlyAud && audSum ? activeKpis.unique_learners : null,
      classes: onlyAud && audSum ? activeKpis.total_classes : clsSum,
      courses: onlyAud && audSum ? activeKpis.total_courses : null,
      avg_score: activeKpis.avg_score,
      scored_count: activeKpis.scored_count,
      cancelled_classes: activeKpis.cancelled_classes,
      monthly: byMonth,
      groups: mapToSorted(byGroup),
      orgs: mapToSorted(byOrg),
      evaluations: activeEvals,
      eval_matrix: activeEvalMat,
      score_dist: activeScoreDist,
      mix: activeMix,
      top_courses: activeCourses
    };
  }

  /* --- GitHub v2 ui.py SVG Charts --- */
  function buildAreaCurveSvg(labels, values, strokeColor, gradId, valueSuffix) {
    var w = 640, h = 232, padL = 22, padR = 22, padT = 26, padB = 34;
    var plotW = w - padL - padR, plotH = h - padT - padB;
    var n = values.length;
    if (!n) return "";
    var vmax = 0;
    for (var i = 0; i < n; i++) if (values[i] > vmax) vmax = values[i];
    if (vmax <= 0) vmax = 1;
    var pts = [];
    for (var j = 0; j < n; j++) {
      var x = padL + (n === 1 ? plotW / 2 : (plotW / (n - 1)) * j);
      var y = padT + plotH - (values[j] / vmax) * plotH;
      pts.push({ x: x, y: y, v: values[j], lbl: labels[j] });
    }
    var lineD = "M " + pts[0].x.toFixed(1) + " " + pts[0].y.toFixed(1);
    for (var k = 1; k < n; k++) {
      var p0 = pts[k - 1], p1 = pts[k];
      var cx = ((p0.x + p1.x) / 2).toFixed(1);
      lineD += " C " + cx + " " + p0.y.toFixed(1) + ", " + cx + " " + p1.y.toFixed(1) + ", " + p1.x.toFixed(1) + " " + p1.y.toFixed(1);
    }
    var baseY = (padT + plotH).toFixed(1);
    var areaD = lineD + " L " + pts[n - 1].x.toFixed(1) + " " + baseY + " L " + pts[0].x.toFixed(1) + " " + baseY + " Z";

    var out = '<svg viewBox="0 0 ' + w + ' ' + h + '" role="img">';
    out += '<defs><linearGradient id="' + gradId + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="' + strokeColor + '" stop-opacity="0.34"/><stop offset="100%" stop-color="' + strokeColor + '" stop-opacity="0.02"/></linearGradient></defs>';
    for (var g = 0; g <= 3; g++) {
      var gy = padT + (plotH / 3) * g;
      out += '<line x1="' + padL + '" y1="' + gy + '" x2="' + (w - padR) + '" y2="' + gy + '" stroke="#e4effa" stroke-width="1"/>';
    }
    out += '<path d="' + areaD + '" fill="url(#' + gradId + ')"/>';
    out += '<path d="' + lineD + '" fill="none" stroke="' + strokeColor + '" stroke-width="3.2" stroke-linecap="round"/>';
    for (var m = 0; m < n; m++) {
      var pt = pts[m];
      var isPeak = pt.v === vmax && vmax > 1;
      var valLbl = pt.v >= 1000 ? (Math.round(pt.v / 100) / 10) + "k" : String(Math.round(pt.v));
      out += '<g><title>' + esc(pt.lbl) + ": " + fmtInt(pt.v) + (valueSuffix || "") + "</title>";
      out += '<circle cx="' + pt.x.toFixed(1) + '" cy="' + pt.y.toFixed(1) + '" r="' + (isPeak ? "6" : "3.6") + '" fill="' + (isPeak ? "#b04e2a" : "#ffffff") + '" stroke="' + strokeColor + '" stroke-width="2.4"/>';
      if (pt.v > 0 && (isPeak || n <= 8 || m % 2 === 0)) {
        out += '<text x="' + pt.x.toFixed(1) + '" y="' + (pt.y - 10).toFixed(1) + '" text-anchor="middle" font-size="10" font-weight="800" fill="' + (isPeak ? "#923d22" : "#475569") + '">' + valLbl + "</text>";
      }
      out += '<text x="' + pt.x.toFixed(1) + '" y="' + (h - 10) + '" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">' + esc(String(pt.lbl).slice(0, 8)) + "</text></g>";
    }
    out += "</svg>";
    return out;
  }

  function buildYearlyLineSvg(yearly) {
    if (!yearly || !yearly.length) return '<div style="padding:20px;color:#64748b;font-size:12px;">داده مقایسه سالانه موجود نیست.</div>';
    var w = 640, h = 212, padL = 22, padR = 22, padT = 18, padB = 30;
    var plotW = w - padL - padR, plotH = h - padT - padB;
    var vmax = 0;
    yearly.forEach(function (y) { (y.monthly_presence || []).forEach(function (v) { if (v > vmax) vmax = v; }); });
    if (vmax <= 0) vmax = 1;
    var out = '<svg viewBox="0 0 ' + w + ' ' + h + '" role="img">';
    for (var g = 0; g <= 3; g++) {
      var gy = padT + (plotH / 3) * g;
      out += '<line x1="' + padL + '" y1="' + gy + '" x2="' + (w - padR) + '" y2="' + gy + '" stroke="#e4effa" stroke-width="1"/>';
    }
    yearly.forEach(function (y, yi) {
      var col = YEAR_COLORS[yi % YEAR_COLORS.length];
      var pts = [];
      var arr = y.monthly_presence || [];
      for (var m = 0; m < 12; m++) {
        var val = arr[m] || 0;
        var px = padL + (plotW / 11) * m;
        var py = padT + plotH - (val / vmax) * plotH;
        pts.push(px.toFixed(1) + "," + py.toFixed(1));
      }
      var isLast = yi === yearly.length - 1;
      out += '<polyline fill="none" stroke="' + col + '" stroke-width="' + (isLast ? "3.4" : "2.1") + '" stroke-linecap="round" stroke-linejoin="round" points="' + pts.join(" ") + '"/>';
      for (var m2 = 0; m2 < 12; m2++) {
        var val2 = arr[m2] || 0;
        var cx = padL + (plotW / 11) * m2;
        var cy = padT + plotH - (val2 / vmax) * plotH;
        out += '<circle cx="' + cx.toFixed(1) + '" cy="' + cy.toFixed(1) + '" r="' + (isLast ? "4.2" : "2.8") + '" fill="' + col + '"><title>سال ' + y.year + " - " + MONTH_NAMES[m2] + ": " + fmtInt(val2) + " نفرساعت</title></circle>";
      }
    });
    for (var ml = 0; ml < 12; ml++) {
      var lx = padL + (plotW / 11) * ml;
      out += '<text x="' + lx.toFixed(1) + '" y="' + (h - 9) + '" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">' + esc(MONTH_NAMES[ml].slice(0, 4)) + "</text>";
    }
    out += "</svg>";
    return out;
  }

  function buildDonutSvg(items, valueField, centerLabel) {
    var top = (items || []).slice(0, 6);
    var total = 0;
    top.forEach(function (it) { total += Number(it[valueField]) || 0; });
    if (total <= 0) return '<div style="font-size:12px;color:#64748b;text-align:center;padding:18px;">داده‌ای موجود نیست.</div>';
    var r = 46, c = 2 * Math.PI * r, offset = 0;
    var segs = "";
    var leg = "";
    top.forEach(function (it, idx) {
      var v = Number(it[valueField]) || 0;
      var frac = v / total;
      var dash = frac * c;
      var col = PALETTE[idx % PALETTE.length];
      segs += '<circle cx="64" cy="64" r="' + r + '" fill="none" stroke="' + col + '" stroke-width="18" stroke-dasharray="' + dash.toFixed(2) + " " + (c - dash).toFixed(2) + '" stroke-dashoffset="' + (-offset).toFixed(2) + '" transform="rotate(-90 64 64)"><title>' + esc(it.name) + ": " + fmtInt(v) + " (" + fmtDec(frac * 100) + "%)</title></circle>";
      offset += dash;
      leg += '<div class="cu-an-donut-row"><span style="display:inline-flex;align-items:center;gap:6px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;"><span class="cu-an-leg-dot" style="background:' + col + ';flex-shrink:0;"></span>' + esc(it.name) + '</span><b>' + fmtDec(frac * 100) + "%</b></div>";
    });
    return '<div class="cu-an-donut-wrap">' +
      '<svg width="128" height="128" viewBox="0 0 128 128" style="flex-shrink:0;">' + segs +
      '<text x="64" y="61" text-anchor="middle" font-size="14" font-weight="900" fill="#18181b">' + fmtInt(total) + "</text>" +
      '<text x="64" y="77" text-anchor="middle" font-size="10" font-weight="700" fill="#64748b">' + esc(centerLabel) + "</text></svg>" +
      '<div class="cu-an-donut-leg">' + leg + "</div></div>";
  }

  function buildPodiumRow(list, unitText) {
    if (!list || list.length < 3) return "";
    var ranks = [
      { idx: 0, cls: "is-r1", lbl: "رتبه ۱" },
      { idx: 1, cls: "is-r2", lbl: "رتبه ۲" },
      { idx: 2, cls: "is-r3", lbl: "رتبه ۳" }
    ];
    var h = '<div class="cu-an-podium">';
    ranks.forEach(function (rk) {
      var it = list[rk.idx];
      h += '<div class="cu-an-pod-card ' + rk.cls + '">' +
        '<span class="cu-an-pod-rank">' + rk.lbl + "</span>" +
        '<div class="cu-an-pod-name" title="' + esc(it.name) + '">' + esc(it.name) + "</div>" +
        '<div class="cu-an-pod-val">' + fmtInt(it.presence) + " " + unitText + "</div>" +
        '<div class="cu-an-pod-sub">' + fmtInt(it.classes) + " کلاس | حضور " + fmtDec(it.attendance_pct || 0) + "%</div></div>";
    });
    return h + "</div>";
  }

  function buildStackedCompareBars(list, clsName) {
    if (!list || !list.length) return '<div style="font-size:12px;color:#64748b;">داده‌ای در این فیلتر یافت نشد.</div>';
    var top = list.slice(0, 8);
    var vmax = 0;
    top.forEach(function (x) { var t = (x.presence || 0) + (x.absence || 0); if (t > vmax) vmax = t; });
    if (vmax <= 0) vmax = 1;
    var html = '<div class="cu-an-hbars">';
    top.forEach(function (item) {
      var p = item.presence || 0, a = item.absence || 0;
      var pw = Math.max(2, (p / vmax) * 100);
      var aw = (a / vmax) * 100;
      html += "<div>";
      html += '<div class="cu-an-hbar-top"><span class="cu-an-hbar-name" title="' + esc(item.name) + '">' + esc(item.name) + '</span><span class="cu-an-hbar-meta">' + fmtInt(p) + ' <span class="cu-an-hbar-sub">حضور | ' + fmtDec(item.attendance_pct || 0) + "%</span></span></div>";
      html += '<div class="cu-an-hbar-track" title="حضور: ' + fmtInt(p) + ' | غیبت: ' + fmtInt(a) + '"><div class="cu-an-hbar-fill ' + (clsName || "") + '" style="width:' + pw.toFixed(1) + '%"></div><div class="cu-an-hbar-fill is-abs" style="width:' + aw.toFixed(1) + '%"></div></div>';
      html += "</div>";
    });
    return html + "</div>";
  }

  function buildLollipopSvg(teachers) {
    if (!teachers || !teachers.length) return '<div style="font-size:12px;color:#64748b;">داده‌ای موجود نیست.</div>';
    var top = teachers.slice(0, 10);
    var vmax = 0;
    top.forEach(function (t) { if (t.presence > vmax) vmax = t.presence; });
    if (vmax <= 0) vmax = 1;
    var rowH = 30, w = 540, padR = 138, padL = 56, padT = 12;
    var h = padT + top.length * rowH + 10;
    var plotW = w - padR - padL;
    var out = '<svg viewBox="0 0 ' + w + ' ' + h + '" role="img">';
    top.forEach(function (t, i) {
      var cy = padT + i * rowH + rowH / 2;
      var len = Math.max(8, (t.presence / vmax) * plotW);
      var x0 = w - padR;
      var x1 = x0 - len;
      var isExt = String(t.teacher_type || "").indexOf("خارج") !== -1 || String(t.teacher_type || "").indexOf("بیرون") !== -1;
      var col = isExt ? "#b04e2a" : "#0c4a6e";
      out += '<g><title>' + esc(t.name) + " (" + esc(t.teacher_type || "نامشخص") + "): " + fmtInt(t.presence) + " نفرساعت | " + fmtInt(t.classes) + " کلاس</title>";
      out += '<text x="' + (w - 6) + '" y="' + (cy + 4) + '" text-anchor="end" font-size="11" font-weight="700" fill="#18181b">' + esc(String(t.name).slice(0, 22)) + "</text>";
      out += '<line x1="' + x0 + '" y1="' + cy + '" x2="' + x1.toFixed(1) + '" y2="' + cy + '" stroke="' + col + '" stroke-width="3.2" stroke-linecap="round" opacity="0.65"/>';
      out += '<circle cx="' + x1.toFixed(1) + '" cy="' + cy + '" r="6" fill="' + col + '"/>';
      out += '<text x="' + (x1 - 10).toFixed(1) + '" y="' + (cy + 4) + '" text-anchor="end" font-size="10.5" font-weight="900" fill="' + col + '">' + fmtInt(t.presence) + "</text></g>";
    });
    return out + "</svg>";
  }

  function heatColor(val, vmax) {
    if (val === null || val === undefined || isNaN(val)) return { bg: "#f1f5f9", fg: "#94a3b8" };
    var t = vmax > 0 ? Math.max(0, Math.min(1, val / vmax)) : 0;
    if (t >= 0.75) return { bg: "#0c4a6e", fg: "#ffffff" };
    if (t >= 0.5) return { bg: "#2a669e", fg: "#ffffff" };
    if (t >= 0.25) return { bg: "#c4dff1", fg: "#0c4a6e" };
    return { bg: "#f3f8fc", fg: "#334155" };
  }

  function buildEvalMatrixHtml(mat) {
    if (!mat || !mat.rows || !mat.rows.length) return '<div style="font-size:12px;color:#64748b;">ماتریس ارزیابی موجود نیست.</div>';
    var h = '<div class="cu-an-tbl-wrap"><table class="cu-an-hm-tbl"><thead><tr><th class="is-row">روش آموزش</th>';
    mat.levels.forEach(function (lv) { h += "<th>" + esc(lv) + "</th>"; });
    h += "</tr></thead><tbody>";
    mat.rows.forEach(function (r) {
      h += '<tr><th class="is-row">' + esc(r.method) + "</th>";
      r.values.forEach(function (v) {
        var c = heatColor(v, 100);
        h += '<td class="cu-an-hm-cell" style="background:' + c.bg + ";color:" + c.fg + ';">' + (v === null ? "—" : fmtDec(v) + "%") + "</td>";
      });
      h += "</tr>";
    });
    return h + "</tbody></table></div>";
  }

  function buildCalendarStackedSvg(calMonthly) {
    if (!calMonthly || !calMonthly.length) return '<div style="padding:16px;color:#64748b;font-size:12px;">داده ماهانه تقویم موجود نیست.</div>';
    var w = 640, h = 236, padL = 14, padR = 14, padT = 26, padB = 34;
    var plotW = w - padL - padR, plotH = h - padT - padB;
    var vmax = 0;
    calMonthly.forEach(function (m) { if (m.planned > vmax) vmax = m.planned; });
    if (vmax <= 0) vmax = 1;
    var n = calMonthly.length, step = plotW / Math.max(1, n), barW = Math.min(32, step * 0.6);
    var segDefs = [
      { key: "on_time", color: "#0f766e" },
      { key: "shifted", color: "#e08057" },
      { key: "cancelled", color: "#b04e2a" },
      { key: "not_held", color: "#2a669e" },
      { key: "missing", color: "#94a3b8" },
      { key: "not_due", color: "#c4dff1" }
    ];
    var out = '<svg viewBox="0 0 ' + w + ' ' + h + '" role="img">';
    for (var g = 0; g <= 3; g++) {
      var gy = padT + (plotH / 3) * g;
      out += '<line x1="' + padL + '" y1="' + gy + '" x2="' + (w - padR) + '" y2="' + gy + '" stroke="#e4effa" stroke-width="1"/>';
    }
    for (var i = 0; i < n; i++) {
      var it = calMonthly[i], bx = padL + i * step + (step - barW) / 2, curY = padT + plotH;
      var vals = { on_time: it.on_time || 0, shifted: it.shifted || 0, cancelled: it.cancelled || 0, not_held: it.not_held || 0, missing: it.missing || 0, not_due: it.not_due || 0 };
      out += "<g><title>" + esc(it.name || it.label) + " | برنامه: " + fmtInt(it.planned) + " | در زمان: " + fmtInt(vals.on_time) + " | ماه دیگر: " + fmtInt(vals.shifted) + " | لغو: " + fmtInt(vals.cancelled) + " | برگزارنشده: " + fmtInt(vals.not_held) + " | فاقد کد: " + fmtInt(vals.missing) + " | موعدنشده: " + fmtInt(vals.not_due) + "</title>";
      for (var s = 0; s < segDefs.length; s++) {
        var sv = vals[segDefs[s].key];
        if (sv <= 0) continue;
        var sh = (sv / vmax) * plotH;
        curY -= sh;
        out += '<rect x="' + bx.toFixed(1) + '" y="' + curY.toFixed(1) + '" width="' + barW.toFixed(1) + '" height="' + Math.max(1.5, sh).toFixed(1) + '" fill="' + segDefs[s].color + '"/>';
      }
      if (it.pct !== null && it.pct !== undefined && (it.planned - vals.not_due) > 0) {
        out += '<text x="' + (bx + barW / 2).toFixed(1) + '" y="' + (curY - 6).toFixed(1) + '" text-anchor="middle" font-size="9.5" font-weight="800" fill="#0f766e">' + Math.round(it.pct) + "%</text>";
      } else if (it.planned > 0) {
        out += '<text x="' + (bx + barW / 2).toFixed(1) + '" y="' + (curY - 6).toFixed(1) + '" text-anchor="middle" font-size="9.5" font-weight="700" fill="#94a3b8">' + fmtInt(it.planned) + "</text>";
      }
      out += '<text x="' + (bx + barW / 2).toFixed(1) + '" y="' + (h - 11) + '" text-anchor="middle" font-size="10" font-weight="700" fill="#334155">' + esc(String(it.name || it.label || "").slice(0, 5)) + "</text></g>";
    }
    return out + "</svg>";
  }

  function buildCalGroupBars(groups) {
    if (!groups || !groups.length) return '<div style="font-size:12px;color:#64748b;">داده‌ای یافت نشد.</div>';
    var top = groups.slice(0, 9);
    var html = '<div class="cu-an-hbars">';
    top.forEach(function (g) {
      var hasDue = g.due > 0, w = Math.max(3, Math.min(100, hasDue ? g.pct : 0));
      html += '<div><div class="cu-an-hbar-top"><span class="cu-an-hbar-name">' + esc(g.name) + '</span><span class="cu-an-hbar-meta">' + (hasDue ? fmtDec(g.pct) + "%" : "موعد نشده") + ' <span class="cu-an-hbar-sub">(' + fmtInt(g.realized) + " از " + fmtInt(g.due) + ")</span></span></div>";
      html += '<div class="cu-an-hbar-track"><div class="cu-an-hbar-fill is-teal" style="width:' + w.toFixed(1) + '%"></div></div></div>';
    });
    return html + "</div>";
  }

  function buildRing(pct, color, label) {
    var r = 28, c = 2 * Math.PI * r, clamped = Math.max(0, Math.min(100, Number(pct) || 0)), off = c * (1 - clamped / 100);
    return '<div class="cu-an-ring-card"><svg width="72" height="72" viewBox="0 0 72 72" style="margin:0 auto;display:block;">' +
      '<circle cx="36" cy="36" r="' + r + '" fill="none" stroke="#e2edf7" stroke-width="7"/>' +
      '<circle cx="36" cy="36" r="' + r + '" fill="none" stroke="' + color + '" stroke-width="7" stroke-linecap="round" stroke-dasharray="' + c.toFixed(1) + '" stroke-dashoffset="' + off.toFixed(1) + '" transform="rotate(-90 36 36)"/>' +
      '<text x="36" y="40" text-anchor="middle" font-size="13" font-weight="900" fill="#18181b">' + fmtDec(clamped) + "%</text></svg>" +
      '<div class="cu-an-ring-lbl">' + esc(label) + "</div></div>";
  }

  function buildHeroGaugeSvg(pct) {
    var r = 44, c = 2 * Math.PI * r, clamped = Math.max(0, Math.min(100, Number(pct) || 0)), off = c * (1 - clamped / 100);
    return '<svg width="112" height="112" viewBox="0 0 112 112" style="display:block;margin:0 auto;">' +
      '<circle cx="56" cy="56" r="' + r + '" fill="none" stroke="rgba(255,255,255,0.16)" stroke-width="9"/>' +
      '<circle cx="56" cy="56" r="' + r + '" fill="none" stroke="#2dd4bf" stroke-width="9" stroke-linecap="round" stroke-dasharray="' + c.toFixed(1) + '" stroke-dashoffset="' + off.toFixed(1) + '" transform="rotate(-90 56 56)"/>' +
      '<text x="56" y="54" text-anchor="middle" font-size="20" font-weight="900" fill="#ffffff">' + fmtDec(clamped) + "%</text>" +
      '<text x="56" y="72" text-anchor="middle" font-size="10" font-weight="700" fill="#99f6e4">تحقق سررسید</text></svg>';
  }

  function buildCalRingCardHtml(title, subtitle, pct, detail, color, badge, badgeBg, badgeFg) {
    var r = 36, circ = 2 * Math.PI * r;
    var hasPct = pct !== null && pct !== undefined && !isNaN(pct);
    var clamped = hasPct ? Math.max(0, Math.min(100, Number(pct))) : 0;
    var off = circ * (1 - clamped / 100);
    var badgeHtml = badge ? '<div class="cu-an-cal-ring-badge" style="background:' + badgeBg + ";color:" + badgeFg + ';">' + esc(badge) + "</div>" : "";
    return '<div class="cu-an-cal-ring-card">' +
      '<div class="cu-an-cal-ring-wrap"><svg viewBox="0 0 90 90">' +
      '<circle cx="45" cy="45" r="' + r + '" fill="none" stroke="#e2eff8" stroke-width="8"/>' +
      '<circle cx="45" cy="45" r="' + r + '" fill="none" stroke="' + color + '" stroke-width="8" stroke-linecap="round" stroke-dasharray="' + circ.toFixed(2) + '" stroke-dashoffset="' + off.toFixed(2) + '"/>' +
      '</svg><div class="cu-an-cal-ring-center" style="color:' + color + ';">' + (hasPct ? fmtDec(clamped) + "%" : "—") + "</div></div>" +
      '<div class="cu-an-cal-ring-meta">' +
      '<div class="cu-an-cal-ring-title">' + esc(title) + "</div>" +
      '<div class="cu-an-cal-ring-sub">' + esc(subtitle) + "</div>" +
      '<div class="cu-an-cal-ring-detail">' + esc(detail) + "</div>" +
      badgeHtml + "</div></div>";
  }

  function buildSemesterMixSvg(byMonth, accentColor) {
    if (!byMonth || !byMonth.length) return '<div style="font-size:12px;color:#64748b;padding:18px;text-align:center;">کلاسی ثبت نشده است.</div>';
    var w = 480, h = 165, padL = 12, padR = 12, padT = 18, padB = 28;
    var plotW = w - padL - padR, plotH = h - padT - padB;
    var vmax = 0;
    byMonth.forEach(function (m) { var t = (m.cal_created || 0) + (m.adhoc || 0); if (t > vmax) vmax = t; });
    if (vmax <= 0) vmax = 1;
    var n = byMonth.length, step = plotW / Math.max(1, n), barW = Math.min(34, step * 0.56);
    var out = '<svg viewBox="0 0 ' + w + ' ' + h + '" role="img">';
    for (var g = 0; g <= 2; g++) {
      var gy = padT + (plotH / 2) * g;
      out += '<line x1="' + padL + '" y1="' + gy + '" x2="' + (w - padR) + '" y2="' + gy + '" stroke="#e4effa" stroke-width="1"/>';
    }
    byMonth.forEach(function (m, i) {
      var bx = padL + i * step + (step - barW) / 2;
      var calV = m.cal_created || 0, adV = m.adhoc || 0;
      var hCal = (calV / vmax) * plotH, hAd = (adV / vmax) * plotH;
      var yCal = padT + plotH - hCal, yAd = yCal - hAd;
      out += "<g><title>" + esc(m.name) + " | تقویمی: " + fmtInt(calV) + " | موردی: " + fmtInt(adV) + "</title>";
      if (calV > 0) out += '<rect x="' + bx.toFixed(1) + '" y="' + yCal.toFixed(1) + '" width="' + barW.toFixed(1) + '" height="' + Math.max(1.5, hCal).toFixed(1) + '" fill="' + accentColor + '" rx="3"/>';
      if (adV > 0) out += '<rect x="' + bx.toFixed(1) + '" y="' + yAd.toFixed(1) + '" width="' + barW.toFixed(1) + '" height="' + Math.max(1.5, hAd).toFixed(1) + '" fill="#c4dff1" rx="3"/>';
      out += '<text x="' + (bx + barW / 2).toFixed(1) + '" y="' + (h - 9) + '" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">' + esc(String(m.name || "").slice(0, 6)) + "</text></g>";
    });
    return out + "</svg>";
  }

  function buildCalendarSectionHtml(b) {
    if (role === "external") {
      var dc = b.deputy_calendar;
      if (!dc) return "";
      return '<div class="cu-an-card is-cal-feature">' +
        '<div class="cu-an-card-head"><div><h3 class="cu-an-card-title">سهم این معاونت در برنامه‌های تقویم رسمی آموزش ' + dc.year + '</h3><p class="cu-an-card-desc">تفکیک کلاس‌های کارکنان این معاونت بین تقویم مصوب سایت و دوره‌های تقاضامحور تا ' + esc(dc.cutoff_label) + '</p></div><span class="cu-an-pill-mini">سهم تقویمی: ' + fmtDec(dc.calendar_share_pct) + "% کلاس‌ها</span></div>" +
        '<div class="cu-an-depcal-grid">' +
        '<div class="cu-an-depcal-box is-hi"><div style="font-size:11.5px;font-weight:800;color:#0f766e;">منطبق با تقویم رسمی ' + dc.year + '</div><div style="font-size:21px;font-weight:900;margin-top:5px;">' + fmtInt(dc.in_calendar.classes) + ' کلاس</div><div style="font-size:11px;color:#334155;margin-top:3px;">' + fmtInt(dc.in_calendar.presence) + " نفرساعت حضور</div></div>" +
        '<div class="cu-an-depcal-box"><div style="font-size:11.5px;font-weight:800;color:#334155;">تقویم نیم‌سال اول</div><div style="font-size:20px;font-weight:900;margin-top:5px;">' + fmtInt(dc.sem1.classes) + ' کلاس</div><div style="font-size:11px;color:#64748b;margin-top:3px;">' + fmtInt(dc.sem1.presence) + " نفرساعت حضور</div></div>" +
        '<div class="cu-an-depcal-box"><div style="font-size:11.5px;font-weight:800;color:#334155;">تقویم نیم‌سال دوم (تا ' + esc(dc.cutoff_label) + ')</div><div style="font-size:20px;font-weight:900;margin-top:5px;">' + fmtInt(dc.sem2.classes) + ' کلاس</div><div style="font-size:11px;color:#64748b;margin-top:3px;">' + fmtInt(dc.sem2.presence) + " نفرساعت حضور</div></div>" +
        '<div class="cu-an-depcal-box"><div style="font-size:11.5px;font-weight:800;color:#923d22;">تقاضامحور / خارج از تقویم</div><div style="font-size:20px;font-weight:900;margin-top:5px;">' + fmtInt(dc.outside_calendar.classes) + ' کلاس</div><div style="font-size:11px;color:#64748b;margin-top:3px;">' + fmtInt(dc.outside_calendar.presence) + " نفرساعت حضور</div></div>" +
        "</div></div>";
    }

    var cal = b.calendar;
    var cv = getActiveCalendarView(b);
    if (!cal || !cv) return "";
    var activeScopes = cv.scopes;
    var sa = cv.semester_analysis || {};
    var yr = cal.year;

    // ۱) کارت‌های حلقه‌ای تشخیص خودکار کلاس‌های تقویمی نیمسال اول و دوم (calendar_view.py)
    var overviewHtml = "";
    if (sa.sem1 || sa.sem2) {
      overviewHtml += '<div class="cu-an-cal-ring-row">';
      if (sa.sem1) {
        var o1 = sa.sem1;
        overviewHtml += buildCalRingCardHtml(
          "نیمسال اول " + yr + " (فروردین تا شهریور)",
          "ایجاد قبل از " + yr + "/01/01 · شروع در " + yr + "/01/01 تا " + yr + "/06/31",
          o1.cal_share_pct,
          fmtInt(o1.cal_created) + " کلاس تقویمی از " + fmtInt(o1.total) + " کلاس نیمسال اول",
          "#b04e2a",
          fmtInt(o1.cal_held) + " برگزارشده · " + fmtInt(o1.cal_running) + " در حال اجرا · " + fmtInt(o1.cal_cancelled) + " لغو",
          "#fdf6f2", "#923d22"
        );
      }
      if (sa.sem2) {
        var o2 = sa.sem2;
        overviewHtml += buildCalRingCardHtml(
          "نیمسال دوم " + yr + " (مهر تا اسفند)",
          "ایجاد قبل از " + yr + "/07/01 · شروع در " + yr + "/07/01 تا " + yr + "/12/30",
          o2.cal_share_pct,
          fmtInt(o2.cal_created) + " کلاس تقویمی از " + fmtInt(o2.total) + " کلاس نیمسال دوم",
          "#2a669e",
          fmtInt(o2.cal_held) + " برگزارشده · " + fmtInt(o2.cal_running) + " در حال اجرا · " + fmtInt(o2.cal_cancelled) + " لغو",
          "#e2eff8", "#0c4a6e"
        );
      }
      overviewHtml += "</div>";
      overviewHtml += '<div class="cu-an-cal-mix-row">';
      if (sa.sem1) {
        overviewHtml += '<div class="cu-an-cal-subbox"><h4>ترکیب ماهانه نیمسال اول ' + yr + '</h4>' +
          '<div class="cu-an-legend"><span class="cu-an-leg-item"><span class="cu-an-leg-dot" style="background:#b04e2a"></span>تقویمی (ایجاد قبل از نیمسال)</span><span class="cu-an-leg-item"><span class="cu-an-leg-dot" style="background:#c4dff1"></span>موردی (ایجاد حین نیمسال)</span></div>' +
          '<div class="cu-an-svg-box">' + buildSemesterMixSvg(sa.sem1.by_month, "#b04e2a") + "</div></div>";
      }
      if (sa.sem2) {
        overviewHtml += '<div class="cu-an-cal-subbox"><h4>ترکیب ماهانه نیمسال دوم ' + yr + '</h4>' +
          '<div class="cu-an-legend"><span class="cu-an-leg-item"><span class="cu-an-leg-dot" style="background:#2a669e"></span>تقویمی (ایجاد قبل از نیمسال)</span><span class="cu-an-leg-item"><span class="cu-an-leg-dot" style="background:#c4dff1"></span>موردی (ایجاد حین نیمسال)</span></div>' +
          '<div class="cu-an-svg-box">' + buildSemesterMixSvg(sa.sem2.by_month, "#2a669e") + "</div></div>";
      }
      overviewHtml += "</div>";
    }

    // ۲) مقایسه تطابق فایل‌های تقویم نیمسال اول و دوم (compare_semester)
    var cmpCardsHtml = "";
    if (activeScopes.sem1 || activeScopes.sem2) {
      cmpCardsHtml = '<div class="cu-an-cal-ring-row">';
      [
        { key: "sem1", title: "تطابق تقویم نیمسال اول " + yr, rng: yr + "/01/01 تا " + yr + "/06/31", col: "#b04e2a", bg: "#fdf6f2" },
        { key: "sem2", title: "تطابق تقویم نیمسال دوم " + yr, rng: yr + "/07/01 تا " + yr + "/12/30", col: "#2a669e", bg: "#e2eff8" }
      ].forEach(function (cfg) {
        var scC = activeScopes[cfg.key];
        if (!scC) return;
        var kc = scC.kpis;
        var mp = kc.has_created ? kc.cal_strict_pct : kc.pct;
        var det = kc.has_created
          ? fmtInt(kc.cal_strict_realized) + " از " + fmtInt(kc.cal_strict_due) + " برنامهٔ سررسیدشده از " + fmtInt(kc.planned) + " ردیف تقویم (تا " + (scC.cutoff || cal.cutoff) + ")"
          : fmtInt(kc.realized) + " از " + fmtInt(kc.due) + " برنامهٔ سررسیدشده از " + fmtInt(kc.planned) + " ردیف تقویم";
        var bdg = kc.has_created
          ? "تحقق کل با موردی: " + fmtDec(kc.pct) + "% · خارج از تقویم: " + fmtInt(kc.out_classes)
          : "خارج از تقویم: " + fmtInt(kc.out_classes) + " کلاس (" + fmtDec(kc.pct_out_classes) + "%)";
        cmpCardsHtml += buildCalRingCardHtml(cfg.title, cfg.rng, mp, det, cfg.col, bdg, cfg.bg, cfg.col);
      });
      cmpCardsHtml += "</div>";
    }

    var scopesMap = {};
    Object.keys(activeScopes).forEach(function (k) { scopesMap[k] = activeScopes[k]; });
    if (state.customCalScope) scopesMap.custom = state.customCalScope;
    var curKey = scopesMap[state.calScope] ? state.calScope : (activeScopes.sem1 ? "sem1" : (cal.default_scope || "all"));
    var sc = scopesMap[curKey];
    if (!sc) return "";
    var kp = sc.kpis, unheldTot = (kp.not_held || 0) + (kp.missing || 0);
    var cancPct = kp.planned > 0 ? (kp.cancelled / kp.planned) * 100 : 0;

    var segHtml = '<div class="cu-an-seg">';
    if (scopesMap.sem1) segHtml += '<button type="button" class="cu-an-seg-btn' + (curKey === "sem1" ? " is-on" : "") + '" data-cal-scope="sem1">نیمسال اول (' + fmtInt(scopesMap.sem1.kpis.planned) + ")</button>";
    if (scopesMap.sem2) segHtml += '<button type="button" class="cu-an-seg-btn' + (curKey === "sem2" ? " is-on" : "") + '" data-cal-scope="sem2">نیمسال دوم (' + fmtInt(scopesMap.sem2.kpis.planned) + ")</button>";
    if (scopesMap.all) segHtml += '<button type="button" class="cu-an-seg-btn' + (curKey === "all" ? " is-on" : "") + '" data-cal-scope="all">کل سال ' + cal.year + " (" + fmtInt(scopesMap.all.kpis.planned) + ")</button>";
    if (scopesMap.custom) segHtml += '<button type="button" class="cu-an-seg-btn' + (curKey === "custom" ? " is-on" : "") + '" data-cal-scope="custom">' + esc(scopesMap.custom.label) + "</button>";
    segHtml += "</div>";
    var fileLinkHtml = sc.file_url ? '<a class="cu-an-pill-link" href="' + esc(sc.file_url) + '" target="_blank" rel="noopener">دریافت اکسل این تقویم</a>' : "";

    var kpi5Html = kp.has_created
      ? '<div class="cu-an-cal-kpi5">' +
        '<div class="cu-an-cal-oc is-accent"><div class="cu-an-cal-oc-top"><span>تطابق با کلاس‌های تقویمی</span></div><div class="cu-an-cal-oc-val">' + fmtDec(kp.cal_strict_pct) + '%</div><div class="cu-an-cal-oc-sub">' + fmtInt(kp.cal_strict_realized) + " از " + fmtInt(kp.cal_strict_due) + " سررسیدشده</div></div>" +
        '<div class="cu-an-cal-oc"><div class="cu-an-cal-oc-top"><span>تحقق کل در نیمسال</span><span class="cu-an-leg-dot" style="background:#0f766e"></span></div><div class="cu-an-cal-oc-val" style="color:#0f766e;">' + fmtDec(kp.pct) + '%</div><div class="cu-an-cal-oc-sub">' + fmtInt(kp.realized) + " از " + fmtInt(kp.due) + " (با موردی)</div></div>" +
        '<div class="cu-an-cal-oc"><div class="cu-an-cal-oc-top"><span>پوشش تقویمی‌های فایل</span><span class="cu-an-leg-dot" style="background:#2a669e"></span></div><div class="cu-an-cal-oc-val" style="color:#0c4a6e;">' + fmtDec(kp.cal_file_coverage_pct) + '%</div><div class="cu-an-cal-oc-sub">' + fmtInt(kp.cal_matched_total) + " از " + fmtInt(kp.sem_cal_classes) + " کلاس</div></div>" +
        '<div class="cu-an-cal-oc"><div class="cu-an-cal-oc-top"><span>لغوشده</span><span class="cu-an-leg-dot" style="background:#b04e2a"></span></div><div class="cu-an-cal-oc-val" style="color:#b04e2a;">' + fmtInt(kp.cancelled) + '</div><div class="cu-an-cal-oc-sub">' + fmtDec(cancPct) + "% از برنامه‌ها</div></div>" +
        '<div class="cu-an-cal-oc"><div class="cu-an-cal-oc-top"><span>خارج از تقویم</span><span class="cu-an-leg-dot" style="background:#e08057"></span></div><div class="cu-an-cal-oc-val" style="color:#923d22;">' + fmtInt(kp.out_classes) + '</div><div class="cu-an-cal-oc-sub">' + fmtDec(kp.pct_out_classes) + "% از " + fmtInt(kp.scope_classes) + " اجراشده</div></div>" +
        "</div>"
      : '<div class="cu-an-cal-kpi5">' +
        '<div class="cu-an-cal-oc is-accent"><div class="cu-an-cal-oc-top"><span>درصد تطابق با تقویم</span></div><div class="cu-an-cal-oc-val">' + fmtDec(kp.pct) + '%</div><div class="cu-an-cal-oc-sub">' + fmtInt(kp.realized) + " از " + fmtInt(kp.due) + " سررسیدشده</div></div>" +
        '<div class="cu-an-cal-oc"><div class="cu-an-cal-oc-top"><span>دارای فراگیر</span><span class="cu-an-leg-dot" style="background:#0f766e"></span></div><div class="cu-an-cal-oc-val" style="color:#0f766e;">' + fmtInt(kp.with_learner) + '</div><div class="cu-an-cal-oc-sub">' + fmtDec(kp.pct_learner) + "% از برنامه‌ها</div></div>" +
        '<div class="cu-an-cal-oc"><div class="cu-an-cal-oc-top"><span>لغوشده</span><span class="cu-an-leg-dot" style="background:#b04e2a"></span></div><div class="cu-an-cal-oc-val" style="color:#b04e2a;">' + fmtInt(kp.cancelled) + '</div><div class="cu-an-cal-oc-sub">' + fmtDec(cancPct) + "% از برنامه‌ها</div></div>" +
        '<div class="cu-an-cal-oc"><div class="cu-an-cal-oc-top"><span>برگزارنشده / فاقد کد</span><span class="cu-an-leg-dot" style="background:#2a669e"></span></div><div class="cu-an-cal-oc-val" style="color:#0c4a6e;">' + fmtInt(unheldTot) + '</div><div class="cu-an-cal-oc-sub">' + fmtInt(kp.not_held) + " + " + fmtInt(kp.missing) + "</div></div>" +
        '<div class="cu-an-cal-oc"><div class="cu-an-cal-oc-top"><span>خارج از تقویم</span><span class="cu-an-leg-dot" style="background:#e08057"></span></div><div class="cu-an-cal-oc-val" style="color:#923d22;">' + fmtInt(kp.out_classes) + '</div><div class="cu-an-cal-oc-sub">' + fmtDec(kp.pct_out_classes) + "% از اجراشده</div></div>" +
        "</div>";

    var outDefs = [
      { lbl: "برگزارشده در زمان تقویم", val: kp.on_time || 0, col: "#0f766e" },
      { lbl: "برگزارشده در ماه دیگر", val: kp.shifted || 0, col: "#e08057" },
      { lbl: "لغوشده", val: kp.cancelled || 0, col: "#b04e2a" },
      { lbl: "در فایل اصلی هست، برگزار نشده", val: kp.not_held || 0, col: "#2a669e" },
      { lbl: "کد در فایل اصلی نیست", val: kp.missing || 0, col: "#94a3b8" },
      { lbl: "هنوز موعد نشده", val: kp.not_due || 0, col: "#c4dff1" }
    ];
    var outRows = "";
    outDefs.forEach(function (od) {
      var p = kp.planned > 0 ? (od.val / kp.planned) * 100 : 0;
      outRows += '<tr><td><span class="cu-an-leg-item"><span class="cu-an-leg-dot" style="background:' + od.col + '"></span>' + esc(od.lbl) + "</span></td><td><b>" + fmtInt(od.val) + "</b></td><td>" + fmtDec(p) + "%</td></tr>";
    });

    var sampleRows = "";
    (sc.unrealized_sample || []).forEach(function (u, idx) {
      var isCanc = u.outcome.indexOf("لغو") !== -1;
      sampleRows += "<tr><td>" + (idx + 1) + '</td><td style="direction:ltr;text-align:right;font-weight:800;">' + esc(u.code) + "</td><td><b>" + esc(u.title) + '</b></td><td><span class="cu-an-tag">' + esc(u.group) + "</span></td><td>" + esc(u.date || u.month) + '</td><td><span class="cu-an-tag ' + (isCanc ? "is-red" : "is-amber") + '">' + esc(u.outcome) + "</span></td></tr>";
    });
    var detailsHtml = sampleRows ? '<details class="cu-an-cal-details"><summary>فهرست نمونه برنامه‌های سررسیدشده محقق‌نشده (' + fmtInt((sc.unrealized_sample || []).length) + " از " + fmtInt((kp.cancelled || 0) + unheldTot) + ' برنامه غیرمحقق)</summary><div class="cu-an-tbl-wrap" style="margin-top:10px;"><table class="cu-an-tbl"><thead><tr><th>#</th><th>کد کلاس تقویم</th><th>عنوان دوره</th><th>گروه</th><th>زمان برنامه</th><th>وضعیت در آمار</th></tr></thead><tbody>' + sampleRows + "</tbody></table></div></details>" : "";

    var calNoteHtml = (b.meta && b.meta.creator_scope === "other")
      ? '<div class="cu-an-cal-note">توجه: فایل‌های تقویم رسمی مربوط به حوزه سرچشمه هستند؛ در نمای دیگر حوزه‌ها صرفاً تطابق کدهای این حوزه با آن تقویم نمایش داده می‌شود.</div>'
      : "";

    return '<div class="cu-an-card is-cal-feature">' +
      '<div class="cu-an-card-head"><div><h3 class="cu-an-card-title">تقویم آموزشی نیمسال اول و دوم ' + yr + '</h3><p class="cu-an-card-desc">تشخیص خودکار کلاس‌های تقویمی (ایجادشده قبل از شروع هر نیمسال) و تطابق با فایل تقویم نیمسال اول و دوم | آخرین تاریخ داده: ' + esc(cal.cutoff) + " (" + esc(cal.cutoff_label) + ')</p></div><span class="cu-an-pill-mini">' + esc(cv.audLabel) + "</span></div>" +
      calNoteHtml +
      overviewHtml +
      cmpCardsHtml +
      '<div class="cu-an-card-head" style="margin-top:8px;"><div><h4 style="margin:0;font-size:13.5px;font-weight:900;color:#0f172a;">جزئیات تطابق ' + esc(sc.label) + '</h4></div>' +
      '<div style="display:flex;flex-wrap:wrap;align-items:center;gap:8px;">' + fileLinkHtml + segHtml + "</div></div>" +
      kpi5Html +
      '<div class="cu-an-cal-body">' +
      '<div class="cu-an-cal-subbox"><h4>روند ماهانهٔ تطابق و توزیع وضعیت</h4>' +
      '<div class="cu-an-legend"><span class="cu-an-leg-item"><span class="cu-an-leg-dot" style="background:#0f766e"></span>در زمان</span><span class="cu-an-leg-item"><span class="cu-an-leg-dot" style="background:#e08057"></span>ماه دیگر</span><span class="cu-an-leg-item"><span class="cu-an-leg-dot" style="background:#b04e2a"></span>لغو</span><span class="cu-an-leg-item"><span class="cu-an-leg-dot" style="background:#2a669e"></span>برگزارنشده</span><span class="cu-an-leg-item"><span class="cu-an-leg-dot" style="background:#94a3b8"></span>فاقد کد</span><span class="cu-an-leg-item"><span class="cu-an-leg-dot" style="background:#c4dff1"></span>موعدنشده</span></div>' +
      '<div class="cu-an-svg-box">' + buildCalendarStackedSvg(sc.monthly) + "</div></div>" +
      '<div class="cu-an-cal-subbox"><h4>خلاصه نتیجه برنامه‌های تقویم</h4><div class="cu-an-tbl-wrap"><table class="cu-an-tbl"><thead><tr><th>نتیجه</th><th>تعداد</th><th>درصد</th></tr></thead><tbody>' + outRows + '</tbody></table></div><h4 style="margin-top:14px;">درصد تحقق به تفکیک گروه</h4>' + buildCalGroupBars(sc.by_group) + "</div></div>" +
      detailsHtml + "</div>";
  }

  /* --- Dependency-free browser .xlsx parser for Admin live calendar check --- */
  function toAsciiDigits(str) {
    var s = String(str || ""), out = "";
    for (var i = 0; i < s.length; i++) {
      var code = s.charCodeAt(i);
      if (code >= 1776 && code <= 1785) out += String(code - 1776);
      else if (code >= 1632 && code <= 1641) out += String(code - 1632);
      else out += s.charAt(i);
    }
    return out;
  }

  function gregToJalali(gy, gm, gd) {
    var g_d_m = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334];
    var gy2 = (gm > 2) ? (gy + 1) : gy;
    var days = 355666 + (365 * gy) + Math.floor((gy2 + 3) / 4) - Math.floor((gy2 + 99) / 100) + Math.floor((gy2 + 399) / 400) + gd + g_d_m[gm - 1];
    var jy = -1595 + (33 * Math.floor(days / 12053)); days %= 12053;
    jy += 4 * Math.floor(days / 1461); days %= 1461;
    if (days > 365) { jy += Math.floor((days - 1) / 365); days = (days - 1) % 365; }
    var jm = (days < 186) ? 1 + Math.floor(days / 31) : 7 + Math.floor((days - 186) / 30);
    var jd = 1 + ((days < 186) ? (days % 31) : ((days - 186) % 30));
    return jy + "/" + (jm < 10 ? "0" + jm : jm) + "/" + (jd < 10 ? "0" + jd : jd);
  }

  function parseCalDateStr(rawVal, defaultYear) {
    var s = toAsciiDigits(rawVal).trim();
    if (!s) return "";
    var m = s.match(/^(\d{4})[\/\-\.](\d{1,2})[\/\-\.](\d{1,2})/);
    if (m) {
      var y = parseInt(m[1], 10), mo = parseInt(m[2], 10), d = parseInt(m[3], 10);
      if (y > 1700) return gregToJalali(y, mo, d);
      return y + "/" + (mo < 10 ? "0" + mo : mo) + "/" + (d < 10 ? "0" + d : d);
    }
    if (/^\d{5}(\.\d+)?$/.test(s)) {
      var serial = Math.floor(parseFloat(s));
      if (serial > 35000 && serial < 65000) {
        var utc = new Date((serial - 25569) * 86400 * 1000);
        return gregToJalali(utc.getUTCFullYear(), utc.getUTCMonth() + 1, utc.getUTCDate());
      }
    }
    for (var mi = 0; mi < 12; mi++) {
      if (s.indexOf(MONTH_NAMES[mi]) !== -1) return defaultYear + "/" + ((mi + 1) < 10 ? "0" + (mi + 1) : (mi + 1)) + "/15";
    }
    return "";
  }

  function inflateRawBytes(compBytes, method) {
    if (method === 0) return Promise.resolve(compBytes);
    if (typeof DecompressionStream === "undefined") return Promise.reject(new Error("مرورگر از DecompressionStream پشتیبانی نمی‌کند."));
    var ds = new DecompressionStream("deflate-raw");
    var writer = ds.writable.getWriter();
    writer.write(compBytes); writer.close();
    return new Response(ds.readable).arrayBuffer().then(function (ab) { return new Uint8Array(ab); });
  }

  function parseXlsxRows(arrayBuffer) {
    var bytes = new Uint8Array(arrayBuffer), dv = new DataView(arrayBuffer), entries = {}, pos = 0;
    while (pos + 30 < bytes.length) {
      if (dv.getUint32(pos, true) !== 0x04034b50) { pos++; continue; }
      var method = dv.getUint16(pos + 8, true), compSize = dv.getUint32(pos + 18, true);
      var nameLen = dv.getUint16(pos + 26, true), extraLen = dv.getUint16(pos + 28, true);
      var name = new TextDecoder("utf-8").decode(bytes.subarray(pos + 30, pos + 30 + nameLen));
      var dataStart = pos + 30 + nameLen + extraLen;
      entries[name] = { method: method, data: bytes.subarray(dataStart, dataStart + compSize) };
      pos = dataStart + compSize;
    }
    var sheetKey = null, bestLen = -1;
    Object.keys(entries).forEach(function (k) {
      if (k.indexOf("xl/worksheets/sheet") === 0 && k.slice(-4) === ".xml" && entries[k].data.length > bestLen) { bestLen = entries[k].data.length; sheetKey = k; }
    });
    if (!sheetKey) return Promise.reject(new Error("شیت اکسل یافت نشد."));
    var ssProm = entries["xl/sharedStrings.xml"] ? inflateRawBytes(entries["xl/sharedStrings.xml"].data, entries["xl/sharedStrings.xml"].method) : Promise.resolve(null);
    return Promise.all([ssProm, inflateRawBytes(entries[sheetKey].data, entries[sheetKey].method)]).then(function (arr) {
      var dec = new TextDecoder("utf-8"), parser = new DOMParser(), shared = [];
      if (arr[0]) {
        var sis = parser.parseFromString(dec.decode(arr[0]), "application/xml").getElementsByTagName("si");
        for (var i = 0; i < sis.length; i++) shared.push(sis[i].textContent || "");
      }
      var rowEls = parser.parseFromString(dec.decode(arr[1]), "application/xml").getElementsByTagName("row"), rows = [];
      for (var r = 0; r < rowEls.length; r++) {
        var cEls = rowEls[r].getElementsByTagName("c"), rowObj = [];
        for (var c = 0; c < cEls.length; c++) {
          var cel = cEls[c], colLetters = (cel.getAttribute("r") || "").replace(/\d+/g, ""), colIdx = 0;
          for (var li = 0; li < colLetters.length; li++) colIdx = colIdx * 26 + (colLetters.charCodeAt(li) - 64);
          colIdx = Math.max(0, colIdx - 1);
          var t = cel.getAttribute("t") || "", vEl = cel.getElementsByTagName("v")[0], isEl = cel.getElementsByTagName("is")[0], val = "";
          if (t === "s" && vEl) val = shared[parseInt(vEl.textContent || "0", 10)] || "";
          else if (t === "inlineStr" && isEl) val = isEl.textContent || "";
          else if (vEl) val = vEl.textContent || "";
          rowObj[colIdx] = String(val).trim();
        }
        rows.push(rowObj);
      }
      return rows;
    });
  }

  function matchRowsAgainstBundle(rows, label, calObj) {
    var headerIdx = -1, codeCol = -1, nameCol = -1, dateCol = -1;
    for (var i = 0; i < Math.min(15, rows.length); i++) {
      var r = rows[i] || [];
      for (var c = 0; c < r.length; c++) { var cell = String(r[c] || ""); if (cell.indexOf("کد کلاس") !== -1 || cell.indexOf("کد دوره") !== -1) { headerIdx = i; codeCol = c; } }
      if (headerIdx !== -1) {
        for (var c2 = 0; c2 < r.length; c2++) {
          var s2 = String(r[c2] || "");
          if (nameCol === -1 && (s2.indexOf("نام دوره") !== -1 || s2.indexOf("عنوان") !== -1)) nameCol = c2;
          if (dateCol === -1 && s2.indexOf("تاریخ") !== -1 && s2.indexOf("پایان") === -1) dateCol = c2;
        }
        break;
      }
    }
    if (headerIdx === -1 || codeCol === -1) throw new Error("ستون کد کلاس در فایل اکسل تقویم پیدا نشد.");
    var idxMap = calObj.class_index || {}, cutoff = calObj.cutoff || (calObj.year + "/12/29"), cutM = cutoff.slice(0, 7);
    var seen = {}, counts = { on_time: 0, shifted: 0, cancelled: 0, not_held: 0, missing: 0, not_due: 0 }, withLrn = 0, byMonth = {}, byGroup = {}, unreal = [], matchedCodes = {};
    for (var ri = headerIdx + 1; ri < rows.length; ri++) {
      var row = rows[ri] || [], rawCode = toAsciiDigits(row[codeCol] || "").toUpperCase().trim();
      if (!rawCode || !/[A-Z0-9]/.test(rawCode) || seen[rawCode]) continue;
      seen[rawCode] = true;
      var title = nameCol !== -1 ? String(row[nameCol] || "").trim() : rawCode;
      var dStr = dateCol !== -1 ? parseCalDateStr(row[dateCol] || "", calObj.year) : "", mKey = dStr ? dStr.slice(0, 7) : "";
      var grp = GROUP_MAP_PREFIX[rawCode.split("-")[0].slice(0, 2)] || "سایر";
      var mInfo = idxMap[rawCode], due = dStr ? (dStr <= cutoff) : (mKey ? (mKey <= cutM) : true), outKey = "missing", outFa = "کد در فایل اصلی نیست";
      if (mInfo) {
        matchedCodes[rawCode] = true; if (mInfo[2] > 0) withLrn++;
        if (mInfo[0] === 1) { if (mKey && mInfo[1] && mKey !== mInfo[1]) { outKey = "shifted"; outFa = "برگزارشده در ماه دیگر"; } else { outKey = "on_time"; outFa = "برگزارشده در زمان تقویم"; } }
        else if (mInfo[0] === 3) { outKey = "cancelled"; outFa = "لغوشده"; }
        else if (!due) { outKey = "not_due"; outFa = "هنوز موعد نشده"; }
        else { outKey = "not_held"; outFa = "در فایل اصلی هست، برگزار نشده"; }
      } else if (!due) { outKey = "not_due"; outFa = "هنوز موعد نشده"; }
      counts[outKey]++;
      var mkUse = mKey || (calObj.year + "/00");
      if (!byMonth[mkUse]) byMonth[mkUse] = { mk: mkUse, month: parseInt(mkUse.slice(5, 7), 10) || 0, planned: 0, on_time: 0, shifted: 0, cancelled: 0, not_held: 0, missing: 0, not_due: 0, out_classes: 0 };
      byMonth[mkUse].planned++; byMonth[mkUse][outKey]++;
      if (!byGroup[grp]) byGroup[grp] = { name: grp, planned: 0, due: 0, realized: 0, on_time: 0, shifted: 0, cancelled: 0, unheld: 0, not_due: 0 };
      byGroup[grp].planned++; if (outKey === "not_due") byGroup[grp].not_due++; else byGroup[grp].due++;
      if (outKey === "on_time" || outKey === "shifted") byGroup[grp].realized++;
      if (outKey === "cancelled") byGroup[grp].cancelled++; if (outKey === "not_held" || outKey === "missing") byGroup[grp].unheld++;
      if ((outKey === "cancelled" || outKey === "not_held" || outKey === "missing") && unreal.length < 30) unreal.push({ code: rawCode, title: title, group: grp, month: mkUse, date: dStr, outcome: outFa });
    }
    var mKeys = Object.keys(byMonth).sort(), loM = mKeys.length ? mKeys[0] : "", hiM = mKeys.length ? mKeys[mKeys.length - 1] : "", scopeCls = 0, outCls = 0;
    Object.keys(idxMap).forEach(function (ck) { var inf = idxMap[ck]; if (inf[0] === 1 && (!loM || (inf[1] >= loM && inf[1] <= hiM))) { scopeCls++; if (!matchedCodes[ck]) outCls++; } });
    var monthlyArr = mKeys.map(function (k) { var mo = byMonth[k]; mo.name = (mo.month >= 1 && mo.month <= 12) ? MONTH_NAMES[mo.month - 1] : "نامشخص"; mo.label = mo.name; var dN = mo.planned - mo.not_due; mo.pct = dN > 0 ? Math.round(((mo.on_time + mo.shifted) / dN) * 1000) / 10 : null; return mo; });
    var groupArr = Object.keys(byGroup).map(function (gk) { var g = byGroup[gk]; g.pct = g.due > 0 ? Math.round((g.realized / g.due) * 1000) / 10 : 0; return g; }).sort(function (a, b2) { return b2.planned - a.planned; });
    var plannedTot = counts.on_time + counts.shifted + counts.cancelled + counts.not_held + counts.missing + counts.not_due, dueTot = plannedTot - counts.not_due, realTot = counts.on_time + counts.shifted;
    return {
      label: label, file_url: "", level: "کد کلاس",
      kpis: { planned: plannedTot, due: dueTot, realized: realTot, pct: dueTot > 0 ? Math.round((realTot / dueTot) * 1000) / 10 : 0, on_time: counts.on_time, shifted: counts.shifted, cancelled: counts.cancelled, not_held: counts.not_held, missing: counts.missing, not_due: counts.not_due, with_learner: withLrn, pct_learner: plannedTot > 0 ? Math.round((withLrn / plannedTot) * 1000) / 10 : 0, scope_classes: scopeCls, out_classes: outCls, pct_out_classes: scopeCls > 0 ? Math.round((outCls / scopeCls) * 1000) / 10 : 0 },
      monthly: monthlyArr, by_group: groupArr, unrealized_sample: unreal
    };
  }

  function exportCsv(b, view) {
    var lines = ["\uFEFFبخش,عنوان,نفرساعت حضور,کلاس,درصد حضور"];
    view.groups.forEach(function (g) { lines.push(DQ + "گروه آموزشی" + DQ + "," + DQ + g.name.split(DQ).join(SQ) + DQ + "," + g.presence + "," + g.classes + "," + (g.attendance_pct || 0)); });
    view.orgs.forEach(function (o) { lines.push(DQ + b.org_units.primary_label + DQ + "," + DQ + o.name.split(DQ).join(SQ) + DQ + "," + o.presence + "," + o.classes + "," + (o.attendance_pct || 0)); });
    (b.top_courses || []).forEach(function (c) { lines.push(DQ + "دوره برتر" + DQ + "," + DQ + c.title.split(DQ).join(SQ) + DQ + "," + c.presence + "," + c.classes + "," + (c.attendance_pct || 0)); });
    var blob = new Blob([lines.join("\r\n")], { type: "text/csv;charset=utf-8;" }), url = URL.createObjectURL(blob), a = document.createElement("a");
    a.href = url; a.download = "training_analytics_" + b.meta.active_year + "_v2.csv"; document.body.appendChild(a); a.click(); document.body.removeChild(a); URL.revokeObjectURL(url);
  }

  function render() {
    var rootB = state.bundle;
    if (!rootB) return;
    var b = activeBundle();
    var v = computeFilteredView(b);
    var isExternal = role === "external";
    var isAdmin = role === "admin";
    var roleText = activeAccountLabel || ROLE_LABELS[role] || ROLE_LABELS.manager;

    var adminHtml = "";
    if (isAdmin) {
      var depOpts = '<option value="bundle_full.json"' + (bundleFile === "bundle_full.json" ? " selected" : "") + ">کل شرکت / امور آموزش (نمای کامل)</option>";
      depOpts += '<option value="bundle_hse.json"' + (bundleFile === "bundle_hse.json" ? " selected" : "") + ">پیش‌نمایش مدیر HSE (فقط دوره‌های ایمنی)</option>";
      if (state.manifest && state.manifest.deputies) {
        state.manifest.deputies.forEach(function (d) { depOpts += '<option value="' + esc(d.file) + '"' + (bundleFile === d.file ? " selected" : "") + ">پیش‌نمایش معاونت: " + esc(d.name) + " (" + d.size_kb + " KB)</option>"; });
      }
      var calUploadBtn = (rootB.calendar && rootB.calendar.class_index) ? '<label class="cu-an-file-label is-teal"><span>تست اکسل تقویم جدید (.xlsx)</span><input type="file" id="cuAdminCalXlsx" accept=".xlsx"/></label>' : "";
      adminHtml = '<div class="cu-an-admin-bar is-visible"><div class="cu-an-admin-row"><div class="cu-an-admin-title"><span>پنل ادمین آموزش (پیش‌نمایش دسترسی‌ها + تست زنده اکسل تقویم و JSON)</span></div>' +
        '<div class="cu-an-admin-controls"><select id="cuAdminBundlePick" class="cu-an-select" style="width:270px;">' + depOpts + "</select>" + calUploadBtn +
        '<label class="cu-an-file-label"><span>بارگذاری JSON</span><input type="file" id="cuAdminJsonFile" accept=".json"/></label></div></div>' +
        '<div class="cu-an-admin-note">برای بروزرسانی دائمی آمار و بسته‌های JSON از اکسل جدید، <code>build_cms_bundle.py</code> را اجرا و فایل‌های خروجی را در <b>/uploads/42/analytics_bundles/</b> جایگزین کنید.</div></div>';
    }

    var yMode = activeYoyMode(b);
    var activeYearly = (yMode === "ytd" && b.yearly_ytd && b.yearly_ytd.length) ? b.yearly_ytd : (b.yearly_comparison || []);
    var yoyToggleHtml = (b.meta && b.meta.is_partial_year && b.yearly_ytd && b.yearly_ytd.length)
      ? '<div class="cu-an-seg"><button type="button" class="cu-an-seg-btn' + (yMode === "ytd" ? " is-on" : "") + '" data-yoy-mode="ytd">هم‌بازه تا ' + esc(b.meta.ytd_label) + '</button><button type="button" class="cu-an-seg-btn' + (yMode === "full" ? " is-on" : "") + '" data-yoy-mode="full">کل سال</button></div>'
      : '<span class="cu-an-pill-mini">' + activeYearly.length + " سال</span>";

    var legendHtml = '<div class="cu-an-legend">';
    activeYearly.forEach(function (y, yi) { legendHtml += '<span class="cu-an-leg-item"><span class="cu-an-leg-dot" style="background:' + YEAR_COLORS[yi % YEAR_COLORS.length] + '"></span>سال ' + y.year + "</span>"; });
    legendHtml += "</div>";

    var yoyRows = "";
    activeYearly.forEach(function (y, yi) {
      var gCell = (yi > 0 && activeYearly[yi - 1].presence > 0) ? fmtDelta(((y.presence - activeYearly[yi - 1].presence) / activeYearly[yi - 1].presence) * 100) : "—";
      yoyRows += "<tr><td><b>" + y.year + "</b></td><td>" + fmtInt(y.presence) + "</td><td>" + gCell + "</td><td>" + fmtInt(y.classes) + "</td><td>" + fmtInt(y.learners) + "</td><td>" + fmtDec(y.attendance_pct) + "%</td></tr>";
    });

    var q = (state.courseQuery || "").trim().toLowerCase();
    var coursesFiltered = (v.top_courses || b.top_courses || []).filter(function (c) {
      if (state.group !== "all" && c.group !== state.group) return false;
      if (!q) return true;
      return (c.title + " " + c.code + " " + c.group).toLowerCase().indexOf(q) !== -1;
    });
    var courseRows = "";
    coursesFiltered.forEach(function (c, idx) {
      courseRows += "<tr><td>" + (idx + 1) + '</td><td><div style="font-weight:800;color:#18181b;">' + esc(c.title) + '</div><div style="font-size:10.5px;color:#64748b;direction:ltr;display:inline-block;">' + esc(c.code) + '</div></td><td><span class="cu-an-tag">' + esc(c.group) + "</span></td><td><b>" + fmtInt(c.presence) + "</b></td><td>" + fmtInt(c.classes) + "</td><td>" + fmtInt(c.learners) + "</td><td>" + fmtDec(c.attendance_pct) + "%</td></tr>";
    });
    if (!courseRows) courseRows = '<tr><td colspan="7" style="text-align:center;color:#64748b;padding:18px;">دوره‌ای مطابق فیلتر یافت نشد.</td></tr>';

    var mLabels = (v.monthly || []).map(function (m) { return m.name.slice(0, 5); });
    var mValues = (v.monthly || []).map(function (m) { return m.presence || 0; });

    var scDist = v.score_dist || b.score_dist;
    var scoreHtml = "";
    if (scDist && scDist.total > 0) {
      scoreHtml = '<div class="cu-an-card">' +
        '<div class="cu-an-card-head"><div><h3 class="cu-an-card-title">توزیع نمره‌های معتبر (۰ تا ۲۰)</h3><p class="cu-an-card-desc">میانگین: ' + fmtDec(scDist.mean) + " از " + fmtInt(scDist.total) + ' نمره</p></div><span class="cu-an-pill-mini">منحنی مساحت</span></div>' +
        '<div class="cu-an-svg-box">' + buildAreaCurveSvg(scDist.labels, scDist.counts, "#0f766e", "cuGradScore", " نفر") + "</div></div>";
    }

    var mgrOnlyHtml = "";
    if (!isExternal && b.instructors && b.quality) {
      var ltHtml = "";
      if (b.lead_time && b.lead_time.length) {
        ltHtml = '<div style="margin-top:14px;"><div style="font-size:12px;font-weight:800;color:#334155;margin-bottom:8px;">زمان ایجاد کلاس نسبت به برگزاری</div><div class="cu-an-qual-grid">';
        b.lead_time.forEach(function (lt) { ltHtml += '<div class="cu-an-qual-box" style="background:#f3f8fc;border-color:#c4dff1;"><div class="cu-an-qual-val" style="color:#0c4a6e;">' + fmtInt(lt.classes) + '</div><div class="cu-an-qual-lbl">' + esc(lt.name) + "</div></div>"; });
        ltHtml += "</div></div>";
      }
      mgrOnlyHtml = '<div class="cu-an-grid-2">' +
        '<div class="cu-an-card"><div class="cu-an-card-head"><div><h3 class="cu-an-card-title">برترین اساتید (نمودار آبنباتی)</h3><p class="cu-an-card-desc">رنگ سرمه‌ای: استاد داخلی | رنگ مسی: استاد بیرونی (بدون ردیف اعزام)</p></div><span class="cu-an-pill-mini">۱۰ استاد برتر</span></div>' +
        '<div class="cu-an-svg-box">' + buildLollipopSvg(b.instructors) + "</div></div>" +
        '<div class="cu-an-card"><div class="cu-an-card-head"><div><h3 class="cu-an-card-title">سلامت و کیفیت داده‌های آموزشی</h3><p class="cu-an-card-desc">پایش سیستمی رکوردهای سال ' + b.meta.active_year + '</p></div><span class="cu-an-pill-mini">بدون کد ملی</span></div>' +
        '<div class="cu-an-qual-grid">' +
        '<div class="cu-an-qual-box"><div class="cu-an-qual-val">' + fmtDec(b.quality.zero_hour_pct) + '%</div><div class="cu-an-qual-lbl">ساعت صفر (' + fmtInt(b.quality.zero_hour_rows) + ")</div></div>" +
        '<div class="cu-an-qual-box"><div class="cu-an-qual-val">' + fmtDec(b.quality.cancelled_pct) + '%</div><div class="cu-an-qual-lbl">لغوشده (' + fmtInt(b.quality.cancelled_rows) + ")</div></div>" +
        '<div class="cu-an-qual-box"><div class="cu-an-qual-val">' + fmtDec(b.quality.missing_org_pct) + '%</div><div class="cu-an-qual-lbl">فاقد معاونت (' + fmtInt(b.quality.missing_org_rows) + ")</div></div>" +
        "</div>" + ltHtml + "</div></div>";
    }

    applyViewModeClass();

    if (state.viewMode === "tv") {
      app.innerHTML =
        buildHeroBarHtml(b, true) +
        buildFiltersBarHtml(b) +
        buildKpiGridHtml(b, v) +
        buildTvGridHtml(b, v, activeYearly, yMode, yoyToggleHtml, legendHtml, mLabels, mValues);
      bindEvents();
      hydrateLogos();
      return;
    }

    app.innerHTML =
      buildHeroBarHtml(b, false) +

      adminHtml +

      buildFiltersBarHtml(b) +

      buildKpiGridHtml(b, v) +

      buildCalendarSectionHtml(b) +

      '<div class="cu-an-grid-2">' +
      '<div class="cu-an-card"><div class="cu-an-card-head"><div><h3 class="cu-an-card-title">منحنی روند ماهانه نفرساعت حضور (' + b.meta.active_year + ')</h3><p class="cu-an-card-desc">نقطه اوج سالانه با رنگ مسی مشخص شده است</p></div><span class="cu-an-pill-mini">منحنی مساحت</span></div><div class="cu-an-svg-box">' + buildAreaCurveSvg(mLabels, mValues, "#2a669e", "cuGradTrend", " نفرساعت") + "</div></div>" +
      '<div class="cu-an-card"><div class="cu-an-card-head"><div><h3 class="cu-an-card-title">مقایسه عملکرد سال ' + b.meta.active_year + ' با سال‌های قبل</h3><p class="cu-an-card-desc">' + (yMode === "ytd" ? "مقایسه هم‌بازه تا " + esc(b.meta.ytd_label) : "مقایسه کامل ۱۲ ماهه") + "</p></div>" + yoyToggleHtml + "</div>" + legendHtml + '<div class="cu-an-svg-box">' + buildYearlyLineSvg(activeYearly) + '</div><table class="cu-an-yoy-tbl"><thead><tr><th>سال</th><th>نفرساعت</th><th>رشد</th><th>کلاس</th><th>فراگیر</th><th>حضور</th></tr></thead><tbody>' + yoyRows + "</tbody></table></div></div>" +

      '<div class="cu-an-grid-3">' +
      '<div class="cu-an-card"><div class="cu-an-card-head"><h3 class="cu-an-card-title">وضعیت کلاس‌ها</h3><span class="cu-an-pill-mini">دونات</span></div>' + buildDonutSvg(v.mix.class_status, "classes", "کلاس") + "</div>" +
      '<div class="cu-an-card"><div class="cu-an-card-head"><h3 class="cu-an-card-title">روش آموزش</h3><span class="cu-an-pill-mini">دونات</span></div>' + buildDonutSvg(v.mix.methods, "classes", "کلاس") + "</div>" +
      '<div class="cu-an-card"><div class="cu-an-card-head"><h3 class="cu-an-card-title">نوع استاد</h3><span class="cu-an-pill-mini">دونات</span></div>' + buildDonutSvg(v.mix.teacher_types, "classes", "کلاس") + "</div></div>" +

      '<div class="cu-an-grid-2">' +
      '<div class="cu-an-card"><div class="cu-an-card-head"><div><h3 class="cu-an-card-title">گروه‌های آموزشی (حضور در برابر غیبت)</h3><p class="cu-an-card-desc">سکوی ۳ گروه برتر + مقایسه انباشته حضور و غیبت</p></div><span class="cu-an-pill-mini">' + v.groups.length + " گروه</span></div>" + buildPodiumRow(v.groups, "ساعت") + buildStackedCompareBars(v.groups, "") + "</div>" +
      '<div class="cu-an-card"><div class="cu-an-card-head"><div><h3 class="cu-an-card-title">تفکیک ' + esc(b.org_units.primary_label) + '‌ها</h3><p class="cu-an-card-desc">سکوی ۳ واحد برتر + مقایسه انباشته حضور و غیبت</p></div><span class="cu-an-pill-mini">' + v.orgs.length + " واحد</span></div>" + buildPodiumRow(v.orgs, "ساعت") + buildStackedCompareBars(v.orgs, "is-sky") + "</div></div>" +

      '<div class="cu-an-grid-asym">' +
      '<div class="cu-an-card"><div class="cu-an-card-head"><div><h3 class="cu-an-card-title">دوره‌های پرمخاطب و پرتکرار</h3><p class="cu-an-card-desc">برترین دوره‌های برگزارشده در سال ' + b.meta.active_year + '</p></div><input type="search" id="cuAnCourseSearch" class="cu-an-search" placeholder="جست‌وجوی نام یا کد دوره..." value="' + esc(state.courseQuery) + '"/></div><div class="cu-an-tbl-wrap"><table class="cu-an-tbl"><thead><tr><th>#</th><th>عنوان و کد دوره</th><th>گروه</th><th>نفرساعت</th><th>کلاس</th><th>فراگیر</th><th>حضور</th></tr></thead><tbody>' + courseRows + "</tbody></table></div></div>" +
      '<div class="cu-an-card"><div class="cu-an-card-head"><div><h3 class="cu-an-card-title">ارزیابی‌ها و ماتریس روش آموزش</h3><p class="cu-an-card-desc">درصد انجام ارزیابی‌های سه‌گانه و نقشه حرارتی</p></div></div>' +
      '<div class="cu-an-rings">' + buildRing(v.evaluations.reaction_pct, "#2a669e", "واکنشی") + buildRing(v.evaluations.learning_pct, "#0f766e", "یادگیری") + buildRing(v.evaluations.effectiveness_pct, "#b04e2a", "اثربخشی") + "</div>" +
      buildEvalMatrixHtml(v.eval_matrix) + "</div></div>" +

      (scoreHtml ? '<div class="cu-an-grid-2">' + scoreHtml + '<div class="cu-an-card"><div class="cu-an-card-head"><div><h3 class="cu-an-card-title">مجتمع‌های سازمانی</h3><p class="cu-an-card-desc">مقایسه انباشته حضور و غیبت مجتمع‌ها</p></div><span class="cu-an-pill-mini">تفکیک مجتمع</span></div>' + buildStackedCompareBars((b.org_units.complexes || []).slice(0, 6), "is-teal") + "</div></div>" : "") +

      mgrOnlyHtml;

    bindEvents();
    hydrateLogos();
  }

  function closeAllDropdowns() {
    app.querySelectorAll(".cu-an-dd.is-open").forEach(function (w) {
      w.classList.remove("is-open");
      var bEl = w.querySelector(".cu-an-dd-btn");
      if (bEl) bEl.setAttribute("aria-expanded", "false");
    });
  }

  function bindEvents() {
    var rst = document.getElementById("cuAnResetBtn"), srch = document.getElementById("cuAnCourseSearch"), csvBtn = document.getElementById("cuAnCsvBtn"), outBtn = document.getElementById("cuAnLogoutBtn");
    var admPick = document.getElementById("cuAdminBundlePick"), admFile = document.getElementById("cuAdminJsonFile"), admCal = document.getElementById("cuAdminCalXlsx");
    app.querySelectorAll("[data-dd-toggle]").forEach(function (btn) {
      btn.addEventListener("click", function (ev) {
        ev.stopPropagation();
        var wrap = btn.closest(".cu-an-dd");
        if (!wrap) return;
        var wasOpen = wrap.classList.contains("is-open");
        closeAllDropdowns();
        if (!wasOpen) {
          wrap.classList.add("is-open");
          btn.setAttribute("aria-expanded", "true");
        }
      });
    });
    app.querySelectorAll("[data-dd-key]").forEach(function (opt) {
      opt.addEventListener("click", function (ev) {
        ev.stopPropagation();
        var k = opt.getAttribute("data-dd-key");
        var val = opt.getAttribute("data-dd-val");
        closeAllDropdowns();
        if (k === "month") {
          state.month = val;
          if (val !== "all") { state.dateFrom = ""; state.dateTo = ""; }
        }
        else if (k === "group") state.group = val;
        else if (k === "org") state.org = val;
        else if (k === "audience") state.audience = val;
        render();
      });
    });
    // تاریخ جلسه (Popover events)
    app.querySelectorAll(".cu-an-date-pop").forEach(function (pop) {
      pop.addEventListener("click", function (ev) { ev.stopPropagation(); });
    });
    app.querySelectorAll("[data-date-preset]").forEach(function (btn) {
      btn.addEventListener("click", function (ev) {
        ev.stopPropagation();
        var pr = btn.getAttribute("data-date-preset");
        var ab = activeBundle();
        var dl = (ab && ab.daily) || {};
        var yr = String((ab && ab.meta && ab.meta.active_year) || "1405");
        var maxD = dl.max || (yr + "/09/29");
        state.month = "all";
        if (pr === "all") { state.dateFrom = ""; state.dateTo = ""; }
        else if (pr === "sem1") { state.dateFrom = yr + "/01/01"; state.dateTo = yr + "/06/31"; }
        else if (pr === "sem2") { state.dateFrom = yr + "/07/01"; state.dateTo = maxD; }
        else if (pr === "last30") { state.dateFrom = shiftJalaliBack(maxD, 30); state.dateTo = maxD; }
        else if (pr === "last7") { state.dateFrom = shiftJalaliBack(maxD, 7); state.dateTo = maxD; }
        closeAllDropdowns();
        render();
      });
    });
    var dpApply = document.getElementById("cuDpApply");
    var dpClear = document.getElementById("cuDpClear");
    var dpFrom = document.getElementById("cuDpFrom");
    var dpTo = document.getElementById("cuDpTo");
    var dpErr = document.getElementById("cuDpErr");
    function normJDateInput(s) {
      var v = toAsciiDigits(String(s || "")).trim().replace(/[\-\.]/g, "/");
      var m = v.match(/^(\d{4})\/(\d{1,2})\/(\d{1,2})$/);
      if (!m) return "";
      var mo = parseInt(m[2], 10), da = parseInt(m[3], 10);
      if (mo < 1 || mo > 12 || da < 1 || da > 31) return "";
      return m[1] + "/" + (mo < 10 ? "0" + mo : mo) + "/" + (da < 10 ? "0" + da : da);
    }
    if (dpApply) {
      dpApply.addEventListener("click", function (ev) {
        ev.stopPropagation();
        var f = normJDateInput(dpFrom ? dpFrom.value : "");
        var t = normJDateInput(dpTo ? dpTo.value : "");
        if (!f || !t) {
          if (dpErr) { dpErr.textContent = "فرمت تاریخ باید مانند 1405/07/01 باشد."; dpErr.classList.add("is-show"); }
          return;
        }
        if (f > t) { var tmp = f; f = t; t = tmp; }
        state.dateFrom = f;
        state.dateTo = t;
        state.month = "all";
        closeAllDropdowns();
        render();
      });
    }
    if (dpClear) {
      dpClear.addEventListener("click", function (ev) {
        ev.stopPropagation();
        state.dateFrom = "";
        state.dateTo = "";
        closeAllDropdowns();
        render();
      });
    }
    app.querySelectorAll("[data-creator-scope]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var nextCr = btn.getAttribute("data-creator-scope") === "other" ? "other" : "sarcheshmeh";
        if (state.creator !== nextCr) {
          state.creator = nextCr;
          var nb = activeBundle();
          if (nb && nb.cube) {
            if (state.group !== "all" && (nb.cube.groups || []).indexOf(state.group) === -1) state.group = "all";
            if (state.org !== "all" && (nb.cube.orgs || []).indexOf(state.org) === -1) state.org = "all";
          }
          render();
        }
      });
    });
    if (rst) rst.addEventListener("click", function () { state.creator = "sarcheshmeh"; state.dateFrom = ""; state.dateTo = ""; state.month = "all"; state.group = "all"; state.org = "all"; state.audience = "emp"; state.courseQuery = ""; render(); });
    app.querySelectorAll("[data-yoy-mode]").forEach(function (btn) { btn.addEventListener("click", function () { state.yoyMode = btn.getAttribute("data-yoy-mode"); render(); }); });
    app.querySelectorAll("[data-cal-scope]").forEach(function (btn) { btn.addEventListener("click", function () { state.calScope = btn.getAttribute("data-cal-scope"); render(); }); });
    app.querySelectorAll("[data-view-mode]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var next = btn.getAttribute("data-view-mode") === "tv" ? "tv" : "web";
        if (state.viewMode !== next) {
          state.viewMode = next;
          if (next === "tv") { try { window.scrollTo(0, 0); } catch (e) {} }
          render();
        }
      });
    });
    if (srch) srch.addEventListener("input", function () { var pos = srch.selectionStart; state.courseQuery = srch.value; render(); var s2 = document.getElementById("cuAnCourseSearch"); if (s2) { s2.focus(); try { s2.setSelectionRange(pos, pos); } catch (e) {} } });
    if (csvBtn) csvBtn.addEventListener("click", function () { var ab = activeBundle(); exportCsv(ab, computeFilteredView(ab)); });
    if (outBtn) outBtn.addEventListener("click", function () { try { sessionStorage.removeItem(SESSION_KEY); } catch (e) {} state.bundle = null; state.manifest = null; state.customCalScope = null; state.creator = "sarcheshmeh"; state.dateFrom = ""; state.dateTo = ""; state.month = "all"; state.group = "all"; state.org = "all"; state.audience = "emp"; state.viewMode = "web"; applyViewModeClass(); renderAuthModal(""); });
    if (admPick) admPick.addEventListener("change", function () { bundleFile = admPick.value; state.creator = "sarcheshmeh"; state.dateFrom = ""; state.dateTo = ""; state.month = "all"; state.group = "all"; state.org = "all"; state.audience = "emp"; state.customCalScope = null; state.calScope = "all"; loadBundle(baseDir + bundleFile); });
    if (admFile) admFile.addEventListener("change", function () { var f = admFile.files && admFile.files[0]; if (!f) return; var reader = new FileReader(); reader.onload = function () { try { state.bundle = JSON.parse(String(reader.result || "{}")); state.creator = "sarcheshmeh"; state.dateFrom = ""; state.dateTo = ""; state.month = "all"; state.group = "all"; state.org = "all"; state.audience = "emp"; state.customCalScope = null; state.calScope = "all"; state.yoyMode = "auto"; render(); } catch (err) { alert("فایل انتخاب‌شده JSON معتبر نیست."); } }; reader.readAsText(f, "utf-8"); });
    if (admCal) admCal.addEventListener("change", function () { var f = admCal.files && admCal.files[0]; if (!f || !state.bundle || !state.bundle.calendar) return; f.arrayBuffer().then(function (ab) { return parseXlsxRows(ab); }).then(function (rows) { state.customCalScope = matchRowsAgainstBundle(rows, "تست اکسل: " + f.name, state.bundle.calendar); state.creator = "sarcheshmeh"; state.calScope = "custom"; render(); }).catch(function (err) { alert("خطا در خواندن فایل اکسل تقویم: " + (err && err.message ? err.message : err)); }); });
  }

  function loadBundle(url) {
    app.innerHTML = '<div class="cu-an-state">در حال دریافت بسته داده تحلیلی نسخه ۲...</div>';
    fetch(url + "?v=" + Date.now(), { credentials: "same-origin" })
      .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
      .then(function (data) { state.bundle = data; render(); })
      .catch(function (err) { app.innerHTML = '<div class="cu-an-state" style="color:#b91c1c;">امکان بارگذاری فایل داده (' + esc(url) + ") وجود نداشت: " + esc(err.message) + "</div>"; });
  }

  function sha256Hex(msg) {
    if (window.crypto && window.crypto.subtle && typeof TextEncoder !== "undefined") {
      return window.crypto.subtle.digest("SHA-256", new TextEncoder().encode(msg)).then(function (buf) {
        var bytes = new Uint8Array(buf), hex = "";
        for (var i = 0; i < bytes.length; i++) hex += (bytes[i] < 16 ? "0" : "") + bytes[i].toString(16);
        return hex;
      });
    }
    return Promise.reject(new Error("مرورگر از رمزنگاری ایمن پشتیبانی نمی‌کند."));
  }

  function startDashboard() {
    if (role === "admin") {
      fetch(baseDir + "manifest.json?v=" + Date.now(), { credentials: "same-origin" })
        .then(function (r) { return r.ok ? r.json() : null; })
        .then(function (m) { state.manifest = m; })
        .catch(function () {})
        .finally(function () { loadBundle(baseDir + bundleFile); });
    } else {
      loadBundle(baseDir + bundleFile);
    }
  }

  function renderAuthModal(errMsg) {
    app.innerHTML =
      '<div class="cu-an-auth-stage"><div class="cu-an-auth-modal" role="dialog" aria-modal="true" aria-label="ورود با کد دسترسی">' +
      '<div class="cu-an-auth-head">' +
      '<img class="cu-an-auth-logo" data-cu-logo="' + esc(LOGO_URL) + '" alt="لوگوی مجتمع مس سرچشمه" />' +
      "<h2>ورود به داشبورد تحلیلی آمار آموزش</h2>" +
      "<p>مجتمع مس سرچشمه | ویژه ادمین آموزش، کاربر آموزش و مدیر HSE</p></div>" +
      '<form class="cu-an-auth-body" id="cuAnAuthForm" autocomplete="off">' +
      '<div class="cu-an-auth-err' + (errMsg ? " is-show" : "") + '" id="cuAnAuthErr">' + esc(errMsg || "") + "</div>" +
      '<div class="cu-an-auth-field"><label for="cuAnAuthCode">کد ورود اختصاصی</label><div class="cu-an-auth-inp-wrap"><input type="password" id="cuAnAuthCode" class="cu-an-auth-inp" style="padding-right:42px;letter-spacing:1.2px;text-align:center;" placeholder="کد دسترسی را وارد کنید..." required/><button type="button" class="cu-an-auth-eye" id="cuAnAuthEye" aria-label="نمایش کد"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg></button></div></div>' +
      '<button type="submit" class="cu-an-auth-submit" id="cuAnAuthBtn">ورود به داشبورد</button>' +
      '<div class="cu-an-auth-foot">با وارد کردن کد ورود اختصاصی، سطح دسترسی و دامنه سازمانی شما به‌صورت خودکار فعال می‌شود.</div>' +
      "</form></div></div>";

    hydrateLogos();
    var form = document.getElementById("cuAnAuthForm"), cInp = document.getElementById("cuAnAuthCode"), eyeBtn = document.getElementById("cuAnAuthEye"), errEl = document.getElementById("cuAnAuthErr");
    if (cInp) cInp.focus();
    if (eyeBtn && cInp) eyeBtn.addEventListener("click", function () { cInp.type = cInp.type === "password" ? "text" : "password"; });
    if (form) {
      form.addEventListener("submit", function (ev) {
        ev.preventDefault();
        var rawCode = toAsciiDigits(cInp ? cInp.value : "").trim().toUpperCase();
        if (!rawCode) return;
        sha256Hex(AUTH_SALT + "|" + rawCode).then(function (digest) {
          var hit = null;
          for (var i = 0; i < AUTH_ACCOUNTS.length; i++) if (AUTH_ACCOUNTS[i].h === digest) { hit = AUTH_ACCOUNTS[i]; break; }
          if (!hit) { if (errEl) { errEl.textContent = "کد ورود واردشده معتبر نیست."; errEl.classList.add("is-show"); } return; }
          role = hit.role; bundleFile = hit.bundle; activeAccountLabel = hit.label;
          try { sessionStorage.setItem(SESSION_KEY, JSON.stringify({ role: role, bundle: bundleFile, label: activeAccountLabel })); } catch (e) {}
          startDashboard();
        }).catch(function (err) { if (errEl) { errEl.textContent = err.message || "خطا در بررسی کد ورود"; errEl.classList.add("is-show"); } });
      });
    }
  }

  document.addEventListener("click", function (ev) {
    if (!ev.target || !ev.target.closest || !ev.target.closest(".cu-an-dd")) closeAllDropdowns();
  });

  document.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape") {
      if (app.querySelector(".cu-an-dd.is-open")) { closeAllDropdowns(); return; }
      if (state.viewMode === "tv" && state.bundle) { state.viewMode = "web"; render(); }
    }
  });

  if (authMode) {
    var saved = null;
    try { saved = JSON.parse(sessionStorage.getItem(SESSION_KEY) || "null"); } catch (e) {}
    if (saved && saved.role && saved.bundle) { role = saved.role; bundleFile = saved.bundle; activeAccountLabel = saved.label || ""; startDashboard(); }
    else renderAuthModal("");
  } else {
    startDashboard();
  }
})();
