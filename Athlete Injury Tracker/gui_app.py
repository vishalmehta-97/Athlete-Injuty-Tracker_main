import os
import tkinter as tk
from tkinter import ttk, messagebox
from ttkbootstrap import Style
from PIL import Image, ImageTk  # pillow
import pandas as pd
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ---------- Config ----------
DATA_FILE = "player_data.csv"
HEADER_IMAGE = "header.jpg"   # optional, place header.jpg in same folder if you want an image
# ----------------------------

# Create data file header if it doesn't exist
if not os.path.exists(DATA_FILE):
    df = pd.DataFrame(columns=[
        "Player ID", "Player Name", "Age", "Matches Played",
        "Average Session Load", "Match Intensity", "Training Hours", "Recovery Hours"
    ])
    df.to_csv(DATA_FILE, index=False)

# Use a light theme inspired by the screenshot example
style = Style(theme="flatly")  # flatly is a clean light theme
root = style.master
root.title("Athlete Performance — Data Entry")
root.geometry("1560x820")
root.resizable(False, False)


# ---------- Top Header (with optional image) ----------
header_frame = ttk.Frame(root)
header_frame.pack(fill="x", padx=18, pady=(12, 6))

# Left: title
title_lbl = ttk.Label(header_frame, text="Athlete Performance Platform",
                      font=("Segoe UI", 20, "bold"))
title_lbl.pack(side="left", padx=(6, 12))

# Load optional header image (if exists)
if os.path.exists(HEADER_IMAGE):
    try:
        im = Image.open(HEADER_IMAGE)
        im = im.resize((220, 70), Image.LANCZOS)
        photo = ImageTk.PhotoImage(im)
        img_lbl = ttk.Label(header_frame, image=photo)
        img_lbl.image = photo
        img_lbl.pack(side="right", padx=10)
    except Exception:
        pass
else:
    # If no image, add a subtle decorative label (acts like a banner)
    deco = ttk.Label(header_frame, text="  Performance • Recovery • Insight  ",
                     background="#e9f2f9", padding=8, font=("Segoe UI", 10))
    deco.pack(side="right", padx=8)


# ---------- Input Section ----------
input_outer = ttk.Frame(root)
input_outer.pack(fill="x", padx=18, pady=8)

input_card = ttk.LabelFrame(input_outer, text="Player Data Input", padding=16)
input_card.pack(fill="x", padx=0, pady=6)

# Form labels
labels = [
    "Player ID", "Player Name", "Age", "Matches Played (Last 7 Days)",
    "Average Session Load (0-100)", "Match Intensity (1-10)",
    "Training Hours", "Recovery Hours"
]

entries = {}
spin_widgets = {}

for i, lab in enumerate(labels):
    row = ttk.Frame(input_card)
    row.pack(fill="x", pady=6)

    lbl = ttk.Label(row, text=lab, width=28, anchor="w")
    lbl.pack(side="left")

    ent = ttk.Entry(row, width=28)
    ent.pack(side="left", padx=(6, 16))
    entries[lab] = ent

    # Add spinbox to numeric fields allowing quick choose 1..10 (for intensity/hours etc)
    if ("Intensity" in lab) or ("Matches" in lab) or ("Hours" in lab) or ("Load" in lab):
        # spin range differs: if load -> 0..100, else 1..10
        if "Load" in lab:
            spin = ttk.Spinbox(row, from_=0, to=100, width=6)
        else:
            spin = ttk.Spinbox(row, from_=1, to=10, width=6)
        spin.pack(side="left")
        spin_widgets[lab] = spin


# ---------- Buttons ----------
btn_frame = ttk.Frame(root)
btn_frame.pack(fill="x", padx=18, pady=(8, 14))

