# Kamus Data: kuesioner_stres.csv

## 1. Deskripsi Dataset

Dataset `kuesioner_stres.csv` merupakan data sintetis (bukan data klinis) yang berisi 800 responden. Dataset dibuat menggunakan script `src/buat_dataset.py` dengan seed 2.

Dataset ini digunakan untuk penelitian dan pengembangan aplikasi skrining risiko stres mahasiswa. Dataset tidak memuat nama maupun NIM responden.

## 2. Kamus Data

| Kolom | Tipe Data | Keterangan | Data Pribadi |
|---|---|---|---|
| id_responden | Teks | Kode acak responden (R1000...), bukan NIM | Tidak |
| jenis_kelamin | Kategori L/P | Digunakan untuk audit fairness, bukan fitur model | Atribut sensitif |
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

Berdasarkan dokumentasi dataset, proporsi kelas adalah:

| Kelas Risiko Stres | Proporsi |
|---|---:|
| Rendah | 41,9% |
| Sedang | 38,9% |
| Tinggi | 19,2% |

Jumlah responden setiap kelas perlu diverifikasi langsung dari file CSV.

## 4. Catatan Privasi dan Penggunaan Data

- Dataset yang tersedia merupakan data sintetis, bukan data klinis.
- Dataset tidak menggunakan nama dan NIM.
- Jenis kelamin merupakan atribut sensitif dan hanya digunakan untuk audit fairness.
- Label risiko stres termasuk data kesehatan spesifik.
- Data nyata dari kuesioner hanya boleh digunakan dengan lembar persetujuan.
- Data nyata tidak boleh diunggah ke GitHub.

## 5. Sumber Dataset

Dataset dibuat menggunakan script `src/buat_dataset.py` dengan seed 2.
