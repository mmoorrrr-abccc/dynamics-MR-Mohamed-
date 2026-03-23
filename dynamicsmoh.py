"""
╔══════════════════════════════════════════════════════════════════╗
║        DYNAMICS ANALYZER   —  Mr. Mohamed ElSayed             ║
║        📞 01002789996                                            ║
╚══════════════════════════════════════════════════════════════════╝
تشغيل:  python dynamics_v7.py
متطلبات: Python 3.x  (tkinter مدمج)
"""

import tkinter as tk
from tkinter import ttk, messagebox
from fractions import Fraction
import math

# ─── Color Palette ──────────────────────────────────────────────
BG      = "#000000"
PANEL   = "#050a05"
PANEL2  = "#0a100a"
BORDER  = "#1a2a1a"
BORDER2 = "#2a4a2a"
GREEN   = "#00ff66"
GREEN2  = "#39ff14"
AMBER   = "#ffaa00"
AMBER2  = "#ffd060"
CYAN    = "#00d4ff"
CYAN2   = "#80eaff"
RED     = "#ff3344"
RED2    = "#ff6677"
PINK    = "#ff66cc"
WHITE   = "#e0f0e0"
DIM     = "#405040"
DIM2    = "#203020"

# ─── Fonts ──────────────────────────────────────────────────────
F_SUB    = ("Consolas", 15, "bold")
F_LABEL  = ("Consolas", 13, "bold")
F_INPUT  = ("Consolas", 14, "bold")
F_STEP   = ("Consolas", 13)
F_BTN    = ("Consolas", 13, "bold")
F_SMALL  = ("Consolas", 11)
F_MONO   = ("Consolas", 12)
F_BIG    = ("Consolas", 26, "bold")


def to_nice_fraction(val, max_denom=1000):
    try:
        f = Fraction(val).limit_denominator(max_denom)
        if f.denominator == 1:
            return str(f.numerator)
        return f"{f.numerator}/{f.denominator}"
    except Exception:
        return ""


def fmt_both(val, decimals=4):
    if not math.isfinite(val):
        return "inf", "inf"
    dec_str  = f"{val:.{decimals}f}".rstrip("0").rstrip(".")
    frac_str = to_nice_fraction(val)
    return frac_str, dec_str


