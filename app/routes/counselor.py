from datetime import datetime, timedelta, timezone

from flask import Blueprint, jsonify, render_template, request

from ..services.counselor import CATATAN, daftar_prioritas
from .auth import konselor_required

bp = Blueprint("counselor", __name__)

BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]


@bp.app_template_filter("wib")
def waktu_wib(iso):
    """Ubah waktu UTC (ISO 8601) di log menjadi tampilan WIB yang mudah dibaca."""
    try:
        t = datetime.fromisoformat(str(iso)).astimezone(timezone(timedelta(hours=7)))
        return f"{t.day} {BULAN[t.month - 1]} {t.year}, {t:%H.%M} WIB"
    except (ValueError, TypeError):
        return str(iso)


@bp.get("/prioritas")
@konselor_required
def prioritas():
    daftar = daftar_prioritas()
    if request.args.get("format") == "json":
        return jsonify(catatan=CATATAN, jumlah=len(daftar), daftar=daftar)
    return render_template("prioritas.html", daftar=daftar, catatan=CATATAN)
