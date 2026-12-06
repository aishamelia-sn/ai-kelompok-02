# Kamus Data: kuesioner_stres.csv
Data SINTETIS (bukan data klinis), 800 responden, dibuat `src/buat_dataset.py` (seed 2). Tanpa nama dan NIM.

| Kolom | Tipe | Keterangan | Data pribadi? |
|---|---|---|---|
| id_responden | teks | Kode acak (R1000...), bukan NIM, bukan fitur | Tidak (acak) |
| jenis_kelamin | kategori L/P | Tidak dipakai sebagai fitur; hanya untuk audit fairness | Atribut sensitif (audit saja) |
| semester | angka 1-8 | Semester berjalan | Tidak |
| beban_sks | angka 12-24 | SKS yang diambil | Tidak |
| jam_tidur | angka 3-10 | Rata-rata jam tidur per hari | Terkait kesehatan |
| jam_kerja | angka 0-24 | Jam kerja paruh waktu per minggu | Tidak |
| jam_layar | angka 1-16 | Jam di depan layar per hari | Tidak |
| olahraga_per_minggu | angka 0-5 | Hari berolahraga per minggu | Terkait kesehatan |
| dukungan_sosial | skala 1-5 | Persepsi dukungan teman/keluarga | Terkait kesehatan |
| ipk | angka 1,5-4,0 | IPK terakhir | Tidak (tanpa identitas) |
| risiko_stres | kategori | LABEL: rendah / sedang / tinggi | Data kesehatan (spesifik, UU PDP) |

Proporsi kelas: rendah 41,9%, sedang 38,9%, tinggi 19,2%.
Data nyata (kuesioner sendiri) hanya boleh dipakai dengan lembar persetujuan, tanpa nama/NIM, dan tidak diunggah ke GitHub.
