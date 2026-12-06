"""Akses konselor sederhana: token rahasia dari .env (header X-Konselor-Token atau ?token=).
Label 'tinggi' tidak boleh terlihat dosen atau mahasiswa lain, jadi halaman konselor dikunci."""
import secrets
from functools import wraps

from flask import current_app, jsonify, request


def konselor_required(fungsi):
    @wraps(fungsi)
    def bungkus(*a, **kw):
        token = current_app.config["KONSELOR_TOKEN"]
        kirim = request.headers.get("X-Konselor-Token") or request.args.get("token", "")
        if not token or not secrets.compare_digest(kirim, token):
            return jsonify(error="Halaman ini khusus konselor. Token tidak valid atau belum diatur."), 403
        return fungsi(*a, **kw)
    return bungkus
