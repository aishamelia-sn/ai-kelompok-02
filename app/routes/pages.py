from flask import Blueprint, current_app, jsonify, render_template

from ..services.kuesioner import KUESIONER, TEKS_PERSETUJUAN
from ..services.screening import DISCLAIMER, muat_model

bp = Blueprint("pages", __name__)


@bp.get("/")
def beranda():
    return render_template("index.html", kuesioner=KUESIONER, persetujuan=TEKS_PERSETUJUAN,
                           disclaimer=DISCLAIMER, kontak=current_app.config["KONTAK"])


@bp.get("/health")
def health():
    ok = muat_model() is not None
    return jsonify(status="ok" if ok else "model_tidak_tersedia"), (200 if ok else 503)
