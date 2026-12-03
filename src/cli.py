"""
cli.py  --  Pemilik: Iurie Nabiil (Ketua)
==========================================
Antarmuka terminal. Hanya input/print di sini; logika ada di src/logic/.
Jalankan dari folder utama proyek:  python src/cli.py
(Karena dijalankan dari src/, impor memakai `from logic.xxx import ...`)
"""

from logic.praproses import hitung_total_skor, hitung_kuota_maks, urutkan_jobdesc
from logic.validasi import validasi_skor, parse_baris_anggota, validasi_semua_input
from logic.penyimpanan import simpan_data, muat_data
from logic.seleksi import alokasi_semua
from logic.output import format_rekap


# CONTOH GENERIK fungsi input berulang sampai valid (hapus kalau sudah paham):
#
#   def minta_umur():
#       while True:
#           teks = input("Umur (0-120): ")
#           if teks.isdigit() and 0 <= int(teks) <= 120:
#               return int(teks)
#           print("Input tidak valid, coba lagi.")
#
# Pola ini bisa dipakai untuk: skor minimal, jumlah anggota, urgensi, dll.
# Buat 1-2 fungsi bantu seperti ini di atas main() supaya main() tetap rapi.


def main():
    # LANGKAH (tulis kode per langkah, jalankan, baru lanjut):
    #  1. Tanya: muat dari berkas atau input baru? (muat_data bisa mengembalikan None)
    #  2. Input kriteria (urut prioritas) dan skor minimal
    #  3. Input jobdesc: nama, skill (harus ada di kriteria), urgensi 1-3; bentuk dict sesuai kontrak
    #  4. Input anggota: baca satu baris "Nama s1 s2 s3" -> parse_baris_anggota
    #     (None = salah format -> minta ulang)
    #  5. validasi_semua_input -> kalau (False, pesan): tampilkan pesan, jangan lanjut
    #  6. isi total_skor tiap anggota, hitung kuota, urutkan jobdesc, alokasi_semua
    #  7. print(format_rekap(...)); tawarkan simpan_data
    raise NotImplementedError


if __name__ == "__main__":
    main()