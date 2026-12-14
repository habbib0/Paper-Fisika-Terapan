"""
Simulasi Torsi pada Kunci (2D) - TANPA matplotlib
Rumus: torsi = r x F x sin(theta)

Hanya memakai library bawaan Python (tkinter dan math),
jadi TIDAK perlu pip install apa pun. Cukup jalankan file ini.
"""

import math
import tkinter as tk

# ------------------------------------------------------------------
# DATA SIMULASI (silakan ubah di sini)
# ------------------------------------------------------------------
# Simulasi 1: variasi panjang kunci (gaya tetap 20 N, sudut 90 derajat)
panjang_cm = [5, 10, 15, 20, 25, 30, 35, 40]
gaya_tetap = 20

# Simulasi 2: variasi besar gaya (panjang kunci tetap 0,20 m, sudut 90 derajat)
panjang_tetap = 0.20
daftar_gaya = [5, 10, 15, 20, 25, 30, 35, 40]

# Simulasi 3 (opsional): variasi sudut (r = 0,20 m, F = 20 N)
daftar_sudut = list(range(20, 91, 5))

# Nilai awal slider
NILAI_AWAL_R = panjang_tetap * 100   # cm
NILAI_AWAL_F = gaya_tetap            # N
NILAI_AWAL_T = 90                    # derajat


def hitung_torsi(r_meter, gaya_newton, sudut_derajat=90):
    """Menghitung torsi (Nm) dari panjang kunci (m), gaya (N), dan sudut (derajat)."""
    return r_meter * gaya_newton * math.sin(math.radians(sudut_derajat))


# ------------------------------------------------------------------
# TABEL DI TERMINAL
# ------------------------------------------------------------------
def simulasi_1():
    print("\n=== SIMULASI 1: Variasi Panjang Kunci (Gaya = 20 N) ===")
    print(f"{'No':<4}{'Panjang (cm)':>14}{'Panjang (m)':>14}{'Gaya (N)':>11}{'Torsi (Nm)':>13}")
    for i, cm in enumerate(panjang_cm, start=1):
        r = cm / 100
        print(f"{i:<4}{cm:>14}{r:>14.2f}{gaya_tetap:>11}{hitung_torsi(r, gaya_tetap):>13.2f}")


def simulasi_2():
    print("\n=== SIMULASI 2: Variasi Besar Gaya (Panjang Kunci = 0,20 m) ===")
    print(f"{'No':<4}{'Panjang (m)':>14}{'Gaya (N)':>11}{'Torsi (Nm)':>13}")
    for i, f in enumerate(daftar_gaya, start=1):
        print(f"{i:<4}{panjang_tetap:>14.2f}{f:>11}{hitung_torsi(panjang_tetap, f):>13.2f}")


def simulasi_3():
    print("\n=== SIMULASI 3: Variasi Sudut Gaya (r = 0,20 m, F = 20 N) ===")
    print(f"{'No':<4}{'Panjang (m)':>14}{'Gaya (N)':>11}{'Sudut':>8}{'Torsi (Nm)':>13}")
    for i, s in enumerate(daftar_sudut, start=1):
        t = hitung_torsi(panjang_tetap, gaya_tetap, s)
        print(f"{i:<4}{panjang_tetap:>14.2f}{gaya_tetap:>11}{str(s) + '°':>8}{t:>13.2f}")


# ------------------------------------------------------------------
# TAMPILAN
# ------------------------------------------------------------------
FONT = "Segoe UI"
BG = "#eef2f7"
PANEL = "#ffffff"
TEKS = "#1f2937"
TEKS2 = "#6b7280"
GRID = "#e5e7eb"
MERAH = "#e63946"
HIJAU = "#16a34a"
ABU = "#94a3b8"
UNGU = "#7c3aed"

