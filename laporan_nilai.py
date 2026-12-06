from mahasiswa import Mahasiswa


class LaporanNilai:
    """Menampilkan daftar mahasiswa dan menghitung statistik nilai."""

    def __ValidasiDaftarMahasiswa(self, daftar_mahasiswa):
        """Memeriksa isi daftar sebelum laporan dibuat."""

        if not isinstance(daftar_mahasiswa, (list, tuple)):
            raise TypeError("Data mahasiswa harus berupa list atau tuple!")

        for mahasiswa in daftar_mahasiswa:
            if not isinstance(mahasiswa, Mahasiswa):
                raise TypeError(
                    "Seluruh data harus berupa objek Mahasiswa!"
                )

            if mahasiswa.GetNilaiAkhir() is None:
                raise ValueError("Semua nilai mahasiswa harus diproses!")

    def TampilkanSemuaData(self, daftar_mahasiswa):
        """Menampilkan seluruh data mahasiswa dengan format sederhana."""

        self.__ValidasiDaftarMahasiswa(daftar_mahasiswa)

        if not daftar_mahasiswa:
            print("Belum ada data mahasiswa!")
            return

        print("\nDAFTAR NILAI MAHASISWA")
        print("NIM | Nama | Tugas | UTS | UAS | Akhir | Grade | Status")

        for mahasiswa in daftar_mahasiswa:
            print(
                f"{mahasiswa.GetNim()} | "
                f"{mahasiswa.GetNama()} | "
                f"{mahasiswa.GetNilaiTugas():.2f} | "
                f"{mahasiswa.GetNilaiUts():.2f} | "
                f"{mahasiswa.GetNilaiUas():.2f} | "
                f"{mahasiswa.GetNilaiAkhir():.2f} | "
                f"{mahasiswa.GetGrade()} | "
                f"{mahasiswa.GetStatusKelulusan()}"
            )

        print(f"Jumlah Mahasiswa: {len(daftar_mahasiswa)}")

    def HitungStatistik(self, daftar_mahasiswa):
        """Menghitung statistik keseluruhan nilai mahasiswa."""

        self.__ValidasiDaftarMahasiswa(daftar_mahasiswa)
        jumlah = len(daftar_mahasiswa)

        if jumlah == 0:
            return {
                "jumlah_mahasiswa": 0,
                "rata_rata": 0.0,
                "nilai_tertinggi": None,
                "nilai_terendah": None,
                "jumlah_lulus": 0,
                "jumlah_tidak_lulus": 0
            }

        daftar_nilai = [
            mahasiswa.GetNilaiAkhir() for mahasiswa in daftar_mahasiswa
        ]

        jumlah_lulus = sum(
            1 for mahasiswa in daftar_mahasiswa
            if mahasiswa.GetStatusKelulusan() == "Lulus"
        )

        jumlah_tidak_lulus = sum(
            1 for mahasiswa in daftar_mahasiswa
            if mahasiswa.GetStatusKelulusan() == "Tidak Lulus"
        )

        return {
            "jumlah_mahasiswa": jumlah,
            "rata_rata": round(sum(daftar_nilai) / jumlah, 2),
            "nilai_tertinggi": max(daftar_nilai),
            "nilai_terendah": min(daftar_nilai),
            "jumlah_lulus": jumlah_lulus,
            "jumlah_tidak_lulus": jumlah_tidak_lulus
        }
