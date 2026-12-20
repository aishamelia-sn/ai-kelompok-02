"""Daftar pertanyaan kuesioner (SATU SUMBER untuk tampilan form dan validasi).
Setiap item = satu fitur model. Mengubah rentang di sini otomatis mengubah form dan validasi.
Definisi tiap pertanyaan harus selaras dengan kamus data dari Data Engineer (data/README.md)."""

# tipe: "angka" | "pilih" | "skala"
KUESIONER = [
    {"id": "semester", "tipe": "pilih", "min": 1, "max": 9, "nama": "semester",
     "tanya": "Sekarang kamu berada di semester berapa?",
     "bantuan": "Pilih semester yang sedang berjalan. Pilih \"9 atau lebih\" bila kamu sudah melewati semester 8 "
                "(misalnya masih mengerjakan skripsi atau tugas akhir).",
     "opsi": [(i, f"Semester {i}") for i in range(1, 9)] + [(9, "Semester 9 atau lebih")]},
    {"id": "beban_sks", "tipe": "angka", "min": 12, "max": 24, "nama": "beban SKS", "langkah": 1,
     "tanya": "Berapa total SKS yang kamu ambil semester ini?",
     "bantuan": "Isi angka 12 sampai 24."},
    {"id": "jam_tidur", "tipe": "angka", "min": 3, "max": 10, "nama": "jam tidur per hari", "langkah": 0.5,
     "tanya": "Dalam sebulan terakhir, rata-rata berapa jam kamu tidur setiap hari?",
     "bantuan": "Isi angka 3 sampai 10 jam. Boleh desimal, gunakan titik, misalnya 6.5."},
    {"id": "jam_kerja", "tipe": "angka", "min": 0, "max": 40, "nama": "jam kerja per minggu", "langkah": 1,
     "tanya": "Berapa jam per minggu kamu bekerja paruh waktu (kerja sampingan atau freelance)?",
     "bantuan": "Isi 0 jika kamu tidak bekerja."},
    {"id": "jam_layar", "tipe": "angka", "min": 0, "max": 24, "nama": "jam layar per hari", "langkah": 0.5,
     "tanya": "Rata-rata berapa jam per hari kamu menatap layar (HP, laptop, atau TV)?",
     "bantuan": "Hitung total sehari, termasuk untuk kuliah dan hiburan."},
    {"id": "olahraga_per_minggu", "tipe": "pilih", "min": 0, "max": 5, "nama": "hari olahraga per minggu",
     "tanya": "Dalam seminggu terakhir, berapa hari kamu berolahraga minimal 30 menit?",
     "bantuan": "Jalan cepat, lari, senam, atau olahraga lain dihitung.",
     "opsi": [(0, "Tidak pernah")] + [(i, f"{i} hari") for i in range(1, 5)] + [(5, "5 hari atau lebih")]},
    {"id": "dukungan_sosial", "tipe": "skala", "min": 1, "max": 5, "nama": "dukungan sosial",
     "tanya": "Seberapa kamu merasa didukung oleh teman atau keluarga saat menghadapi masalah?",
     "bantuan": "1 = tidak merasa didukung sama sekali, 5 = sangat merasa didukung.",
     "opsi": [(1, "1"), (2, "2"), (3, "3"), (4, "4"), (5, "5")], "ujung": ("Tidak terdukung", "Sangat terdukung")},
    {"id": "ipk", "tipe": "angka", "min": 0, "max": 4, "nama": "IPK", "langkah": 0.01,
     "tanya": "Berapa IPK terakhirmu?",
     "bantuan": "Isi dengan titik sebagai tanda desimal, skala 0 sampai 4, misalnya 3.25. "
                "Mahasiswa semester 1 yang belum punya IPK boleh mengosongkannya.",
     "boleh_kosong_semester": 1},
]

# Nilai pengganti IPK untuk semester 1 yang belum punya IPK: median IPK data latih (data/kuesioner_stres.csv).
IPK_PENGGANTI = 3.22
CATATAN_IPK = ("IPK tidak diisi, jadi perkiraan memakai nilai tengah IPK data latih (3,22). "
               "Hasil ini kurang akurat dibanding bila IPK diisi.")

# Model dilatih pada semester 1-8, jadi "9 atau lebih" dihitung sebagai 8 saat prediksi (tidak mengekstrapolasi).
SEMESTER_MAKS_MODEL = 8

RENTANG = {k["id"]: (k["min"], k["max"], k["nama"]) for k in KUESIONER}

TEKS_PERSETUJUAN = ("Saya setuju jawaban saya diproses untuk skrining ini. Tidak ada nama atau NIM yang disimpan, "
                    "dan jawaban kuesioner tidak disimpan. Saya boleh menolak tawaran konseling tanpa konsekuensi akademik.")
