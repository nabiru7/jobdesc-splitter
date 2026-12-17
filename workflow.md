# Workflow Aplikasi Jobdesc Splitter

Dokumen ini menjelaskan perjalanan data dari input pengguna sampai hasil pembagian tugas. Penjelasan dibuat berdasarkan implementasi saat ini, supaya pengguna dan developer pemula bisa mengikuti alurnya.

## Gambaran Singkat

```text
Pengguna mengisi data
        ↓
Data divalidasi
        ↓
Kuota dihitung dan jobdesc diurutkan
        ↓
Setiap jobdesc dialokasikan ke satu anggota
        ↓
Hasil ditampilkan atau disimpan
```

GUI dan CLI memiliki cara input yang berbeda, tetapi keduanya memakai modul logika yang sama di `src/logic/`.

## Workflow GUI: Langkah Pengguna dan Kode

Jalankan GUI dari folder utama proyek:

```bash
python src/gui.py
```

### 1. Tentukan daftar kemampuan dan urutannya

Di tab **1. Kemampuan**, pengguna menambahkan kemampuan, misalnya Python, Desain UI, dan Dokumentasi. Tombol **Naik** dan **Turun** mengubah urutan prioritas.

Daftar kemampuan memiliki dua fungsi:

- Menentukan urutan skor yang diisi untuk setiap anggota.
- Menentukan urutan jobdesc jika beberapa jobdesc memiliki urgensi yang sama.

Urutan kemampuan **tidak menambah nilai anggota**. Ketika urgensi sama, kemampuan yang lebih atas membuat jobdesc terkait diproses lebih dulu. Karena tugas dibagikan satu per satu, urutan proses ini dapat memengaruhi tugas berikutnya melalui perubahan beban dan kuota.

**Kode terkait:** [src/gui.py](src/gui.py), fungsi `tambah_kriteria`, `ubah_kriteria`, dan `render_kriteria`. Urutan sebenarnya diterapkan oleh [src/logic/praproses.py](src/logic/praproses.py), fungsi `urutkan_jobdesc`.

### 2. Pilih skor minimal kompetensi

Di tab yang sama, pengguna memilih skor minimal dari 1 sampai 5. Ini adalah **satu ambang umum** untuk semua kemampuan.

Saat menilai sebuah jobdesc, aplikasi hanya memeriksa skor kemampuan yang dibutuhkan jobdesc tersebut. Contoh: jika jobdesc memerlukan Python, skor Python dibandingkan dengan ambang; skor Desain dan Dokumentasi tidak menentukan kelayakan untuk jobdesc itu.

Jika tidak ada anggota tersisa yang memenuhi ambang, aplikasi tetap memilih kandidat dengan skor skill tertinggi dan menandai tugasnya **Butuh Pendampingan**.

**Kode terkait:** [src/gui.py](src/gui.py), fungsi `pilih_min` dan `bagi_tugas`; aturan kandidat ada di [src/logic/seleksi.py](src/logic/seleksi.py), fungsi `filter_kompetensi`.

### 3. Masukkan jobdesc

Di tab **2. Jobdesc**, untuk setiap jobdesc pengguna mengisi:

- Nama tugas.
- Satu skill utama yang dibutuhkan.
- Urgensi: `1` kritikal, `2` penting, atau `3` pendukung.

Pada versi saat ini, setiap jobdesc mempunyai **satu skill yang dipakai dalam kalkulasi** dan akan diberikan kepada **satu anggota**.

**Kode terkait:** [src/gui.py](src/gui.py), fungsi `tambah_jobdesc`. Fungsi ini menyimpan nama, skill, urgensi, dan posisi skill (`id_skill`) di daftar kemampuan.

### 4. Masukkan anggota dan skor kemampuannya

Di tab **3. Anggota**, pengguna mengisi nama anggota dan memilih skor 1 sampai 5 untuk setiap kemampuan. Banyaknya skor harus sama dengan banyaknya kemampuan, dan posisinya harus mengikuti urutan daftar kemampuan.

Contoh jika daftar kemampuan adalah `Python, Desain`:

```text
Ani: Python = 4, Desain = 2
```

**Kode terkait:** [src/gui.py](src/gui.py), fungsi `render_form_skor` dan `simpan_anggota`. Pembentukan dan pemeriksaan format anggota menggunakan `parse_baris_anggota` di [src/logic/validasi.py](src/logic/validasi.py).

