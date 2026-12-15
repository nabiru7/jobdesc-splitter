"""
penyimpanan.py  --  Pemilik: Foby Rio Yudanto
==============================================
Baca dulu kontrak data di logic/__init__.py.
Cara cek: jalankan  `python src/logic/penyimpanan.py`
Rancangan format berkas (pemisah "|"), satu baris satu data:
    KRITERIA|a|b|c
    MINIMAL|3
    JOBDESC|nama|skill|urgensi
    ANGGOTA|nama|s1|s2|s3
Setelah format ini final, ISI bagian "Format Data" di README.md (itu tugasmu juga).
"""


# ---------------------------------------------------------------
# 1) simpan_data
# ---------------------------------------------------------------
def simpan_data(path, kriteria, skor_minimal, daftar_jobdesc, daftar_anggota):
    """Tulis semua data ke berkas teks."""
    import os

    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        f.write("KRITERIA|" + "|".join(kriteria) + "\n")
        f.write("MINIMAL|" + str(skor_minimal) + "\n")

        for job in daftar_jobdesc:
            f.write("JOBDESC|" + job["nama"] + "|" + job["skill"] + "|" + str(job["urgensi"]) + "\n")

        for anggota in daftar_anggota:
            skor_str = "|".join(str(s) for s in anggota["skor"])
            f.write("ANGGOTA|" + anggota["nama"] + "|" + skor_str + "\n")


# ---------------------------------------------------------------
# 2) muat_data
# ---------------------------------------------------------------
def muat_data(path):
    """Baca berkas. Return (kriteria, skor_minimal, daftar_jobdesc, daftar_anggota),
    atau None bila berkas tidak ada."""
    data_kriteria = []
    skor_minimal = 1
    daftar_jobdesc = []
    daftar_anggota = []

    try:
        with open(path, "r", encoding="utf-8") as f:
            for baris in f:
                teks = baris.strip()
                if not teks:
                    continue

                bagian = teks.split("|")
                if bagian[0] == "KRITERIA":
                    data_kriteria = bagian[1:]
                elif bagian[0] == "MINIMAL":
                    try:
                        skor_minimal = int(bagian[1])
                    except (ValueError, IndexError):
                        return None
                elif bagian[0] == "JOBDESC":
                    if len(bagian) < 4:
                        continue
                    nama, skill, urgensi_str = bagian[1], bagian[2], bagian[3]
                    try:
                        urgensi = int(urgensi_str)
                    except ValueError:
                        continue
                    if skill not in data_kriteria:
                        continue
                    id_skill = data_kriteria.index(skill)
                    daftar_jobdesc.append({
                        "nama": nama,
                        "skill": skill,
                        "urgensi": urgensi,
                        "id_skill": id_skill
                    })
                elif bagian[0] == "ANGGOTA":
                    if len(bagian) < 2 + len(data_kriteria):
                        continue
                    nama = bagian[1]
                    skor_list = []
                    valid_skor = True
                    for skor_str in bagian[2:]:
                        try:
                            skor = int(skor_str)
                            if not (1 <= skor <= 5):
                                valid_skor = False
                                break
                            skor_list.append(skor)
                        except ValueError:
                            valid_skor = False
                            break
                    if not valid_skor or len(skor_list) != len(data_kriteria):
                        continue
                    daftar_anggota.append({
                        "nama": nama,
                        "skor": skor_list,
                        "total_skor": 0,
                        "jml_tugas": 0,
                        "tugas": []
                    })
    except FileNotFoundError:
        return None

    return (data_kriteria, skor_minimal, daftar_jobdesc, daftar_anggota)


if __name__ == "__main__":
    from _cek import cek

    kriteria = ["A", "B"]
    jobs = [{"nama": "J1", "skill": "B", "urgensi": 2, "id_skill": 1}]
    angg = [{"nama": "Ani Lestari", "skor": [3, 4], "total_skor": 7, "jml_tugas": 0, "tugas": []}]

    def _bolak_balik():
        simpan_data("_tes_data.txt", kriteria, 3, jobs, angg)
        k, m, j, a = muat_data("_tes_data.txt")
        return (k, m, j[0]["id_skill"], a[0]["nama"], a[0]["skor"])

    cek("simpan lalu muat", _bolak_balik, (), (["A", "B"], 3, 1, "Ani Lestari", [3, 4]))
    cek("berkas tidak ada", muat_data, ("tidak_ada.txt",), None)
