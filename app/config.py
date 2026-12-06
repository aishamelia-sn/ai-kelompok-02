"""Konfigurasi aplikasi: semua nilai rahasia dibaca dari environment (.env), bukan ditulis di kode."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def muat_env(berkas=ROOT / ".env"):
    """Baca file .env (KEY=nilai) ke os.environ tanpa paket tambahan.
    Variabel yang sudah diset di terminal tidak ditimpa. Spasi di sekitar '=' dan tanda kutip diabaikan."""
    if not Path(berkas).is_file():
        return
    for baris in Path(berkas).read_text(encoding="utf-8-sig").splitlines():
        baris = baris.strip()
        if not baris or baris.startswith("#") or "=" not in baris:
            continue
        kunci, nilai = baris.split("=", 1)
        nilai = nilai.strip()
        if len(nilai) >= 2 and nilai[0] == nilai[-1] and nilai[0] in "\"'":
            nilai = nilai[1:-1]
        os.environ.setdefault(kunci.strip(), nilai)


muat_env()


class Config:
    MODEL_PATH = Path(os.environ.get("MODEL_PATH", ROOT / "models" / "model_stres.joblib"))
    CONFIG_PATH = Path(os.environ.get("MODEL_CONFIG", ROOT / "models" / "config.json"))
    DB_PATH = Path(os.environ.get("DB_PATH", ROOT / "log_screening.db"))
    KONSELOR_TOKEN = os.environ.get("KONSELOR_TOKEN", "")
    KONTAK = os.environ.get("KONTAK_KONSELING", "Layanan BK LP3S UNP, Rektorat Bagonjong Lt. 3, Air Tawar Padang. WhatsApp/telepon 0811-6611-026, telepon kantor 0751-7058692, email layananbk@unp.ac.id")