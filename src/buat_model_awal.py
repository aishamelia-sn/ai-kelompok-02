"""MODEL SEMENTARA agar aplikasi bisa dijalankan sebelum model final dari Model Engineer siap.
Memakai kode awal Panduan Kelompok 2 (data sintetis + Logistic Regression balanced).
Menyimpan models/model_stres.joblib dengan format kontrak: {"model": pipeline, "fitur": [...]}.
Model Engineer cukup menimpa berkas ini dengan model final berformat sama."""
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent.parent
FITUR = ["semester", "beban_sks", "jam_tidur", "jam_kerja", "jam_layar",
         "olahraga_per_minggu", "dukungan_sosial", "ipk"]


def buat_data(n=800, seed=2):
    rng = np.random.default_rng(seed)
    jk = rng.choice(["L", "P"], n)
    semester = rng.integers(1, 9, n)
    beban_sks = rng.integers(12, 25, n)
    jam_tidur = rng.normal(6.5, 1.2, n).clip(3, 10).round(1)
    jam_kerja = rng.choice([0, 0, 0, 8, 16, 24], n)
    jam_layar = rng.normal(7, 2.5, n).clip(1, 16).round(1)
    olahraga = rng.integers(0, 6, n)
    dukungan = rng.integers(1, 6, n)
    ipk = rng.normal(3.2, 0.4, n).clip(1.5, 4).round(2)
    skor = (0.18 * (beban_sks - 18) - 0.8 * (jam_tidur - 6.5) + 0.05 * jam_kerja
            + 0.12 * (jam_layar - 7) - 0.25 * (olahraga - 2) - 0.45 * (dukungan - 3)
            - 0.8 * (ipk - 3.2) + rng.normal(0, 0.9, n))
    risiko = np.select([skor > 1.9, skor > 0.1], ["tinggi", "sedang"], "rendah")
    return pd.DataFrame({"id_responden": [f"R{1000 + i}" for i in range(n)],
                         "jenis_kelamin": jk, "semester": semester, "beban_sks": beban_sks,
                         "jam_tidur": jam_tidur, "jam_kerja": jam_kerja, "jam_layar": jam_layar,
                         "olahraga_per_minggu": olahraga, "dukungan_sosial": dukungan,
                         "ipk": ipk, "risiko_stres": risiko})


if __name__ == "__main__":
    df = buat_data()
    X_train, _, y_train, _ = train_test_split(df[FITUR], df["risiko_stres"], test_size=0.2,
                                              stratify=df["risiko_stres"], random_state=42)
    model = make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced", max_iter=1000))
    model.fit(X_train, y_train)
    (ROOT / "models").mkdir(exist_ok=True)
    joblib.dump({"model": model, "fitur": FITUR}, ROOT / "models" / "model_stres.joblib")
    print("Tersimpan models/model_stres.joblib; kelas:", list(model.classes_))