def compute_risk_internal():
    """Compute simple interpretable risk score (same logic as earlier)."""
    try:
        load_text = entries["Average Session Load (0-100)"].get().strip()
        load_val = float(load_text) if load_text else float(spin_widgets["Average Session Load (0-100)"].get())
        intensity_text = entries["Match Intensity (1-10)"].get().strip()
        intensity = float(intensity_text) if intensity_text else float(spin_widgets["Match Intensity (1-10)"].get())
        training_text = entries["Training Hours"].get().strip()
        training = float(training_text) if training_text else float(spin_widgets["Training Hours"].get())
        recovery_text = entries["Recovery Hours"].get().strip()
        recovery = float(recovery_text) if recovery_text else float(spin_widgets["Recovery Hours"].get())

        # a user-friendly formula (explainable)
        risk_score = (load_val * intensity * (1 + training / 10.0)) / max(1.0, recovery)
        return round(risk_score, 2)
    except Exception as e:
        messagebox.showerror("Input Error", "Please fill numeric fields correctly.")
        return None

def on_compute():
    r = compute_risk_internal()
    if r is not None:
        messagebox.showinfo("Risk Score", f"Calculated Risk Score: {r}\n(Use View Dashboard for visuals)")
        # show a small status update
        status_var.set(f"Last computed risk: {r}")

def on_save():
    # Build record (use spin values if entry empty for numeric)
    rec = {}
    for lab in labels:
        val = entries[lab].get().strip()
        if val == "" and lab in spin_widgets:
            val = spin_widgets[lab].get()
        rec[lab] = val
    df = pd.DataFrame([rec])
    header_present = os.path.getsize(DATA_FILE) > 0
    df.to_csv(DATA_FILE, mode="a", header=not header_present, index=False)
    messagebox.showinfo("Saved", "Player data saved to file.")
    status_var.set("Last action: Data saved")

def on_view_dashboard():
    r = compute_risk_internal()
    if r is None:
        return
    open_dashboard_window(r)

compute_btn = ttk.Button(btn_frame, text="Compute Risk", command=on_compute, bootstyle="primary")
compute_btn.pack(side="left", padx=8)

save_btn = ttk.Button(btn_frame, text="Save Data", command=on_save, bootstyle="success")
save_btn.pack(side="left", padx=8)

view_btn = ttk.Button(btn_frame, text="View Dashboard", command=on_view_dashboard, bootstyle="warning")
view_btn.pack(side="left", padx=8)

# status bar
status_var = tk.StringVar(value="Waiting for input...")
status_lbl = ttk.Label(root, textvariable=status_var, anchor="w")
status_lbl.pack(fill="x", padx=18, pady=(6, 10))


