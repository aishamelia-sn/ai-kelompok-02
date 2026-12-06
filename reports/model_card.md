# Model Card: Klasifikasi Tingkat Risiko Stres Mahasiswa (rendah / sedang / tinggi)

## Detail Model
- Algoritma: Logistic Regression (class_weight='balanced', C=1) dalam Pipeline StandardScaler
- Fitur: semester, beban_sks, jam_tidur, jam_kerja, jam_layar, olahraga_per_minggu, dukungan_sosial, ipk (jenis_kelamin TIDAK dipakai sebagai fitur)
- Aturan keputusan: bila P(tinggi) >= 0.35 maka kategori "tinggi" (ambang dipilih dari 5-fold CV pada data latih)
- Pengembang: [ISI nama kelompok]  | Versi: 1.0

## Tujuan Penggunaan
Membantu konselor memprioritaskan tawaran konseling. Keluaran selalu ditinjau konselor dan mahasiswa berhak menolak.

## Dilarang untuk
Diagnosis, pelabelan mahasiswa, sanksi atau keputusan akademik, dan menampilkan label "tinggi" kepada dosen atau mahasiswa lain.

## Data
- Sintetis (bukan data klinis), 800 responden, seed 2; kelas: rendah 41,9%, sedang 38,9%, tinggi 19,2%
- Tanpa nama/NIM (id_responden acak). k-anonymity jenis kelamin + semester + rentang SKS: k = 7

## Kinerja (data uji 160 responden, dipakai satu kali)
- Macro F1 0,702 (baseline 0,197); recall kelas tinggi 0,871 (baseline 0,000)
- Dari 31 kasus tinggi: 27 terdeteksi, 4 diprediksi sedang, 0 diprediksi rendah

## Analisis Fairness (jenis kelamin)
- Recall tinggi L 0.895 (n tinggi = 19) vs P 0.833 (n tinggi = 12); selisih P-L = -0.062
- Jumlah kasus per kelompok kecil, sehingga selisih ini tidak stabil secara statistik

## Batasan dan Risiko
- Data sintetis dari rumus sederhana; hasil tidak berlaku bagi mahasiswa nyata
- Risiko stigma dan salah label; kuesioner gaya hidup bukan alat diagnosis
- [ISI batasan lain]

## Rekomendasi
Uji dengan data kuesioner nyata berizin, audit ulang tiap semester, sediakan saluran keberatan, dan batasi akses daftar prioritas hanya untuk konselor.
