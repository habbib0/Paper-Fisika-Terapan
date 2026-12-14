
import tkinter as tk
from tkinter import messagebox
import numpy as np
import csv
import time

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ==========================================
# KONFIGURASI WARNA
# ==========================================

BG = "#0f172a"
PANEL = "#1e293b"
CYAN = "#38bdf8"
WHITE = "#f8fafc"
GREEN = "#22c55e"
ORANGE = "#f59e0b"
GRID = "#334155"

# ==========================================
# WINDOW UTAMA
# ==========================================

root = tk.Tk()
root.title("TORRICELLI V3 | Fluid Mechanics Laboratory")
root.geometry("1200x720")
root.configure(bg=BG)

try:
    root.state("zoomed")
except tk.TclError:
    pass

root.minsize(900, 600)

running = False
current_time = 0.0
last_clock = time.perf_counter()
phase = 0.0

# ==========================================
# HEADER
# ==========================================

tk.Label(
    root,
    text="TORRICELLI FLUID LAB",
    font=("Segoe UI", 24, "bold"),
    bg=BG,
    fg=CYAN
).pack(pady=(8, 0))

tk.Label(
    root,
    text="Analisis Laju Pengosongan Tangki Air Berdasarkan Hukum Torricelli",
    font=("Segoe UI", 11),
    bg=BG,
    fg=WHITE
).pack(pady=(0, 8))

# ==========================================
# INPUT PARAMETER
# ==========================================

parameter_frame = tk.Frame(root, bg=PANEL)
parameter_frame.pack(fill="x", padx=12, pady=5)

entries = {}

parameters = [
    ("D", "Diameter tangki (cm)", 20),
    ("d", "Diameter lubang (mm)", 5),
    ("h", "Tinggi awal air (cm)", 30),
    ("Cd", "Koefisien debit", 0.62),
    ("g", "Gravitasi (m/s²)", 9.81)
]

for i, (key, label, value) in enumerate(parameters):

    parameter_frame.columnconfigure(i, weight=1)

    tk.Label(
        parameter_frame,
        text=label,
        bg=PANEL,
        fg=WHITE,
        font=("Segoe UI", 10)
    ).grid(row=0, column=i, padx=8, pady=(7, 2))

    entry = tk.Entry(
        parameter_frame,
        bg=GRID,
        fg=WHITE,
        insertbackground=WHITE,
        font=("Segoe UI", 12),
        justify="center",
        relief="flat",
        width=12
    )

    entry.insert(0, str(value))

    entry.grid(
        row=1,
        column=i,
        padx=8,
        pady=(0, 8),
        sticky="ew"
    )

    entries[key] = entry

# ==========================================
# TOMBOL KONTROL
# ==========================================

control = tk.Frame(root, bg=BG)
control.pack(fill="x", padx=12, pady=5)

def create_button(text, command, color):

    button = tk.Button(
        control,
        text=text,
        command=command,
        bg=color,
        fg=WHITE,
        activebackground=color,
        activeforeground=WHITE,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=15,
        pady=7
    )

    button.pack(side="left", padx=3)

    return button

# ==========================================
# KECEPATAN SIMULASI
# ==========================================

speed = tk.DoubleVar(value=20)

tk.Label(
    control,
    text="Kecepatan animasi:",
    bg=BG,
    fg=WHITE
).pack(side="left", padx=(15, 3))

tk.Scale(
    control,
    from_=1,
    to=100,
    orient="horizontal",
    variable=speed,
    bg=BG,
    fg=WHITE,
    highlightthickness=0,
    troughcolor=GRID,
    length=140
).pack(side="left")

# ==========================================
# STATUS SIMULASI
# ==========================================

status = tk.StringVar(value="READY")

tk.Label(
    root,
    textvariable=status,
    bg=PANEL,
    fg=CYAN,
    font=("Consolas", 11),
    pady=7
).pack(side="bottom", fill="x", padx=12, pady=8)

# ==========================================
# LAYOUT UTAMA
# ==========================================

main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True, padx=12, pady=5)

main.columnconfigure(0, weight=1)
main.columnconfigure(1, weight=1)
main.rowconfigure(0, weight=1)

left = tk.Frame(main, bg=PANEL)
left.grid(
    row=0, column=0,
    sticky="nsew",
    padx=(0, 6)
)

right = tk.Frame(main, bg=PANEL)
right.grid(
    row=0, column=1,
    sticky="nsew",
    padx=(6, 0)
)

# ==========================================
# SIMULASI TANDON AIR 2D
# ==========================================

tk.Label(
    left,
    text="2D WATER TANK SIMULATION",
    font=("Segoe UI", 14, "bold"),
    bg=PANEL,
    fg=CYAN
).pack(pady=8)