# ---------- Dashboard window (embedded plots + cards) ----------
def open_dashboard_window(risk_score):
    # New top-level window
    dash = tk.Toplevel(root)
    dash.title("Analytics Dashboard")
    dash.geometry("1100x800")
    dash.configure(bg="#F6F9FC")  # soft, light background

    # Header for dashboard (with big title and optional image)
    header = ttk.Frame(dash)
    header.pack(fill="x", padx=18, pady=12)
    header_lbl = ttk.Label(header, text="Data Dashboard", font=("Segoe UI", 18, "bold"))
    header_lbl.pack(side="left")

    # Small summary cards (Risk, Load, Recovery, Predicted)
    cards = ttk.Frame(dash)
    cards.pack(fill="x", padx=18)

    # helper to create card
    def make_card(parent, title, value, subtitle=None, width=22):
        card = ttk.Frame(parent, relief="raised", padding=12)
        val_lbl = ttk.Label(card, text=value, font=("Segoe UI", 16, "bold"))
        title_lbl = ttk.Label(card, text=title)
        val_lbl.pack()
        title_lbl.pack()
        if subtitle:
            sub_lbl = ttk.Label(card, text=subtitle, font=("Segoe UI", 9))
            sub_lbl.pack(pady=(6,0))
        return card

    # get current input values (fallback default)
    try:
        load_val = float(entries["Average Session Load (0-100)"].get() or spin_widgets["Average Session Load (0-100)"].get())
    except Exception:
        load_val = 50.0
    try:
        intensity_val = float(entries["Match Intensity (1-10)"].get() or spin_widgets["Match Intensity (1-10)"].get())
    except Exception:
        intensity_val = 5.0
    try:
        recovery_val = float(entries["Recovery Hours"].get() or spin_widgets["Recovery Hours"].get())
    except Exception:
        recovery_val = 6.0

    # Cards row
    card_row = ttk.Frame(cards)
    card_row.pack(fill="x", pady=6)

    c1 = make_card(card_row, "Risk Score", str(risk_score), subtitle="Higher → more fatigue")
    c1.pack(side="left", padx=8, pady=6)
    c2 = make_card(card_row, "Training Load", f"{load_val:.0f}", subtitle="Avg session load (0-100)")
    c2.pack(side="left", padx=8)
    c3 = make_card(card_row, "Match Intensity", f"{intensity_val:.1f}", subtitle="(1-10)")
    c3.pack(side="left", padx=8)
    c4 = make_card(card_row, "Recovery Hours", f"{recovery_val:.1f}", subtitle="Sleep/rehab hours")
    c4.pack(side="left", padx=8)

    # Charts area (2x2 grid)
    charts_frame = ttk.Frame(dash)
    charts_frame.pack(fill="both", expand=True, padx=18, pady=12)

    fig = Figure(figsize=(11, 7), dpi=100, facecolor="#F6F9FC")
    axs = fig.subplots(2, 2)
    fig.subplots_adjust(hspace=0.4, wspace=0.35)

    # Chart 1: Area chart (simulated history of Load vs Fatigue)
    days = np.arange(1, 31)
    # simulate series (real app would read CSV history)
    random = np.clip(np.sin(days / 4.0) * 10 + load_val + np.random.randn(len(days))*3, 0, 100)
    fatigue = np.clip(np.cos(days / 6.0) * 5 + (intensity_val*5) + np.random.randn(len(days))*1.5, 0, 50)
    axs[0,0].fill_between(days, random, color="#D6EAF8", alpha=0.9)
    axs[0,0].plot(days, random, label="Load (sim)", linewidth=2, color="#2E86DE")
    axs[0,0].plot(days, fatigue, label="Fatigue (sim)", linewidth=1.2, color="#FF6B6B")
    axs[0,0].set_title("Training Load vs Fatigue")
    axs[0,0].legend(frameon=False)

    # Chart 2: Pie chart (performance composition)
    vals = [load_val, intensity_val*8, recovery_val*5]
    labels_pie = ["Load", "Intensity", "Recovery"]
    axs[0,1].pie(vals, labels=labels_pie, autopct="%1.1f%%", startangle=90,
                 colors=["#2E86DE", "#FF6B6B", "#58D68D"])
    axs[0,1].set_title("Performance Composition")

    # Chart 3: Future performance line (decreasing with risk)
    future_days = np.arange(1, 15)
    performance = np.clip(100 - (risk_score * 0.25 * future_days), 0, 100)
    axs[1,0].plot(future_days, performance, marker="o", color="#00A8A8")
    axs[1,0].set_title("Predicted Performance (%)")
    axs[1,0].set_xlabel("Days Ahead")
    axs[1,0].set_ylabel("Performance (%)")
    axs[1,0].grid(alpha=0.2)

    # Chart 4: Injury risk projection
    injury = np.clip(risk_score * np.log1p(future_days), 0, 100)
    axs[1,1].plot(future_days, injury, marker="o", color="#FF6B6B")
    axs[1,1].set_title("Injury Risk Projection")
    axs[1,1].set_xlabel("Days Ahead")
    axs[1,1].set_ylabel("Risk Level")

    # style axes (light)
    for ax in axs.flatten():
        ax.set_facecolor("#FFFFFF")
        ax.grid(color="#EEEEEE", linewidth=0.8)

    # Create canvas and embed
    canvas = FigureCanvasTkAgg(fig, master=charts_frame)
    canvas.draw()
    canvas_widget = canvas.get_tk_widget()
    canvas_widget.pack(fill="both", expand=True)

    # Small footer
    footer = ttk.Label(dash, text="Tip: Save data to keep historical logs. Use View Dashboard for visualization.",
                       font=("Segoe UI", 9))
    footer.pack(side="bottom", pady=8)


# ---------- Main loop ----------
root.mainloop()
