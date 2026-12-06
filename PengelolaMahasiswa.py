from mahasiswa import Mahasiswa


class PengelolaMahasiswa:
    """Mengelola data mahasiswa: menambah, mencari, dan menyeleksi."""

    def __init__(self):
        # Daftar mahasiswa disimpan sebagai atribut private.
        self.__daftar_mahasiswa = []

    def GetDaftarMahasiswa(self):
        """Mengembalikan salinan daftar agar daftar internal terlindungi."""
        return self.__daftar_mahasiswa.copy()

    def __CariMahasiswaInternal(self, nim):
        """Mencari mahasiswa di dalam daftar tanpa validasi tambahan."""

        for mahasiswa in self.__daftar_mahasiswa:
            if mahasiswa.GetNim() == nim:
                return mahasiswa

        return None

    def TambahMahasiswa(self, mahasiswa):
        """Menambahkan objek mahasiswa jika data dan NIM valid."""

        if not isinstance(mahasiswa, Mahasiswa):
            raise TypeError(
                "Data yang ditambahkan harus berupa objek Mahasiswa!"
            )

        if mahasiswa.GetNilaiAkhir() is None:
            raise ValueError(
                "Nilai mahasiswa harus diproses sebelum ditambahkan!"
            )

        if self.__CariMahasiswaInternal(mahasiswa.GetNim()) is not None:
            raise ValueError(
                f"NIM {mahasiswa.GetNim()} sudah terdaftar!"
            )

        self.__daftar_mahasiswa.append(mahasiswa)

    def CariMahasiswa(self, nim):
        """Mencari mahasiswa berdasarkan NIM."""

        if not isinstance(nim, str):
            raise TypeError("NIM harus berupa teks!")

        nim = nim.strip()

        if nim == "":
            raise ValueError("NIM tidak boleh kosong!")

        return self.__CariMahasiswaInternal(nim)

    def SeleksiMahasiswa(self, kriteria, nilai):
        """Menyeleksi mahasiswa berdasarkan grade atau status kelulusan."""

        if not isinstance(kriteria, str):
            raise TypeError("Kriteria harus berupa teks!")

        kriteria = kriteria.strip().lower()

        if kriteria == "grade":
            if not isinstance(nilai, str):
                raise TypeError("Grade harus berupa teks!")

            nilai = nilai.strip().upper()

            if nilai not in ("A", "B", "C", "D", "E"):
                raise ValueError("Grade tidak valid!")

            return [
                mahasiswa for mahasiswa in self.__daftar_mahasiswa
                if mahasiswa.GetGrade() == nilai
            ]

        if kriteria == "status":
            if not isinstance(nilai, str):
                raise TypeError("Status harus berupa teks!")

            nilai = nilai.strip().lower()

            if nilai not in ("lulus", "tidak lulus"):
                raise ValueError("Status kelulusan tidak valid!")

            return [
                mahasiswa for mahasiswa in self.__daftar_mahasiswa
                if mahasiswa.GetStatusKelulusan().lower() == nilai
            ]

        raise ValueError("Kriteria hanya boleh 'grade' atau 'status'!")