canvas = tk.Canvas(
    left,
    bg=BG,
    highlightthickness=0
)

canvas.pack(
    fill="both",
    expand=True,
    padx=8,
    pady=5
)

# ==========================================
# INFORMASI REAL-TIME
# ==========================================

info = tk.StringVar(value="")

tk.Label(
    left,
    textvariable=info,
    bg=PANEL,
    fg=WHITE,
    font=("Consolas", 11),
    justify="left",
    anchor="w"
).pack(fill="x", padx=15, pady=8)

# ==========================================
# GRAFIK MATPLOTLIB
# ==========================================

fig = Figure(figsize=(6, 6), dpi=100)
fig.patch.set_facecolor(BG)

ax1 = fig.add_subplot(311)
ax2 = fig.add_subplot(312)
ax3 = fig.add_subplot(313)

fig.subplots_adjust(
    left=0.16,
    right=0.96,
    top=0.93,
    bottom=0.09,
    hspace=0.65
)

graph = FigureCanvasTkAgg(fig, master=right)

graph.get_tk_widget().pack(
    fill="both",
    expand=True
)

def style_axis(ax, title, ylabel):

    ax.set_facecolor(PANEL)

    ax.set_title(
        title,
        color=WHITE,
        fontsize=11
    )

    ax.set_xlabel(
        "Waktu (s)",
        color=WHITE,
        fontsize=9
    )

    ax.set_ylabel(
        ylabel,
        color=WHITE,
        fontsize=9
    )

    ax.tick_params(
        colors=WHITE,
        labelsize=8
    )

    ax.grid(
        True,
        color=GRID,
        alpha=0.8
    )

    for spine in ax.spines.values():
        spine.set_color(GRID)

# ==========================================
# MODEL FISIKA TORRICELLI
# ==========================================

def calculate_model():

    global D, d, h0, Cd, g
    global A, a, T, k
    global times, heights, velocities
    global discharges, euler, rmse

    values = [
        float(entries[key].get().replace(",", "."))
        for key in ["D", "d", "h", "Cd", "g"]
    ]

    if not np.all(np.isfinite(values)):
        raise ValueError("Parameter harus berupa angka terbatas.")

    if min(values) <= 0:
        raise ValueError("Parameter harus lebih besar dari nol.")

    D = values[0] / 100
    d = values[1] / 1000
    h0 = values[2] / 100
    Cd = values[3]
    g = values[4]

    if Cd > 1:
        raise ValueError("Koefisien debit maksimal 1.")

    if d >= D:
        raise ValueError("Lubang harus lebih kecil dari tangki.")

    # Luas penampang tangki
    A = np.pi * D**2 / 4

    # Luas penampang lubang
    a = np.pi * d**2 / 4

    # Konstanta pengosongan
    k = Cd * a * np.sqrt(2 * g) / A

    # Waktu pengosongan teoritis
    T = 2 * np.sqrt(h0) / k

    # Data waktu
    times = np.linspace(0, T, 2001)

    # Solusi analitis
    heights = np.maximum(
        np.sqrt(h0) - k * times / 2,
        0
    )**2

    # Kecepatan ideal Torricelli
    velocities = np.sqrt(2 * g * heights)

    # Debit aliran
    discharges = Cd * a * velocities

    # Solusi numerik Euler
    euler = np.zeros_like(times)
    euler[0] = h0

    for i in range(1, len(times)):

        dt = times[i] - times[i - 1]

        euler[i] = max(
            euler[i - 1]
            - k * np.sqrt(euler[i - 1]) * dt,
            0
        )

    # Root Mean Square Error
    rmse = np.sqrt(
        np.mean((heights - euler)**2)
    )

# ==========================================
# MENAMPILKAN GRAFIK LANGSUNG
# ==========================================

