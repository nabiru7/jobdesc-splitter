# Pembagi Jobdesc Tim

Aplikasi sederhana berbasis **Python + tkinter** untuk membagi tugas (jobdesc) kepada anggota tim secara otomatis. Jobdesc diproses berdasarkan urgensi; jika urgensinya sama, urutan prioritas kemampuan menentukan jobdesc yang diproses lebih dulu. Pemilihan anggota mempertimbangkan skor skill yang dibutuhkan dan pemerataan beban kerja.

Proyek ini dibuat untuk **Tugas Besar Pemrograman Dasar**, Teknik Komputer, UPI Kampus Cibiru.

## Fitur

- Pengurutan jobdesc berdasarkan urgensi (1 = kritikal sampai 3 = pendukung), lalu prioritas kemampuan jika urgensinya sama
- Seleksi kandidat dengan kuota, skor kompetensi minimal, pemerataan beban, dan tie-breaker total skor
- Validasi skor 1-5 dan pembuatan rekap dengan bar, contoh `[■■■■□] 4/5`
- Format penyimpanan lokal dirancang dengan pemisah `|`; modul relasi tim (+/- 0,5) masih dalam pengembangan

Prioritas kemampuan hanya menentukan **urutan pemrosesan jobdesc** saat urgensinya sama; prioritas ini tidak menambah skor anggota. Anggota dipilih berdasarkan skor pada skill yang dibutuhkan oleh jobdesc tersebut.

## Alur Kalkulasi Pembagian

1. Aplikasi menghitung kuota maksimal per anggota dengan rumus pembulatan ke atas: `(jumlah jobdesc + jumlah anggota - 1) // jumlah anggota`.
2. Jobdesc diurutkan berdasarkan urgensi terkecil lebih dulu (`1` kritikal, `2` penting, `3` pendukung). Jika urgensinya sama, skill yang lebih atas dalam daftar prioritas diproses lebih dulu.
3. Untuk setiap jobdesc, anggota yang sudah mencapai kuota dikeluarkan dari kandidat.
4. Dari kandidat yang tersisa, aplikasi memilih anggota dengan skor tertinggi pada skill jobdesc. Jika tidak ada yang mencapai skor minimal, skor tertinggi tetap dipilih dan hasilnya ditandai **Butuh Pendampingan**.
5. Jika skor skill tertinggi dimiliki beberapa anggota, pemutus seri berturut-turut adalah jumlah tugas paling sedikit, total skor semua skill paling rendah, lalu urutan input paling awal.
6. Jobdesc diberikan kepada pemenang, jumlah tugasnya bertambah, lalu proses berlanjut ke jobdesc berikutnya.

Prioritas urgensi dan kemampuan dapat memengaruhi hasil pembagian secara tidak langsung karena jobdesc yang diproses lebih dulu mengubah beban tugas dan kuota yang tersisa. Prioritas tersebut bukan bonus skor anggota. Rincian workflow dan contoh tersedia di [panduan cara pakai](docs/CARA_PAKAI.md).

## Teknologi

- Python 3.10 atau lebih baru
- tkinter (bawaan Python)
- Tanpa pustaka eksternal

## Cara Menjalankan

```bash
git clone https://github.com/nabiru7/jobdesc-splitter.git
cd jobdesc-splitter
python src/gui.py      # versi tampilan (GUI)
python src/cli.py      # versi terminal
```

Panduan workflow lengkap dan contoh penggunaan tersedia di [Cara Pakai Jobdesc Splitter](docs/CARA_PAKAI.md).

> Pengguna Linux: jika tkinter belum ada, jalankan `sudo apt install python3-tk`.

## Struktur Folder

```
jobdesc-splitter/
├── src/
│   ├── logic/       # modul validasi, seleksi, praproses, output, penyimpanan
│   ├── cli.py       # antarmuka terminal
│   └── gui.py       # antarmuka tkinter
├── data/            # contoh dan skenario data
├── docs/            # spesifikasi dan laporan
├── tests/           # skenario pengujian
└── README.md
```

## Format Data

Format yang direncanakan memakai satu baris per data dengan pemisah `|`:

```text
KRITERIA|Python|Desain|Laporan
MINIMAL|3
JOBDESC|Bikin tampilan|Desain|1
ANGGOTA|Ani|4|2|3
```

**Catatan:** format di atas adalah format penyimpanan yang digunakan oleh `simpan_data` dan `muat_data`.

## Status Implementasi

Status berikut diperiksa dari kode di working tree pada 13 Desember 2026; ini bukan persentase penyelesaian dan bukan pembaruan laporan PDF.

| Bagian | Status saat ini | Catatan |
|--------|-----------------|---------|
| Seleksi dan alokasi | Sebagian berjalan | Filter kuota, kompetensi, tie-breaker, dan alokasi memiliki self-check yang lulus. |
| Validasi dan rekap | Sebagian berjalan | Validasi dasar, bar skor, dan format rekap memiliki self-check yang lulus. |
| Pra-pemrosesan | Selesai | `hitung_total_skor`, `hitung_kuota_maks`, dan `urutkan_jobdesc` sudah diimplementasikan dan self-check lulus. |
| Simpan/muat data | Selesai | `simpan_data` dan `muat_data` diambil dari remote branch `fitur/penyimpanan` dan self-check lulus. |
| CLI | Berjalan | Alur input, validasi, alokasi, rekap, penyimpanan, dan pemuatan dapat dijalankan. |
| GUI | Berjalan | Tampilan, pembagian tugas, rekap, penyimpanan, dan pemuatan telah terhubung ke modul logika. |
| Relasi tim | Belum dimulai | Fitur Fase 2; perlu keputusan model kolaborasi sebelum dibuat. |
| Pengujian | Berjalan terbatas | Self-check modul dan uji integrasi dasar tersedia melalui `python -m unittest -v tests/index.py`; cakupan uji masih dapat diperluas. |

