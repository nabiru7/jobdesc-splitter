"""
praproses.py  --  Pemilik: Nabeel Wiguna Rahman
================================================
Baca dulu kontrak data di logic/__init__.py.
Cara cek: jalankan  `python src/logic/praproses.py`  (baca laporan OK/SALAH di bawah).
Kerjakan dari atas ke bawah. Hapus `raise NotImplementedError` setelah kamu isi fungsinya.
Buntu > 30 menit? Tanya di grup.
"""


# ---------------------------------------------------------------
# 1) hitung_total_skor  (paling mudah)
# ---------------------------------------------------------------
def hitung_total_skor(skor_list):
    """Jumlah semua skor satu anggota. Contoh: [4, 2, 5] -> 11"""
    # HINT: pola "siapkan wadah -> ulangi -> isi wadah -> return".
    #
    # CONTOH SERUPA (bukan jawabannya): menghitung ada berapa angka genap di list
    #
    #   def hitung_genap(angka_list):
    #       banyak = 0                      # 1. siapkan wadah awal
    #       for angka in angka_list:        # 2. ambil satu per satu
    #           if angka % 2 == 0:
    #               banyak = banyak + 1     # 3. isi wadah
    #       return banyak                   # 4. kembalikan hasil
    #
    # Pikirkan: pada tugasmu, wadahnya diisi dengan apa, dan kapan?
    # (Python punya sum(), tapi coba dulu pakai for supaya paham polanya.)
    total = 0
    for skor in skor_list:
        total = total + skor
    return total


# ---------------------------------------------------------------
# 2) hitung_kuota_maks
# ---------------------------------------------------------------
def hitung_kuota_maks(jml_job, jml_member):
    """Batas maksimal tugas per anggota, dibulatkan ke atas.
    Contoh: 7 job, 3 member -> 3"""
    # HINT: `//` adalah pembagian yang membuang desimal (7 // 3 = 2).
    # Kita butuh pembulatan KE ATAS. Rumusnya sudah ada di JOBDESC.md;
    # tugasmu: coba di kertas dengan 7 job/3 member, 6 job/3 member, 1 job/5 member
    # sampai paham kenapa rumus itu bekerja.
    #
    # CONTOH SERUPA: berapa lembar kertas untuk 25 soal bila 10 soal per lembar?
    #   lembar = (25 + 10 - 1) // 10     # hasil 3, bukan 2
    if jml_member <= 0:
        return 0
    return (jml_job + jml_member - 1) // jml_member


# ---------------------------------------------------------------
# 3) urutkan_jobdesc  (paling menantang, wajib manual, dilarang sorted()/.sort())
# ---------------------------------------------------------------
def urutkan_jobdesc(daftar_jobdesc):
    """Kembalikan LIST BARU: urgensi kecil->besar, kalau sama id_skill kecil->besar."""
    # HINT 1: salin dulu supaya list asli tidak berubah:  data = daftar_jobdesc[:]
    # HINT 2: Bubble Sort = bandingkan dua tetangga, tukar bila urutannya salah,
    #         ulangi sampai satu putaran penuh tanpa tukar.
    #
    # CONTOH SERUPA: Bubble Sort daftar produk berdasarkan harga (satu kunci)
    #
    #   def urutkan_harga(produk):
    #       data = produk[:]
    #       n = len(data)
    #       for putaran in range(n - 1):
    #           for i in range(n - 1 - putaran):
    #               if data[i]["harga"] > data[i + 1]["harga"]:        # urutan salah?
    #                   data[i], data[i + 1] = data[i + 1], data[i]    # tukar
    #       return data
    #
    # HINT 3 (dua kunci): bagian `data[i]["harga"] > data[i+1]["harga"]` harus jadi
    #   "kiri lebih besar dari kanan menurut (urgensi, lalu id_skill)".
    #   Python bisa membandingkan tuple: (1, 5) < (2, 1) -> True ; (1, 5) < (1, 7) -> True
    #   Coba ketik itu di terminal Python untuk melihatnya sendiri.
    data = daftar_jobdesc[:]
    n = len(data)

    for putaran in range(n - 1):
        tukar = False
        for i in range(n - 1 - putaran):
            kiri = (data[i]["urgensi"], data[i]["id_skill"])
            kanan = (data[i + 1]["urgensi"], data[i + 1]["id_skill"])
            if kiri > kanan:
                data[i], data[i + 1] = data[i + 1], data[i]
                tukar = True
        if not tukar:
            break

    return data


if __name__ == "__main__":
    from _cek import cek

    cek("total_skor", hitung_total_skor, ([4, 2, 5],), 11)
    cek("kuota 7/3", hitung_kuota_maks, (7, 3), 3)
    cek("kuota 6/3", hitung_kuota_maks, (6, 3), 2)
    cek("kuota 1/5", hitung_kuota_maks, (1, 5), 1)

    contoh = [
        {"nama": "A", "urgensi": 2, "id_skill": 0},
        {"nama": "B", "urgensi": 1, "id_skill": 2},
        {"nama": "C", "urgensi": 1, "id_skill": 1},
    ]
    cek("urutkan", lambda d: [j["nama"] for j in urutkan_jobdesc(d)], (contoh,), ["C", "B", "A"])
