"""Uji pipeline eksperimen: privasi data, tidak ada kebocoran, dan hasil tersedia."""
import json
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import pandas as pd  # noqa: E402
from umum import FITUR, bagi, muat_data  # noqa: E402


def test_tanpa_identitas():
    df = muat_data()
    assert not {"nama", "nim"} & set(c.lower() for c in df.columns)
    assert df.id_responden.is_unique and "jenis_kelamin" not in FITUR


def test_split_stratified_dan_tidak_beririsan():
    Xtr, Xte, ytr, yte = bagi()
    assert not set(Xtr.index) & set(Xte.index) and len(Xte) == 160
    awal = muat_data().risiko_stres.value_counts(normalize=True)
    assert abs(ytr.value_counts(normalize=True)["tinggi"] - awal["tinggi"]) < 0.01


def test_scaler_di_dalam_pipeline():
    import joblib
    p = joblib.load(ROOT / "models" / "model_stres.joblib")["model"]
    assert [n for n, _ in p.steps] == ["standardscaler", "logisticregression"]


def test_hasil_akhir_konsisten():
    h = json.loads((ROOT / "reports" / "hasil_akhir.json").read_text())
    cm = h["cm"]
    assert sum(map(sum, cm)) == h["n_uji"] and cm[2][0] == h["tinggi_ke_rendah"]
    assert round(cm[2][2] / sum(cm[2]), 3) == h["recall_tinggi"]
