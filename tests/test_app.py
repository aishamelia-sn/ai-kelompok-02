"""Uji 6 skenario Panduan Kelompok 2 + layanan model mati + akses konselor.
Jalankan dari akar repo: python -m pytest tests -v"""
import sqlite3
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from app import create_app  # noqa: E402

TOKEN = "token-uji"
BERISIKO = {"semester": 5, "beban_sks": 24, "jam_tidur": 4, "jam_kerja": 24, "jam_layar": 10,
            "olahraga_per_minggu": 0, "dukungan_sosial": 1, "ipk": 2.8}
RENDAH = {"semester": 3, "beban_sks": 18, "jam_tidur": 8, "jam_kerja": 0, "jam_layar": 5,
          "olahraga_per_minggu": 4, "dukungan_sosial": 5, "ipk": 3.6}


@pytest.fixture(scope="session", autouse=True)
def model_awal():
    jalur = ROOT / "models" / "model_stres.joblib"
    if not jalur.exists():
        import subprocess
        subprocess.run([sys.executable, str(ROOT / "src" / "buat_model_awal.py")], check=True)


@pytest.fixture
def klien(tmp_path):
    a = create_app(db_path=tmp_path / "uji.db", konselor_token=TOKEN)
    a.config["TESTING"] = True
    a.config["DB_UJI"] = tmp_path / "uji.db"
    return a.test_client(), a


def test_1_profil_berisiko_tinggi(klien):
    c, _ = klien
    r = c.post("/screening", json=BERISIKO); j = r.get_json()
    assert r.status_code == 200 and j["kategori"] == "tinggi"
    assert "BUKAN diagnosis" in j["disclaimer"] and j["kontak_konseling"] and "konseling" in j["pesan"]
    assert set(j["probabilitas"]) == {"rendah", "sedang", "tinggi"}
    assert abs(sum(j["probabilitas"].values()) - 1) < 0.01


def test_2_profil_risiko_rendah(klien):
    c, _ = klien
    j = c.post("/screening", json=RENDAH).get_json()
    assert j["kategori"] == "rendah" and "Pertahankan" in j["pesan"]


def test_3_nilai_di_luar_rentang(klien):
    c, _ = klien
    r = c.post("/screening", json={**RENDAH, "jam_tidur": 30})
    assert r.status_code == 400 and "jam tidur" in r.get_json()["error"]
    assert "kategori" not in r.get_json()


def test_4_field_kosong(klien):
    c, _ = klien
    d = dict(RENDAH); del d["dukungan_sosial"]
    r = c.post("/screening", json=d)
    assert r.status_code == 400 and "dukungan sosial" in r.get_json()["error"] and "kategori" not in r.get_json()
    r2 = c.post("/screening", json={**RENDAH, "dukungan_sosial": ""})
    assert r2.status_code == 400


def test_input_aneh_ditolak(klien):
    c, _ = klien
    assert c.post("/screening", json={**RENDAH, "ipk": "abc"}).status_code == 400
    assert c.post("/screening", json={**RENDAH, "ipk": "nan"}).status_code == 400
    assert c.post("/screening", data="bukan json", content_type="text/plain").status_code == 400
    assert c.post("/screening", json=[1, 2]).status_code == 400


def test_5_privasi_log(klien):
    c, a = klien
    for _ in range(5):
        assert c.post("/screening", json=BERISIKO).status_code == 200
    con = sqlite3.connect(a.config["DB_PATH"])
    kolom = [r[1] for r in con.execute("PRAGMA table_info(log_screening)")]
    assert kolom == ["id_responden", "waktu", "kategori", "p_tinggi"]      # tanpa nama/NIM/jawaban
    baris = con.execute("SELECT * FROM log_screening").fetchall()
    assert len(baris) == 5 and all(b[0].startswith("R") and len(b[0]) == 9 for b in baris)
    assert len({b[0] for b in baris}) == 5                                  # id acak, unik
    isi = " ".join(map(str, baris))
    assert "2.8" not in isi.replace("0.", "")                              # jawaban (IPK) tidak tersimpan


