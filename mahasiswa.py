from math import isfinite


class Mahasiswa:
    """Menyimpan identitas dan komponen nilai seorang mahasiswa."""

    def __init__(
        self,
        nim,
        nama,
        mata_kuliah,
        nilai_tugas,
        nilai_uts,
        nilai_uas
    ):
        # Memvalidasi seluruh data sebelum disimpan ke atribut objek.
        data = self.__ValidasiData(
            nim,
            nama,
            mata_kuliah,
            nilai_tugas,
            nilai_uts,
            nilai_uas
        )

        self.__nim = data[0]
        self.__nama = data[1]
        self.__mata_kuliah = data[2]
        self.__nilai_tugas = data[3]
        self.__nilai_uts = data[4]
        self.__nilai_uas = data[5]

        # Hasil penilaian diisi oleh class KalkulasiNilai.
        self.__nilai_akhir = None
        self.__grade = None
        self.__status_kelulusan = None

    def __ValidasiData(
        self,
        nim,
        nama,
        mata_kuliah,
        nilai_tugas,
        nilai_uts,
        nilai_uas
    ):
        """Memvalidasi identitas dan komponen nilai mahasiswa."""

        data_teks = {
            "NIM": nim,
            "Nama": nama,
            "Mata Kuliah": mata_kuliah
        }

        for atribut, nilai in data_teks.items():
            if not isinstance(nilai, str):
                raise TypeError(f"{atribut} harus berupa teks!")

            if nilai.strip() == "":
                raise ValueError(f"{atribut} tidak boleh kosong!")

        data_nilai = {
            "Nilai Tugas": nilai_tugas,
            "Nilai UTS": nilai_uts,
            "Nilai UAS": nilai_uas
        }

        hasil_nilai = []

        for atribut, nilai in data_nilai.items():
            if isinstance(nilai, bool) or not isinstance(nilai, (int, float)):
                raise TypeError(f"{atribut} harus berupa angka!")

            nilai = float(nilai)

            if not isfinite(nilai):
                raise ValueError(f"{atribut} harus berupa angka yang valid!")

            if not 0 <= nilai <= 100:
                raise ValueError(
                    f"{atribut} harus berada antara 0 sampai 100!"
                )

            hasil_nilai.append(nilai)

        return (
            nim.strip(),
            nama.strip(),
            mata_kuliah.strip(),
            hasil_nilai[0],
            hasil_nilai[1],
            hasil_nilai[2]
        )

    # Getter biasa untuk membaca atribut private.
    def GetNim(self):
        return self.__nim

    def GetNama(self):
        return self.__nama

    def GetMataKuliah(self):
        return self.__mata_kuliah

    def GetNilaiTugas(self):
        return self.__nilai_tugas

    def GetNilaiUts(self):
        return self.__nilai_uts

    def GetNilaiUas(self):
        return self.__nilai_uas

    def GetNilaiAkhir(self):
        return self.__nilai_akhir

    def GetGrade(self):
        return self.__grade

    def GetStatusKelulusan(self):
        return self.__status_kelulusan

    def AturHasilNilai(self, nilai_akhir, grade, status_kelulusan):
        """Mengatur hasil pengolahan nilai dari class KalkulasiNilai."""

        if isinstance(nilai_akhir, bool) or not isinstance(
            nilai_akhir, (int, float)
        ):
            raise TypeError("Nilai akhir harus berupa angka!")

        nilai_akhir = float(nilai_akhir)

        if not isfinite(nilai_akhir) or not 0 <= nilai_akhir <= 100:
            raise ValueError("Nilai akhir harus berada antara 0 sampai 100!")

        if not isinstance(grade, str) or grade not in ("A", "B", "C", "D", "E"):
            raise ValueError("Grade tidak valid!")

        if status_kelulusan not in ("Lulus", "Tidak Lulus"):
            raise ValueError("Status kelulusan tidak valid!")

        self.__nilai_akhir = round(nilai_akhir, 2)
        self.__grade = grade
        self.__status_kelulusan = status_kelulusan

    def __str__(self):
        if self.__nilai_akhir is None:
            raise ValueError("Nilai mahasiswa belum diproses!")

        return (
            f"NIM             : {self.__nim}\n"
            f"Nama            : {self.__nama}\n"
            f"Mata Kuliah     : {self.__mata_kuliah}\n"
            f"Nilai Tugas     : {self.__nilai_tugas:.2f}\n"
            f"Nilai UTS       : {self.__nilai_uts:.2f}\n"
            f"Nilai UAS       : {self.__nilai_uas:.2f}\n"
            f"Nilai Akhir     : {self.__nilai_akhir:.2f}\n"
            f"Grade           : {self.__grade}\n"
            f"Status          : {self.__status_kelulusan}"
        )
