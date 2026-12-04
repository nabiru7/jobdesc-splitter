# JOBDESC: Pembagian Tugas Kelompok 7
 
Dokumen ini berisi pembagian tugas tiap anggota dan **blok tugas** yang bisa ditempel ke Copilot Chat.
 
## Ringkasan pembagian
 
| Anggota | Peran | Modul | Fungsi |
|---------|-------|-------|--------|
| Iurie Nabiil | Ketua | `src/logic/seleksi.py`, `src/cli.py`, integrasi, review PR | `filter_kuota`, `filter_kompetensi`, `tiebreak_beban`, `tiebreak_spesialis`, `penentu_akhir`, `alokasi_semua`, `main` (CLI) |
| Huda Saputra | Anggota | `src/gui.py` | `main` (GUI tkinter) |
| Foby Rio Yudanto | Anggota | `src/logic/validasi.py`, `src/logic/penyimpanan.py` | `validasi_skor`, `parse_baris_anggota`, `validasi_semua_input`, `simpan_data`, `muat_data` |
| Nabeel Wiguna Rahman | Anggota | `src/logic/praproses.py` | `hitung_total_skor`, `hitung_kuota_maks`, `urutkan_jobdesc` |
| Elvan Firdaus Gunandar | Anggota | `src/logic/output.py` + dataset contoh + bahan laporan | `buat_bar`, `format_rekap` |
 
## Iurie Nabiil: `src/logic/seleksi.py` dan integrasi
 
```
TUGAS: file src/logic/seleksi.py. Fungsi: filter_kuota, filter_kompetensi, tiebreak_beban, tiebreak_spesialis, penentu_akhir, alokasi_semua.
Aturan seleksi per jobdesc (sudah terurut): (1) buang anggota yang jml_tugas >= kuota_maks; (2) dari yang tersisa pilih skor tertinggi pada skill jobdesc yang >= skor minimal; kalau tidak ada yang lolos, ambil skor tertinggi yang tersisa dan tandai "[!] Butuh Pendampingan"; (3) kalau seri, pilih jml_tugas paling sedikit; (4) kalau masih seri, pilih total_skor paling rendah; (5) kalau masih seri, pilih urutan input paling awal. Pemenang: jml_tugas bertambah 1, nama tugas masuk ke daftar tugasnya.
Setelah itu aku juga mengerjakan src/cli.py: fungsi main() yang meminta input di terminal, memanggil fungsi di src/logic/, lalu menampilkan rekap.
```
 
---
 
## Huda Saputra: `src/gui.py`
 
```
TUGAS: file src/gui.py (tkinter, bawaan Python). Fungsi: main(). GUI hanya memanggil fungsi dari src/logic/, tanpa logika pembagian di dalamnya.
Layar yang dibutuhkan: input daftar kemampuan (urut prioritas) dan skor minimal, input jobdesc (nama, skill, urgensi 1-3), input anggota (nama + skor tiap kemampuan), tombol "Bagi Tugas", area hasil (rekap per anggota dengan bar dan peringatan).
Sementara fungsi logic belum selesai, aku mau uji tampilan dengan data dummy. Contoh widget yang kamu beri harus generik (bukan layar proyek ini).
```
 
---
 
## Foby Rio Yudanto: `src/logic/validasi.py` dan `src/logic/penyimpanan.py`
 
```
TUGAS: dua file.
src/logic/validasi.py: validasi_skor (angka bulat 1-5), parse_baris_anggota (ubah baris "Nama Skor1 Skor2 ..." jadi dict anggota, kembalikan None kalau salah format), validasi_semua_input (jumlah anggota > 0, jumlah skor sesuai jumlah kriteria, urgensi 1-3, skill jobdesc ada di daftar kriteria; kembalikan (True/False, pesan)).
src/logic/penyimpanan.py: simpan_data dan muat_data untuk berkas teks dengan pemisah "|". Rancangan awal format: baris KRITERIA|a|b|c, MINIMAL|3, JOBDESC|nama|skill|urgensi, ANGGOTA|nama|s1|s2|s3.
```
 
---
 
## Nabeel Wiguna Rahman: `src/logic/praproses.py`
 
