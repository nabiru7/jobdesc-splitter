"""
cli.py  --  Pemilik: Iurie Nabiil (Ketua)
==========================================
Antarmuka terminal. Hanya input/print di sini; logika ada di src/logic/.
Jalankan dari folder utama proyek:  python src/cli.py
(Karena dijalankan dari src/, impor memakai `from logic.xxx import ...`)
"""

#   Untuk memudahkan pengujian manual, impor semua fungsi dari logic/ di sini.
from logic.praproses import hitung_total_skor, hitung_kuota_maks, urutkan_jobdesc
from logic.validasi import validasi_skor, parse_baris_anggota, validasi_semua_input
from logic.penyimpanan import simpan_data, muat_data
from logic.seleksi import alokasi_semua
from logic.output import format_rekap

#   Lokasi berkas data (relatif terhadap folder utama proyek)
BERKAS_DATA = "data/data_tim.txt"

#   1. Fungsi utilitas untuk input Y/N pada terminal. Mengembalikan True untuk Y, False untuk N.
def minta_ya_tidak(pertanyaan):
    while True:
        teks = input(f"{pertanyaan} (Y/N)? ").strip().upper()
        if teks in ["Y", "N"]:
            return teks == "Y"
        print("Input tidak valid, coba lagi. Masukkan Y atau N.")
        
'''
Penjelasan:
- minta_ya_tidak: fungsi untuk meminta input Y/N dari pengguna.
- pertanyaan: string yang berisi pertanyaan yang akan ditampilkan kepada pengguna.
- while True: loop yang terus berjalan sampai pengguna memberikan input yang valid.
- teks: variabel yang menyimpan input pengguna setelah di-strip dan diubah menjadi huruf kapital.
- if teks in ["Y", "N"]: memeriksa apakah input pengguna adalah Y atau N.
- return teks == "Y": mengembalikan True jika input adalah Y, dan False jika input adalah N.
- print: menampilkan pesan kesalahan jika input tidak valid.
'''

            
#   2. Fungsi utilitas untuk input angka bulat positif. Mengembalikan angka.
def minta_angka(pertanyaan, minimal, maksimal):
    while True:
        teks = input(pertanyaan).strip()
        if teks.isdigit() and minimal <= int(teks) <= maksimal:
            return int(teks)
        print(f"Input tidak valid, coba lagi. Masukkan angka antara {minimal} dan {maksimal}.")

'''
Penjelasan:
- minta_angka: fungsi untuk meminta input angka bulat positif dari pengguna.
- pertanyaan: string yang berisi pertanyaan yang akan ditampilkan kepada pengguna.
- minimal: nilai minimum yang diperbolehkan untuk input.
- maksimal: nilai maksimum yang diperbolehkan untuk input.
- while True: loop yang terus berjalan sampai pengguna memberikan input yang valid.
- teks: variabel yang menyimpan input pengguna setelah di-strip.
- if teks.isdigit() and minimal <= int(teks) <= maksimal: memeriksa apakah input pengguna adalah angka dan berada dalam rentang yang ditentukan.
- return int(teks): mengembalikan input pengguna sebagai integer jika valid.
- print: menampilkan pesan kesalahan jika input tidak valid.
'''


#   3. Fungsi untuk input data anggota (satu baris per anggota).
#      Jika boleh_kosong=True, menekan Enter pada baris kosong berarti "selesai" (mengembalikan None).
def minta_anggota(kriteria, boleh_kosong=False):
    jumlah_kriteria = len(kriteria)
    contoh = "Budi " + " ".join(["3"] * jumlah_kriteria)
    akhiran = " [Enter = selesai]" if boleh_kosong else ""
    while True:
        baris = input(f"Anggota (Nama + {jumlah_kriteria} skor 1-5 urut: {', '.join(kriteria)}), contoh '{contoh}'{akhiran}: ")
        if baris.strip() == "" and boleh_kosong:
            return None
        hasil = parse_baris_anggota(baris, jumlah_kriteria)
        if hasil is not None:
            return hasil
        print(f"Format salah. Tulis nama lalu {jumlah_kriteria} skor angka 1-5, dipisah spasi.")

