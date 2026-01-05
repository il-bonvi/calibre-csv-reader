import pandas as pd
import tkinter as tk
from tkinter import filedialog, messagebox
import os

# ==========================
# PARAMETRI
# ==========================
CSV_SEPARATOR = ","
TIME_KEYWORD = "Tempo"

# ==========================
# FUNZIONI
# ==========================

def clean_time(value):
    """
    Pulisce tempo tipo h:mm:ss,ms → h:mm:ss
    """
    if pd.isna(value):
        return value

    value = str(value).strip()

    if ',' in value:
        try:
            hms, _ = value.split(',')
            h, m, s = hms.split(':')
            s = round(float(s))

            if s >= 60:
                s -= 60
                m = int(m) + 1

            return f"{h}:{str(m).zfill(2)}:{str(s).zfill(2)}"
        except Exception:
            return value

    return value


def normalize_text(series):
    """
    Mantiene TUTTO come testo.
    Normalizza solo eventuali virgole decimali.
    """
    return series.astype(str).str.strip().str.replace(',', '.', regex=False)


def process_csv_to_xlsx():
    # ==========================
    # INPUT CSV
    # ==========================
    input_path = filedialog.askopenfilename(
        title="Seleziona CSV",
        filetypes=[("CSV files", "*.csv")]
    )

    if not input_path:
        return

    # ==========================
    # OUTPUT XLSX
    # ==========================
    output_path = filedialog.asksaveasfilename(
        title="Salva Excel",
        defaultextension=".xlsx",
        filetypes=[("Excel files", "*.xlsx")],
        initialfile=os.path.splitext(os.path.basename(input_path))[0] + "_pulito.xlsx"
    )

    if not output_path:
        return

    try:
        # ==========================
        # LETTURA CSV SICURA
        # ==========================
        df = pd.read_csv(
            input_path,
            sep=CSV_SEPARATOR,
            dtype=str,      # FONDAMENTALE
            encoding="utf-8"
        )

        # ==========================
        # TEMPO
        # ==========================
        time_cols = [c for c in df.columns if TIME_KEYWORD in c]
        for col in time_cols:
            df[col] = df[col].apply(clean_time)

        # ==========================
        # NORMALIZZAZIONE TESTUALE
        # ==========================
        for col in df.columns:
            if col not in time_cols:
                df[col] = normalize_text(df[col])

        # ==========================
        # EXPORT EXCEL
        # ==========================
        with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
            df.to_excel(writer, index=False, sheet_name="Dati")

        messagebox.showinfo(
            "Completato",
            f"File Excel creato correttamente:\n{output_path}"
        )

    except Exception as e:
        messagebox.showerror("Errore", str(e))


# ==========================
# GUI
# ==========================
root = tk.Tk()
root.title("CSV → Excel (incolonnato)")
root.geometry("420x180")
root.resizable(False, False)

label = tk.Label(
    root,
    text="Apre CSV danneggiati da Excel\ned esporta XLSX già incolonnato",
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