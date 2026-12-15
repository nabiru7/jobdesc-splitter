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


#   1) fungsi untuk memfilter anggota yang masih memiliki kuota tugas
def filter_kuota(daftar_anggota, kuota_maks):
    sisa = [] 
    for a in daftar_anggota:
        if a["jml_tugas"] < kuota_maks:
            sisa.append(a)
    return sisa

''' penjelasan:
    -def adalah fungsi yg memiliki parameter variabel daftar_anggota dan kuota_maks.
    -[] atau array kosong digunakan untuk menampung anggota yang lolos filter kuota.
    -loop for digunakan untuk memeriksa setiap anggota dalam daftar_anggota.
    -variabel a digunakan untuk menampung setiap anggota dalam daftar_anggota.
    -jika jumlah tugas anggota kurang dari kuota_maks, anggota tersebut ditambahkan ke dalam list sisa.
'''


#   2) fungsi untuk memfilter anggota yang memiliki skor kompetensi minimal
def filter_kompetensi(kandidat, id_skill, skor_minimal):
    if not kandidat:
        return [], False
    
    lolos = [k for k in kandidat if k["skor"][id_skill] >= skor_minimal]
    if not lolos:
        kolam = kandidat
        butuh_pendampingan = True
    else:
        kolam = lolos
        butuh_pendampingan = False
        
    tertinggi = max(k["skor"][id_skill] for k in kolam)
    list_terbaik = [k for k in kolam if k["skor"][id_skill] == tertinggi]
    return list_terbaik, butuh_pendampingan

''' penjelasan:
    -def adalah fungsi yg memiliki parameter variabel kandidat, id_skill, dan skor_minimal
    -jika kandidat kosong, fungsi mengembalikan list kosong dan False.
    -lolos adalah list comprehension yang berisi anggota yang memiliki skor kompetensi minimal.
    -jika tidak ada anggota yang lolos, kolam diisi dengan kandidat dan butuh_pendampingan diatur ke True.
    -jika ada anggota yang lolos, kolam diisi dengan anggota yang lolos dan butuh_pendampingan diatur ke False
    -tertiggi adalah skor tertinggi dari anggota dalam kolam untuk id_skill tertentu.
    -list_terbaik adalah list comprehension yang berisi anggota dengan skor tertinggi untuk id_skill tertentu.
    -fungsi mengembalikan list_terbaik dan butuh_pendampingan.
'''


#   3) fungsi untuk memfilter kandidat yang memiliki beban tugas paling sedikit
def tiebreak_beban(kandidat):
    terendah = kandidat[0]["jml_tugas"]
    for k in kandidat:
        if k["jml_tugas"] < terendah:
            terendah = k["jml_tugas"]
    return [k for k in kandidat if k["jml_tugas"] == terendah]

''' penjelasan:
    -def adalah fungsi yg memiliki parameter variabel kandidat.
    -terendah diinisialisasi dengan jumlah tugas dari kandidat pertama.
    -loop for digunakan untuk memeriksa setiap kandidat dalam list kandidat.
    -jika jumlah tugas kandidat lebih sedikit dari terendah, terendah diperbarui.
    -fungsi mengembalikan list comprehension yang berisi kandidat dengan jumlah tugas sama dengan terendah.
'''


#   4) fungsi untuk memfilter kandidat yang memiliki skor spesialisasi paling tinggi
def tiebreak_spesialis(kandidat):
    if not kandidat:
        return []
    terendah = min(sum(k["skor"]) for k in kandidat)
    return [k for k in kandidat if sum(k["skor"]) == terendah]

''' penjelasan:
    -def adalah fungsi yg memiliki parameter variabel kandidat.
    -jika kandidat kosong, fungsi mengembalikan list kosong.
    -terendah diinisialisasi dengan skor total terendah dari kandidat.
    -fungsi mengembalikan list comprehension yang berisi kandidat dengan skor total sama dengan terendah.
'''


#   5) fungsi untuk menentukan pemenang akhir dari kandidat yang tersisa
def penentu_akhir(kandidat):
    return kandidat[0]

''' penjelasan:
    -def adalah fungsi yg memiliki parameter variabel kandidat.
    -fungsi mengembalikan kandidat pertama dari list kandidat.
    -asumsi: kandidat sudah diurutkan sesuai kriteria sebelumnya, sehingga kandidat pertama adalah pemenang akhir.
'''


#   6) fungsi utama untuk mengalokasikan semua jobdesc ke anggota
def alokasi_semua(jobdesc_terurut, daftar_anggota, skor_minimal, kuota_maks):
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

''' penjelasan:
    -def adalah fungsi yg memiliki parameter variabel jobdesc_terurut, daftar_anggota, skor_minimal, dan kuota_maks.
    -loop for digunakan untuk memproses setiap jobdesc dalam jobdesc_terurut.
    -id_skill diambil dari jobdesc
    -anggota yang lolos filter kuota disimpan dalam lolos_kuota
    -anggota yang lolos filter kompetensi disimpan dalam lolos_kompetensi, dan butuh_pendampingan diatur sesuai hasil filter_kompetensi
    -anggota yang lolos filter beban disimpan dalam lolos_beban
    -anggota yang lolos filter spesialis disimpan dalam lolos_spesialis
    -pemenang ditentukan dari lolos_spesialis menggunakan penentu_akhir
    -jumlah tugas pemenang ditingkatkan dan jobdesc ditambahkan ke daftar tugas pemenang
    -fungsi mengembalikan daftar_anggota yang telah diperbarui dengan tugas yang dialokasikan.
'''


# untuk memudahkan pengujian manual: jalankan python src/logic/seleksi.py, dan lihat hasilnya.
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
