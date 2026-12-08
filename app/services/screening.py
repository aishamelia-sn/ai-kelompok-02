"""Logika skrining: validasi input, memuat model, prediksi, dan aturan prioritas."""
import json

import joblib
import pandas as pd
from flask import current_app

from .kuesioner import IPK_PENGGANTI, RENTANG, SEMESTER_MAKS_MODEL  # noqa: E402  (satu sumber dengan form)

DISCLAIMER = ("Hasil ini BUKAN diagnosis. Ini hanya perkiraan untuk membantu konselor menawarkan "
              "sesi konseling, dan kamu berhak menolak tanpa konsekuensi akademik.")

PESAN = {
    "tinggi": "Jawaban kuesionermu menunjukkan beban yang cukup berat. Kami menyarankan kamu mempertimbangkan "
              "sesi konseling di Unit Layanan Konseling kampus.",
    "sedang": "Ada beberapa faktor yang perlu diperhatikan. Atur waktu tidur dan istirahat, dan kamu "
              "boleh berkonsultasi ke layanan konseling bila merasa perlu.",
    "rendah": "Kebiasaanmu saat ini tampak cukup seimbang. Pertahankan pola tidur, olahraga, dan dukungan sosial.",
}


def validasi(data):
    """Return (nilai_dict, pesan_galat). Semua field wajib (IPK boleh kosong hanya untuk semester 1); angka dalam rentang."""
    if not isinstance(data, dict):
        return None, "Isi permintaan harus berupa objek JSON atau formulir."
    nilai, kosong, luar = {}, [], []
    for f, (lo, hi, nama) in RENTANG.items():
        mentah = data.get(f)
        if mentah is None or str(mentah).strip() == "":
            if f == "ipk" and nilai.get("semester") == 1:
                nilai[f] = IPK_PENGGANTI          # semester 1 belum punya IPK: pakai nilai tengah data latih
                nilai["_ipk_diganti"] = True
                continue
            kosong.append(nama)
            continue
        try:
            v = float(mentah)
        except (TypeError, ValueError):
            luar.append(f"{nama} harus berupa angka")
            continue
        if v != v or not lo <= v <= hi:
            luar.append(f"{nama} harus di antara {lo} dan {hi}")
            continue
        nilai[f] = v
    if kosong:
        return None, "Field wajib belum diisi: " + ", ".join(kosong) + "."
    if luar:
        return None, "; ".join(luar) + "."
    return nilai, None


def muat_model():
    """Muat model sekali. Gagal -> None (layanan model mati: jawab 503, bukan crash)."""
    ext = current_app.extensions
    if ext.get("model_stres") is None:
        try:
            ext["model_stres"] = joblib.load(current_app.config["MODEL_PATH"])
        except Exception:
            return None
    return ext["model_stres"]


def _ambang():
    try:
        teks = current_app.config["CONFIG_PATH"].read_text(encoding="utf-8")
        return json.loads(teks).get("ambang_tinggi")
    except Exception:
        return None


def prediksi(nilai):
    """Return (kategori, {kelas: probabilitas}) atau None bila model tidak tersedia."""
    paket = muat_model()
    if paket is None:
        return None
    model, fitur = paket["model"], paket["fitur"]
    masuk = {f: nilai[f] for f in fitur}
    if "semester" in masuk:
        masuk["semester"] = min(masuk["semester"], SEMESTER_MAKS_MODEL)
    proba = model.predict_proba(pd.DataFrame([masuk]))[0]
    peta = {str(k): float(p) for k, p in zip(model.classes_, proba)}
    kategori = max(peta, key=peta.get)
    a = _ambang()
    # Aturan prioritas: bila P(tinggi) >= ambang dari CV, utamakan kelas tinggi
    if a is not None and peta.get("tinggi", 0) >= float(a):
        kategori = "tinggi"
    return kategori, peta
