"""
==========================================================
KONTRAK DATA  (dibaca SEMUA anggota sebelum mulai ngoding)
==========================================================

Supaya fungsi buatan orang berbeda bisa nyambung, semua pakai bentuk data ini.
Kalau mau mengubah, sepakati dulu di grup, lalu ubah di sini.

kriteria     : list[str], urut prioritas.        contoh: ["Python", "Desain", "Laporan"]
               id_skill = posisi di list ini (mulai dari 0).
skor_minimal : int (1-5).

jobdesc      : dict
    {"nama": "Bikin GUI", "skill": "Desain", "urgensi": 1, "id_skill": 1}
    urgensi 1 = kritikal ... 3 = pendukung

anggota      : dict
    {"nama": "Budi Santoso",
     "skor": [4, 2, 5],        # satu skor per kriteria, urutan sama dengan kriteria
     "total_skor": 11,         # diisi oleh hitung_total_skor
     "jml_tugas": 0,           # bertambah 1 tiap menang jobdesc
     "tugas": []}              # isinya dict tugas (di bawah)

tugas (isi list "tugas" milik anggota) : dict
    {"nama": "Bikin GUI", "skor": 2, "butuh_pendampingan": True}

Urutan input paling awal = posisi di list anggota (index 0 paling awal).
"""
