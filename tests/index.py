import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from logic.output import format_rekap
from logic.penyimpanan import muat_data, simpan_data
from logic.praproses import hitung_kuota_maks, hitung_total_skor, urutkan_jobdesc
from logic.seleksi import alokasi_semua
from logic.validasi import validasi_semua_input, validasi_skor


class ValidasiTest(unittest.TestCase):
    def test_validasi_skor_menerima_bilangan_bulat_1_hingga_5(self):
        self.assertTrue(validasi_skor(1))
        self.assertTrue(validasi_skor("5"))
        self.assertFalse(validasi_skor(True))
        self.assertFalse(validasi_skor("3.5"))
        self.assertFalse(validasi_skor(0))

    def test_validasi_semua_input(self):
        kriteria = ["Python", "Desain"]
        anggota = [{"nama": "Ani", "skor": [4, 2]}]
        jobdesc = [{"nama": "Bikin UI", "skill": "Desain", "urgensi": 1}]
        self.assertEqual(validasi_semua_input(kriteria, anggota, jobdesc)[0], True)


class AlokasiTest(unittest.TestCase):
    def test_pra_pemrosesan_dan_alokasi(self):
        jobs = [
            {"nama": "Tugas 1", "skill": "A", "urgensi": 2, "id_skill": 0},
            {"nama": "Tugas 2", "skill": "B", "urgensi": 1, "id_skill": 1},
        ]
        anggota = [
            {"nama": "Ani", "skor": [5, 2], "total_skor": 7, "jml_tugas": 0, "tugas": []},
            {"nama": "Budi", "skor": [2, 5], "total_skor": 7, "jml_tugas": 0, "tugas": []},
        ]
        urut = urutkan_jobdesc(jobs)
        kuota = hitung_kuota_maks(len(jobs), len(anggota))
        hasil = alokasi_semua(urut, anggota, 3, kuota)

        self.assertEqual(hitung_total_skor([4, 2, 5]), 11)
        self.assertEqual(kuota, 1)
        self.assertIn("Tugas", format_rekap(hasil))


class PenyimpananTest(unittest.TestCase):
    def test_simpan_dan_muat(self):
        kriteria = ["Python", "Desain"]
        jobs = [{"nama": "Bikin UI", "skill": "Desain", "urgensi": 1, "id_skill": 1}]
        anggota = [{"nama": "Ani", "skor": [4, 3], "total_skor": 7, "jml_tugas": 0, "tugas": []}]

        with tempfile.TemporaryDirectory() as folder:
            path = str(Path(folder) / "data" / "tim.txt")
            simpan_data(path, kriteria, 3, jobs, anggota)
            data = muat_data(path)

        self.assertIsNotNone(data)
        self.assertEqual(data[0], kriteria)
        self.assertEqual(data[1], 3)
        self.assertEqual(data[2][0]["nama"], "Bikin UI")
        self.assertEqual(data[3][0]["nama"], "Ani")


if __name__ == "__main__":
    unittest.main()
