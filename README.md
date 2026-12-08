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
6. Uji: `python -m pytest tests -v` (30 tes)

## Catatan `.env`
Aplikasi ini **tidak memakai API key apa pun**. `.env` hanya berisi `KONSELOR_TOKEN` (kata sandi buatan sendiri untuk halaman konselor),
`KONTAK_KONSELING` (kontak resmi Unit Layanan Konseling kampus) dan `DB_PATH`. File `.env` tidak boleh di-commit.

## Mengganti tampilan dengan template
Ambil hanya CSS/gambar template ke `app/static/`, lalu ubah `base.html` (kerangka) dan `index.html`. Pertahankan atribut `name` pada input,
teks persetujuan, disclaimer, dan kontak konseling. Cantumkan sumber dan lisensi template di bagian ini.

## Sumber tampilan dan lisensi
Tampilan memakai tema **Style** dari BootstrapMade (https://bootstrapmade.com/style-bootstrap-portfolio-template/),
lisensi: https://bootstrapmade.com/license/. Aset tema ada di `app/static/tema/`; tautan kredit di footer (`base.html`) harus tetap ada.
Foto contoh dan font Google bawaan tema tidak dipakai (ilustrasi memakai ikon, font memakai font sistem), sehingga aplikasi tidak menghubungi pihak luar.
Halaman beranda (`index.html`) memetakan bagian template: Hero, Tentang, Kontak -> Kuesioner (kartu info biru + form), dan FAQ.
Warna utama diubah di `app/static/tema/css/main.css` (variabel `--accent-color`); tambahan khusus aplikasi di `app/static/css/style.css`.

## Keputusan: IPK mahasiswa semester 1
IPK boleh dikosongkan hanya bila semester = 1. Aplikasi lalu memakai median IPK data latih (3,22) dan menampilkan catatan
"hasil kurang akurat". Untuk semester lain IPK wajib (HTTP 400 bila kosong). Keputusan ini perlu dikonfirmasi Data Engineer dan Ketua.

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

## Kontrak dengan Model Engineer
- `models/model_stres.joblib` berisi dict `{"model": <Pipeline dengan predict_proba>, "fitur": [8 nama kolom]}`.
  Fitur: semester, beban_sks, jam_tidur, jam_kerja, jam_layar, olahraga_per_minggu, dukungan_sosial, ipk.
  `jenis_kelamin` tidak dipakai sebagai fitur dan tidak dikumpulkan aplikasi.
- Kelas bernama `rendah`, `sedang`, `tinggi` (`model.classes_`).
- Aturan prioritas: isi `ambang_tinggi` (0–1) di `models/config.json` dari hasil CV. Bila P(tinggi) ≥ ambang → "tinggi". `null` = kelas probabilitas tertinggi.
- Butir dan rentang validasi ada di `app/services/kuesioner.py` (form dan validasi memakai sumber yang sama).

## Catatan untuk QA & Ethics
- Log menyimpan `p_tinggi` (bukan jawaban) karena `/prioritas` perlu mengurutkan; panduan menyebut log "id acak, waktu, kategori", jadi ini tambahan yang perlu disetujui kelompok.
- Waktu log dalam UTC. Id responden acak (`R` + 8 karakter heks), tidak terkait NIM.
- Skenario model mati (503) sudah diuji. Skenario batas (nilai tepat di batas rentang) belum ada.

## Pipeline eksperimen (Model/Data/QA)
Jalankan berurutan dari akar repo (semua angka laporan berasal dari `reports/`):
1. `python src/buat_dataset.py` → `data/kuesioner_stres.csv`
2. `python src/eksperimen.py` → `reports/hasil_cv.csv`, confusion matrix CV (L4)
3. `python src/perbaikan.py` → `reports/tabel_sebelum_sesudah.csv`, `models/model_stres.joblib`, `models/config.json` (ambang) (L5)
4. `python src/evaluasi_akhir.py` → `reports/hasil_akhir.json`, audit jenis kelamin, `reports/model_card.md` (data uji dipakai SEKALI)
Tes: `python -m pytest tests -v` (30 tes).
