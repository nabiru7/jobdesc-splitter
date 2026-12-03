"""Alat bantu cek mandiri. Tidak perlu diubah."""


def cek(nama, fungsi, argumen, harapan):
    try:
        hasil = fungsi(*argumen)
    except NotImplementedError:
        print(f"[ .. ] {nama}: belum dikerjakan")
        return
    status = "OK   " if hasil == harapan else "SALAH"
    print(f"[{status}] {nama}: hasil={hasil!r} | harapan={harapan!r}")
