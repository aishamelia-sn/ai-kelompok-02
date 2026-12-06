"""Konfigurasi aplikasi: semua nilai rahasia dibaca dari environment (.env), bukan ditulis di kode."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class Config:
    MODEL_PATH = Path(os.environ.get("MODEL_PATH", ROOT / "models" / "model_stres.joblib"))
    CONFIG_PATH = Path(os.environ.get("MODEL_CONFIG", ROOT / "models" / "config.json"))
    DB_PATH = Path(os.environ.get("DB_PATH", ROOT / "log_screening.db"))
    KONSELOR_TOKEN = os.environ.get("KONSELOR_TOKEN", "")
    KONTAK = os.environ.get("KONTAK_KONSELING", "[ISI kontak resmi Unit Layanan Konseling kampus]")