```
TUGAS: file src/logic/praproses.py. Fungsi: hitung_total_skor (jumlah seluruh skor satu anggota), hitung_kuota_maks (pembulatan ke atas: (jml_job + jml_member - 1) // jml_member), urutkan_jobdesc (urut manual dengan Bubble atau Selection Sort memakai dua kunci: urgensi kecil ke besar, lalu id_skill kecil ke besar; dilarang pakai sorted() atau .sort()).
Aku baru belajar Python, jadi mulai dari fungsi yang paling mudah.
```
 
---
 
## Elvan Firdaus Gunandar: `src/logic/output.py`
 
```
TUGAS: file src/logic/output.py. Fungsi: buat_bar(skor, maks=5) yang menghasilkan teks seperti "[■■■■□] 4/5", dan format_rekap(daftar_anggota) yang menghasilkan teks rekap: tiap anggota, daftar tugasnya, bar skor untuk tiap tugas, dan tanda "[!] Butuh Pendampingan" bila ada. Fungsi hanya mengembalikan teks (string), tidak print.
Aku baru belajar Python, jadi mulai dari fungsi yang paling mudah.
```
 
Selain kodenya, Elvan juga menyiapkan `data/contoh_data_tim.txt` (3 anggota, 3 kriteria, 4 jobdesc) dan bahan revisi laporan serta flowchart.
 
---
 
## Catatan

- Satu orang satu file untuk menghindari konflik merge.
- Jangan commit langsung ke `main` atau `dev`.
- Kalau buntu lebih dari 30 menit, tanya di grup. Jangan memaksa Copilot memberi jawaban lengkap.
- Saat review, siapa pun bisa diminta menjelaskan baris kodenya sendiri.

## Catatan Progres dan Prioritas Berikutnya

Catatan ini menggambarkan kondisi kode di working tree per 4 Desember 2026, bukan isi laporan PDF yang dibuat 26 November 2026.

- **Sudah memiliki implementasi dan self-check:** seleksi/alokasi, validasi dasar, serta pembuatan bar dan rekap.
- **Belum selesai:** tiga fungsi di `src/logic/praproses.py`, dua fungsi di `src/logic/penyimpanan.py`, dan `main()` di `src/gui.py`. Karena itu CLI belum berjalan utuh, meskipun alur pemanggilannya sudah tersedia.
- **Belum ada integrasi pengujian menyeluruh:** jalankan self-check tiap modul, lalu tambahkan/siapkan pengujian alur input, alokasi, dan output setelah fungsi yang belum selesai dilengkapi.
- **Urutan kerja yang disarankan:** tuntaskan praproses dan penyimpanan, uji CLI dari input hingga simpan/muat, lalu sambungkan GUI ke fungsi `src/logic/`. Jangan mulai modul relasi sebelum alur inti stabil.

### Usulan Bentuk Fitur Relasi (Fase 2)

Spesifikasi menyebut relasi `+/- 0,5` pada tugas kolaboratif, tetapi struktur data saat ini memberikan setiap jobdesc kepada **satu anggota** saja. Belum ada daftar rekan satu tugas, sehingga belum jelas relasi pasangan mana yang seharusnya memengaruhi hasil. Jangan menambahkan relasi ke algoritma Fase 1 sebelum keputusan ini disepakati.

Jika fitur ini akan dibuat, bentuk minimal yang konsisten dengan spesifikasi adalah:

1. Relasi bernilai `+0,5` (mendukung), `0` (netral/tidak diisi), atau `-0,5` (perlu dihindari), dan berlaku simetris untuk sepasang anggota.
2. Relasi hanya relevan ketika sebuah jobdesc memang dikerjakan bersama. Data jobdesc perlu menunjukkan siapa rekan kolaborasinya; tanpa itu, jangan menganggap semua anggota tim sebagai rekan satu tugas.
3. Terapkan penyesuaian hanya setelah kandidat memenuhi skor kompetensi minimal dan gunakan relasi sebagai pemutus seri/penyesuaian kecil, bukan untuk mengalahkan perbedaan kemampuan utama.
4. Status “Butuh Pendampingan” tetap ditentukan dari skor kemampuan dasar, bukan skor relasi. Data relasi yang kosong diperlakukan netral.
5. Jadikan fitur opsional dan nonaktif secara default; hasil Fase 1 harus tetap sama jika fitur tidak digunakan.

**Pertanyaan keputusan sebelum implementasi:** apakah satu jobdesc memang dapat memiliki beberapa anggota/rekan kolaborasi? Jika jawabannya tidak, relasi sebaiknya tetap menjadi informasi/catatan tim dan tidak mengubah algoritma penentuan satu pemilik tugas.
 
