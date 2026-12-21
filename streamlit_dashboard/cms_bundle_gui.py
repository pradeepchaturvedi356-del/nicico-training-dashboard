# -*- coding: utf-8 -*-
"""
cms_bundle_gui.py — اپلیکیشن دسکتاپ (EXE) تبدیل اکسل آمار و تقویم به بسته‌های JSON داشبورد CMS
"""
import os
import queue
import sys
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk

if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(os.path.abspath(sys.executable))
    BUNDLE_CODE_DIR = getattr(sys, "_MEIPASS", BASE_DIR)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    BUNDLE_CODE_DIR = BASE_DIR

if BUNDLE_CODE_DIR not in sys.path:
    sys.path.insert(0, BUNDLE_CODE_DIR)

import build_cms_bundle as bcb


def _detect_default_cache_dir():
    local_cache = os.path.join(BASE_DIR, "year_cache")
    if os.path.isdir(local_cache):
        return local_cache
    dev_cache = r"e:\hasanzadeh\Claude\streamlit_dashboard\year_cache"
    if os.path.isdir(dev_cache):
        return dev_cache
    return local_cache


def _detect_default_out_dir():
    cms_dir = r"e:\hasanzadeh\training_nicico_copy\cms_deploy"
    if os.path.isdir(cms_dir):
        return os.path.join(cms_dir, "analytics_bundles")
    return os.path.join(BASE_DIR, "analytics_bundles")


class _QueueWriter:
    def __init__(self, log_queue):
        self.q = log_queue

    def write(self, msg):
        if msg:
            self.q.put(("log", str(msg)))

    def flush(self):
        pass


class BundleConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("مبدل اکسل آمار آموزش به بسته‌های JSON داشبورد CMS")
        self.root.geometry("820x660")
        self.root.minsize(740, 580)
        self.root.configure(bg="#f4f8fc")

        self.q = queue.Queue()
        self.running = False

        self.var_excel = tk.StringVar(value="")
        self.var_sem1 = tk.StringVar(value=bcb.DEFAULT_CAL_SEM1 if os.path.exists(bcb.DEFAULT_CAL_SEM1) else "")
        self.var_sem2 = tk.StringVar(value=bcb.DEFAULT_CAL_SEM2 if os.path.exists(bcb.DEFAULT_CAL_SEM2) else "")
        self.var_out = tk.StringVar(value=_detect_default_out_dir())
        self.var_cache = tk.StringVar(value=_detect_default_cache_dir())
        self.var_top_dep = tk.StringVar(value="12")
        self.var_status = tk.StringVar(value="آماده برای ساخت فایل‌های JSON بدون کد ملی (آماده آپلود در CMS)")

        self._build_ui()
        self.root.after(120, self._poll_queue)

    def _build_ui(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        # هدر
        hdr = tk.Frame(self.root, bg="#0f172a", padx=20, pady=14)
        hdr.pack(fill="x")
        tk.Label(
            hdr,
            text="مبدل اکسل آمار آموزش به بسته‌های JSON داشبورد وب (NICICO CMS)",
            bg="#0f172a",
            fg="#ffffff",
            font=("Tahoma", 12, "bold"),
            anchor="e",
        ).pack(fill="x")
        tk.Label(
            hdr,
            text="خروجی بدون اطلاعات هویتی (کد ملی حذف می‌شود) — تفکیک حوزه سرچشمه/دیگر حوزه‌ها، کارکنان/غیرکارکنان، بسته HSE و معاونت‌ها",
            bg="#0f172a",
            fg="#cbd5e1",
            font=("Tahoma", 9),
            anchor="e",
        ).pack(fill="x", pady=(3, 0))

        body = tk.Frame(self.root, bg="#f4f8fc", padx=18, pady=14)
        body.pack(fill="both", expand=True)

        # ردیف انتخاب فایل‌ها
        form = tk.LabelFrame(
            body,
            text="  تنظیمات ورودی و مسیر خروجی  ",
            bg="#ffffff",
            fg="#0f172a",
            font=("Tahoma", 9, "bold"),
            padx=14,
            pady=10,
            bd=1,
            relief="solid",
        )
        form.pack(fill="x")

        self._add_path_row(
            form,
            row=0,
            label="فایل اکسل آمار سال جدید (.xlsx):",
            var=self.var_excel,
            browse_cmd=self._pick_excel,
            hint="اختیاری اگر سال‌ها از قبل در کش موجودند",
        )
        self._add_path_row(
            form,
            row=1,
            label="فایل تقویم نیم‌سال اول (.xlsx):",
            var=self.var_sem1,
            browse_cmd=lambda: self._pick_file(self.var_sem1, "انتخاب فایل اکسل تقویم نیم‌سال اول"),
        )
        self._add_path_row(
            form,
            row=2,
            label="فایل تقویم نیم‌سال دوم (.xlsx):",
            var=self.var_sem2,
            browse_cmd=lambda: self._pick_file(self.var_sem2, "انتخاب فایل اکسل تقویم نیم‌سال دوم"),
        )
        self._add_path_row(
            form,
            row=3,
            label="پوشه خروجی فایل‌های JSON:",
            var=self.var_out,
            browse_cmd=lambda: self._pick_dir(self.var_out, "انتخاب پوشه خروجی فایل‌های JSON"),
        )
        self._add_path_row(
            form,
            row=4,
            label="پوشه کش سال‌ها (year_cache):",
            var=self.var_cache,
            browse_cmd=lambda: self._pick_dir(self.var_cache, "انتخاب پوشه year_cache"),
        )

        opt_row = tk.Frame(form, bg="#ffffff")
        opt_row.grid(row=5, column=0, columnspan=3, sticky="ew", pady=(8, 2))
        tk.Label(
            opt_row,
            text="تعداد معاونت‌های برتر (فایل ایزوله مدیر بیرونی):",
            bg="#ffffff",
            fg="#334155",
            font=("Tahoma", 9),
        ).pack(side="right", padx=(6, 0))
        tk.Entry(opt_row, textvariable=self.var_top_dep, width=6, justify="center", font=("Tahoma", 9)).pack(
            side="right", padx=6
        )

        # دکمه‌های عملیات
        btns = tk.Frame(body, bg="#f4f8fc", pady=12)
        btns.pack(fill="x")

        self.btn_run = tk.Button(
            btns,
            text="تولید بسته‌های JSON برای CMS",
            command=self._start_build,
            bg="#b04e2a",
            fg="#ffffff",
            activebackground="#923d22",
            activeforeground="#ffffff",
            font=("Tahoma", 10, "bold"),
            padx=20,
            pady=8,
            relief="flat",
            cursor="hand2",
        )
        self.btn_run.pack(side="right")

        self.btn_open = tk.Button(
            btns,
            text="باز کردن پوشه خروجی",
            command=self._open_out_dir,
            bg="#0284c7",
            fg="#ffffff",
            activebackground="#0369a1",
            activeforeground="#ffffff",
            font=("Tahoma", 9, "bold"),
            padx=14,
            pady=8,
            relief="flat",
            cursor="hand2",
        )
        self.btn_open.pack(side="right", padx=10)

        self.pbar = ttk.Progressbar(btns, mode="indeterminate", length=220)
        self.pbar.pack(side="left", padx=(0, 8))

        # وضعیت و گزارش لحظه‌ای
        tk.Label(
            body,
            textvariable=self.var_status,
            bg="#f4f8fc",
            fg="#0f766e",
            font=("Tahoma", 9, "bold"),
            anchor="e",
        ).pack(fill="x", pady=(0, 4))

        log_frame = tk.LabelFrame(
            body,
            text="  گزارش مراحل اجرا  ",
            bg="#ffffff",
            fg="#0f172a",
            font=("Tahoma", 9, "bold"),
            padx=8,
            pady=8,
            bd=1,
            relief="solid",
        )
        log_frame.pack(fill="both", expand=True)

        self.txt_log = scrolledtext.ScrolledText(
            log_frame,
            height=12,
            font=("Consolas", 9),
            bg="#0f172a",
            fg="#e2e8f0",
            insertbackground="#ffffff",
            wrap="word",
        )
        self.txt_log.pack(fill="both", expand=True)
        self.txt_log.configure(state="disabled")

    def _add_path_row(self, parent, row, label, var, browse_cmd, hint=""):
        parent.grid_columnconfigure(1, weight=1)
        btn = tk.Button(
            parent,
            text="انتخاب...",
            command=browse_cmd,
            bg="#e2edf7",
            fg="#0f172a",
            font=("Tahoma", 8, "bold"),
            padx=10,
            pady=3,
            relief="flat",
            cursor="hand2",
        )
        btn.grid(row=row, column=0, padx=(0, 8), pady=5, sticky="w")

        ent = tk.Entry(parent, textvariable=var, font=("Tahoma", 9), bg="#f8fbff", relief="solid", bd=1)
        ent.grid(row=row, column=1, padx=6, pady=5, sticky="ew")

        lbl_text = f"{label}" + (f"\n({hint})" if hint else "")
        tk.Label(
            parent,
            text=lbl_text,
            bg="#ffffff",
            fg="#1e293b",
            font=("Tahoma", 8 if hint else 9),
            justify="right",
            anchor="e",
        ).grid(row=row, column=2, padx=(8, 0), pady=5, sticky="e")

    def _pick_excel(self):
        p = filedialog.askopenfilename(
            title="انتخاب فایل اکسل آمار آموزش",
            filetypes=[("Excel Files", "*.xlsx *.xls"), ("All Files", "*.*")],
        )
        if p:
            self.var_excel.set(p)

    def _pick_file(self, var, title):
        p = filedialog.askopenfilename(
            title=title,
            filetypes=[("Excel Files", "*.xlsx *.xls"), ("All Files", "*.*")],
        )
        if p:
            var.set(p)

    def _pick_dir(self, var, title):
        p = filedialog.askdirectory(title=title)
        if p:
            var.set(p)

    def _open_out_dir(self):
        out_dir = self.var_out.get().strip()
        if not out_dir:
            return
        os.makedirs(out_dir, exist_ok=True)
        try:
            os.startfile(out_dir)
        except Exception as exc:
            messagebox.showerror("خطا", f"امکان باز کردن پوشه وجود نداشت:\n{exc}")

    def _append_log(self, text):
        self.txt_log.configure(state="normal")
        self.txt_log.insert("end", text)
        self.txt_log.see("end")
        self.txt_log.configure(state="disabled")

    def _start_build(self):
        if self.running:
            return
        excel = self.var_excel.get().strip() or None
        sem1 = self.var_sem1.get().strip() or None
        sem2 = self.var_sem2.get().strip() or None
        out_dir = self.var_out.get().strip()
        cache_dir = self.var_cache.get().strip() or None

        if not out_dir:
            messagebox.showwarning("هشدار", "لطفاً پوشه خروجی فایل‌های JSON را مشخص کنید.")
            return
        if excel and not os.path.exists(excel):
            messagebox.showerror("خطا", f"فایل اکسل انتخاب‌شده پیدا نشد:\n{excel}")
            return
        try:
            top_dep = max(1, int(self.var_top_dep.get().strip() or "12"))
        except ValueError:
            messagebox.showwarning("هشدار", "تعداد معاونت‌ها باید عدد صحیح باشد.")
            return

        self.running = True
        self.btn_run.configure(state="disabled", text="در حال پردازش...")
        self.var_status.set("در حال خواندن اکسل و ساخت بسته‌های JSON... لطفاً صبر کنید")
        self.txt_log.configure(state="normal")
        self.txt_log.delete("1.0", "end")
        self.txt_log.configure(state="disabled")
        self.pbar.start(12)

        def worker():
            old_out, old_err = sys.stdout, sys.stderr
            writer = _QueueWriter(self.q)
            sys.stdout = writer
            sys.stderr = writer
            try:
                manifest = bcb.run_bundle_build(
                    excel=excel,
                    cal_sem1=sem1,
                    cal_sem2=sem2,
                    out=out_dir,
                    preview_out=None,
                    top_deputies=top_dep,
                    cache_dir=cache_dir,
                )
                self.q.put(("done", manifest))
            except Exception as exc:
                import traceback
                self.q.put(("log", "\n" + traceback.format_exc()))
                self.q.put(("error", str(exc)))
            finally:
                sys.stdout = old_out
                sys.stderr = old_err

        threading.Thread(target=worker, daemon=True).start()

    def _poll_queue(self):
        try:
            while True:
                kind, payload = self.q.get_nowait()
                if kind == "log":
                    self._append_log(payload)
                elif kind == "done":
                    self.running = False
                    self.pbar.stop()
                    self.btn_run.configure(state="normal", text="تولید بسته‌های JSON برای CMS")
                    yr = payload.get("active_year", "")
                    n_dep = len(payload.get("deputies", []))
                    cs = payload.get("creator_summary", {})
                    sc_c = cs.get("sarcheshmeh_classes", "")
                    ot_c = cs.get("other_classes", "")
                    extra = f" | سرچشمه: {sc_c} / دیگر حوزه‌ها: {ot_c} کلاس" if cs else ""
                    self.var_status.set(f"تکمیل شد! سال فعال: {yr} | کل + HSE + {n_dep} معاونت{extra}")
                    messagebox.showinfo(
                        "موفق",
                        f"فایل‌های JSON با موفقیت ساخته شدند.\n\n"
                        f"سال فعال: {yr}\n"
                        f"بسته کامل (کل شرکت) + بسته HSE (ایمنی) + {n_dep} بسته معاونت\n"
                        + (f"تفکیک ایجادکنندگان: حوزه سرچشمه ({sc_c} کلاس) | دیگر حوزه‌ها ({ot_c} کلاس)\n" if cs else "")
                        + f"مسیر خروجی:\n{self.var_out.get()}",
                    )
                elif kind == "error":
                    self.running = False
                    self.pbar.stop()
                    self.btn_run.configure(state="normal", text="تولید بسته‌های JSON برای CMS")
                    self.var_status.set("خطا در پردازش — جزئیات را در گزارش ببینید")
                    messagebox.showerror("خطا", f"عملیات ناموفق بود:\n{payload}")
        except queue.Empty:
            pass
        self.root.after(120, self._poll_queue)


def main():
    if len(sys.argv) > 1:
        bcb.main()
        return
    root = tk.Tk()
    BundleConverterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
