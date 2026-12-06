"""Berbagi konfigurasi dan pembagian data untuk semua skrip eksperimen (satu sumber)."""
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parent.parent
SEED = 42
FITUR = ["semester", "beban_sks", "jam_tidur", "jam_kerja", "jam_layar",
         "olahraga_per_minggu", "dukungan_sosial", "ipk"]
TARGET = "risiko_stres"
KELAS = ["rendah", "sedang", "tinggi"]
(ROOT / "reports" / "figures").mkdir(parents=True, exist_ok=True)


def muat_data():
    return pd.read_csv(ROOT / "data" / "kuesioner_stres.csv")


def bagi(df=None):
    """Split 80/20 stratified, random_state tetap. Mengembalikan X_train, X_test, y_train, y_test (indeks asli dipertahankan)."""
    df = muat_data() if df is None else df
    return train_test_split(df[FITUR], df[TARGET], test_size=0.2, stratify=df[TARGET], random_state=SEED)
