from flask import Blueprint, jsonify, render_template, request

from ..services.counselor import CATATAN, daftar_prioritas
from .auth import konselor_required

bp = Blueprint("counselor", __name__)


@bp.get("/prioritas")
@konselor_required
def prioritas():
    daftar = daftar_prioritas()
    if request.args.get("format") == "json":
        return jsonify(catatan=CATATAN, jumlah=len(daftar), daftar=daftar)
    return render_template("prioritas.html", daftar=daftar, catatan=CATATAN)