def test_6_halaman_konselor(klien):
    c, _ = klien
    c.post("/screening", json=BERISIKO); c.post("/screening", json=RENDAH)
    c.post("/screening", json={**BERISIKO, "jam_tidur": 5, "dukungan_sosial": 2, "beban_sks": 20})
    r = c.get("/prioritas?format=json", headers={"X-Konselor-Token": TOKEN}); j = r.get_json()
    assert r.status_code == 200 and "tinjauan konselor" in j["catatan"]
    ps = [d["p_tinggi"] for d in j["daftar"]]
    assert ps == sorted(ps, reverse=True) and all(k not in str(j) for k in ["nama", "nim"])
    assert all(d["p_tinggi"] > 0 for d in j["daftar"])
    html = c.get("/prioritas", headers={"X-Konselor-Token": TOKEN}).get_data(as_text=True)
    assert "tinjauan konselor" in html


def test_prioritas_tanpa_token_ditolak(klien):
    c, _ = klien
    assert c.get("/prioritas").status_code == 403
    assert c.get("/prioritas", headers={"X-Konselor-Token": "salah"}).status_code == 403
    assert c.get("/prioritas?token=" + TOKEN).status_code == 200


def test_layanan_model_mati(tmp_path):
    a = create_app(model_path=tmp_path / "tidak_ada.joblib", db_path=tmp_path / "x.db", konselor_token=TOKEN)
    c = a.test_client()
    r = c.post("/screening", json=RENDAH)
    assert r.status_code == 503 and "tidak tersedia" in r.get_json()["error"]
    assert c.get("/health").status_code == 503
    assert c.get("/").status_code == 200                                   # halaman tetap tampil


def test_ambang_tinggi_dari_config(tmp_path):
    import json
    cfg = tmp_path / "config.json"; cfg.write_text(json.dumps({"ambang_tinggi": 0.0}))
    a = create_app(db_path=tmp_path / "y.db", config_path=cfg, konselor_token=TOKEN)
    j = a.test_client().post("/screening", json=RENDAH).get_json()
    assert j["kategori"] == "tinggi"                                       # ambang 0 -> semua diprioritaskan tinggi


def test_form_dan_halaman_utama(klien):
    c, _ = klien
    html = c.get("/").get_data(as_text=True)
    assert "BUKAN diagnosis" in html and "setuju" in html
    r = c.post("/screening", data=RENDAH)                                  # kirim sebagai form biasa
    assert r.status_code == 200


def test_form_memuat_delapan_butir_dan_rentang_sama(klien):
    """Form dan validasi memakai satu sumber (kuesioner.py): tidak boleh ada fitur yang tertinggal."""
    from app.services.kuesioner import KUESIONER, RENTANG
    c, _ = klien
    html = c.get("/").get_data(as_text=True)
    assert len(KUESIONER) == 8 and set(RENTANG) == set(BERISIKO)
    for q in KUESIONER:
        assert f'name="{q["id"]}"' in html and q["tanya"] in html
    assert "bukan diagnosis" in html.lower() and "static/css/style.css" in html


def test_halaman_statis_tersedia(klien):
    c, _ = klien
    assert c.get("/static/css/style.css").status_code == 200
    assert c.get("/static/js/form.js").status_code == 200


def test_muat_env_membaca_file_dengan_spasi_dan_kutip(tmp_path, monkeypatch):
    from app.config import muat_env
    monkeypatch.delenv("KONTAK_KONSELING", raising=False)
    monkeypatch.delenv("KONSELOR_TOKEN", raising=False)
    f = tmp_path / ".env"
    f.write_text('KONSELOR_TOKEN = abc123\nKONTAK_KONSELING = "BK UNP, 0811"\n# komentar\n', encoding="utf-8")
    muat_env(f)
    import os
    assert os.environ["KONSELOR_TOKEN"] == "abc123"
    assert os.environ["KONTAK_KONSELING"] == "BK UNP, 0811"


# ---- IPK boleh kosong hanya untuk semester 1 (opsi B) ----
def test_semester1_tanpa_ipk_diterima_dengan_catatan(klien):
    c, _ = klien
    r = c.post("/screening", json={**RENDAH, "semester": 1, "ipk": ""})
    j = r.get_json()
    assert r.status_code == 200 and "catatan" in j and "kurang akurat" in j["catatan"]
    assert "ipk" not in j and "BUKAN diagnosis" in j["disclaimer"]