def setup_graphs():

    global markers, dots

    ax1.clear()
    ax2.clear()
    ax3.clear()

    style_axis(
        ax1,
        "Water Height vs Time",
        "Tinggi (cm)"
    )

    style_axis(
        ax2,
        "Flow Velocity vs Time",
        "Kecepatan (m/s)"
    )

    style_axis(
        ax3,
        "Water Discharge vs Time",
        "Debit (L/s)"
    )

    ax1.plot(
        times,
        heights * 100,
        color=CYAN,
        linewidth=2.5,
        label="Analitis"
    )

    ax1.plot(
        times,
        euler * 100,
        color=ORANGE,
        linestyle="--",
        linewidth=1.2,
        label="Euler"
    )

    ax1.legend(
        facecolor=PANEL,
        labelcolor=WHITE,
        fontsize=8
    )

    ax2.plot(
        times,
        velocities,
        color=GREEN,
        linewidth=2.5
    )

    ax3.plot(
        times,
        discharges * 1000,
        color=ORANGE,
        linewidth=2.5
    )

    markers = []
    dots = []

    initial_values = [
        h0 * 100,
        velocities[0],
        discharges[0] * 1000
    ]

    for ax, value, color in zip(
        [ax1, ax2, ax3],
        initial_values,
        [CYAN, GREEN, ORANGE]
    ):

        ax.set_xlim(0, T)
        ax.set_ylim(bottom=0)

        marker = ax.axvline(
            0,
            color=WHITE,
            linestyle="--",
            linewidth=1
        )

        dot, = ax.plot(
            [0],
            [value],
            marker="o",
            markersize=6,
            color=color
        )

        markers.append(marker)
        dots.append(dot)

    graph.draw_idle()

# ==========================================
# ANIMASI AIR KELUAR DARI TANDON
# ==========================================

def draw_tank(h, velocity):

    canvas.delete("all")

    W = max(canvas.winfo_width(), 200)
    H = max(canvas.winfo_height(), 200)

    # Background grid
    for x in range(0, W, 35):

        canvas.create_line(
            x, 0, x, H,
            fill=GRID
        )

    for y in range(0, H, 35):

        canvas.create_line(
            0, y, W, y,
            fill=GRID
        )

    # Skala visual tangki
    scale = min(
        H * 0.55 / h0,
        W * 0.30 / D
    )

    x1 = W * 0.14
    x2 = x1 + D * scale

    bottom = H * 0.73
    top = bottom - h0 * scale * 1.12

    water_y = bottom - h * scale

    # Isi air
    canvas.create_rectangle(
        x1,
        water_y,
        x2,
        bottom,
        fill="#0879b5",
        outline=""
    )

    # Permukaan air
    if h > 0:

        canvas.create_line(
            x1,
            water_y,
            x2,
            water_y,
            fill="#7dd3fc",
            width=3
        )

    # Dinding tandon
    canvas.create_line(
        x1, top,
        x1, bottom,
        x2, bottom,
        fill=WHITE,
        width=4
    )

    canvas.create_line(
        x2, top,
        x2, bottom - 8,
        fill=WHITE,
        width=4
    )

    # Lubang keluaran
    outlet_x = x2 + 10
    outlet_y = bottom

    canvas.create_rectangle(
        x2,
        bottom - 5,
        outlet_x,
        bottom + 3,
        fill="#94a3b8",
        outline=""
    )

    # Garis lantai
    floor = H * 0.94

    canvas.create_line(
        15, floor,
        W - 15, floor,
        fill="#94a3b8",
        width=2
    )

    # Pancaran air berdasarkan gerak parabola
    if h > 0 and velocity > 0:

        drop = (floor - outlet_y) / scale

        flight_time = np.sqrt(
            2 * drop / g
        )

        flight_time = min(
            flight_time,
            max(W - outlet_x - 12, 0)
            / (velocity * scale)
        )

        flight = np.linspace(
            0,
            flight_time,
            100
        )

        jet_x = (
            outlet_x
            + velocity * flight * scale
        )

        jet_y = (
            outlet_y
            + 0.5 * g * flight**2 * scale
        )

        points = []

        for x, y in zip(jet_x, jet_y):
            points.extend([x, y])

        jet_width = max(
            2,
            min(8, d * scale)
        )

        canvas.create_line(
            *points,
            fill=CYAN,
            width=jet_width,
            smooth=True
        )

        # Partikel air bergerak
        for i in range(18):

            fraction = (
                i / 18 + phase
            ) % 1

            tf = fraction * flight_time

            px = (
                outlet_x
                + velocity * tf * scale
            )

            py = (
                outlet_y
                + 0.5 * g * tf**2 * scale
            )

            r = 2

            canvas.create_oval(
                px-r, py-r,
                px+r, py+r,
                fill="#bae6fd",
                outline=""
            )

        canvas.create_text(
            min(outlet_x + 75, W - 65),
            outlet_y - 22,
            text="Water discharge",
            fill=CYAN,
            font=("Segoe UI", 10)
        )

    # Judul tandon
    canvas.create_text(
        (x1 + x2) / 2,
        top - 16,
        text="WATER TANK",
        fill=WHITE,
        font=("Segoe UI", 12, "bold")
    )

    # Indikator tinggi air
    if h > 0:

        canvas.create_line(
            x1 - 18,
            water_y,
            x1 - 18,
            bottom,
            fill=WHITE,
            dash=(4, 4)
        )

    canvas.create_text(
        (x1 + x2) / 2,
        bottom - 20,
        text=f"{h * 100:.2f} cm",
        fill=WHITE,
        font=("Segoe UI", 14, "bold")
    )

    canvas.create_text(
        W * 0.76,
        H * 0.12,
        text=f"Water remaining\n{h / h0 * 100:.1f}%",
        fill=CYAN,
        font=("Consolas", 12),
        justify="center"
    )

