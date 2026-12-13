# Audit Fairness Model Skrining Risiko Stres

## 1. Tujuan Audit
Audit dilakukan untuk mengidentifikasi keterbatasan keadilan model dalam mengelompokkan risiko stres mahasiswa.

## 2. Ketersediaan Data Jenis Kelamin
Dataset proyek memiliki informasi jenis kelamin untuk kebutuhan audit. Namun, kuesioner aplikasi tidak memiliki kolom jenis kelamin dan jenis kelamin tidak digunakan sebagai fitur prediksi.

## 3. Keterbatasan Audit
Audit berdasarkan jenis kelamin belum dapat dilakukan secara menyeluruh pada pengguna aplikasi karena aplikasi tidak mengumpulkan informasi tersebut.

Oleh karena itu, belum tersedia dasar yang cukup untuk menyimpulkan bahwa model memiliki tingkat kesalahan yang sama pada setiap kelompok jenis kelamin.

## 4. Risiko Keadilan
- Kemungkinan perbedaan kesalahan prediksi antarkelompok belum dapat dipastikan.
- Data sintetis belum tentu menggambarkan kondisi mahasiswa sebenarnya.
- Kesalahan klasifikasi dapat menyebabkan mahasiswa memperoleh prioritas yang kurang tepat.

## 5. Rekomendasi
- Tidak menjadikan hasil model sebagai diagnosis.
- Melibatkan konselor dalam peninjauan hasil.
- Melakukan evaluasi fairness lebih lanjut jika tersedia data yang sesuai dan penggunaannya memiliki dasar yang sah.
- Tidak menyimpulkan model bebas bias tanpa pengujian.

## 6. Kesimpulan
Audit fairness berdasarkan jenis kelamin masih terbatas. Hal ini disebabkan kuesioner aplikasi tidak mengumpulkan jenis kelamin, meskipun dataset proyek memiliki variabel tersebut untuk kebutuhan audit. Keterbatasan ini harus disampaikan secara terbuka dalam presentasi dan dokumentasi.
