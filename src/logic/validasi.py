"""
validasi.py  --  Pemilik: Foby Rio Yudanto
===========================================
Baca dulu kontrak data di logic/__init__.py.
Cara cek: jalankan  `python src/logic/validasi.py`
Fungsi di sini TIDAK boleh print/input; cukup return hasilnya.
"""


# ---------------------------------------------------------------
# 1) validasi_skor
# ---------------------------------------------------------------
def validasi_skor(nilai):
    if not isinstance(nilai, bool) and not isinstance(nilai, int) and not isinstance(nilai, str):
        return False
    try:
        skor = int(nilai)
    except (ValueError, TypeError):
        return False
    return 1 <= skor <= 5
    """True jika `nilai` (biasanya teks dari input) adalah bilangan bulat 1-5."""
    # HINT: int("3") -> 3 tetapi int("abc") dan int("3.5") menimbulkan ValueError.
    #       Tangkap dengan try/except lalu return False.
    #
    # CONTOH SERUPA: validasi umur 0-120
    #
    #   def validasi_umur(teks):
    #       try:
    #           umur = int(teks)
    #       except ValueError:
    #           return False
    #       return 0 <= umur <= 120        # perbandingan berantai boleh di Python



# ---------------------------------------------------------------
# 2) parse_baris_anggota
# ---------------------------------------------------------------
def parse_baris_anggota(baris, jml_kriteria):
    if not isinstance(jml_kriteria, int) or jml_kriteria < 1:
        return None
    
    kata = baris.split()
    if len(kata) < jml_kriteria + 1:
        return None

    parsed_skor = []
    for skor_str in kata[-jml_kriteria:]:
        if not validasi_skor(skor_str):
            return None
        parsed_skor.append(int(skor_str))

    nama = " ".join(kata[:-jml_kriteria])
    return {
        "nama": nama,
        "skor": parsed_skor,
        "total_skor": 0,    
        "jml_tugas": 0,
        "tugas": []
    }
    """Ubah "Elvan Firdaus 4 2 5" (jml_kriteria=3) jadi dict anggota.
    Salah format -> return None."""
    # HINT 1: baris.split() memecah teks per spasi menjadi list kata.
    # HINT 2: NAMA BISA TERDIRI DARI BEBERAPA KATA, jadi jangan ambil "kata pertama = nama".
    #         Yang pasti: kata TERAKHIR sebanyak jml_kriteria adalah skor.
    #         Pelajari irisan list: kata[-3:] (3 terakhir) dan kata[:-3] (sisanya).
    # HINT 3: nama = sisa kata digabung lagi dengan " ".join(...).
    # HINT 4: tiap skor harus lolos validasi_skor; dict yang dikembalikan bentuknya
    #         sesuai kontrak (skor jadi int, total_skor 0, jml_tugas 0, tugas []).
    # Tolak juga bila kata kurang dari jml_kriteria + 1 (tidak ada namanya).
    #
    # CONTOH SERUPA: memisahkan "Kota Asal Suhu1 Suhu2" (2 suhu di belakang)
    #   kata = "Nusa Tenggara 30 28".split()     # ['Nusa', 'Tenggara', '30', '28']
    #   suhu = kata[-2:]                         # ['30', '28']
    #   kota = " ".join(kata[:-2])               # 'Nusa Tenggara'


# ---------------------------------------------------------------
# 3) validasi_semua_input
# ---------------------------------------------------------------
def validasi_semua_input(kriteria, daftar_anggota, daftar_jobdesc):
    if not kriteria:
        return (False, "Kriteria kosong")
    if not daftar_anggota:
        return (False, "Daftar anggota kosong")
    if not daftar_jobdesc:
        return (False, "Daftar jobdesc kosong")
    
    for anggota in daftar_anggota:
        if not anggota.get("nama", "").strip():
            return (False, "Terdapat anggota dengan nama kosong")
        if len(anggota["skor"]) != len(kriteria):
            return (False, f"Anggota {anggota['nama']} memiliki jumlah skor tidak sama dengan jumlah kriteria")
        for s in anggota["skor"]:
            if not validasi_skor(s):
                return (False, f"Anggota {anggota['nama']} memiliki skor tidak valid (harus bulat 1-5)")
        
    for job in daftar_jobdesc:
        if not job.get("nama", "").strip():
            return (False, "Terdapat jobdesc dengan nama kosong")
        urg = job["urgensi"]
        if isinstance(urg, bool) or not isinstance(urg, int) or not (1 <= urg <= 3):
            return (False, f"Jobdesc {job['nama']} memiliki urgensi di luar 1-3")
        if job["skill"] not in kriteria:
            return (False, f"Jobdesc {job['nama']} memiliki skill {job['skill']} yang tidak ada di kriteria")
    
    return (True, "OK")
    """Return (True, "OK") atau (False, "pesan kenapa salah")."""
    # HINT: periksa satu aturan per if; begitu ada yang salah langsung
    #       `return (False, "pesan jelas")`. Kalau lolos semua: `return (True, "OK")`.
    # Aturan: anggota > 0 | jumlah skor tiap anggota == jumlah kriteria |
    #         urgensi tiap jobdesc 1-3 | skill jobdesc ada di `kriteria` (operator `in`).
    # Tulis pesan yang menyebut NAMA yang bermasalah, supaya pengguna tahu harus
    # memperbaiki yang mana.
    #
    # CONTOH SERUPA: validasi formulir pendaftaran
    #
    #   def cek_form(nama, umur):
    #       if nama == "":
    #           return (False, "Nama wajib diisi")
    #       if umur < 17:
    #           return (False, "Umur minimal 17")
    #       return (True, "OK")
    


if __name__ == "__main__":
    from _cek import cek

    cek("skor '3'", validasi_skor, ("3",), True)
    cek("skor 0", validasi_skor, ("0",), False)
    cek("skor 6", validasi_skor, ("6",), False)
    cek("skor 'abc'", validasi_skor, ("abc",), False)
    cek("skor '3.5'", validasi_skor, ("3.5",), False)

    def _nama_skor(baris, n):
        h = parse_baris_anggota(baris, n)
        return None if h is None else (h["nama"], h["skor"])

    cek("parse nama 2 kata", _nama_skor, ("Elvan Firdaus 4 2 5", 3), ("Elvan Firdaus", [4, 2, 5]))
    cek("parse skor kurang", _nama_skor, ("Budi 4 2", 3), None)
    cek("parse skor bukan angka", _nama_skor, ("Budi 4 x 5", 3), None)

    ang = [{"nama": "Ani", "skor": [3, 4], "total_skor": 7, "jml_tugas": 0, "tugas": []}]
    job_ok = [{"nama": "J1", "skill": "A", "urgensi": 1, "id_skill": 0}]
    job_salah = [{"nama": "J1", "skill": "Z", "urgensi": 1, "id_skill": 0}]
    cek("semua OK", lambda: validasi_semua_input(["A", "B"], ang, job_ok)[0], (), True)
    cek("skill tak dikenal", lambda: validasi_semua_input(["A", "B"], ang, job_salah)[0], (), False)
    cek("anggota kosong", lambda: validasi_semua_input(["A", "B"], [], job_ok)[0], (), False)
