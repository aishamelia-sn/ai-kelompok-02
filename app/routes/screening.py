import secrets

from flask import Blueprint, current_app, jsonify, request

from ..database import simpan_log
from ..services.kuesioner import CATATAN_IPK
from ..services.screening import DISCLAIMER, PESAN, prediksi, validasi

bp = Blueprint("screening", __name__)


@bp.post("/screening")
def screening():
    data = request.get_json(silent=True)
    if data is None and request.form:
        data = request.form.to_dict()
    nilai, galat = validasi(data)
    if galat:
        return jsonify(error=galat), 400
    kontak = current_app.config["KONTAK"]
    hasil = prediksi(nilai)
    if hasil is None:
        return jsonify(error="Layanan model sedang tidak tersedia. Silakan coba lagi nanti.",
                       kontak_konseling=kontak), 503
    kategori, proba = hasil
    id_resp = "R" + secrets.token_hex(4)          # id acak, tidak terkait NIM/identitas
    simpan_log(id_resp, kategori, proba.get("tinggi", 0.0))
    isi = dict(id_responden=id_resp, kategori=kategori,
               probabilitas={k: round(v, 3) for k, v in proba.items()},
               pesan=PESAN[kategori], disclaimer=DISCLAIMER, kontak_konseling=kontak)
    if nilai.get("_ipk_diganti"):
        isi["catatan"] = CATATAN_IPK
    return jsonify(**isi)
