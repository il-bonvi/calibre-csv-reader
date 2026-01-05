import pandas as pd
import tkinter as tk
from tkinter import filedialog, messagebox
import os

CSV_SEPARATOR = ","

def normalize_and_convert(series):
    """
    - converte NaN → vuoto
    - converte valori numerici in float (Excel li legge come numeri)
    - testo rimane testo
    """
    s = series.fillna("").astype(str).str.strip()

    def to_number(val):
        if val == "":
            return ""
        try:
            return float(val)  # mantiene float con '.' decimale
        except ValueError:
            return val

    return s.apply(to_number)

def process_csv_to_xlsx():
    input_path = filedialog.askopenfilename(
        title="Seleziona CSV",
        filetypes=[("CSV files", "*.csv")]
    )
    if not input_path:
        return

    output_path = filedialog.asksaveasfilename(
        title="Salva Excel",
        defaultextension=".xlsx",
        filetypes=[("Excel files", "*.xlsx")],
        initialfile=os.path.splitext(os.path.basename(input_path))[0] + "_pulito.xlsx"
    )
    if not output_path:
        return

    try:
        # Legge CSV come testo puro
        df = pd.read_csv(
            input_path,
            sep=CSV_SEPARATOR,
            dtype=str,
            encoding="utf-8"
        )

        # Elimina colonne sempre vuote (ultime 3)
        df = df.drop(columns=['TSI (%)','O2Hb (μmol/l)','HHb (μmol/l)'], errors='ignore')

        # Normalizza e converte numeri
        for col in df.columns:
            df[col] = normalize_and_convert(df[col])

        # Scrive XLSX
        with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
            df.to_excel(writer, index=False, sheet_name="Dati")

        messagebox.showinfo(
            "Completato",
            f"File Excel creato correttamente:\n{output_path}\n"
            "Numeri veri e celle vuote corrette."
        )

    except Exception as e:
        messagebox.showerror("Errore", str(e))

# GUI
root = tk.Tk()
root.title("CSV → Excel (numeri veri)")
root.geometry("420x180")
root.resizable(False, False)

label = tk.Label(
    root,
    text="Apre CSV e crea XLSX già incolonnato\nnumeri veri, celle vuote corrette",
    font=("Arial", 11),
    pady=20
)
label.pack()

btn = tk.Button(
    root,
    text="Apri CSV e crea Excel",
    font=("Arial", 11),
    command=process_csv_to_xlsx,
    width=30,
    height=2
)
btn.pack()

root.mainloop()