### 5. Tekan “Bagi Tugas”

Di tab **4. Hasil**, tombol **Bagi Tugas** memulai proses berikut:

1. Memeriksa skor minimal, daftar kemampuan, anggota, skor, jobdesc, dan urgensi.
2. Menghitung total skor setiap anggota dan kuota maksimal.
3. Mengurutkan jobdesc berdasarkan urgensi, lalu prioritas kemampuan.
4. Memilih penerima untuk setiap jobdesc secara berurutan.
5. Membentuk dan menampilkan rekap.

**Kode pemanggil alur:** fungsi `bagi_tugas` di [src/gui.py](src/gui.py).

## Bagaimana Kalkulasi Memilih Anggota?

### A. Kuota maksimal

Kuota maksimal adalah batas jumlah jobdesc yang dapat diterima satu anggota. Rumusnya membulatkan ke atas:

```text
kuota = (jumlah jobdesc + jumlah anggota - 1) // jumlah anggota
```

Contoh: 4 jobdesc dan 5 anggota menghasilkan kuota 1 tugas per orang. Kuota adalah batas, bukan janji bahwa semua orang pasti mendapat tugas.

**Kode:** `hitung_kuota_maks` di [src/logic/praproses.py](src/logic/praproses.py).

### B. Urutan jobdesc

Jobdesc diurutkan dengan dua kunci:

1. Urgensi terkecil lebih dulu (`1`, kemudian `2`, kemudian `3`).
2. Jika urgensinya sama, skill yang posisinya lebih atas di daftar kemampuan lebih dulu.

Jika kedua kunci sama, urutan input jobdesc dipertahankan. Prioritas kemampuan mengatur urutan jobdesc, bukan skor kandidat.

**Kode:** `urutkan_jobdesc` di [src/logic/praproses.py](src/logic/praproses.py). GUI memanggil fungsi ini sebelum alokasi.

### C. Seleksi untuk setiap jobdesc

Untuk setiap jobdesc yang sudah diurutkan:

1. **Saring kuota:** anggota yang sudah menerima kuota maksimal tidak lagi menjadi kandidat untuk jobdesc berikutnya.
2. **Periksa skill tugas:** aplikasi melihat skor pada skill yang diminta jobdesc.
3. **Terapkan skor minimal:** jika ada kandidat yang skornya memenuhi batas, hanya kandidat yang lolos yang dipertimbangkan. Dari mereka, skor skill tertinggi dipilih.
4. **Jika tak ada yang memenuhi batas:** skor tertinggi di antara kandidat tersisa tetap dipilih; tugas tersebut diberi status **Butuh Pendampingan**.
5. **Jika skor skill tertinggi seri:** pilih anggota dengan jumlah tugas paling sedikit.
6. **Jika masih seri:** pilih anggota dengan total skor semua kemampuan paling rendah.
7. **Jika masih seri:** pilih anggota yang dimasukkan lebih awal.
8. Pemenang menerima jobdesc, jumlah tugasnya bertambah, lalu aplikasi melanjutkan ke jobdesc berikutnya.

**Kode:** `filter_kuota`, `filter_kompetensi`, `tiebreak_beban`, `tiebreak_spesialis`, `penentu_akhir`, dan `alokasi_semua` di [src/logic/seleksi.py](src/logic/seleksi.py).

> Catatan untuk membaca implementasi: nama `tiebreak_spesialis` merujuk pada pemilihan total skor paling rendah. Kode menghitung jumlah skor dari daftar skor anggota, bukan memberi bonus atau nilai spesialisasi terpisah.

### Contoh pendek

Skor minimal 3. Jobdesc membutuhkan Python:

| Anggota | Skor Python | Jumlah tugas saat ini |
|---|---:|---:|
| Ani | 5 | 0 |
| Budi | 4 | 0 |
| Citra | 2 | 0 |

Ani dipilih karena skor Python-nya tertinggi dan melewati batas 3. Jika tidak ada yang mencapai 3, kandidat tersisa dengan skor Python tertinggi tetap dipilih, tetapi tugasnya ditandai **Butuh Pendampingan**.

## Validasi Input

Sebelum alokasi, aplikasi memeriksa bahwa:

