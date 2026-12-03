"""
output.py  --  Pemilik: Elvan Firdaus Gunandar
===============================================
Baca dulu kontrak data di logic/__init__.py.
Cara cek: jalankan  `python src/logic/output.py`
ATURAN: fungsi di sini hanya MENGEMBALIKAN teks (return), tidak boleh print().
"""


# ---------------------------------------------------------------
# 1) buat_bar  (paling mudah)
# ---------------------------------------------------------------
def buat_bar(skor, maks=5):
    """buat_bar(4) -> "[■■■■□] 4/5" """
    return "[" + "■" * skor + "□" * (maks - skor) + "] " + str(skor) + "/" + str(maks)


# ---------------------------------------------------------------
# 2) format_rekap
# ---------------------------------------------------------------
def format_rekap(daftar_anggota):
    """Satu teks panjang berisi rekap semua anggota (lihat bentuk anggota di kontrak)."""
    # HINT: kumpulkan baris-baris ke dalam list `baris = []`, lalu di akhir
    #       gabung dengan  "\n".join(baris)  dan return.
    #       Struktur: for tiap anggota -> tulis nama -> for tiap tugasnya -> tulis tugas + bar.
    #       Jika tugas["butuh_pendampingan"] bernilai True, tambahkan "[!] Butuh Pendampingan".
    #       Anggota tanpa tugas? Putuskan sendiri tampilannya (misal "(belum ada tugas)").
    #
    # CONTOH SERUPA: nota belanja
    #
    #   def format_nota(daftar_belanja):          # [{"toko": "A", "item": [("Apel", 5000)]}]
    #       baris = []
    #       for toko in daftar_belanja:
    #           baris.append("Toko " + toko["toko"])
    #           for nama, harga in toko["item"]:
    #               baris.append(f"  - {nama}: Rp{harga}")
    #       return "\n".join(baris)
    baris = []

    for anggota in daftar_anggota:
        baris.append("Nama: " + anggota["nama"])

        if not anggota["tugas"]:
            baris.append("  (belum ada tugas)")

        for tugas in anggota["tugas"]:
            nama = tugas["nama"]
            skor = tugas["skor"]

            baris.append(f"  - {nama}: {buat_bar(skor)}")

            if tugas["butuh_pendampingan"]:
                baris.append("    [!] Butuh Pendampingan")

    return "\n".join(baris)


if __name__ == "__main__":
    from _cek import cek

    cek("bar 4", buat_bar, (4,), "[■■■■□] 4/5")
    cek("bar 1", buat_bar, (1,), "[■□□□□] 1/5")
    cek("bar 5", buat_bar, (5,), "[■■■■■] 5/5")

    data = [{"nama": "Ani", "skor": [5, 2], "total_skor": 7, "jml_tugas": 1,
             "tugas": [{"nama": "Bikin GUI", "skor": 2, "butuh_pendampingan": True}]}]
    cek("rekap memuat nama", lambda d: "Ani" in format_rekap(d), (data,), True)
    cek("rekap memuat peringatan", lambda d: "[!] Butuh Pendampingan" in format_rekap(d), (data,), True)
    cek("rekap tipe string", lambda d: isinstance(format_rekap(d), str), (data,), True)