MODE = {
    1: {"judul": "Simulasi 1: Variasi Panjang Kunci", "warna": "#2563eb", "terang": "#dbeafe",
        "xlabel": "Panjang kunci r (cm)", "xmin": 0, "xmax": 40, "xstep": 5,
        "titik": panjang_cm, "simbol": "r", "satuan": "cm"},
    2: {"judul": "Simulasi 2: Variasi Besar Gaya", "warna": "#16a34a", "terang": "#dcfce7",
        "xlabel": "Besar gaya F (N)", "xmin": 0, "xmax": 40, "xstep": 5,
        "titik": daftar_gaya, "simbol": "F", "satuan": "N"},
    3: {"judul": "Simulasi 3: Variasi Sudut Gaya", "warna": "#e11d48", "terang": "#ffe4e6",
        "xlabel": "Sudut gaya θ (derajat)", "xmin": 0, "xmax": 90, "xstep": 10,
        "titik": daftar_sudut, "simbol": "θ", "satuan": "°"},
}

KETERANGAN = {
    1: "Gaya dan sudut dibuat tetap, panjang kunci diubah. Semakin panjang kunci, "
       "semakin besar torsi (garis lurus: torsi sebanding dengan r).",
    2: "Panjang kunci dan sudut dibuat tetap, besar gaya diubah. Semakin besar gaya, "
       "semakin besar torsi (garis lurus: torsi sebanding dengan F).",
    3: "Panjang kunci dan gaya dibuat tetap, sudut diubah. Torsi terbesar saat gaya "
       "tegak lurus kunci (θ = 90°) dan nol saat gaya searah kunci (θ = 0°).",
}


def nice(nilai):
    """Membulatkan batas atas sumbu Y ke angka yang rapi."""
    if nilai <= 0:
        return 1.0
    mag = 10 ** math.floor(math.log10(nilai))
    for m in (1, 2, 2.5, 5, 10):
        if nilai <= m * mag:
            return m * mag
    return 10 * mag