class DynamicsV7:
    def __init__(self, root):
        self.root = root
        self.root.title(
            "DYNAMICS ANALYZER   —  Mr. Mohamed ElSayed  📞 01002789996"
        )
        self.root.geometry("1600x960")
        self.root.configure(bg=BG)
        self.root.resizable(True, True)

        self._sim_after = None
        self.sim_data   = None
        self.solve_key  = None
        self.direction  = tk.StringVar(value="toward")

        self._build_ui()

    # ─────────────────────────────────────────────────────────────
    def _build_ui(self):
        hdr = tk.Frame(self.root, bg="#000d00", height=90)
        hdr.pack(fill="x")
        hdr.pack_propagate(False)
        tk.Label(hdr, text="DYNAMICS  ANALYZER  ",
                 font=("Consolas", 28, "bold"), fg=GREEN,
                 bg="#000d00").pack(side="left", padx=30, pady=10)
        tk.Label(hdr, text="MR. MOHAMED ELSAYED  |  01002789996",
                 font=("Consolas", 28, "bold"), fg=GREEN,
                 bg="#000d00").pack(side="right", padx=30)

        sep = tk.Canvas(self.root, height=2, bg=BG, highlightthickness=0)
        sep.pack(fill="x")
        sep.create_line(0, 1, 3000, 1, fill=GREEN, width=2)

        main = tk.Frame(self.root, bg=BG)
        main.pack(fill="both", expand=True)

        left = tk.Frame(main, bg=PANEL, width=520)
        left.pack(side="left", fill="y", padx=(6, 0), pady=6)
        left.pack_propagate(False)

        right = tk.Frame(main, bg=BG)
        right.pack(side="right", fill="both", expand=True, padx=6, pady=6)

        self._build_left(left)
        self._build_right(right)

    # ─────────────────────────────────────────────────────────────
    def _build_left(self, parent):

        def sec(text, color=AMBER):
            f = tk.Frame(parent, bg=PANEL)
            f.pack(fill="x", padx=10, pady=(10, 2))
            tk.Label(f, text=f"  {text}", font=F_LABEL,
                     fg=color, bg=PANEL).pack(side="left")
            tk.Canvas(f, height=1, bg=BORDER2,
                      highlightthickness=0).pack(
                side="left", fill="x", expand=True, padx=(8, 0))

        sec(" الأجسام نوع ", GREEN)
        nf = tk.Frame(parent, bg=PANEL)
        nf.pack(fill="x", padx=14, pady=4)
        self.names = {}
        for col, (k, default, color) in enumerate([
            ("A", "Launcherمطلق", GREEN),
            ("B", "Missileصاروخ",  AMBER),
            ("C", "Targetالهدف",   RED),
        ]):
            cc = tk.Frame(nf, bg=PANEL2,
                          highlightbackground=color, highlightthickness=1)
            cc.grid(row=0, column=col, padx=4, sticky="ew")
            nf.columnconfigure(col, weight=1)
            tk.Label(cc, text=f" {k} ", font=F_LABEL,
                     fg=color, bg=PANEL2).pack(side="left")
            e = tk.Entry(cc, width=10, font=F_INPUT, fg=color, bg=BG,
                         insertbackground=color, relief="flat", bd=3)
            e.insert(0, default)
            e.pack(side="left", fill="x", expand=True)
            self.names[k.lower()] = e

        sec("المتغيرات والوحدات", AMBER)
        self.inputs     = {}
        self.units      = {}
        self.solve_btns = {}

        fields = [
            ("Va", "سرعة المطلق",   "va",   ["km/h", "m/s"], GREEN),
            ("Vb", "سرعة الصاروخ",  "vb",   ["km/h", "m/s"], AMBER),
            ("Vc", "سرعة الهدف",    "vc",   ["km/h", "m/s"], RED),
            ("D",  "المسافة",       "dist", ["km", "m", "cm"], CYAN),
            ("T",  "الزمن",         "time", ["hours", "minutes", "seconds"], PINK),
        ]

        pf = tk.Frame(parent, bg=PANEL)
        pf.pack(fill="x", padx=10)
        for sym, label, key, units, color in fields:
            row = tk.Frame(pf, bg=PANEL, pady=3)
            row.pack(fill="x")
            tk.Label(row, text=sym, width=3,
                     font=("Consolas", 16, "bold"),
                     fg=color, bg=PANEL, anchor="e").pack(side="left")
            tk.Label(row, text=label, width=12, font=F_LABEL,
                     fg=DIM, bg=PANEL, anchor="w").pack(
                side="left", padx=(4, 0))
            e = tk.Entry(row, width=12, font=F_INPUT,
                         fg=GREEN2, bg=BG, insertbackground=GREEN,
                         relief="flat", highlightthickness=1,
                         highlightbackground=BORDER2, highlightcolor=GREEN)
            e.pack(side="left", padx=6)
            self.inputs[key] = e

            u_var = tk.StringVar(value=units[0])
            cb = ttk.Combobox(row, values=units, textvariable=u_var,
                              width=10, state="readonly", font=F_SMALL)
            cb.pack(side="left", padx=4)
            self.units[key] = u_var

            sb = tk.Button(row, text="?", width=3, font=F_BTN,
                           fg=DIM2, bg=BORDER, bd=0, cursor="hand2",
                           command=lambda k=key: self._toggle_solve(k))
            sb.pack(side="left", padx=4)
            self.solve_btns[key] = sb

        sec("اتجاه الحركة", CYAN)
        df = tk.Frame(parent, bg=PANEL)
        df.pack(fill="x", padx=14, pady=4)
        for txt, val, color in [
            ("<-  ->  متقابلان (Toward)", "toward", CYAN),
            ("->  ->  نفس الاتجاه (Same)", "same",  AMBER),
        ]:
            rb = tk.Radiobutton(
                df, text=txt, variable=self.direction,
                value=val, font=F_LABEL, fg=color, bg=PANEL,
                selectcolor=BG, activebackground=PANEL,
                activeforeground=color, cursor="hand2")
            rb.pack(anchor="w", padx=10, pady=2)

        sec("التحكم", WHITE)
        bf = tk.Frame(parent, bg=PANEL)
        bf.pack(fill="x", padx=14, pady=6)
        for txt, fg, cmd in [
            ("  احسب",    GREEN, self.calculate),
            ("  محاكاة", CYAN,  self.simulate),
            ("  اعادة",   RED,   self.reset_all),
        ]:
            b = tk.Button(bf, text=txt, font=F_BTN, fg=fg, bg=BG,
                          activeforeground=fg, activebackground=PANEL2,
                          bd=1, relief="solid", cursor="hand2",
                          highlightbackground=fg, highlightthickness=1,
                          padx=14, pady=6, command=cmd)
            b.pack(side="left", expand=True, fill="x", padx=4)

    # ─────────────────────────────────────────────────────────────
    def _build_right(self, parent):
        sf = tk.Frame(parent, bg=PANEL,
                      highlightbackground=BORDER2, highlightthickness=1)
        sf.pack(fill="x", pady=(0, 6))
        tk.Label(sf, text="  الحل خطوات   /  Solution Steps ",
                 font=F_LABEL, fg=AMBER, bg=PANEL).pack(
            anchor="w", padx=10, pady=(6, 0))

        self.steps = tk.Text(
            sf, height=12, font=F_STEP, bg=BG, fg=GREEN,
            insertbackground=GREEN, relief="flat",
            padx=14, pady=10, wrap="word", state="disabled")
        sb = tk.Scrollbar(sf, command=self.steps.yview, bg=PANEL)
        self.steps.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.steps.pack(fill="x")

        self.steps.tag_configure("head",
                                 foreground=AMBER,
                                 font=("Consolas", 13, "bold"))
        self.steps.tag_configure("val",
                                 foreground=GREEN2,
                                 font=("Consolas", 13, "bold"))
        self.steps.tag_configure("frac",
                                 foreground=CYAN2,
                                 font=("Consolas", 16, "bold"))
        self.steps.tag_configure("dec",
                                 foreground=AMBER2,
                                 font=("Consolas", 16, "bold"))
        self.steps.tag_configure("result",
                                 foreground=CYAN,
                                 font=("Consolas", 17, "bold"))
        self.steps.tag_configure("impact",
                                 foreground=PINK,
                                 font=("Consolas", 13))
        self.steps.tag_configure("err",
                                 foreground=RED,
                                 font=("Consolas", 13, "bold"))

        cf = tk.Frame(parent, bg=BG,
                      highlightbackground=BORDER2, highlightthickness=1)
        cf.pack(fill="both", expand=True)
        self.canvas = tk.Canvas(cf, bg=BG, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda e: self._draw_idle())

    # ─────────────────────────────────────────────────────────────
    def _toggle_solve(self, key):
        prev = self.solve_key
        for k, b in self.solve_btns.items():
            b.configure(fg=DIM2, bg=BORDER, relief="flat")
        self.solve_key = None if prev == key else key
        if self.solve_key:
            self.solve_btns[self.solve_key].configure(
                fg=RED, bg=PANEL2, relief="solid")

    @staticmethod
    def _to_base(val, unit):
        if unit == "m/s":      return val * 3.6
        if unit == "m":        return val / 1000
        if unit == "cm":       return val / 100000
        if unit == "minutes":  return val / 60
        if unit == "seconds":  return val / 3600
        return val

    @staticmethod
    def _from_base(val, unit):
        if unit == "m/s":      return val / 3.6
        if unit == "m":        return val * 1000
        if unit == "cm":       return val * 100000
        if unit == "minutes":  return val * 60
        if unit == "seconds":  return val * 3600
        return val

    # ─────────────────────────────────────────────────────────────
    def _write(self, text, tag=None):
        self.steps.configure(state="normal")
        if tag:
            self.steps.insert("end", text, tag)
        else:
            self.steps.insert("end", text)
        self.steps.configure(state="disabled")
        self.steps.see("end")

    def _clear_steps(self):
        self.steps.configure(state="normal")
        self.steps.delete("1.0", "end")
        self.steps.configure(state="disabled")

    def _write_result_line(self, label, val, unit):
        frac, dec = fmt_both(val, 6)
        self._write(f"\n  {label}  =  ", "head")
        self._write(f" {frac} ", "frac")
        self._write("  =  ")
        self._write(f" {dec} ", "dec")
        self._write(f"  {unit}\n")

    # ─────────────────────────────────────────────────────────────
    def calculate(self):
        if not self.solve_key:
            messagebox.showwarning("تنبيه", "اختر المجهول اولا — اضغط زر ?")
            return

        keys = ["va", "vb", "vc", "dist", "time"]
        vals = {}

        self._clear_steps()
        self._write("=" * 44 + "\n", "head")
        self._write("[ 1 ]  تحويل الوحدات  ->  km , h\n", "head")

        for k in keys:
            if k == self.solve_key:
                continue
            raw = self.inputs[k].get().strip()
            if not raw:
                messagebox.showerror("خطأ", f"بيانات ناقصة: {k}")
                return
            try:
                num = float(Fraction(raw))
            except Exception:
                messagebox.showerror("خطأ", f"قيمة غير صحيحة في {k}: {raw}")
                return
            unit = self.units[k].get()
            base = self._to_base(num, unit)
            vals[k] = base
            bf, bd = fmt_both(base, 6)
            self._write(f"  {k.upper():5s}  {raw:>10} {unit:<12}->  ", "val")
            self._write(f"{bf}", "frac")
            self._write("  =  ")
            self._write(f"{bd}", "dec")
            self._write("  (base)\n")

        va   = vals.get("va",   0)
        vb   = vals.get("vb",   0)
        vc   = vals.get("vc",   0)
        vp   = va + vb
        mode = self.direction.get()

        self._write("\n[ 2 ]المنطلق الصاروخ سرعه Vp=Va+Vb & V_rel=Vpc=Vp-Vc للهدف بالنسبه الصاروخ سرعه  \n", "head")
        fvp_f, fvp_d = fmt_both(vp)
        fva_f, _     = fmt_both(va)
        fvb_f, _     = fmt_both(vb)
        self._write(f"  Vp = Va + Vb = {fva_f} + {fvb_f}  =  ", "val")
        self._write(f" {fvp_f} ", "frac")
        self._write("  =  ")
        self._write(f" {fvp_d} km/h\n", "dec")

        if mode == "toward":
            v_rel = vp + vc
            op = "+"
        else:
            v_rel = vp - vc
            op = "-"

        fvc_f, _ = fmt_both(vc)
        fvr_f, fvr_d = fmt_both(v_rel)
        self._write(f"  V_rel = Vp {op} Vc = {fvp_f} {op} {fvc_f}  =  ", "val")
        self._write(f" {fvr_f} ", "frac")
        self._write("  =  ")
        self._write(f" {fvr_d} km/h\n", "dec")

        if v_rel <= 0 and mode == "same":
            self._write("\n  !!  الصاروخ ابطأ من الهدف!\n", "err")
            return

        uk = self.solve_key
        res_base = 0.0
        if   uk == "time": res_base = vals["dist"] / v_rel
        elif uk == "dist": res_base = v_rel * vals["time"]
        elif uk == "vc":
            res_base = (vals["dist"] / vals["time"] - vp) \
                       if mode == "toward" \
                       else (vp - vals["dist"] / vals["time"])
        elif uk == "vb":
            core = vals["dist"] / vals["time"]
            res_base = (core - vc - va) if mode == "toward" \
                       else (core + vc - va)
        elif uk == "va":
            core = vals["dist"] / vals["time"]
            res_base = (core - vc - vb) if mode == "toward" \
                       else (core + vc - vb)

        out_unit   = self.units[uk].get()
        final_res  = self._from_base(res_base, out_unit)
        t_final    = res_base if uk == "time"  else vals.get("time", 0)
        dist_final = res_base if uk == "dist"  else vals.get("dist", 0)
        vc_final   = res_base if uk == "vc"    else vals.get("vc",   vc)

        sym = {"va": "Va", "vb": "Vb", "vc": "Vc", "dist": "D", "time": "T"}

        self._write("\n" + "=" * 44 + "\n", "head")
        self._write("[ 3 ]  النتائج ملخص \n", "head")
        self._write_result_line(sym[uk], final_res, out_unit)

        # Vp label in result
        vp_f, vp_d = fmt_both(vp)
        self._write("\n  (Vp)  =  ", "val")
        self._write(f" {vp_f} ", "frac")
        self._write("  =  ")
        self._write(f" {vp_d} km/h\n", "dec")

        # V_rel label
        vr_f, vr_d = fmt_both(v_rel)
        self._write(f"  (V_rel=Vpc)  =  ", "val")
        self._write(f" {vr_f} ", "frac")
        self._write("  =  ")
        self._write(f" {vr_d} km/h\n", "dec")

        impact_km = vp * t_final
        fi_f, fi_d = fmt_both(impact_km)
        self._write("\n الهدف إصابه حتى إطلاقه  لحظه من الصاروخ قطعها التى المسافة   =  ", "impact")
        self._write(f" {fi_f} ", "frac")
        self._write("  =  ")
        self._write(f" {fi_d} km", "dec")
        self._write("  \n", "impact")
        self._write("=" * 44 + "\n", "head")

        self.sim_data = {
            "va": va, "vb": vb, "vc": vc_final,
            "vp": vp, "v_rel": v_rel,
            "dist": dist_final, "time": t_final,
            "mode": mode,
        }

    # ─────────────────────────────────────────────────────────────
    def simulate(self):
        if not self.sim_data:
            messagebox.showinfo("تنبيه", "احسب اولا!")
            return
        if self._sim_after:
            self.root.after_cancel(self._sim_after)
            self._sim_after = None
        if self.sim_data["mode"] == "toward":
            self._simulate_toward(self.sim_data)
        else:
            self._simulate_same(self.sim_data)

    # ═══════════════════════════════════════════════════════════════
    #   TOWARD  (missile launches from launcher, flies to target)
    # ═══════════════════════════════════════════════════════════════
    def _simulate_toward(self, d):
        c   = self.canvas
        cw  = c.winfo_width()
        ch  = c.winfo_height()
        gY  = ch - 80

        total_frames = 240
        scale    = (cw * 0.38) / max(d["vp"] * d["time"],
                                     d["vc"] * d["time"], 0.1)
        impact_x = cw / 2
        start_A  = impact_x - d["vp"] * d["time"] * scale
        start_C  = impact_x + d["vc"] * d["time"] * scale

        LAUNCH_F = 22   # missile stays on launcher for this many frames
        frame    = [0]
        trail_x  = []

        def step():
            f    = frame[0]
            prog = f / total_frames
            t    = prog * d["time"]

            c.delete("all")
            self._draw_ground(c, cw, gY)

            xA = start_A + d["va"] * t * scale
            xB = start_A + d["vp"] * t * scale
            xC = start_C - d["vc"] * t * scale

            # missile sits on launcher before launch
            missile_on_pad = f < LAUNCH_F
            if missile_on_pad:
                xB = xA + 46   # tip of barrel

            # launch flash
            if f == LAUNCH_F:
                for r in [44, 28, 14]:
                    fc = AMBER2 if r > 22 else WHITE
                    c.create_oval(xA + 46 - r // 3, gY - 21 - r,
                                  xA + 46 + r // 3, gY - 21 + r // 4,
                                  fill=fc, outline="")

            # missile trail (horizontal, same y-level as side missile)
            if not missile_on_pad:
                trail_x.append(xB)
                if len(trail_x) > 90:
                    trail_x.pop(0)
                n = len(trail_x)
                for i, tx in enumerate(trail_x):
                    ratio = i / max(n, 1)
                    rc    = int(255 * ratio)
                    gc    = int(80  * ratio * 0.3)
                    col   = f"#{rc:02x}{gc:02x}00"
                    ww    = max(1, int(2 + 7 * (1 - ratio)))
                    c.create_line(tx - 1, gY - 21, tx, gY - 21,
                                  fill=col, width=ww, capstyle="round")

            # gap indicator
            gap = max(0.0, xC - xB)
            if gap > 10 and not missile_on_pad:
                mid = (xB + xC) / 2
                c.create_line(xB + 40, gY - 62, xC - 32, gY - 62,
                              fill=DIM, width=1, arrow="both")
                gf, gd = fmt_both(gap / scale, 3)
                c.create_text(mid, gY - 74,
                              text=f"{gf} = {gd} km",
                              font=F_SMALL, fill=CYAN, anchor="s")

            # draw objects — horizontal missile in toward mode too
            self._draw_launcher(c, xA, gY)
            if missile_on_pad:
                self._draw_missile_on_barrel(c, xA, gY)
            else:
                self._draw_missile_side(c, xB, gY)
            self._draw_target_toward(c, xC, gY)

            self._hud(c, cw, ch, d, t, prog)

            if f >= total_frames:
                self._draw_explosion(c, impact_x, gY)
                return

            frame[0] += 1
            self._sim_after = self.root.after(16, step)

        step()

    # ═══════════════════════════════════════════════════════════════
    #   SAME-DIRECTION  (missile launches from pad, chases target)
    # ═══════════════════════════════════════════════════════════════
    def _simulate_same(self, d):
        c   = self.canvas
        cw  = c.winfo_width()
        ch  = c.winfo_height()
        gY  = ch - 90

        total_frames = 300
        missile_km   = d["vp"] * d["time"]
        scale        = (cw * 0.72) / max(missile_km, 0.1)

        START_A = int(cw * 0.06)
        START_C = START_A + d["dist"] * scale

        LAUNCH_F = 28
        frame    = [0]
        trail_m  = []
        trail_c  = []

        def step():
            f    = frame[0]
            prog = f / total_frames
            t    = prog * d["time"]

            c.delete("all")
            self._draw_ground_road(c, cw, gY, f)

            xA = START_A
            xB = START_A + d["vp"] * t * scale
            xC = START_C + d["vc"] * t * scale

            missile_on_pad = f < LAUNCH_F
            if missile_on_pad:
                xB = xA + 46   # tip of barrel

            # launch flash
            if f == LAUNCH_F:
                for r in [44, 28, 14]:
                    fc = AMBER2 if r > 22 else WHITE
                    c.create_oval(xA + 46 - r // 3, gY - 21 - r,
                                  xA + 46 + r // 3, gY - 21 + r // 4,
                                  fill=fc, outline="")

            # missile fire trail
            if not missile_on_pad:
                trail_m.append(xB)
                if len(trail_m) > 80:
                    trail_m.pop(0)
                n = len(trail_m)
                for i, tx in enumerate(trail_m):
                    ratio = i / max(n, 1)
                    rc    = int(255 * ratio)
                    gc    = int(60  * ratio * 0.3)
                    col   = f"#{rc:02x}{gc:02x}00"
                    ww    = max(1, int(2 + 8 * (1 - ratio)))
                    c.create_line(tx - 1, gY - 21, tx, gY - 21,
                                  fill=col, width=ww, capstyle="round")

            # target trail
            trail_c.append(xC)
            if len(trail_c) > 24:
                trail_c.pop(0)
            nc = len(trail_c)
            for i, tx in enumerate(trail_c):
                ratio = i / max(nc, 1)
                rc    = int(100 * ratio)
                col   = f"#{rc:02x}0000"
                c.create_line(tx - 1, gY - 18, tx, gY - 18,
                              fill=col, width=4, capstyle="round")

            # speed blur lines
            if d["vp"] > 10 and not missile_on_pad:
                for i in range(22):
                    sx   = int((xB - 40 + i * 38 - f * 10) % (cw + 300))
                    llen = int(14 + i * 6)
                    c.create_line(sx, gY - 38 - i * 5,
                                  sx + llen, gY - 38 - i * 5,
                                  fill=DIM2, width=1)

            # gap indicator
            gap_km = max(0.0, (xC - xB) / scale)
            if xC > xB + 16 and not missile_on_pad:
                mid = (xB + xC) / 2
                c.create_line(xB + 38, gY - 62, xC - 46, gY - 62,
                              fill=CYAN, width=1, dash=(5, 4), arrow="both")
                gf, gd = fmt_both(gap_km, 3)
                c.create_text(mid, gY - 74,
                              text=f"Gap: {gf} = {gd} km",
                              font=F_LABEL, fill=CYAN, anchor="s")
            elif xC <= xB + 16 and f < total_frames and not missile_on_pad:
                frame[0] = total_frames

            # speedometers (moved left to avoid overlap with name card)
            self._draw_speedometer(c, cw - 420, 95,
                                   d["vp"], max(d["vp"], d["vc"]) * 1.2,
                                   GREEN, "Vp")
            self._draw_speedometer(c, cw - 310,  95,
                                   d["vc"], max(d["vp"], d["vc"]) * 1.2,
                                   RED, "Vc")

            # draw objects
            self._draw_launcher(c, xA, gY)
            if missile_on_pad:
                self._draw_missile_on_barrel(c, xA, gY)
            else:
                self._draw_missile_side(c, xB, gY)
            self._draw_target_same(c, xC, gY)

            self._hud(c, cw, ch, d, t, prog)

            if f >= total_frames:
                ix = (xB + xC) / 2
                ef = f - total_frames
                self._draw_explosion_big(c, ix, gY, ef)
                if ef < 48:
                    frame[0] += 1
                    self._sim_after = self.root.after(16, step)
                return

            frame[0] += 1
            self._sim_after = self.root.after(16, step)

        step()

    # ─────────────────────────────────────────────────────────────
    #   Draw helpers
    # ─────────────────────────────────────────────────────────────
    def _draw_idle(self):
        c  = self.canvas
        c.delete("all")
        cw = c.winfo_width()
        ch = c.winfo_height()
        if cw < 10:
            return
        gY = ch - 80
        self._draw_ground(c, cw, gY)
        c.create_text(cw // 2, ch // 2,
                      text="[ SIM STANDBY  --  احسب ثم اضغط محاكاة ]",
                      font=("Consolas", 16), fill=BORDER2, anchor="center")

    def _draw_ground(self, c, cw, gY):
        c.create_rectangle(0, gY, cw, gY + 100,
                           fill="#040a04", outline="")
        c.create_line(0, gY, cw, gY, fill=GREEN, width=2)
        c.create_line(0, gY + 1, cw, gY + 1, fill=DIM2, width=4)
        for x in range(0, cw, 60):
            c.create_rectangle(x, gY + 8, x + 32, gY + 12,
                               fill=DIM, outline="")

    def _draw_ground_road(self, c, cw, gY, frame):
        c.create_rectangle(0, gY - 10, cw, gY + 100,
                           fill="#040a04", outline="")
        c.create_line(0, gY, cw, gY, fill=GREEN, width=2)
        offset = (frame * 12) % 80
        for x in range(-80, cw + 80, 80):
            cx = x - offset
            c.create_rectangle(cx, gY + 10, cx + 44, gY + 14,
                               fill=DIM2, outline="")

    def _draw_launcher(self, c, x, gY):
        # body
        c.create_rectangle(x - 28, gY - 38, x + 28, gY,
                           fill="#003300", outline=GREEN, width=2)
        # barrel pointing right
        c.create_rectangle(x + 12, gY - 44, x + 48, gY - 30,
                           fill="#005500", outline=GREEN2, width=1)
        c.create_rectangle(x + 46, gY - 43, x + 50, gY - 31,
                           fill=AMBER2, outline="")
        # wheels
        for wx in [x - 18, x + 18]:
            c.create_oval(wx - 10, gY - 14, wx + 10, gY + 6,
                          fill="#112211", outline=GREEN, width=2)
        c.create_text(x, gY - 54, text="A", font=F_LABEL, fill=GREEN)

    def _draw_missile_on_barrel(self, c, x, gY):
        """Small missile resting on the launcher barrel before fire"""
        bx = x + 50   # barrel tip x
        by = gY - 37  # barrel y center
        c.create_oval(bx, by - 8, bx + 20, by + 8,
                      fill=AMBER, outline=AMBER2, width=1)
        c.create_polygon(bx + 20, by, bx + 30, by - 5, bx + 30, by + 5,
                         fill=AMBER2, outline=AMBER)

    def _draw_missile_vert(self, c, x, gY):
        """Horizontal missile for toward mode"""
        c.create_rectangle(x - 10, gY - 36, x + 10, gY - 10,
                      fill=AMBER, outline=AMBER2, width=2)
        c.create_polygon(x, gY - 54, x - 9, gY - 36, x + 9, gY - 36,
                         fill=AMBER2, outline=AMBER)
        c.create_polygon(x - 6, gY - 10, x + 6, gY - 10,
                         x + 3, gY + 10, x, gY + 20, x - 3, gY + 10,
                         fill="#ff5500", outline="")
        c.create_polygon(x - 3, gY - 10, x + 3, gY - 10,
                         x, gY + 16, fill="#ffff00", outline="")
        c.create_text(x, gY - 66, text="B", font=F_LABEL, fill=AMBER)

    def _draw_missile_side(self, c, x, gY):
        """Horizontal missile for same-direction mode"""
        c.create_rectangle(x - 42, gY - 30, x + 14, gY - 12,
                           fill="#cc7700", outline=AMBER2, width=2)
        c.create_polygon(x + 14, gY - 30, x + 14, gY - 12,
                         x + 38, gY - 21,
                         fill=AMBER2, outline=AMBER)
        c.create_polygon(x - 42, gY - 12, x - 28, gY + 2,
                         x - 22, gY - 12, fill=AMBER, outline="")
        c.create_polygon(x - 42, gY - 30, x - 28, gY - 44,
                         x - 22, gY - 30, fill=AMBER, outline="")
        c.create_polygon(x - 42, gY - 26, x - 42, gY - 16,
                         x - 70, gY - 21, fill="#ff6600", outline="")
        c.create_polygon(x - 42, gY - 24, x - 42, gY - 18,
                         x - 58, gY - 21, fill="#ffee00", outline="")
        c.create_text(x - 14, gY - 50, text="MISSILE B",
                      font=F_MONO, fill=AMBER)

    def _draw_target_toward(self, c, x, gY):
        c.create_rectangle(x - 30, gY - 44, x + 30, gY,
                           fill="#330000", outline=RED, width=2)
        c.create_rectangle(x - 14, gY - 64, x + 14, gY - 44,
                           fill="#220000", outline=RED2, width=1)
        for wx in [x - 18, x + 18]:
            c.create_oval(wx - 10, gY - 14, wx + 10, gY + 6,
                          fill="#1a0000", outline=RED, width=2)
        c.create_text(x, gY - 76, text="C", font=F_LABEL, fill=RED)

    def _draw_target_same(self, c, x, gY):
        c.create_rectangle(x - 44, gY - 36, x + 44, gY,
                           fill="#330000", outline=RED, width=2)
        c.create_rectangle(x - 22, gY - 56, x + 22, gY - 36,
                           fill="#220000", outline=RED2, width=1)
        c.create_rectangle(x - 16, gY - 52, x - 4,  gY - 40,
                           fill="#550000", outline=RED, width=1)
        c.create_rectangle(x + 4,  gY - 52, x + 16, gY - 40,
                           fill="#550000", outline=RED, width=1)
        for wx in [x - 26, x + 26]:
            c.create_oval(wx - 12, gY - 14, wx + 12, gY + 8,
                          fill="#1a0000", outline=RED, width=2)
        c.create_polygon(x - 44, gY - 12, x - 44, gY - 6,
                         x - 58, gY - 9, fill=DIM2, outline="")
        c.create_text(x, gY - 68, text="TARGET C", font=F_MONO, fill=RED)

    def _draw_explosion(self, c, cx, gY):
        for r, col in [(90, "#ff4400"), (64, "#ff8800"),
                       (40, "#ffcc00"), (20, "#ffffff")]:
            c.create_oval(cx - r, gY - 100 - r // 2,
                          cx + r, gY - 100 + r // 2,
                          fill=col, outline="")
        c.create_text(cx, gY - 160,
                      text=" محمد سيدنا على وبارك وسلم صلى اللهم ", font=("Consolas", 28, "bold"), fill=GREEN)

    def _draw_explosion_big(self, c, cx, gY, ef):
        rings = [
            (min(ef * 4, 110), "#ff3300"),
            (min(ef * 3,  80), "#ff8800"),
            (min(ef * 2,  54), "#ffcc00"),
            (min(ef,      26), "#ffffff"),
        ]
        for r, col in rings:
            c.create_oval(cx - r, gY - 66 - r,
                          cx + r, gY - 66 + r // 2,
                          fill=col, outline="")
        if ef < 40:
            c.create_text(cx, gY - 210,
                          text="",
                          font=("Consolas", 28, "bold"), fill=RED)
            c.create_text(cx, gY - 150,
                          text="",
                          font=("Consolas", 28, "bold"), fill=RED)

    def _draw_speedometer(self, c, cx, cy, speed, max_spd, color, label):
        r = 42
        c.create_arc(cx - r, cy - r, cx + r, cy + r,
                     start=220, extent=-240,
                     outline=DIM2, style="arc", width=7)
        ext = -240 * min(speed / max(max_spd, 1), 1)
        c.create_arc(cx - r, cy - r, cx + r, cy + r,
                     start=220, extent=ext,
                     outline=color, style="arc", width=7)
        c.create_text(cx, cy + 4,  text=f"{speed:.0f}",
                      font=F_MONO, fill=color)
        c.create_text(cx, cy + 20, text=label,
                      font=F_SMALL, fill=DIM)
        c.create_text(cx, cy - r - 10, text="km/h",
                      font=F_SMALL, fill=DIM)

    def _hud(self, c, cw, ch, d, t, prog):
        pw = int((cw - 40) * prog)
        c.create_rectangle(20, ch - 22, cw - 20, ch - 10,
                           fill=PANEL2, outline=BORDER2)
        c.create_rectangle(20, ch - 22, 20 + pw, ch - 10,
                           fill=GREEN, outline="")
        elapsed = t * 60 if d["time"] < 0.5 else t
        unit    = "min" if d["time"] < 0.5 else "h"
        tf, td  = fmt_both(elapsed, 3)
        info = (f"  Vp(صاروخ)={d['vp']:.1f}  "
                f"Vc(هدف)={d['vc']:.1f}  "
                f"V_rel(نسبية)={d['v_rel']:.1f} km/h   "
                f"t = {tf} = {td} {unit}")
        c.create_text(20, ch - 34, text=info,
                      font=F_SMALL, fill=DIM, anchor="w")

        # ── اسم المعلم ثابت في الزاوية العلوية اليمنى ──
        # صندوق خلفية
        c.create_rectangle(cw - 340, 8, cw - 8, 64,
                           fill="#000d00", outline=GREEN, width=1)
        c.create_text(cw - 174, 26,
                      text="MR. MOHAMED ELSAYED",
                      font=("Consolas", 13, "bold"),
                      fill=GREEN, anchor="center")
        c.create_text(cw - 174, 48,
                      text="01002789996",
                      font=("Consolas", 12, "bold"),
                      fill=AMBER, anchor="center")

    # ─────────────────────────────────────────────────────────────
    def reset_all(self):
        if self._sim_after:
            self.root.after_cancel(self._sim_after)
            self._sim_after = None
        for e in self.inputs.values():
            e.delete(0, "end")
        for k, b in self.solve_btns.items():
            b.configure(fg=DIM2, bg=BORDER, relief="flat")
        self.solve_key = None
        self.sim_data  = None
        self._clear_steps()
        self._write("[ جاهز -- اختر المجهول وادخل القيم ]\n", "head")
        self.canvas.delete("all")
        self._draw_idle()


# ─── Entry ───────────────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()

    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure("TCombobox",
                    fieldbackground=BG, background=PANEL,
                    foreground=CYAN, arrowcolor=CYAN,
                    selectbackground=PANEL2, selectforeground=CYAN,
                    font=("Consolas", 11))

    app = DynamicsV7(root)
    root.mainloop()
