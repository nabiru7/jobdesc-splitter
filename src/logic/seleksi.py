"""
seleksi.py  --  Pemilik: Iurie Nabiil (Ketua)
==============================================
Baca dulu kontrak data di logic/__init__.py.
Cara cek: jalankan  `python src/logic/seleksi.py`
Alur satu jobdesc:  filter_kuota -> filter_kompetensi -> tiebreak_beban
                    -> tiebreak_spesialis -> penentu_akhir
Tiap fungsi menerima list kandidat dan mengembalikan list kandidat yang lebih sempit
(kecuali penentu_akhir yang mengembalikan SATU anggota). Dengan begitu tiap tahap bisa
diuji sendiri dan urutannya bisa dirangkai di alokasi_semua.
"""


# 1) -------------------------------------------------------------
def filter_kuota(daftar_anggota, kuota_maks):
    sisa = [] 
    for a in daftar_anggota:
        if a["jml_tugas"] < kuota_maks:
            sisa.append(a)
    return sisa

# penjelasan:
# def adalah fungsi yg memiliki parameter variabel daftar_anggota dan kuota_maks.
# [] atau array kosong digunakan untuk menampung anggota yang lolos filter kuota.
# loop for digunakan untuk memeriksa setiap anggota dalam daftar_anggota.
# variabel a digunakan untuk menampung setiap anggota dalam daftar_anggota.
# jika jumlah tugas anggota kurang dari kuota_maks, anggota tersebut ditambahkan ke dalam list sisa.

# 2) -------------------------------------------------------------
def filter_kompetensi(kandidat, id_skill, skor_minimal):
    if not kandidat:
        return [], False
    
    # a. kumpulan kandidat yang punya skor skill >= skor_minimal
    lolos = [k for k in kandidat if k["skor"][id_skill] >= skor_minimal]
    
    # b. tentukan kolam dan flag butuh_pendampingan
    if not lolos:
        kolam = kandidat
        butuh_pendampingan = True
    else:
        kolam = lolos
        butuh_pendampingan = False
        
    # c. tentukan skor skill
    tertinggi = max(k["skor"][id_skill] for k in kolam)
    
    # d. kumpulkan kandidat yang punya skor skill tertinggi
    list_terbaik = [k for k in kolam if k["skor"][id_skill] == tertinggi]
    return list_terbaik, butuh_pendampingan

# 3) -------------------------------------------------------------
def tiebreak_beban(kandidat):
    terendah = kandidat[0]["jml_tugas"]
    for k in kandidat:
        if k["jml_tugas"] < terendah:
            terendah = k["jml_tugas"]
    return [k for k in kandidat if k["jml_tugas"] == terendah]


# 4) -------------------------------------------------------------
def tiebreak_spesialis(kandidat):
    # simpan skor paling rendah tiap kandidat (spesialis > generalis)
    if not kandidat:
        return []
    terendah = min(sum(k["skor"]) for k in kandidat)
    return [k for k in kandidat if sum(k["skor"]) == terendah]


# 5) -------------------------------------------------------------
def penentu_akhir(kandidat):
    # jika masih seri, pilih kandidat pertama (urut input)
    return kandidat[0]


# 6) -------------------------------------------------------------
def alokasi_semua(jobdesc_terurut, daftar_anggota, skor_minimal, kuota_maks):
    # bagikan semua jobdesc ke anggota, return daftar_anggota yang sudah diisi tugas
    for job in jobdesc_terurut:
        id_skill = job["id_skill"]
        
        lolos_kuota = filter_kuota(daftar_anggota, kuota_maks)
        lolos_kompetensi, butuh_pendampingan = filter_kompetensi(
            lolos_kuota, id_skill, skor_minimal
            )
        lolos_beban = tiebreak_beban(lolos_kompetensi)
        lolos_spesialis = tiebreak_spesialis(lolos_beban)
        pemenang = penentu_akhir(lolos_spesialis)
        
        pemenang["jml_tugas"] += 1
        pemenang["tugas"].append({
            "nama": job["nama"],
            "skor": pemenang["skor"][id_skill],
            "butuh_pendampingan": butuh_pendampingan
        })
        
    return daftar_anggota



if __name__ == "__main__":
    from _cek import cek

    def _a(nama, skor, jml=0):
        return {"nama": nama, "skor": skor, "total_skor": sum(skor), "jml_tugas": jml, "tugas": []}

    # filter_kuota: A=2 tugas, B=1, C=0, kuota 2 -> hanya B dan C yang lolos
    grup = [_a("A", [3], 2), _a("B", [3], 1), _a("C", [3], 0)]
    cek("filter_kuota", lambda g: [x["nama"] for x in filter_kuota(g, 2)], (grup,), ["B", "C"])

    # tiebreak_beban: yang paling sedikit tugas = C
    cek("tiebreak_beban", lambda g: [x["nama"] for x in tiebreak_beban(g)], (grup,), ["C"])

    # skenario kecil: 2 anggota, 2 jobdesc, kuota 2
    def _skenario():
        angg = [_a("Ani", [5, 2]), _a("Budi", [2, 5])]
        jobs = [{"nama": "J1", "skill": "A", "urgensi": 1, "id_skill": 0},
                {"nama": "J2", "skill": "B", "urgensi": 1, "id_skill": 1}]
        hasil = alokasi_semua(jobs, angg, 3, 2)
        return [(x["nama"], [t["nama"] for t in x["tugas"]]) for x in hasil]

    cek("alokasi_semua", _skenario, (), [("Ani", ["J1"]), ("Budi", ["J2"])])

# DOKUMENTASI
# penjelasan if __name__ == "__main__":
# Setiap file Python punya variabel otomatis bernama __name__.
# - Kalau file dijalankan langsung (python3 src/logic/seleksi.py),
#   isi __name__ adalah "__main__".
# - Kalau file di-import file lain (misalnya oleh cli.py),
#   isi __name__ adalah nama filenya ("seleksi"), bukan "__main__".
# Jadi baris if di bawah artinya: "jalankan blok tes ini hanya kalau
# file ini dijalankan langsung". Saat di-import, blok tes dilewati,
# sehingga tes tidak ikut tampil di program utama.