'''
Penjelasan:
- minta_anggota: fungsi untuk meminta input data anggota dari pengguna.
- kriteria: list yang berisi nama-nama kriteria yang digunakan untuk menilai anggota
- boleh_kosong: boolean yang menentukan apakah input kosong diperbolehkan (untuk menandai selesai).
- jumlah_kriteria: variabel yang menyimpan jumlah kriteria.
- contoh: string yang berisi contoh format input yang benar.
- akhiran: string yang ditambahkan ke prompt jika input kosong diperbolehkan.
- while True: loop yang terus berjalan sampai pengguna memberikan input yang valid.
- baris: variabel yang menyimpan input pengguna.
- if baris.strip() == "" and boleh_kosong: memeriksa apakah input kosong dan diperbolehkan, jika ya, mengembalikan None.
- hasil: variabel yang menyimpan hasil parsing input menggunakan fungsi parse_baris_anggota.
- if hasil is not None: memeriksa apakah parsing berhasil, jika ya, mengembalikan hasil.
- print: menampilkan pesan kesalahan jika format input salah.
'''


#   4. Fungsi untuk input satu jobdesc dalam SATU baris: nama, skill, urgensi
#      Jika boleh_kosong=True, menekan Enter pada baris kosong berarti "selesai" (mengembalikan None).
def minta_jobdesc(kriteria, boleh_kosong=False):
    contoh = f"Bikin laporan, {kriteria[0]}, 1"
    akhiran = " [Enter = selesai]" if boleh_kosong else ""
    while True:
        baris = input(f"Jobdesc (nama, skill, urgensi 1-3), contoh '{contoh}'{akhiran}: ").strip()
        if baris == "" and boleh_kosong:
            return None
        bagian = [b.strip() for b in baris.split(",")]
        if (len(bagian) == 3 and bagian[0] != "" and bagian[1] in kriteria
                and bagian[2].isdigit() and 1 <= int(bagian[2]) <= 3):
            return {"nama": bagian[0], "urgensi": int(bagian[2]), "skill": bagian[1],
                    "id_skill": kriteria.index(bagian[1])}
        print(f"Format salah. Tulis: nama, skill, urgensi. Skill dari: {', '.join(kriteria)}; urgensi 1-3.")

'''
Penjelasan:
- minta_jobdesc: fungsi untuk meminta input data jobdesc dari pengguna.
- kriteria: list yang berisi nama-nama kriteria yang digunakan untuk menilai jobdesc.
- boleh_kosong: boolean yang menentukan apakah input kosong diperbolehkan (untuk menandai selesai).
- contoh: string yang berisi contoh format input yang benar.
- akhiran: string yang ditambahkan ke prompt jika input kosong diperbolehkan.
- while True: loop yang terus berjalan sampai pengguna memberikan input yang valid.
- baris: variabel yang menyimpan input pengguna setelah di-strip.
- if baris == "" and boleh_kosong: memeriksa apakah input kosong dan diperbolehkan, jika ya, mengembalikan None.
- bagian: list yang berisi tiga elemen hasil split input berdasarkan koma, di-strip dari spasi.
- if (len(bagian) == 3 and bagian[0] != "" and bagian[1] in kriteria and bagian[2].isdigit() and 1 <= int(bagian[2]) <= 3): memeriksa apakah input valid sesuai format yang diharapkan.
- return: mengembalikan dictionary yang berisi nama jobdesc, urgensi, skill, dan id_skill jika input valid.
- print: menampilkan pesan kesalahan jika format input salah.
'''


#   5. Fungsi untuk input semua data baru: kriteria, skor minimal, anggota, jobdesc
def input_baru():
    # 1a. Input kriteria
    kriteria = []
    while True:
        teks = input("Masukkan kriteria (pisahkan dengan koma, misal: Python,SQL,HTML): ")
        kriteria = [k.strip() for k in teks.split(",") if k.strip()]
        if kriteria:
            break
        print("Kriteria tidak boleh kosong, coba lagi.")

    # 1b. Input skor minimal (skala skor 1-5)
    skor_minimal = minta_angka("Skor minimal (1-5): ", 1, 5)
    
    # 2. Input anggota (Enter pada baris kosong = selesai, minimal 1 anggota)
    daftar_anggota = []
    while True:
        anggota = minta_anggota(kriteria, boleh_kosong=len(daftar_anggota) > 0)
        if anggota is None:
            break
        daftar_anggota.append(anggota)
    
    # 3. Input jobdesc (Enter pada baris kosong = selesai, minimal 1 jobdesc)
    daftar_jobdesc = []
    while True:
        jobdesc = minta_jobdesc(kriteria, boleh_kosong=len(daftar_jobdesc) > 0)
        if jobdesc is None:
            break
        daftar_jobdesc.append(jobdesc)
    
    return kriteria, skor_minimal, daftar_jobdesc, daftar_anggota

