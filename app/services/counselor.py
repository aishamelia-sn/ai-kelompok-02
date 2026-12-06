"""Logika halaman konselor."""
from ..database import ambil_prioritas

CATATAN = "Perlu tinjauan konselor. Mahasiswa berhak menolak tawaran konseling."


def daftar_prioritas():
    return ambil_prioritas()
