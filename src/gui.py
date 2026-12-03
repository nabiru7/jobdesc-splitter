"""
gui.py  --  Pemilik: Huda Saputra
==================================
Antarmuka tkinter. GUI HANYA memanggil fungsi dari src/logic/, tanpa logika pembagian.
Lihat contoh widget:   python src/gui.py --contoh
Jalankan versi proyek: python src/gui.py

Layar yang dibutuhkan (kerjakan satu per satu, tes per layar):
  1. kemampuan (urut prioritas) + skor minimal
  2. jobdesc (nama, skill, urgensi 1-3)
  3. anggota (nama + skor tiap kemampuan)
  4. tombol "Bagi Tugas"
  5. area hasil (rekap per anggota, dengan bar dan peringatan)
"""

import sys
import tkinter as tk
from tkinter import messagebox

# DATA DUMMY untuk menguji tampilan sebelum logic selesai (bentuk = kontrak data)
KRITERIA_DUMMY = ["Python", "Desain", "Laporan"]
ANGGOTA_DUMMY = [
    {"nama": "Ani", "skor": [5, 2, 3], "total_skor": 10, "jml_tugas": 1,
     "tugas": [{"nama": "Bikin GUI", "skor": 2, "butuh_pendampingan": True}]},
]
TEKS_REKAP_DUMMY = "Ani\n  - Bikin GUI [■■□□□] 2/5 [!] Butuh Pendampingan"


def contoh_generik():
    """CONTOH WIDGET DASAR (bukan layar proyek): daftar belanja. Hapus nanti bila sudah paham."""
    root = tk.Tk()
    root.title("Contoh: Daftar Belanja")

    tk.Label(root, text="Nama barang:").grid(row=0, column=0, padx=5, pady=5)
    entri = tk.Entry(root, width=25)
    entri.grid(row=0, column=1)
    daftar = tk.Listbox(root, width=40, height=8)
    daftar.grid(row=1, column=0, columnspan=3, padx=5, pady=5)

    def tambah():
        teks = entri.get().strip()
        if teks == "":
            messagebox.showwarning("Peringatan", "Nama barang tidak boleh kosong")
            return
        daftar.insert(tk.END, teks)
        entri.delete(0, tk.END)

    tk.Button(root, text="Tambah", command=tambah).grid(row=0, column=2, padx=5)
    root.mainloop()


def main():
    # HINT:
    #  - Mulai dari jendela kosong + satu Label, jalankan, baru tambah widget satu per satu.
    #  - Banyak layar: bisa pakai beberapa tk.Frame lalu tampilkan/sembunyikan,
    #    atau tkinter.ttk.Notebook (tab). Pilih yang lebih mudah buatmu.
    #  - Mengambil isi kotak isian: entri.get(); tombol memanggil fungsi lewat command=namaFungsi
    #    (tanpa tanda kurung).
    #  - Area hasil: tk.Text. Mengisi: teks.delete("1.0", tk.END) lalu teks.insert(tk.END, isi).
    #  - Font monospace (mis. "Courier") membuat bar ■□ rata.
    #  - Awal: isi area hasil dengan TEKS_REKAP_DUMMY supaya bisa menata tampilan.
    #  - Nanti, alur di tombol "Bagi Tugas": kumpulkan data dari widget -> validasi_semua_input
    #    -> (isi total_skor, hitung kuota, urutkan jobdesc) -> alokasi_semua -> format_rekap
    #    -> tampilkan. Kalau validasi gagal: messagebox.showerror(...).
    raise NotImplementedError


if __name__ == "__main__":
    if "--contoh" in sys.argv:
        contoh_generik()
    else:
        main()