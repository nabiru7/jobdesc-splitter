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
git clone https://github.com/<username>/pembagi-jobdesc-tim.git
cd pembagi-jobdesc-tim
python src/gui.py      # versi tampilan (GUI)
python src/cli.py      # versi terminal
```

> Pengguna Linux: jika tkinter belum ada, jalankan `sudo apt install python3-tk`.

## Struktur Folder

```
pembagi-jobdesc-tim/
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

## Aturan Kerja Tim

1. Jangan commit langsung ke `main`.
2. Buat branch sendiri, misalnya `fitur/input-validasi`.
3. Selesai satu bagian, buka **Pull Request** ke `main`; ketua yang review dan merge.
4. Sebelum mulai kerja, selalu `git pull` dulu.
5. Logika hanya boleh ada di `logic.py`; tampilan di `cli.py` dan `gui.py`.