- Daftar kemampuan, anggota, dan jobdesc tidak kosong.
- Nama anggota dan jobdesc tidak kosong.
- Setiap anggota memiliki satu skor per kemampuan.
- Setiap skor berada pada rentang bulat 1 sampai 5.
- Urgensi jobdesc berada pada rentang 1 sampai 3.
- Skill jobdesc ada di daftar kemampuan.

**Kode utama:** `validasi_skor`, `parse_baris_anggota`, dan `validasi_semua_input` di [src/logic/validasi.py](src/logic/validasi.py). GUI juga melakukan pemeriksaan dasar saat pengguna menambahkan data agar kesalahan sederhana langsung terlihat.

## Hasil yang Ditampilkan

GUI menampilkan anggota, tugas yang diterima, skor skill yang dipakai sebagai bar skor, status memenuhi minimum atau butuh pendampingan, dan jumlah tugas dibanding kuota. Anggota yang tidak menerima tugas ditampilkan sebagai belum memiliki tugas.

Mode teks dibuat oleh `format_rekap` di [src/logic/output.py](src/logic/output.py). Pada implementasi sekarang, bar skor hasil menunjukkan angka skill yang dinilai untuk tugas, tetapi nama skill dan angka skor minimum tidak ditampilkan dalam setiap baris rekap.

## Simpan dan Muat Data

GUI menyimpan atau memuat data melalui tombol di tab **4. Hasil**. CLI menanyakan apakah pengguna ingin memuat data saat mulai dan menawarkan penyimpanan setelah hasil ditampilkan. Kedua antarmuka menggunakan file `data/data_tim.txt`.

- `muat_data` membaca kemampuan, skor minimal, jobdesc, dan skor anggota.
- `simpan_data` menulis data input ke file.
- Tugas hasil alokasi tidak disimpan; hasil dihitung ulang ketika pembagian dijalankan.

**Kode penyimpanan:** [src/logic/penyimpanan.py](src/logic/penyimpanan.py). Pemanggil GUI berada di `muat_gui` dan `simpan_gui` dalam [src/gui.py](src/gui.py); pemanggil CLI berada di `main` dalam [src/cli.py](src/cli.py).

## Alur CLI

Jalankan dari folder utama proyek:

```bash
python src/cli.py
```

CLI menanyakan apakah data ingin dimuat. Jika tidak dimuat atau file tidak tersedia, CLI meminta:

1. Daftar kemampuan dipisahkan koma.
2. Skor minimal 1 sampai 5.
3. Data anggota: nama diikuti satu skor per kemampuan; tekan Enter kosong untuk mengakhiri setelah setidaknya satu anggota dimasukkan.
4. Data jobdesc dalam format `nama, skill, urgensi`; tekan Enter kosong untuk mengakhiri setelah setidaknya satu jobdesc dimasukkan.

Kemudian CLI menjalankan validasi, kalkulasi, alokasi, dan rekap yang sama seperti GUI. Implementasi interaksi terminal dan urutan pemanggilan utama ada di [src/cli.py](src/cli.py), terutama `input_baru`, `minta_anggota`, `minta_jobdesc`, dan `main`.

## Peta File untuk Junior Developer

| File | Tanggung jawab |
|---|---|
| [src/gui.py](src/gui.py) | Tampilan Tkinter, membaca input GUI, validasi awal untuk form, memanggil logika, dan menampilkan hasil. |
| [src/cli.py](src/cli.py) | Input dan output terminal; mengatur urutan pemanggilan fungsi logika. |
| [src/logic/validasi.py](src/logic/validasi.py) | Memastikan skor, anggota, jobdesc, skill, dan urgensi valid. |
| [src/logic/praproses.py](src/logic/praproses.py) | Menjumlah skor, menghitung kuota, dan mengurutkan jobdesc. |
| [src/logic/seleksi.py](src/logic/seleksi.py) | Memilih anggota untuk tiap jobdesc dan memperbarui beban tugas. |
| [src/logic/output.py](src/logic/output.py) | Mengubah hasil alokasi menjadi rekap teks dan bar skor. |
| [src/logic/penyimpanan.py](src/logic/penyimpanan.py) | Membaca dan menulis data input ke file. |
| [src/logic/__init__.py](src/logic/__init__.py) | Menjelaskan bentuk data yang dipakai bersama antar modul. |

## Menjalankan Tes

Uji integrasi dasar:

```bash
python -m unittest -v tests/index.py
```