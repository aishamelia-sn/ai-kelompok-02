"""Membangkitkan data kuesioner sintetis (BUKAN data klinis) -> data/kuesioner_stres.csv.
Kode dasar dari Panduan Kelompok 2 (seed 2, 800 responden)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from buat_model_awal import buat_data  # noqa: E402
from umum import ROOT  # noqa: E402

if __name__ == "__main__":
    df = buat_data()
    (ROOT / "data").mkdir(exist_ok=True)
    df.to_csv(ROOT / "data" / "kuesioner_stres.csv", index=False)
    print(f"Tersimpan data/kuesioner_stres.csv: {len(df)} baris")
    print(df["risiko_stres"].value_counts(normalize=True).round(3).to_string())
