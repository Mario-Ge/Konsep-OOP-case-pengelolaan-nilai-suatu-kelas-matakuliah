from math import isfinite

from konfigurasi_nilai import KonfigurasiNilai
from mahasiswa import Mahasiswa


class KalkulasiNilai:
    """Menghitung nilai akhir, grade, dan status kelulusan."""

    def __init__(self):
        self.__konfigurasi = KonfigurasiNilai()

    def __ValidasiNilai(self, nilai, nama_nilai):
        """Memastikan nilai berupa angka valid dalam rentang 0 sampai 100."""

        if isinstance(nilai, bool) or not isinstance(nilai, (int, float)):
            raise TypeError(f"{nama_nilai} harus berupa angka!")

        nilai = float(nilai)

        if not isfinite(nilai) or not 0 <= nilai <= 100:
            raise ValueError(
                f"{nama_nilai} harus berada antara 0 sampai 100!"
            )

        return nilai

    def HitungNilaiAkhir(self, nilai_tugas, nilai_uts, nilai_uas):
        """Menghitung nilai akhir berdasarkan bobot setiap komponen."""

        nilai_tugas = self.__ValidasiNilai(nilai_tugas, "Nilai Tugas")
        nilai_uts = self.__ValidasiNilai(nilai_uts, "Nilai UTS")
        nilai_uas = self.__ValidasiNilai(nilai_uas, "Nilai UAS")

        nilai_akhir = (
            nilai_tugas * self.__konfigurasi.BOBOT_TUGAS
            + nilai_uts * self.__konfigurasi.BOBOT_UTS
            + nilai_uas * self.__konfigurasi.BOBOT_UAS
        )

        return round(nilai_akhir, 2)

    def TentukanGrade(self, nilai_akhir):
        """Menentukan grade berdasarkan nilai akhir."""

        nilai_akhir = self.__ValidasiNilai(nilai_akhir, "Nilai akhir")

        if nilai_akhir >= self.__konfigurasi.BATAS_GRADE_A:
            return "A"
        elif nilai_akhir >= self.__konfigurasi.BATAS_GRADE_B:
            return "B"
        elif nilai_akhir >= self.__konfigurasi.BATAS_GRADE_C:
            return "C"
        elif nilai_akhir >= self.__konfigurasi.BATAS_GRADE_D:
            return "D"

        return "E"

    def TentukanStatus(self, nilai_akhir):
        """Menentukan status kelulusan berdasarkan batas kelulusan."""

        nilai_akhir = self.__ValidasiNilai(nilai_akhir, "Nilai akhir")

        if nilai_akhir >= self.__konfigurasi.BATAS_LULUS:
            return "Lulus"

        return "Tidak Lulus"

    def ProsesNilai(self, mahasiswa):
        """Menghitung dan menyimpan seluruh hasil penilaian mahasiswa."""

        if not isinstance(mahasiswa, Mahasiswa):
            raise TypeError("Data yang diproses harus berupa objek Mahasiswa!")

        nilai_akhir = self.HitungNilaiAkhir(
            mahasiswa.GetNilaiTugas(),
            mahasiswa.GetNilaiUts(),
            mahasiswa.GetNilaiUas()
        )

        grade = self.TentukanGrade(nilai_akhir)
        status = self.TentukanStatus(nilai_akhir)

        mahasiswa.AturHasilNilai(nilai_akhir, grade, status)
        return nilai_akhir
