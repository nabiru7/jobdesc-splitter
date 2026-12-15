'''Alat bantu cek mandiri. Tidak perlu diubah'''


def cek(nama, fungsi, argumen, harapan):
    try:
        hasil = fungsi(*argumen)
    except NotImplementedError:
        print(f"[ .. ] {nama}: belum dikerjakan")
        return
    status = "OK   " if hasil == harapan else "SALAH"
    print(f"[{status}] {nama}: hasil={hasil!r} | harapan={harapan!r}")
 
    
''' 
 DOKUMENTASI PENGGUNAAN
 1) cek() dipanggil dengan nama fungsi, fungsi itu sendiri, argumen (dalam bentuk tuple), dan harapan hasilnya.
 2) cek() memanggil fungsi dengan argumen yang diberikan, lalu membandingkan hasilnya dengan harapan.
 3) Jika hasilnya sama dengan harapan, statusnya "OK", jika tidak, statusnya "SALAH".
 4) Jika fungsi belum dikerjakan dan memunculkan NotImplementedError, maka statusnya "belum dikerjakan".
'''