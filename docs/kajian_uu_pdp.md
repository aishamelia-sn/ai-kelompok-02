\# Kajian UU No. 27 Tahun 2022 (PDP) untuk Sistem Skrining Risiko Stres



Disusun oleh: Fatinah Khairunnisa (QA \& Ethics Officer), 13 Desember 2026



\## 1. Ruang lingkup

Data pada proyek ini sintetis (800 responden, bukan data pribadi nyata). Kajian ini menilai

bagaimana sistem harus patuh JIKA dipakai pada mahasiswa sungguhan.



\## 2. Klasifikasi data

Skor dan kategori risiko stres adalah data dan informasi kesehatan, termasuk kesehatan

mental (Pasal 4 ayat (2) huruf a beserta penjelasannya), sehingga tergolong data pribadi

spesifik. Penjelasan UU menyebut data spesifik berdampak lebih besar, antara lain diskriminasi.

Jenis kelamin adalah data pribadi umum; di sistem ini hanya ada di dataset untuk audit,

tidak dikumpulkan aplikasi dan tidak menjadi fitur.



\## 3. Pemetaan pasal dan penerapan di aplikasi



| Pasal | Ketentuan | Penerapan di aplikasi | Status |

|---|---|---|---|

| 20 ayat (1), (2) huruf a; 22 ayat (4) | Persetujuan eksplisit, jelas, bahasa sederhana | Kotak persetujuan di form; lembar persetujuan (docs/lembar\_persetujuan.md) | Terpenuhi |

| 27, 28 | Pemrosesan terbatas, sah, transparan, sesuai tujuan | 8 butir saja; tanpa nama/NIM; tujuan hanya prioritas tawaran konseling | Terpenuhi |

| 9, 40 ayat (1) | Tarik persetujuan; pemrosesan dihentikan | Jawaban kuesioner tidak disimpan; mahasiswa boleh mengabaikan kode hasil | Sebagian: belum ada fitur hapus data; permintaan lewat peneliti |

| 10 ayat (1) | Keberatan atas keputusan otomatis/pemrofilan | Sistem hanya memberi prioritas; selalu ditinjau konselor; boleh menolak tanpa konsekuensi akademik | Sebagian: saluran keberatan belum dibangun |

| 34 | Penilaian dampak untuk pemrosesan berisiko tinggi | Dokumen ini sebagai penilaian awal | Awal |

| 35, 36, 38, 39 ayat (2) | Keamanan dan kerahasiaan | Token konselor; log tanpa identitas; label tinggi hanya untuk konselor | Sebagian: lihat risiko |



\## 4. Risiko dan mitigasi

\- Token konselor lewat URL dapat tersimpan di riwayat browser dan log server. Usulan: login

&#x20; konselor atau token lewat header.

\- Waktu masuk sampai menit di /prioritas dapat membantu re-identifikasi. Usulan: bulatkan

&#x20; ke jam atau hari.

\- Log menyimpan p\_tinggi (tambahan dari panduan) untuk pengurutan; ini data kesehatan

&#x20; turunan dan perlu persetujuan kelompok.

\- Salah label dan stigma: 19 kasus sedang diprediksi tinggi. Hasil bukan diagnosis;

&#x20; konselor meninjau.

\- k-anonymity (jenis kelamin + semester + SKS mentah) k = 1; dengan rentang SKS k = 7.



\## 5. Jawaban pertanyaan checkpoint 4

Pasal paling relevan: 4 ayat (2) huruf a (data kesehatan = data spesifik); 20 dan 22

(persetujuan eksplisit); 27 dan 28 (minimalisasi dan tujuan); 9 dan 40 (tarik persetujuan);

10 (keberatan atas keputusan otomatis); 34 (penilaian dampak); 35, 36, 38, 39 (keamanan).

Penerapannya ada di tabel bagian 3.



\## 6. Keterbatasan

Kajian ini bukan nasihat hukum. Nomor pasal perlu dirujuk pada naskah resmi

(jdih.komdigi.go.id); peraturan pelaksana dapat berubah.

