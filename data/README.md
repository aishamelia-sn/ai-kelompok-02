**# Kamus Data: kuesioner_stres.csv

## 1. Deskripsi Dataset

Dataset `kuesioner_stres.csv` merupakan data sintetis (bukan data klinis) yang berisi 800 responden. Dataset dibuat menggunakan script `src/buat_dataset.py` dengan seed 2.

Dataset ini digunakan untuk penelitian dan pengembangan aplikasi skrining risiko stres mahasiswa. Dataset tidak memuat nama, NIM, maupun jenis kelamin responden.

## 2. Kamus Data

| Kolom | Tipe Data | Keterangan | Data Pribadi |
|---|---|---|---|
| id_responden | Teks | Kode acak responden (R1000...), bukan NIM | Tidak |
| semester | Integer (1–8) | Semester yang sedang dijalani | Tidak |
| beban_sks | Integer (12–24) | Jumlah SKS yang diambil | Tidak |
| jam_tidur | Integer (3–10) | Rata-rata jam tidur per hari | Terkait kesehatan |
| jam_kerja | Integer (0–24) | Jam kerja paruh waktu per minggu | Tidak |
| jam_layar | Integer (1–16) | Lama penggunaan layar per hari | Tidak |
| olahraga_per_minggu | Integer (0–5) | Frekuensi olahraga per minggu | Terkait kesehatan |
| dukungan_sosial | Skala 1–5 | Persepsi dukungan teman dan keluarga | Terkait kesehatan |
| ipk | Numerik (1,5–4,0) | IPK terakhir responden | Tidak (tanpa identitas) |
| risiko_stres | Kategori | Label kelas: rendah, sedang, tinggi | Data kesehatan spesifik |

## 3. Distribusi Kelas

Berdasarkan hasil pemeriksaan file CSV:

| Kelas Risiko Stres | Jumlah | Proporsi |
|---|---:|---:|
| Rendah | 335 | 41,88% |
| Sedang | 311 | 38,88% |
| Tinggi | 154 | 19,25% |
| **Total** | **800** | **100%** |

## 4. Catatan Privasi dan Penggunaan Data

- Dataset yang tersedia merupakan data sintetis, bukan data klinis.
- Dataset tidak menggunakan nama, NIM, maupun jenis kelamin.
- Label risiko stres termasuk data kesehatan spesifik sintetis.
- Data nyata dari kuesioner hanya boleh digunakan dengan lembar persetujuan.
- Data nyata tidak boleh diunggah ke GitHub.

## 5. Sumber Dataset

Dataset dibuat menggunakan script `src/buat_dataset.py` dengan seed 2.
**
