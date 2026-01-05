import pandas as pd
import tkinter as tk
from tkinter import filedialog, messagebox

# ==========================
# PARAMETRI SCIENTIFICI
# ==========================
SLPM_COLUMNS = ["VO2 (slpm)", "VCO2 (slpm)"]
THRESHOLD_SLPM = 10  # sopra questo valore -> /1000

df = None
input_path = None

# ==========================
# FUNZIONI DI PROCESSING
# ==========================
def fix_slpm(value):
    if value is None:
        return None
    value = str(value).strip()
    if value == "":
        return None
    try:
        v = float(value)
        return v / 1000 if v > THRESHOLD_SLPM else v
    except ValueError:
        return None

def process_dataframe(df):
    for col in SLPM_COLUMNS:
        if col in df.columns:
            df[col] = df[col].apply(fix_slpm)
    return df

# ==========================
# CALLBACK GUI
# ==========================
def load_csv():
    global df, input_path
    path = filedialog.askopenfilename(
        filetypes=[("CSV files", "*.csv")]
    )
    if not path:
        return

    try:
        df = pd.read_csv(path, sep=",", dtype=str)
        input_path = path
        status_label.config(text=f"File caricato: {path}")
        messagebox.showinfo("OK", "CSV importato correttamente")
    except Exception as e:
        messagebox.showerror("Errore", str(e))

def process_csv():
    global df
    if df is None:
        messagebox.showwarning("Attenzione", "Carica prima un CSV")
        return

    df = process_dataframe(df)
    messagebox.showinfo("OK", "Dati processati correttamente")

def export_csv():
    global df
    if df is None:
        messagebox.showwarning("Attenzione", "Nessun dato da esportare")
        return

    path = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV files", "*.csv")]
    )
    if not path:
        return

    try:
        df.to_csv(path, index=False)
        messagebox.showinfo("OK", f"CSV esportato:\n{path}")
    except Exception as e:
        messagebox.showerror("Errore", str(e))

# ==========================
# GUI
# ==========================
root = tk.Tk()
root.title("CSV Metabolic Cleaner")
root.geometry("480x260")

title = tk.Label(root, text="CSV VO₂ / VCO₂ Cleaner", font=("Arial", 14, "bold"))
title.pack(pady=10)

btn_load = tk.Button(root, text="📂 Apri CSV", width=25, command=load_csv)
btn_load.pack(pady=5)

btn_process = tk.Button(root, text="🧠 Processa dati", width=25, command=process_csv)
btn_process.pack(pady=5)

btn_export = tk.Button(root, text="💾 Esporta CSV", width=25, command=export_csv)
btn_export.pack(pady=5)

status_label = tk.Label(root, text="Nessun file caricato", wraplength=440)
status_label.pack(pady=15)

root.mainloop()