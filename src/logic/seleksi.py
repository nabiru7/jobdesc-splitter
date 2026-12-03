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
    """Buang anggota yang jml_tugas >= kuota_maks. Return list sisa."""
    # HINT: for + if + append ke list hasil baru. Jangan menghapus dari list asli
    #       saat sedang di-for (sumber bug klasik).
    raise NotImplementedError


# 2) -------------------------------------------------------------
def filter_kompetensi(kandidat, id_skill, skor_minimal):
    """Return (list_terbaik, butuh_pendampingan).
    list_terbaik = semua kandidat yang skornya sama-sama tertinggi pada skill itu."""
    # HINT (pecah jadi 4 langkah, tulis sebagai komentar dulu baru kode):
    #   a. kumpulkan kandidat dengan skor[id_skill] >= skor_minimal  -> `lolos`
    #   b. kalau `lolos` kosong: kolam = kandidat, flag = True ; kalau tidak: kolam = lolos, flag = False
    #   c. cari skor tertinggi di `kolam`
    #   d. kumpulkan SEMUA di `kolam` yang skornya == skor tertinggi (itulah yang "seri")
    #
    # CONTOH SERUPA untuk langkah c-d: memilih kurir dengan rating tertinggi,
    # tetapi yang seri tetap dibawa ke tahap berikutnya
    #
    #   def kurir_terbaik(daftar):
    #       tertinggi = 0
    #       for k in daftar:
    #           if k["rating"] > tertinggi:
    #               tertinggi = k["rating"]
    #       return [k for k in daftar if k["rating"] == tertinggi]
    #
    # Catatan: dengan kuota yang dibulatkan ke atas, `kandidat` seharusnya tidak pernah
    # kosong. Tetap pikirkan apa yang terjadi bila kosong.
    raise NotImplementedError


# 3) -------------------------------------------------------------
def tiebreak_beban(kandidat):
    """Dari yang seri, simpan yang jml_tugas PALING SEDIKIT (bisa lebih dari satu)."""
    # HINT: pola sama dengan langkah c-d di filter_kompetensi, tetapi mencari yang TERENDAH.
    raise NotImplementedError


# 4) -------------------------------------------------------------
def tiebreak_spesialis(kandidat):
    """Simpan yang total_skor PALING RENDAH (spesialis dipilih dulu daripada generalis)."""
    # HINT: lagi pola "cari nilai terendah lalu kumpulkan yang sama".
    #       Pikirkan: apakah tiga fungsi mirip ini bisa berbagi satu fungsi bantu
    #       (mis. _ambil_terendah(kandidat, kunci))? Itu opsional, boleh dikerjakan belakangan.
    raise NotImplementedError


# 5) -------------------------------------------------------------
def penentu_akhir(kandidat):
    """Masih seri? Pilih yang urutan inputnya paling awal. Return SATU anggota."""
    # HINT: urutan input = urutan di list. Kalau list-mu tidak diacak oleh fungsi
    #       sebelumnya, "paling awal" itu mudah dicari. Pastikan tiap filter di atas
    #       menjaga urutan aslinya.
    raise NotImplementedError


# 6) -------------------------------------------------------------
def alokasi_semua(jobdesc_terurut, daftar_anggota, skor_minimal, kuota_maks):
    """Bagikan semua jobdesc. Return daftar_anggota yang sudah terisi tugasnya."""
    # HINT: for tiap jobdesc, rangkai 5 fungsi di atas secara berurutan
    #       (hasil satu fungsi jadi masukan fungsi berikutnya).
    #       Setelah dapat pemenang: pemenang["jml_tugas"] += 1 dan
    #       pemenang["tugas"].append({"nama": ..., "skor": skor pemenang pada skill itu,
    #                                 "butuh_pendampingan": flag dari filter_kompetensi})
    #       Karena dict itu "dibagi bersama", mengubah pemenang otomatis mengubah isi
    #       daftar_anggota (jelaskan kenapa begitu, nanti bisa ditanya saat review).
    raise NotImplementedError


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
