import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from main import tinh_diem_trung_binh, xep_loai


class TestQuanLyDiem(unittest.TestCase):
    def test_tinh_diem_trung_binh(self):
        self.assertEqual(tinh_diem_trung_binh(8.0, 7.0), 7.5)
        self.assertEqual(tinh_diem_trung_binh(9.0, 8.5), 8.75)

    def test_xep_loai(self):
        self.assertEqual(xep_loai(8.5), "Gioi")
        self.assertEqual(xep_loai(7.0), "Kha")
        self.assertEqual(xep_loai(5.5), "Trung binh")
        self.assertEqual(xep_loai(4.0), "Yeu")


if __name__ == "__main__":
    unittest.main()
