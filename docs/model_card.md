# Model Card – Sistem Skrining Risiko Stres Mahasiswa

## 1. Identitas Model
Nama model: Model Klasifikasi Risiko Stres Mahasiswa.

Proyek: Tugas Kuliah Artificial Intelligence, Informatika UNP, Kelompok 2.

Tujuan: Membantu konselor menentukan prioritas mahasiswa yang akan ditawari sesi konseling.

## 2. Penggunaan yang Diharapkan
Model digunakan sebagai alat bantu skrining awal dan bukan sebagai alat diagnosis medis atau psikologis.

Hasil prediksi harus ditinjau oleh konselor sebelum digunakan sebagai dasar tindak lanjut.

## 3. Data
Dataset proyek menggunakan 800 responden sintetis, bukan data pribadi nyata.

Fitur yang digunakan meliputi semester, beban SKS, jam tidur, jam layar, jam kerja per minggu, hari olahraga per minggu, dukungan sosial, dan IPK terakhir.

## 4. Keluaran Model
Model menghasilkan kategori risiko stres, kode hasil acak, dan informasi pendukung untuk proses peninjauan konselor.

## 5. Evaluasi
Pengujian aplikasi mencatat 33 tes otomatis lulus dan 0 gagal.

Enam skenario pengujian aplikasi juga dinyatakan lulus.

Angka tersebut merupakan hasil pengujian aplikasi, bukan otomatis ukuran akurasi model.

## 6. Keterbatasan
- Dataset bersifat sintetis sehingga belum mewakili kondisi mahasiswa sebenarnya.
- Hasil model bukan diagnosis.
- Prediksi dapat mengalami kesalahan klasifikasi.
- Hasil harus ditinjau oleh konselor.
- Model belum dapat dinyatakan adil untuk seluruh kelompok demografis.

## 7. Pengawasan Manusia
Konselor tetap bertanggung jawab dalam meninjau hasil dan menentukan tindak lanjut. Mahasiswa berhak menolak tawaran konseling tanpa konsekuensi akademik.