class AplikasiTorsi:
    UKURAN = 500        # ukuran kanvas kunci (px)
    SKALA_R = 4.8       # px per cm
    SKALA_F = 1.35      # px per N
    TAU_MAKS = 16.0     # torsi maksimum untuk bar (0,40 m x 40 N)

    def __init__(self, root):
        self.root = root
        root.title("Simulasi Torsi pada Kunci (2D)")
        root.configure(bg=BG)
        root.resizable(False, False)

        self.mode = tk.IntVar(value=1)
        self.var_r = tk.DoubleVar(value=NILAI_AWAL_R)
        self.var_f = tk.DoubleVar(value=NILAI_AWAL_F)
        self.var_t = tk.DoubleVar(value=NILAI_AWAL_T)
        self.phi = 0.0          # sudut putar baut (derajat)
        self.main = False
        self.arah = -1

        self._bangun_ui()
        self.gambar_semua()

    # ---------------- nilai saat ini ----------------
    def r_cm(self):
        return self.var_r.get()

    def gaya(self):
        return self.var_f.get()

    def sudut(self):
        return self.var_t.get()

    def torsi_sekarang(self):
        return hitung_torsi(self.r_cm() / 100, self.gaya(), self.sudut())

    def torsi_mode(self, k, x):
        r, f, t = self.r_cm(), self.gaya(), self.sudut()
        if k == 1:
            r = x
        elif k == 2:
            f = x
        else:
            t = x
        return hitung_torsi(r / 100, f, t)

    def variabel_mode(self):
        k = self.mode.get()
        if k == 1:
            return self.var_r, 5, 40, 0.5
        if k == 2:
            return self.var_f, 5, 40, 0.5
        return self.var_t, 0, 90, 1

    # ---------------- susunan jendela ----------------
    def _bangun_ui(self):
        S = self.UKURAN
        kiri = tk.Frame(self.root, bg=BG)
        kiri.grid(row=0, column=0, padx=(14, 7), pady=14, sticky="n")
        kanan = tk.Frame(self.root, bg=BG)
        kanan.grid(row=0, column=1, padx=(7, 14), pady=14, sticky="n")

        tepi = dict(highlightthickness=1, highlightbackground="#d1d5db", bg=PANEL)
        self.cv_kunci = tk.Canvas(kiri, width=S, height=S, **tepi)
        self.cv_kunci.pack()
        self.cv_info = tk.Canvas(kiri, width=S, height=120, **tepi)
        self.cv_info.pack(pady=(8, 0))

        # baris tombol di atas grafik
        bar = tk.Frame(kanan, bg=BG)
        bar.pack(fill="x")
        for k in (1, 2, 3):
            tk.Radiobutton(bar, text=f"Simulasi {k}", variable=self.mode, value=k,
                           indicatoron=0, command=self.ganti_mode,
                           font=(FONT, 10, "bold"), padx=12, pady=6, bg="#e5e7eb",
                           fg=TEKS, selectcolor=MODE[k]["terang"], relief="flat",
                           bd=0).pack(side="left", padx=(0, 6))
        tk.Button(bar, text="↺ Reset", command=self.reset, font=(FONT, 10, "bold"),
                  padx=12, pady=5, bg="#e5e7eb", relief="flat").pack(side="right")
        self.tombol_main = tk.Button(bar, text="▶ Jalankan animasi", command=self.toggle,
                                     font=(FONT, 10, "bold"), padx=12, pady=5,
                                     bg="#2563eb", fg="white", activebackground="#1d4ed8",
                                     activeforeground="white", relief="flat")
        self.tombol_main.pack(side="right", padx=6)

        self.cv_grafik = tk.Canvas(kanan, width=620, height=320, **tepi)
        self.cv_grafik.pack(pady=8)

        # slider
        box = tk.Frame(kanan, bg=PANEL, highlightthickness=1, highlightbackground="#d1d5db")
        box.pack(fill="x")

        def slider(baris, teks, var, lo, hi, res, warna):
            tk.Label(box, text=teks, bg=PANEL, fg=warna, font=(FONT, 10, "bold"),
                     width=22, anchor="w").grid(row=baris, column=0, padx=10, pady=2)
            tk.Scale(box, from_=lo, to=hi, resolution=res, orient="horizontal",
                     variable=var, length=380, showvalue=True, bg=PANEL,
                     troughcolor="#e5e7eb", highlightthickness=0,
                     command=lambda v: self.gambar_semua()).grid(row=baris, column=1, padx=6)

        slider(0, "Panjang kunci r (cm)", self.var_r, 5, 40, 0.5, MODE[1]["warna"])
        slider(1, "Besar gaya F (N)", self.var_f, 5, 40, 0.5, MODE[2]["warna"])
        slider(2, "Sudut gaya θ (derajat)", self.var_t, 0, 90, 1, MODE[3]["warna"])

        self.lbl_rumus = tk.Label(kanan, bg=BG, fg=TEKS, font=(FONT, 12, "bold"), anchor="w")
        self.lbl_rumus.pack(fill="x", pady=(8, 0))
        self.lbl_ket = tk.Label(kanan, bg=BG, fg=TEKS2, font=(FONT, 9), anchor="w",
                                justify="left", wraplength=620)
        self.lbl_ket.pack(fill="x")

    # ---------------- kontrol ----------------
    def reset_nilai(self):
        self.var_r.set(NILAI_AWAL_R)
        self.var_f.set(NILAI_AWAL_F)
        self.var_t.set(NILAI_AWAL_T)

    def ganti_mode(self):
        self.reset_nilai()
        self.arah = -1
        self.gambar_semua()

    def reset(self):
        self.main = False
        self.tombol_main.config(text="▶ Jalankan animasi", bg="#2563eb", activebackground="#1d4ed8")
        self.phi = 0.0
        self.arah = -1
        self.reset_nilai()
        self.gambar_semua()

    def toggle(self):
        self.main = not self.main
        if self.main:
            self.tombol_main.config(text="⏸ Jeda", bg="#f59e0b", activebackground="#d97706")
            self._loop()
        else:
            self.tombol_main.config(text="▶ Jalankan animasi", bg="#2563eb",
                                    activebackground="#1d4ed8")

    def _loop(self):
        if not self.main:
            return
        var, lo, hi, step = self.variabel_mode()
        v = var.get() + self.arah * step
        if v >= hi:
            v, self.arah = hi, -1
        elif v <= lo:
            v, self.arah = lo, 1
        var.set(v)
        self.phi = (self.phi + self.torsi_sekarang() * 0.4) % 360
        self.gambar_semua()
        self.root.after(33, self._loop)

    # ---------------- menggambar ----------------
    def gambar_semua(self):
        r, f, t = self.r_cm(), self.gaya(), self.sudut()
        tau = self.torsi_sekarang()
        self.lbl_rumus.config(
            text=f"τ = r × F × sin θ = {r / 100:g} m × {f:g} N × sin({t:g}°) = {tau:.2f} Nm")
        self.lbl_ket.config(text=KETERANGAN[self.mode.get()])
        self.gambar_kunci()
        self.gambar_info()
        self.gambar_grafik()

    def gambar_kunci(self):
        c = self.cv_kunci
        c.delete("all")
        S = self.UKURAN
        cx = cy = S / 2
        r_cm, F, th = self.r_cm(), self.gaya(), self.sudut()
        phi = self.phi
        rp = r_cm * self.SKALA_R
        warna = MODE[self.mode.get()]["warna"]

        # latar berpetak
        for g in range(0, S + 1, 25):
            c.create_line(g, 0, g, S, fill="#f1f5f9")
            c.create_line(0, g, S, g, fill="#f1f5f9")

        def W(x, y):
            """Koordinat lokal kunci -> layar (kunci berputar sebesar phi)."""
            a = math.radians(phi)
            return (cx + x * math.cos(a) - y * math.sin(a),
                    cy - (x * math.sin(a) + y * math.cos(a)))

        def arah(sudut, panjang, x, y):
            a = math.radians(sudut)
            return (x + panjang * math.cos(a), y - panjang * math.sin(a))

        # lintasan ujung kunci
        c.create_oval(cx - rp, cy - rp, cx + rp, cy + rp, outline="#cbd5e1", dash=(4, 4))

        # piringan skala (diam) untuk melihat berapa baut sudah berputar
        c.create_oval(cx - 30, cy - 30, cx + 30, cy + 30, outline="#cbd5e1", width=2)
        for d in range(0, 360, 15):
            a = math.radians(d)
            r2 = 42 if d % 45 == 0 else 36
            c.create_line(cx + 30 * math.cos(a), cy - 30 * math.sin(a),
                          cx + r2 * math.cos(a), cy - r2 * math.sin(a), fill="#94a3b8", width=2)
        c.create_line(cx + 28, cy, cx + 50, cy, fill="#ef4444", width=3)

        # badan kunci
        tepi, isi = "#64748b", "#cbd5e1"
        c.create_polygon(*W(0, -9), *W(rp, -7), *W(rp, 7), *W(0, 9),
                         fill=isi, outline=tepi, width=2)
        tx, ty = W(rp, 0)
        c.create_oval(tx - 8, ty - 8, tx + 8, ty + 8, fill=isi, outline=tepi, width=2)
        c.create_oval(cx - 20, cy - 20, cx + 20, cy + 20, fill=isi, outline=tepi, width=2)

        # baut segi enam
        hexa = []
        for k in range(6):
            a = math.radians(k * 60)
            hexa.extend(W(11 * math.cos(a), 11 * math.sin(a)))
        c.create_polygon(*hexa, fill="#f59e0b", outline="#b45309", width=2)
        c.create_oval(cx - 3, cy - 3, cx + 3, cy + 3, fill="#b45309", outline="")

        # garis ukur panjang kunci r
        c.create_line(*W(0, -30), *W(rp, -30), arrow=tk.BOTH, fill="#475569", width=2)
        c.create_line(*W(0, -24), *W(0, -36), fill="#475569", width=2)
        c.create_line(*W(rp, -24), *W(rp, -36), fill="#475569", width=2)
        a360 = phi % 360
        sudut_teks = a360 if (a360 <= 90 or a360 >= 270) else a360 - 180
        lx, ly = W(rp / 2, -44)
        c.create_text(lx, ly, text=f"r = {r_cm:g} cm", angle=sudut_teks,
                      font=(FONT, 10, "bold"), fill="#475569")

        # ---- vektor gaya di ujung kunci ----
        sudut_total = phi + th
        Lf = F * self.SKALA_F
        Lper = F * math.sin(math.radians(th)) * self.SKALA_F
        Lpar = F * math.cos(math.radians(th)) * self.SKALA_F

        # garis perpanjangan kunci (acuan sudut)
        c.create_line(tx, ty, *arah(phi, 75, tx, ty), fill="#94a3b8", dash=(5, 4), width=2)

        # komponen sejajar (tidak memutar)
        if Lpar > 4:
            c.create_line(tx, ty, *arah(phi, Lpar, tx, ty), fill=ABU, width=3,
                          dash=(6, 3), arrow=tk.LAST, arrowshape=(10, 12, 4))
        # komponen tegak lurus (efektif)
        if Lper > 4:
            c.create_line(tx, ty, *arah(phi + 90, Lper, tx, ty), fill=HIJAU, width=8,
                          arrow=tk.LAST, arrowshape=(16, 18, 8), capstyle="round")
        # gaya total
        c.create_line(tx, ty, *arah(sudut_total, Lf, tx, ty), fill=MERAH, width=3,
                      arrow=tk.LAST, arrowshape=(13, 15, 5))

        # busur sudut theta
        if th > 1:
            c.create_arc(tx - 32, ty - 32, tx + 32, ty + 32, start=phi, extent=th,
                         style=tk.ARC, outline=UNGU, width=3)
            px_, py_ = arah(phi + th / 2, 50, tx, ty)
            c.create_text(px_, py_, text=f"θ={th:g}°", fill=UNGU, font=(FONT, 10, "bold"))

        # titik tangkap gaya
        c.create_oval(tx - 6, ty - 6, tx + 6, ty + 6, fill=MERAH, outline="white", width=2)

        # judul
        c.create_text(14, 14, anchor="nw", text="Tampak atas: kunci memutar baut",
                      font=(FONT, 11, "bold"), fill=TEKS)
        c.create_text(14, 34, anchor="nw", text=MODE[self.mode.get()]["judul"],
                      font=(FONT, 9), fill=warna)

    def gambar_info(self):
        c = self.cv_info
        c.delete("all")
        S = self.UKURAN
        F, th = self.gaya(), self.sudut()
        tau = self.torsi_sekarang()
        warna = MODE[self.mode.get()]["warna"]

        c.create_text(16, 20, anchor="w", text=f"Torsi τ = {tau:.2f} Nm",
                      font=(FONT, 15, "bold"), fill=warna)
        c.create_text(S - 16, 20, anchor="e", text=f"Sudut putar baut: {self.phi % 360:.0f}°",
                      font=(FONT, 10), fill=TEKS2)

        # bar torsi
        c.create_rectangle(16, 42, S - 16, 60, fill="#e5e7eb", outline="")
        lebar = (S - 32) * min(tau / self.TAU_MAKS, 1)
        if lebar > 0:
            c.create_rectangle(16, 42, 16 + lebar, 60, fill=warna, outline="")
        c.create_text(16, 70, anchor="w", text="0", font=(FONT, 8), fill=TEKS2)
        c.create_text(S - 16, 70, anchor="e", text=f"{self.TAU_MAKS:g} Nm", font=(FONT, 8), fill=TEKS2)

        # legenda
        efektif = F * math.sin(math.radians(th))
        sejajar = F * math.cos(math.radians(th))
        item = [(MERAH, f"Gaya F = {F:g} N"),
                (HIJAU, f"Efektif F·sinθ = {efektif:.1f} N"),
                (ABU, f"Sejajar F·cosθ = {sejajar:.1f} N")]
        for i, (w, teks) in enumerate(item):
            x = 16 + i * 160
            c.create_rectangle(x, 88, x + 12, 100, fill=w, outline="")
            c.create_text(x + 18, 94, anchor="w", text=teks, font=(FONT, 9), fill=TEKS)
        c.create_text(16, 112, anchor="w",
                      text="Hanya komponen tegak lurus kunci (hijau) yang memutar baut.",
                      font=(FONT, 8), fill=TEKS2)

    def gambar_grafik(self):
        c = self.cv_grafik
        c.delete("all")
        W_, H_ = 620, 320
        x0, y0, x1, y1 = 66, 56, 596, 262
        k = self.mode.get()
        m = MODE[k]
        r, F, t = self.r_cm(), self.gaya(), self.sudut()
        xmin, xmax = m["xmin"], m["xmax"]

        n = 120
        xs = [xmin + (xmax - xmin) * i / n for i in range(n + 1)]
        ys = [self.torsi_mode(k, x) for x in xs]
        ymax = nice(max(ys) * 1.15)

        def px(x):
            return x0 + (x - xmin) / (xmax - xmin) * (x1 - x0)

        def py(y):
            return y1 - y / ymax * (y1 - y0)

        # judul
        tetap = {1: f"F = {F:g} N, θ = {t:g}°",
                 2: f"r = {r:g} cm, θ = {t:g}°",
                 3: f"r = {r:g} cm, F = {F:g} N"}[k]
        c.create_text(W_ / 2, 16, text=m["judul"], font=(FONT, 13, "bold"), fill=TEKS)
        c.create_text(W_ / 2, 37, text=f"Nilai tetap: {tetap}", font=(FONT, 9), fill=TEKS2)

        # grid + label sumbu Y
        fmt = ".2f" if ymax < 2 else ".1f"
        for i in range(6):
            v = ymax * i / 5
            yy = py(v)
            c.create_line(x0, yy, x1, yy, fill="#cbd5e1" if i == 0 else GRID)
            c.create_text(x0 - 8, yy, anchor="e", text=format(v, fmt), font=(FONT, 9), fill=TEKS2)
        # grid + label sumbu X
        for v in range(xmin, xmax + 1, m["xstep"]):
            xx = px(v)
            c.create_line(xx, y0, xx, y1, fill=GRID)
            c.create_text(xx, y1 + 13, text=str(v), font=(FONT, 9), fill=TEKS2)
        c.create_text((x0 + x1) / 2, y1 + 40, text=m["xlabel"], font=(FONT, 10, "bold"), fill=TEKS)
        c.create_text(16, (y0 + y1) / 2, text="Torsi τ (Nm)", angle=90,
                      font=(FONT, 10, "bold"), fill=TEKS)

        # area di bawah kurva + kurva
        kurva = [(px(x), py(y)) for x, y in zip(xs, ys)]
        poligon = [(px(xs[0]), y1)] + kurva + [(px(xs[-1]), y1)]
        c.create_polygon(*[v for p in poligon for v in p], fill=m["terang"], outline="")
        c.create_line(*[v for p in kurva for v in p], fill=m["warna"], width=3)

        # titik data dari tabel
        for i, x in enumerate(m["titik"]):
            y = self.torsi_mode(k, x)
            xx, yy = px(x), py(y)
            c.create_oval(xx - 4, yy - 4, xx + 4, yy + 4, fill="white", outline=m["warna"], width=2)
            if k != 3 or i % 2 == 0 or i == len(m["titik"]) - 1:
                c.create_text(xx, yy - 13, text=f"{y:.2f}", font=(FONT, 8), fill=TEKS2)

        # penanda posisi slider saat ini
        var = {1: r, 2: F, 3: t}[k]
        xc = min(max(var, xmin), xmax)
        yc = self.torsi_mode(k, xc)
        mx, my = px(xc), py(yc)
        c.create_line(mx, my, mx, y1, fill=m["warna"], dash=(4, 3))
        c.create_line(mx, my, x0, my, fill=m["warna"], dash=(4, 3))
        c.create_oval(mx - 7, my - 7, mx + 7, my + 7, fill=m["warna"], outline="white", width=2)

        teks = f"{m['simbol']} = {xc:g} {m['satuan']}   →   τ = {yc:.2f} Nm"
        lebar = len(teks) * 6.6 + 18
        bx = min(max(mx, x0 + lebar / 2), x1 - lebar / 2)
        by = my - 26 if my - 26 > y0 - 6 else my + 26
        c.create_rectangle(bx - lebar / 2, by - 12, bx + lebar / 2, by + 12,
                           fill=m["warna"], outline="")
        c.create_text(bx, by, text=teks, font=(FONT, 9, "bold"), fill="white")


# ------------------------------------------------------------------
# PROGRAM UTAMA
# ------------------------------------------------------------------
if __name__ == "__main__":
    simulasi_1()
    simulasi_2()
    simulasi_3()

    root = tk.Tk()
    AplikasiTorsi(root)
    root.mainloop()
