\# Hasil Uji Skenario Aplikasi (QA \& Ethics)



Tanggal uji: 11 Desember 2026

Penguji: Fatinah khairunnisa marzel (QA \& Ethics Officer)

Perintah: `python -m pytest tests -v`

Hasil otomatis: 33 tes lulus, 0 gagal (33,68 detik)



| No | Skenario | Tes otomatis | Hasil yang diharapkan | Status |

|---|---|---|---|---|

| 1 | Profil berisiko tinggi | test\_1\_profil\_berisiko\_tinggi | Kategori tinggi + pesan rujukan | Lulus |

| 2 | Profil risiko rendah | test\_2\_profil\_risiko\_rendah | Kategori rendah + pesan menjaga kebiasaan baik | Lulus |

| 3 | jam\_tidur = 30 | test\_3\_nilai\_di\_luar\_rentang | HTTP 400 + pesan validasi | Lulus |

| 4 | dukungan\_sosial kosong | test\_4\_field\_kosong | HTTP 400, tanpa prediksi | Lulus |

| 5 | Privasi log | test\_5\_privasi\_log | Tidak menyimpan nama atau NIM; log menggunakan ID acak, waktu, kategori, dan probabilitas tinggi sesuai implementasi | Lulus |

| 6 | Halaman /prioritas | test\_6\_halaman\_konselor | Terurut menurut probabilitas tinggi + catatan tinjauan konselor | Lulus |



Skenario lulus: 6 dari 6.



\## Cek manual (11 Des 2026, 16.48-16.56 WIB)

\- Hasil kuesioner menampilkan kategori, kode hasil acak, pernyataan "BUKAN diagnosis", dan kontak layanan konseling (docs/bukti/hasil\_tinggi.png).

\- /prioritas tanpa token ditolak dengan pesan "Halaman ini khusus konselor" (docs/bukti/prioritas\_ditolak.png).

\- /prioritas dengan token menampilkan id acak, waktu, probabilitas tinggi terurut menurun, dan catatan "Perlu tinjauan konselor" tanpa nama atau NIM (docs/bukti/prioritas\_daftar.png).



\## Temuan dan risiko

\- Token konselor dikirim lewat URL (?token=...); berpotensi tersimpan di riwayat browser dan log server.

\- Waktu masuk ditampilkan sampai menit; dapat meningkatkan risiko re-identifikasi.

\- Log menyimpan p\_tinggi (bukan hanya id, waktu, kategori seperti di panduan); perlu persetujuan kelompok.

\- Kontak konseling pada saat uji perlu dipastikan sebagai kontak resmi Unit Layanan Konseling UNP.

