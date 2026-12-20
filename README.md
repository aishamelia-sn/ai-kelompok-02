# ai-kelompok-02 — Bagian App: Skrining Prioritas Risiko Stres Mahasiswa

Aplikasi Flask untuk **memprioritaskan tawaran konseling** (bukan diagnosis).
Data: sintetis. Jawaban kuesioner **tidak disimpan**; log hanya id acak, waktu, kategori, dan P(tinggi).

## Struktur
```
ai-kelompok-02/
├── run.py                    # titik masuk: python run.py
├── app/
│   ├── __init__.py           # create_app(): merakit konfigurasi, database, blueprint
│   ├── config.py             # konfigurasi dari environment (.env)
│   ├── database.py           # log SQLite tanpa identitas
│   ├── routes/               # pages.py (/, /health), screening.py (/screening),
│   │                         # counselor.py (/prioritas), auth.py (token konselor)
│   ├── services/             # kuesioner.py (8 butir: sumber tunggal form + rentang validasi),
│   │                         # screening.py (validasi, model, prediksi), counselor.py
│   ├── templates/            # base.html (kerangka), index.html (form), prioritas.html
│   └── static/               # css/style.css, js/form.js (kirim form ke /screening), assets/
├── src/buat_model_awal.py    # model sementara; ditimpa model final Model Engineer
├── models/                   # model_stres.joblib, config.json (ambang_tinggi)
├── tests/test_app.py         # 30 tes
├── docs/logbook.md           # template logbook harian
└── .github/                  # template issue (kartu tugas) dan pull request
```

## Cara menjalankan
1. `pip install -r requirements.txt`
2. Salin `.env.example` menjadi `.env`, isi `KONSELOR_TOKEN` dan `KONTAK_KONSELING`.
   Tanpa `.env`, set lewat terminal, contoh PowerShell: `$env:KONSELOR_TOKEN="rahasia123"`
3. `python src/buat_model_awal.py`
4. `python run.py` lalu buka http://localhost:5000
5. Halaman konselor: http://localhost:5000/prioritas?token=<KONSELOR_TOKEN> (tambah `&format=json` untuk JSON)
6. Uji: `python -m pytest tests -v`

## Catatan `.env`
Aplikasi ini **tidak memakai API key apa pun**. `.env` hanya berisi `KONSELOR_TOKEN` (kata sandi buatan sendiri untuk halaman konselor), `KONTAK_KONSELING` (kontak resmi Unit Layanan Konseling kampus), dan `DB_PATH`. File `.env` tidak boleh di-commit.

## Sumber tampilan dan lisensi
Tampilan memakai tema **Style** dari BootstrapMade (https://bootstrapmade.com/style-bootstrap-portfolio-template/),
lisensi: https://bootstrapmade.com/license/. Aset tema ada di `app/static/tema/`; tautan kredit di footer (`base.html`) harus tetap ada.
Foto contoh dan font Google bawaan tema tidak dipakai (ilustrasi memakai ikon, font memakai font sistem), sehingga aplikasi tidak menghubungi pihak luar.
Halaman beranda (`index.html`) memetakan bagian template: Hero, Tentang, Kontak -> Kuesioner (kartu info biru + form), dan FAQ.
Warna utama diubah di `app/static/tema/css/main.css` (variabel `--accent-color`); tambahan khusus aplikasi di `app/static/css/style.css`.

## Keputusan: IPK mahasiswa semester 1
IPK boleh dikosongkan hanya bila semester = 1. Aplikasi lalu memakai median IPK data latih (3,22) dan menampilkan catatan
"hasil kurang akurat". Untuk semester lain IPK wajib (HTTP 400 bila kosong). 

## Keputusan: semester 9 atau lebih
Formulir menyediakan pilihan "Semester 9 atau lebih" untuk mahasiswa yang masih mengerjakan skripsi/TA. Model dilatih pada semester 1-8,
jadi nilai itu dihitung sebagai semester 8 saat prediksi (`SEMESTER_MAKS_MODEL` di `app/services/kuesioner.py`) agar tidak mengekstrapolasi.

## Endpoint
| Metode | Rute | Fungsi |
|---|---|---|
| GET | `/` | Form kuesioner + persetujuan + pesan "bukan diagnosis" |
| POST | `/screening` | JSON/form 8 field → `kategori`, `probabilitas` (3 kelas), `pesan`, `disclaimer`, `kontak_konseling` |
| GET | `/prioritas` | Daftar kategori tinggi urut P(tinggi) menurun; khusus konselor (token) |
| GET | `/health` | 200 bila model termuat, 503 bila tidak |

Kode galat: 400 input kosong/di luar rentang/bukan angka; 403 token konselor salah; 503 model tidak tersedia.