Laporan di [`docs/Laporan_Progress1.pdf`](docs/Laporan_Progress1.pdf) mencatat kondisi per 26 November 2026, sehingga angka dan status di dalamnya perlu diperbarui saat laporan berikutnya disusun.

## Tim - Kelompok 7

| Peran   | Nama                    | NIM     |
|---------|-------------------------|---------|
| Ketua   | Iurie Nabiil            | 2606381 |
| Anggota | Elvan Firdaus Gunandar  | 2607011 |
| Anggota | Foby Rio Yudanto        | 2607258 |
| Anggota | Huda Saputra            | 2607282 |
| Anggota | Nabeel Wiguna Rahman    | 2606197 |

---

## Alur Branch

Repo ini memakai tiga tingkat branch:

```
main   ← hanya versi stabil / siap dikumpulkan (di-merge oleh ketua)
  ▲
 dev   ← tempat semua pekerjaan digabung dan diuji bersama
  ▲
fitur/nama-bagian   ← branch pribadi tiap anggota
```

| Branch | Fungsi | Siapa yang boleh merge |
|--------|--------|------------------------|
| `main` | Versi stabil dan final. Selalu harus bisa dijalankan. | Ketua, dari `dev` |
| `dev` | Tempat integrasi. Semua hasil kerja anggota digabung di sini lebih dulu. | Ketua, dari branch anggota lewat Pull Request |
| `fitur/...` | Branch kerja pribadi, satu bagian per branch. | Pemilik branch (lalu diajukan lewat Pull Request) |

**Aturan arah merge:**

1. Branch anggota **selalu dibuat dari `dev`**, bukan dari `main`.
2. Pull Request dari branch anggota **ditujukan ke `dev`**.
3. Ketua menggabungkan `dev` ke `main` hanya saat `dev` sudah stabil (misalnya akhir tiap minggu atau menjelang pengumpulan).
4. Tidak ada yang commit langsung ke `main` maupun `dev`.

## Cara Membuat Branch

### Untuk ketua: membuat branch `dev` (sekali saja)

```bash
git checkout main
git pull
git checkout -b dev
git push -u origin dev
```

(Alternatif lewat GitHub: klik dropdown branch → ketik `dev` → **Create branch: dev from main**.)

### Untuk anggota: membuat branch pribadi

Langkah awal (sekali saja):

```bash
git clone https://github.com/nabiru7/jobdesc-splitter.git
cd jobdesc-splitter
```

Setiap kali mulai mengerjakan bagian baru:

```bash
# 1. pindah ke dev dan ambil perubahan terbaru
git checkout dev
git pull origin dev

# 2. buat branch baru dari dev dan langsung pindah ke sana
git checkout -b fitur/nama-bagian
```

Contoh nama branch: `fitur/input-validasi`, `fitur/pengurutan-antrean`, `fitur/seleksi-4-tahap`, `fitur/output-file`, `fitur/gui-tkinter`.

Cek sedang di branch mana:

```bash
git branch
```

Branch yang aktif ditandai tanda `*`.

### Menyimpan dan mengirim pekerjaan

```bash
git add .
git commit -m "feat: tambah validasi skor 1-5"
git push -u origin fitur/nama-bagian
```

Setelah `push`, buka halaman repo di GitHub lalu klik **Compare & pull request**. Pastikan:

- **base** = `dev`
- **compare** = branch kamu

Tulis judul singkat, lalu klik **Create pull request**. Ketua akan mereview dan merge.

### Setelah Pull Request di-merge

```bash
git checkout dev
git pull origin dev
git branch -d fitur/nama-bagian
```

Untuk bagian berikutnya, ulangi dari langkah "membuat branch pribadi".

### Jika dev sudah berubah saat kamu masih bekerja

```bash
git checkout dev
git pull origin dev
git checkout fitur/nama-bagian
git merge dev
```

Jika muncul konflik, jangan panik: beri tahu ketua di grup sebelum menimpa apa pun.

### Alternatif tanpa terminal

- **GitHub Desktop:** pilih branch `dev` di *Current Branch*, klik **Fetch/Pull origin**, lalu *Current Branch → New Branch* (pastikan dibuat dari `dev`). Setelah ngoding: **Commit to ...** lalu **Publish branch**.
- **VS Code:** klik nama branch di pojok kiri bawah, pilih `dev`, lalu **Create new branch**. Commit dan push lewat panel Source Control.

## Aturan Kerja Tim

1. Jangan commit langsung ke `main` atau `dev`.
2. Selalu buat branch pribadi dari `dev`, contoh `fitur/input-validasi`.
3. Selesai satu bagian, buka **Pull Request ke `dev`**; ketua yang review dan merge.
4. Ketua menggabungkan `dev` ke `main` saat versi sudah stabil.
5. Sebelum mulai kerja, selalu `git pull` di branch `dev` dulu.
6. Satu orang satu modul/file untuk menghindari konflik.
7. Logika hanya boleh ada di `src/logic/`; tampilan di `cli.py` dan `gui.py`.
8. Pesan commit singkat dengan awalan `feat:`, `fix:`, `docs:`, atau `test:`.
