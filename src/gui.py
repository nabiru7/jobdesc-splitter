"""
gui.py  --  Pemilik: Huda Saputra
==================================
Antarmuka tkinter. GUI HANYA memanggil fungsi dari src/logic/, tanpa logika pembagian.
Jalankan dari folder utama proyek: python src/gui.py
"""

import tkinter as tk
from tkinter import messagebox, ttk

from logic.output import format_rekap
from logic.praproses import hitung_kuota_maks, hitung_total_skor, urutkan_jobdesc
from logic.seleksi import alokasi_semua
from logic.validasi import parse_baris_anggota, validasi_semua_input, validasi_skor


def main():
    root = tk.Tk()
    root.title("Jobdesc Splitter")
    root.geometry("680x480")

    daftar_kriteria = []
    daftar_jobdesc = []
    daftar_anggota = []

    notebook = ttk.Notebook(root)
    notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    # --- Tab 1: Kemampuan & Skor Minimal ---
    tab_kriteria = ttk.Frame(notebook, padding=10)
    notebook.add(tab_kriteria, text="1. Kemampuan")

    tk.Label(tab_kriteria, text="Skor Minimal (1-5):").grid(row=0, column=0, sticky="w", pady=4)
    entri_minimal = tk.Entry(tab_kriteria, width=10)
    entri_minimal.insert(0, "3")
    entri_minimal.grid(row=0, column=1, sticky="w", pady=4)

    tk.Label(tab_kriteria, text="Nama Kemampuan (urut prioritas):").grid(row=1, column=0, sticky="w", pady=4)
    entri_kriteria = tk.Entry(tab_kriteria, width=28)
    entri_kriteria.grid(row=1, column=1, sticky="w", pady=4)

    list_kriteria = tk.Listbox(tab_kriteria, width=45, height=10)
    list_kriteria.grid(row=2, column=0, columnspan=3, sticky="we", pady=8)

    def tambah_kriteria():
        nama = entri_kriteria.get().strip()
        if not nama:
            messagebox.showwarning("Peringatan", "Nama kemampuan tidak boleh kosong.")
            return
        if nama in daftar_kriteria:
            messagebox.showwarning("Peringatan", "Kemampuan sudah ada.")
            return
        daftar_kriteria.append(nama)
        list_kriteria.insert(tk.END, f"{len(daftar_kriteria)}. {nama}")
        entri_kriteria.delete(0, tk.END)
        combo_skill["values"] = daftar_kriteria
        if len(daftar_kriteria) == 1:
            combo_skill.current(0)

    def hapus_kriteria():
        pilihan = list_kriteria.curselection()
        if not pilihan:
            return
        idx = pilihan[0]
        daftar_kriteria.pop(idx)
        list_kriteria.delete(0, tk.END)
        for i, item in enumerate(daftar_kriteria, start=1):
            list_kriteria.insert(tk.END, f"{i}. {item}")
        combo_skill["values"] = daftar_kriteria
        combo_skill.set(daftar_kriteria[0] if daftar_kriteria else "")

    tk.Button(tab_kriteria, text="Tambah", command=tambah_kriteria).grid(row=1, column=2, padx=5)
    tk.Button(tab_kriteria, text="Hapus Terpilih", command=hapus_kriteria).grid(row=3, column=0, sticky="w")

    # --- Tab 2: Jobdesc ---
    tab_jobdesc = ttk.Frame(notebook, padding=10)
    notebook.add(tab_jobdesc, text="2. Jobdesc")

    tk.Label(tab_jobdesc, text="Nama Jobdesc:").grid(row=0, column=0, sticky="w", pady=4)
    entri_job = tk.Entry(tab_jobdesc, width=28)
    entri_job.grid(row=0, column=1, sticky="w", pady=4)

    tk.Label(tab_jobdesc, text="Skill Dibutuhkan:").grid(row=1, column=0, sticky="w", pady=4)
    combo_skill = ttk.Combobox(tab_jobdesc, state="readonly", width=25)
    combo_skill.grid(row=1, column=1, sticky="w", pady=4)

    tk.Label(tab_jobdesc, text="Urgensi (1-3):").grid(row=2, column=0, sticky="w", pady=4)
    entri_urgensi = tk.Entry(tab_jobdesc, width=10)
    entri_urgensi.insert(0, "1")
    entri_urgensi.grid(row=2, column=1, sticky="w", pady=4)

    list_jobdesc = tk.Listbox(tab_jobdesc, width=55, height=9)
    list_jobdesc.grid(row=3, column=0, columnspan=3, sticky="we", pady=8)

    def tambah_jobdesc():
        nama = entri_job.get().strip()
        skill = combo_skill.get().strip()
        urgensi_teks = entri_urgensi.get().strip()

        if not nama or not skill:
            messagebox.showwarning("Peringatan", "Nama jobdesc dan skill harus diisi.")
            return
        if not urgensi_teks.isdigit() or not (1 <= int(urgensi_teks) <= 3):
            messagebox.showwarning("Peringatan", "Urgensi harus angka 1 sampai 3.")
            return

        urgensi = int(urgensi_teks)
        id_skill = daftar_kriteria.index(skill)
        daftar_jobdesc.append({
            "nama": nama,
            "skill": skill,
            "id_skill": id_skill,
            "urgensi": urgensi,
        })
        list_jobdesc.insert(tk.END, f"{nama} | Skill: {skill} | Urgensi: {urgensi}")
        entri_job.delete(0, tk.END)

    def hapus_jobdesc():
        pilihan = list_jobdesc.curselection()
        if not pilihan:
            return
        idx = pilihan[0]
        daftar_jobdesc.pop(idx)
        list_jobdesc.delete(idx)

    tk.Button(tab_jobdesc, text="Tambah Jobdesc", command=tambah_jobdesc).grid(row=2, column=2, padx=5)
    tk.Button(tab_jobdesc, text="Hapus Terpilih", command=hapus_jobdesc).grid(row=4, column=0, sticky="w")

    # --- Tab 3: Anggota ---
    tab_anggota = ttk.Frame(notebook, padding=10)
    notebook.add(tab_anggota, text="3. Anggota")

    tk.Label(
        tab_anggota,
        text="Format: Nama Skor1 Skor2 ... (pisahkan spasi, skor 1-5 sesuai urutan kemampuan)",
    ).grid(row=0, column=0, columnspan=3, sticky="w", pady=4)

    entri_anggota = tk.Entry(tab_anggota, width=45)
    entri_anggota.grid(row=1, column=0, columnspan=2, sticky="we", pady=4)

    list_anggota = tk.Listbox(tab_anggota, width=55, height=10)
    list_anggota.grid(row=2, column=0, columnspan=3, sticky="we", pady=8)

    def tambah_anggota():
        if not daftar_kriteria:
            messagebox.showwarning("Peringatan", "Isi daftar kemampuan di Tab 1 terlebih dahulu.")
            return
        baris = entri_anggota.get().strip()
        anggota = parse_baris_anggota(baris, len(daftar_kriteria))
        if anggota is None:
            messagebox.showwarning(
                "Format Salah",
                f"Gunakan format: Nama diikuti {len(daftar_kriteria)} angka skor (1-5).",
            )
            return
        daftar_anggota.append(anggota)
        skor_str = " ".join(str(s) for s in anggota["skor"])
        list_anggota.insert(tk.END, f"{anggota['nama']} | Skor: {skor_str}")
        entri_anggota.delete(0, tk.END)

    def hapus_anggota():
        pilihan = list_anggota.curselection()
        if not pilihan:
            return
        idx = pilihan[0]
        daftar_anggota.pop(idx)
        list_anggota.delete(idx)

    tk.Button(tab_anggota, text="Tambah Anggota", command=tambah_anggota).grid(row=1, column=2, padx=5)
    tk.Button(tab_anggota, text="Hapus Terpilih", command=hapus_anggota).grid(row=3, column=0, sticky="w")

    # --- Tab 4: Bagi Tugas & Hasil ---
    tab_hasil = ttk.Frame(notebook, padding=10)
    notebook.add(tab_hasil, text="4. Hasil")

    area_hasil = tk.Text(tab_hasil, width=70, height=18, font=("Courier", 10))
    area_hasil.pack(fill=tk.BOTH, expand=True, pady=(8, 0))

    def bagi_tugas():
        skor_min_teks = entri_minimal.get().strip()
        if not validasi_skor(skor_min_teks):
            messagebox.showerror("Error", "Skor minimal harus angka bulat 1 sampai 5.")
            return
        skor_minimal = int(skor_min_teks)

        ok, pesan = validasi_semua_input(daftar_kriteria, daftar_anggota, daftar_jobdesc)
        if not ok:
            messagebox.showerror("Validasi Gagal", pesan)
            return

        # Reset state anggota sebelum alokasi ulang
        salinan_anggota = []
        for a in daftar_anggota:
            salinan_anggota.append({
                "nama": a["nama"],
                "skor": list(a["skor"]),
                "total_skor": hitung_total_skor(a["skor"]),
                "jml_tugas": 0,
                "tugas": [],
            })

        kuota_maks = hitung_kuota_maks(len(daftar_jobdesc), len(salinan_anggota))
        jobdesc_terurut = urutkan_jobdesc(list(daftar_jobdesc))
        alokasi_semua(jobdesc_terurut, salinan_anggota, skor_minimal, kuota_maks)

        rekap = format_rekap(salinan_anggota)
        area_hasil.delete("1.0", tk.END)
        area_hasil.insert(tk.END, rekap)

    tk.Button(tab_hasil, text="Bagi Tugas", command=bagi_tugas).pack(anchor="w")

    root.mainloop()


if __name__ == "__main__":
    main()
