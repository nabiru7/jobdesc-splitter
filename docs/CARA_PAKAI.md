# Cara Pakai Jobdesc Splitter

Dokumen ini menjelaskan cara menjalankan dan menggunakan aplikasi pembagian tugas untuk tim.

## Persyaratan

- Python 3.10 atau lebih baru
- tkinter tersedia
- Jalankan perintah dari folder utama proyek `jobdesc-splitter`

Pada Linux Debian/Ubuntu, pasang tkinter bila belum tersedia:

```bash
sudo apt install python3-tk
```

## Menjalankan Aplikasi

### Versi GUI

```bash
python src/gui.py
```

### Versi CLI

```bash
python src/cli.py
```

## Workflow Penggunaan

### 1. Isi daftar kemampuan

Tambahkan kemampuan yang dimiliki tim, misalnya:

- Python
- Desain UI
- Dokumentasi

Urutan kemampuan menentukan `id_skill` sekaligus prioritas pemrosesan jobdesc. Jika dua jobdesc memiliki urgensi yang sama, jobdesc yang membutuhkan kemampuan dengan posisi lebih atas akan diproses lebih dulu. Prioritas kemampuan hanya mengatur urutan tugas, bukan menambah skor anggota.

### 2. Pilih skor minimal kompetensi

Pilih angka dari 1 sampai 5 pada bagian **Skor Minimal Kompetensi**.

Nilai ini berlaku sebagai ambang kompetensi untuk skill yang dibutuhkan oleh setiap jobdesc. Nilai tidak perlu dipenuhi pada semua kemampuan sekaligus.

Contoh:

- Skor minimal = `3`
- Jobdesc membutuhkan `Python`
- Anggota harus diperiksa skor **Python**-nya
- Jika skor Python anggota kurang dari `3`, anggota dapat dipilih dengan status `[!] Butuh Pendampingan` ketika tidak ada kandidat yang memenuhi minimum

### 3. Tambahkan jobdesc

Untuk setiap jobdesc, isi:

- Nama jobdesc
- Skill yang dibutuhkan
- Urgensi

Urgensi:

- `1`: kritikal
- `2`: penting
- `3`: pendukung

Jobdesc diurutkan dengan aturan:

1. Urgensi terkecil lebih dulu: `1` (kritikal), lalu `2` (penting), lalu `3` (pendukung).
2. Jika urgensinya sama, skill yang posisinya lebih atas di daftar kemampuan diproses lebih dulu.
3. Jika urgensi dan skill sama, urutan jobdesc saat dimasukkan tetap dipertahankan.

Contoh: jika Python berada di atas Desain UI, dua jobdesc berurgensi 1 yang membutuhkan Python dan Desain UI akan memproses jobdesc Python lebih dulu. Ini tidak berarti anggota dengan skor Python mendapat bonus nilai. Untuk setiap jobdesc, anggota tetap dipilih berdasarkan skor skill yang dibutuhkan jobdesc itu, lalu aturan pemerataan beban dan pemutus seri.

### 4. Tambahkan anggota

Untuk setiap anggota, isi nama dan satu skor untuk setiap kemampuan. Skor harus berupa angka bulat dari 1 sampai 5.

Contoh urutan kemampuan:

```text
Python | Desain UI | Dokumentasi
```

Data anggota:

```text
Ani | 4 | 2 | 3
Budi | 3 | 5 | 2
Citra | 2 | 3 | 5
```

### 5. Jalankan pembagian tugas

Pada GUI, klik **Bagi Tugas** pada tab **4. Hasil**.

Pada CLI, aplikasi akan memproses data setelah semua input selesai dan menampilkan rekap.

Urutan penentuan kandidat adalah:

1. Buang anggota yang sudah mencapai kuota maksimal.
2. Dari kandidat tersisa, pertimbangkan anggota yang skor skill-nya memenuhi skor minimal. Jika ada, pilih skor skill tertinggi di antara mereka.
3. Jika tidak ada kandidat yang memenuhi skor minimal, pilih skor skill tertinggi dari seluruh kandidat tersisa dan tandai tugasnya **Butuh Pendampingan**.
4. Jika skor skill tertinggi dimiliki beberapa kandidat, pilih anggota dengan jumlah tugas paling sedikit.
5. Jika masih seri, pilih anggota dengan total skor seluruh kemampuan paling rendah.
6. Jika masih seri, pilih anggota yang urutan inputnya paling awal.

Pemenang menerima jobdesc dan jumlah tugasnya bertambah satu. Proses ini diulang untuk jobdesc berikutnya. Karena alokasi dilakukan berurutan, jobdesc yang diproses lebih awal dapat memengaruhi pembagian jobdesc berikutnya melalui perubahan beban tugas dan kuota. Prioritas urgensi maupun kemampuan tidak menambahkan bonus ke skor anggota.

Kuota maksimal dihitung dengan pembulatan ke atas:

```text
kuota = (jumlah jobdesc + jumlah anggota - 1) // jumlah anggota
```

Contoh: 7 jobdesc dan 3 anggota menghasilkan kuota 3 tugas per anggota.

## Membaca Hasil

Hasil menampilkan nama anggota dan daftar tugas yang diterimanya.

Contoh rekap:

```text
Nama: Ani
  - Bikin UI: [■■■■□] 4/5
    [!] Butuh Pendampingan
```

Artinya:

- Tugas diterima oleh Ani
- Skor skill terkait adalah 4 dari 5
- Ani butuh pendampingan jika skor untuk skill tersebut berada di bawah skor minimal

Anggota yang belum mendapat tugas ditampilkan sebagai `(belum ada tugas)`.

## Simpan dan Muat Data

GUI menyimpan dan memuat data melalui:

```text
data/data_tim.txt
```

Gunakan tombol **Simpan** untuk menulis data dan tombol **Muat** untuk membacanya kembali.

CLI meminta pilihan simpan atau muat data setelah data diproses.

## Format Berkas Penyimpanan

Berkas penyimpanan menggunakan satu baris per data dengan pemisah `|`:

```text
KRITERIA|Python|Desain UI|Dokumentasi
MINIMAL|3
JOBDESC|Bikin tampilan|Desain UI|1
JOBDESC|Tulis dokumentasi|Dokumentasi|2
ANGGOTA|Ani|4|2|3
ANGGOTA|Budi|3|5|2
ANGGOTA|Citra|2|3|5
```

Contoh lengkap tersedia di:

```text
data/contoh_data_tim.txt
```

## Menguji Aplikasi

### Self-check modul

```bash
python src/logic/praproses.py
python src/logic/validasi.py
python src/logic/penyimpanan.py
python src/logic/seleksi.py
python src/logic/output.py
```

### Uji integrasi dasar

```bash
python -m unittest -v tests/index.py
```

## Catatan

- Fitur relasi tim +0,5/-0,5 belum diimplementasikan.
- Relasi belum dapat digunakan untuk mengubah penentuan satu pemilik tugas sebelum model kolaborasi disepakati.
- Jangan mengubah format pemisah `|` pada berkas penyimpanan secara manual tanpa mengikuti format di atas.
