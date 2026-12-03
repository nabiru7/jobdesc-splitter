"""
penyimpanan.py  --  Pemilik: Foby Rio Yudanto
==============================================
Baca dulu kontrak data di logic/__init__.py.
Cara cek: jalankan  `python src/logic/penyimpanan.py`
Rancangan format berkas (pemisah "|"), satu baris satu data:
    KRITERIA|a|b|c
    MINIMAL|3
    JOBDESC|nama|skill|urgensi
    ANGGOTA|nama|s1|s2|s3
Setelah format ini final, ISI bagian "Format Data" di README.md (itu tugasmu juga).
"""


# ---------------------------------------------------------------
# 1) simpan_data
# ---------------------------------------------------------------
def simpan_data(path, kriteria, skor_minimal, daftar_jobdesc, daftar_anggota):
    """Tulis semua data ke berkas teks."""
    # HINT: with open(path, "w", encoding="utf-8") as f:  ... f.write("...\n")
    #       "|".join(list_teks) menggabung list teks dengan pemisah "|".
    #       Angka harus diubah ke teks dulu dengan str().
    #
    # CONTOH SERUPA: menyimpan daftar kontak, format  KONTAK|nama|nomor
    #
    #   def simpan_kontak(path, daftar):                # daftar = [("Budi", "0812")]
    #       with open(path, "w", encoding="utf-8") as f:
    #           for nama, nomor in daftar:
    #               f.write("KONTAK|" + nama + "|" + nomor + "\n")
    raise NotImplementedError


# ---------------------------------------------------------------
# 2) muat_data
# ---------------------------------------------------------------
def muat_data(path):
    """Baca berkas. Return (kriteria, skor_minimal, daftar_jobdesc, daftar_anggota),
    atau None bila berkas tidak ada."""
    # HINT 1: baca per baris: for baris in f:   lalu  baris.strip().split("|")
    #         kata pertama (bagian[0]) menentukan jenis baris -> pakai if / elif.
    # HINT 2: berkas tidak ada -> Python melempar FileNotFoundError (tangkap dengan try/except).
    # HINT 3: data hasil baca harus sama bentuknya dengan kontrak data:
    #         angka dikembalikan jadi int; jobdesc perlu "id_skill"
    #         (posisi skill di list kriteria, kriteria.index(skill));
    #         anggota perlu total_skor 0, jml_tugas 0, tugas [].
    # HINT 4: baris kosong atau baris dengan awalan tak dikenal sebaiknya diabaikan.
    #
    # CONTOH SERUPA: membaca daftar kontak dari format di atas
    #
    #   def muat_kontak(path):
    #       hasil = []
    #       try:
    #           with open(path, "r", encoding="utf-8") as f:
    #               for baris in f:
    #                   bagian = baris.strip().split("|")
    #                   if bagian[0] == "KONTAK":
    #                       hasil.append((bagian[1], bagian[2]))
    #       except FileNotFoundError:
    #           return None
    #       return hasil
    raise NotImplementedError


if __name__ == "__main__":
    from _cek import cek

    kriteria = ["A", "B"]
    jobs = [{"nama": "J1", "skill": "B", "urgensi": 2, "id_skill": 1}]
    angg = [{"nama": "Ani Lestari", "skor": [3, 4], "total_skor": 7, "jml_tugas": 0, "tugas": []}]

    def _bolak_balik():
        simpan_data("_tes_data.txt", kriteria, 3, jobs, angg)
        k, m, j, a = muat_data("_tes_data.txt")
        return (k, m, j[0]["id_skill"], a[0]["nama"], a[0]["skor"])

    cek("simpan lalu muat", _bolak_balik, (), (["A", "B"], 3, 1, "Ani Lestari", [3, 4]))
    cek("berkas tidak ada", muat_data, ("tidak_ada.txt",), None)