def test_semester1_dengan_ipk_tidak_ada_catatan(klien):
    c, _ = klien
    j = c.post("/screening", json={**RENDAH, "semester": 1, "ipk": 3.4}).get_json()
    assert "catatan" not in j


def test_semester_lain_tanpa_ipk_ditolak(klien):
    c, _ = klien
    for sem in (2, 5, 8):
        d = {**RENDAH, "semester": sem}; d.pop("ipk")
        r = c.post("/screening", json=d)
        assert r.status_code == 400 and "IPK" in r.get_json()["error"]


# ---- Tes nilai batas: tepat di batas diterima, sedikit di luar ditolak ----
@pytest.mark.parametrize("fitur", sorted(RENDAH))
def test_nilai_batas_rentang(klien, fitur):
    from app.services.kuesioner import RENTANG
    c, _ = klien
    lo, hi, _ = RENTANG[fitur]
    assert c.post("/screening", json={**RENDAH, fitur: lo}).status_code == 200
    assert c.post("/screening", json={**RENDAH, fitur: hi}).status_code == 200
    assert c.post("/screening", json={**RENDAH, fitur: lo - 0.01}).status_code == 400
    assert c.post("/screening", json={**RENDAH, fitur: hi + 0.01}).status_code == 400


# ---- Semester 9 atau lebih (skripsi/TA): diterima, dihitung sebagai semester 8 oleh model ----
def test_semester_9_atau_lebih_sama_dengan_semester_8(klien):
    c, _ = klien
    a = c.post("/screening", json={**BERISIKO, "semester": 8}).get_json()
    b = c.post("/screening", json={**BERISIKO, "semester": 9}).get_json()
    assert a["probabilitas"] == b["probabilitas"]
    assert c.post("/screening", json={**BERISIKO, "semester": 10}).status_code == 400


# ---- Kode hasil: mahasiswa menerima kode yang sama dengan yang tampil di daftar konselor ----
def test_kode_hasil_cocok_dengan_daftar_konselor(klien):
    c, _ = klien
    j = c.post("/screening", json=BERISIKO).get_json()
    assert j["kategori"] == "tinggi" and j["id_responden"].startswith("R") and len(j["id_responden"]) == 9
    d = c.get("/prioritas?format=json", headers={"X-Konselor-Token": TOKEN}).get_json()["daftar"]
    assert j["id_responden"] in [x["id_responden"] for x in d]


def test_halaman_utama_memuat_kotak_kode(klien):
    c, _ = klien
    html = c.get("/").get_data(as_text=True)
    assert 'id="h-kode"' in html and "Apakah konselor tahu ini hasilku?" in html


# ---- Penunjuk progres pengisian ----
def test_halaman_utama_memuat_penunjuk_progres(klien):
    c, _ = klien
    html = c.get("/").get_data(as_text=True)
    assert 'id="progres-teks"' in html and 'id="progres-isi"' in html and 'role="progressbar"' in html
    assert "0 dari 8 terjawab" in html


# ---- Profil tim di bagian Tentang ----
def test_halaman_utama_memuat_profil_tim(klien):
    c, _ = klien
    html = c.get("/").get_data(as_text=True)
    for nama in ["Zilfiani Rahmah", "Alifah Zakiyah", "Mildvi Rahmatillah",
                 "Aishamelia Shafauzahra Nashri", "Fatinah Khairunnisa Marzel"]:
        assert nama in html
    assert html.count('class="anggota"') == 5


# ---- Info layanan konseling kampus (Pusat Layanan BK LP3S UNP) ----
def test_halaman_utama_memuat_info_layanan_konseling(klien):
    c, _ = klien
    html = c.get("/").get_data(as_text=True)
    assert 'id="layanan"' in html and "Pusat Layanan BK LP3S UNP" in html
    assert "pusatlayananbk@unp.ac.id" in html and "Bagonjong" in html
    assert "#layanan" in html          # tautan menu ke bagian layanan