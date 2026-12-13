# Penjelasan Model (Model Engineer)

Penulis: Mildvi Rahmatillah

## Model yang dipilih dan alasannya

Model yang digunakan dalam proyek ini adalah **Logistic Regression**. Saya memilih model ini karena cara kerjanya cukup sederhana dan mudah dipahami. Selain itu, model ini bisa digunakan untuk mengelompokkan data berdasarkan kelas tertentu.

Logistic Regression juga dapat menghasilkan nilai probabilitas dari setiap prediksi. Jadi, kita bisa mengatur threshold sesuai kebutuhan. Model ini dipilih karena prosesnya tidak terlalu rumit dan hasilnya juga lebih mudah untuk dianalisis.

## Hasil validasi silang

Berdasarkan hasil Cross Validation (CV), model mendapatkan nilai **macro F1 sebesar 0,709** dan **recall kelas tinggi sebesar 0,789**.

Nilai tersebut menunjukkan bahwa model sudah cukup baik dalam melakukan klasifikasi. Recall kelas tinggi sebesar 0,789 berarti model mampu mengenali sebagian besar data yang termasuk kelas tinggi.

Selain itu, terdapat **1 kesalahan prediksi dari kelas tinggi menjadi kelas rendah**. Artinya, masih ada data yang belum berhasil dikenali dengan benar oleh model.

## Ambang keputusan kelas tinggi

Pada proyek ini, threshold yang digunakan adalah **0,35**. Threshold merupakan batas nilai probabilitas yang digunakan untuk menentukan hasil prediksi kelas tinggi.

Nilai 0,35 dipilih agar model lebih mudah mengenali data yang termasuk kelas tinggi. Jika menggunakan batas 0,5, ada kemungkinan beberapa data kelas tinggi tidak terdeteksi.

Dengan threshold 0,35, diharapkan kemampuan model dalam mengenali kelas tinggi menjadi lebih baik.

## Kasus tinggi yang terlewat

Walaupun hasil model sudah cukup baik, masih ada data kelas tinggi yang diprediksi sebagai kelas rendah. Hal ini bisa terjadi karena beberapa data memiliki karakteristik yang hampir sama sehingga model kesulitan membedakannya.

Kesalahan ini perlu diperhatikan karena data yang sebenarnya termasuk kelas tinggi bisa dianggap sebagai kelas rendah. Oleh karena itu, model perlu dievaluasi agar kesalahan seperti ini bisa dikurangi.

## Jawaban checkpoint

**1. Mengapa macro F1 lebih tepat daripada accuracy?**

Macro F1 lebih tepat digunakan karena menghitung performa setiap kelas secara seimbang. Jadi, kelas yang memiliki jumlah data sedikit tetap diperhitungkan.

Sedangkan accuracy hanya menghitung jumlah prediksi yang benar dari seluruh data. Jika jumlah data setiap kelas berbeda jauh, nilai accuracy belum tentu menunjukkan kemampuan model secara keseluruhan. Karena itu, macro F1 lebih cocok digunakan untuk mengevaluasi model ini.

**2. Kesalahan klasifikasi mana yang paling berbahaya, dan berapa jumlahnya?**

Kesalahan yang paling berbahaya adalah ketika data yang sebenarnya termasuk kelas tinggi justru diprediksi sebagai kelas rendah. Hal ini bisa menyebabkan data penting tidak mendapatkan perhatian yang seharusnya.

Berdasarkan hasil evaluasi, terdapat **1 kasus kesalahan dari kelas tinggi menjadi kelas rendah**.