# ==========================================
# UPDATE SIMULASI REAL-TIME
# ==========================================

def update_display():

    h = max(
        np.sqrt(h0)
        - k * current_time / 2,
        0
    )**2

    v = np.sqrt(2 * g * h)

    Q = Cd * a * v

    volume = A * h * 1000

    draw_tank(h, v)

    values = [
        h * 100,
        v,
        Q * 1000
    ]

    for marker, dot, value in zip(
        markers,
        dots,
        values
    ):

        marker.set_xdata([
            current_time,
            current_time
        ])

        dot.set_data(
            [current_time],
            [value]
        )

    graph.draw_idle()

    info.set(
        f"Waktu simulasi  : {current_time:.2f} s\n"
        f"Ketinggian air  : {h * 100:.3f} cm\n"
        f"Kecepatan ideal : {v:.3f} m/s\n"
        f"Debit air       : {Q * 1000:.5f} L/s\n"
        f"Volume tersisa  : {volume:.3f} L\n"
        f"Waktu kosong    : {T:.2f} s\n"
        f"RMSE Euler      : {rmse * 100:.6f} cm"
    )

# ==========================================
# LOOP ANIMASI
# ==========================================

def animation_loop():

    global current_time
    global running, phase, last_clock

    now = time.perf_counter()
    elapsed = now - last_clock
    last_clock = now

    if running:

        current_time += elapsed * speed.get()

        phase = (phase + elapsed * 2) % 1

        if current_time >= T:

            current_time = T
            running = False

            status.set(
                "FINISHED | Tangki telah kosong"
            )

        update_display()

    root.after(40, animation_loop)

# ==========================================
# FUNGSI TOMBOL
# ==========================================

def apply_parameters():

    global current_time, running

    running = False

    try:

        calculate_model()

        current_time = 0

        setup_graphs()
        update_display()

        status.set(
            "READY | Parameter berhasil diperbarui"
        )

        return True

    except ValueError as error:

        messagebox.showerror(
            "Parameter Error",
            str(error)
        )

        return False

def start():

    global running
    global current_time, last_clock

    if current_time >= T:
        current_time = 0

    last_clock = time.perf_counter()
    running = True

    status.set(
        "RUNNING | Simulasi pengosongan berlangsung"
    )

def pause():

    global running

    running = False

    status.set(
        "PAUSED | Simulasi dihentikan sementara"
    )

def reset():

    global current_time, running, phase

    running = False
    current_time = 0
    phase = 0

    update_display()

    status.set(
        "READY | Simulasi kembali ke kondisi awal"
    )

# ==========================================
# EXPORT DATA PENELITIAN
# ==========================================

def export_data():

    try:

        with open(
            "hasil_torricelli.csv",
            "w",
            newline=""
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Time_s",
                "Height_Analytical_m",
                "Height_Euler_m",
                "Velocity_m_s",
                "Discharge_m3_s"
            ])

            writer.writerows(
                zip(
                    times,
                    heights,
                    euler,
                    velocities,
                    discharges
                )
            )

        fig.savefig(
            "grafik_torricelli.png",
            dpi=300,
            facecolor=BG
        )

        messagebox.showinfo(
            "Export Success",
            "Data berhasil disimpan!\n\n"
            "hasil_torricelli.csv\n"
            "grafik_torricelli.png"
        )

    except OSError as error:

        messagebox.showerror(
            "Export Error",
            str(error)
        )

# ==========================================
# MEMBUAT TOMBOL
# ==========================================

create_button(
    "APPLY",
    apply_parameters,
    "#0369a1"
)

create_button(
    "START",
    start,
    "#16a34a"
)

create_button(
    "PAUSE",
    pause,
    "#d97706"
)

create_button(
    "RESET",
    reset,
    "#dc2626"
)

create_button(
    "EXPORT",
    export_data,
    "#475569"
)

# ==========================================
# MENJALANKAN PROGRAM OTOMATIS
# ==========================================

def initialize():

    if apply_parameters():
        start()

    animation_loop()

canvas.bind(
    "<Configure>",
    lambda event: update_display()
    if "markers" in globals()
    else None
)

root.after(200, initialize)

root.mainloop()
