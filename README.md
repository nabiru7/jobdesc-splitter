# Pembagi Jobdesc Tim

Aplikasi sederhana berbasis **Python + tkinter** untuk membagi tugas (jobdesc) kepada anggota tim secara otomatis. Pembagian didasarkan pada prioritas kemampuan, skor minimal kompetensi, dan kesetaraan beban kerja.

Proyek ini dibuat untuk **Tugas Besar Pemrograman Dasar**, Teknik Komputer, UPI Kampus Cibiru.

## Fitur

- Prioritas ganda: prioritas kemampuan dan urgensi jobdesc (1 = kritikal sampai 3 = pendukung)
- Penilaian kemampuan skala 1-5 dengan tampilan bar, contoh `[■■■■□] 4/5`
- Skor minimal dengan peringatan `[!] Butuh Pendampingan` jika tidak ada kandidat yang memenuhi
- Seleksi 4 tahap dengan tie-breaker berlapis (beban kerja, lalu spesialis/generalis)
- Simpan dan muat data dari berkas `data_tim.txt` (pemisah `|`)
- Modul relasi tim (+/- 0,5), *Fase 2*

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

> Pengguna Linux: jika tkinter belum ada, jalankan `sudo apt install python3-tk`.

## Struktur Folder

```
jobdesc-splitter/
├── src/
│   ├── logic.py     # algoritma inti (tanpa print/input/tkinter)
│   ├── cli.py       # antarmuka terminal
│   └── gui.py       # antarmuka tkinter
├── data/            # contoh data_tim.txt
├── docs/            # laporan dan flowchart
├── tests/           # skenario uji
└── README.md
```

## Format Data

(menyusul)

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
7. Logika hanya boleh ada di `logic.py`; tampilan di `cli.py` dan `gui.py`.
8. Pesan commit singkat dengan awalan `feat:`, `fix:`, `docs:`, atau `test:`.