'''
Penjelasan:
- input_baru: fungsi untuk meminta input semua data baru dari pengguna.
- kriteria: list yang berisi nama-nama kriteria yang digunakan untuk menilai anggota dan jobdesc.
- skor_minimal: integer yang menyimpan skor minimal yang diperbolehkan
- daftar_anggota: list yang berisi dictionary data anggota yang diinput oleh pengguna.
- daftar_jobdesc: list yang berisi dictionary data jobdesc yang diinput oleh pengguna.
- while True: loop yang terus berjalan sampai pengguna memberikan input yang valid untuk kriteria, anggota  dan jobdesc.
- minta_anggota: memanggil fungsi untuk meminta input data anggota.
- minta_jobdesc: memanggil fungsi untuk meminta input data jobdesc.
- return: mengembalikan tuple yang berisi kriteria, skor_minimal, daftar_jobdesc, dan daftar_anggota.
'''


#   Fungsi utama: jalankan seluruh alur program
def main():
    # 0. Muat dari berkas atau input baru
    data = None
    if minta_ya_tidak("Muat data dari file"):
        data = muat_data(BERKAS_DATA)
        if data is None:
            print("Gagal memuat data. Silakan input baru.")
        else:
            print("Data berhasil dimuat.")

    if data is None:
        data = input_baru()

    # 5. Validasi semua input
    kriteria, skor_minimal, daftar_jobdesc, daftar_anggota = data

    ok, pesan = validasi_semua_input(kriteria, daftar_anggota, daftar_jobdesc)
    if not ok:
        print(f"Validasi gagal: {pesan}")
        return

    # 6. Isi total_skor, hitung kuota, urutkan jobdesc, alokasi
    for anggota in daftar_anggota:
        anggota["total_skor"] = hitung_total_skor(anggota["skor"])

    kuota = hitung_kuota_maks(len(daftar_jobdesc), len(daftar_anggota))
    daftar_jobdesc = urutkan_jobdesc(daftar_jobdesc)
    hasil = alokasi_semua(daftar_jobdesc, daftar_anggota, skor_minimal, kuota)

    # 7. Tampilkan rekap, lalu tawarkan simpan
    print(format_rekap(hasil))

    if minta_ya_tidak("Simpan data ke file"):
        simpan_data(BERKAS_DATA, kriteria, skor_minimal, daftar_jobdesc, daftar_anggota)
        print("Data berhasil disimpan.")
        
'''
Penjelasan:
- main: fungsi utama yang menjalankan seluruh alur program.
- data: variabel yang menyimpan data yang dimuat dari file atau input baru.
- minta_ya_tidak: memanggil fungsi untuk meminta input Y/N dari pengguna
- muat_data: memanggil fungsi untuk memuat data dari file.
- input_baru: memanggil fungsi untuk meminta input semua data baru dari pengguna.
- validasi_semua_input: memanggil fungsi untuk memvalidasi semua input yang diberikan
- hitung_total_skor: memanggil fungsi untuk menghitung total skor setiap anggota.
- hitung_kuota_maks: memanggil fungsi untuk menghitung kuota maksimal berdasarkan jumlah jobdesc dan anggota.
- urutkan_jobdesc: memanggil fungsi untuk mengurutkan jobdesc berdasarkan urgensi dan skill.
- alokasi_semua: memanggil fungsi untuk mengalokasikan semua jobdesc ke anggota.
- format_rekap: memanggil fungsi untuk menampilkan rekap hasil alokasi.
- simpan_data: memanggil fungsi untuk menyimpan data ke file jika pengguna memilih untuk menyimpan.
'''
        
        
if __name__ == "__main__":
    main()
# ini untuk memudahkan pengujian manual: jalankan python src/cli.py, input Y/N, dan lihat hasilnya.