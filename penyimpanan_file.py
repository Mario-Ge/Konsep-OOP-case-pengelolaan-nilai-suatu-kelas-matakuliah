from mahasiswa import Mahasiswa


class PenyimpananFile:
    """Menyimpan laporan nilai mahasiswa ke dalam file teks."""

    def __init__(self, nama_file="data_nilai_mahasiswa.txt"):
        if not isinstance(nama_file, str):
            raise TypeError("Nama file harus berupa teks!")

        if nama_file.strip() == "":
            raise ValueError("Nama file tidak boleh kosong!")

        self.__nama_file = nama_file.strip()

    def GetNamaFile(self):
        """Mengembalikan nama file yang digunakan untuk penyimpanan."""
        return self.__nama_file

    def __ValidasiDaftarMahasiswa(self, daftar_mahasiswa):
        """Memeriksa daftar dan memastikan nilai sudah diproses."""

        if not isinstance(daftar_mahasiswa, (list, tuple)):
            raise TypeError("Data mahasiswa harus berupa list atau tuple!")

        for mahasiswa in daftar_mahasiswa:
            if not isinstance(mahasiswa, Mahasiswa):
                raise TypeError(
                    "Isi daftar harus berupa objek Mahasiswa!"
                )

            if mahasiswa.GetNilaiAkhir() is None:
                raise ValueError(
                    "Semua data mahasiswa harus diproses sebelum disimpan!"
                )

    def SimpanData(self, daftar_mahasiswa):
        """Menyimpan seluruh data mahasiswa ke dalam file teks."""

        self.__ValidasiDaftarMahasiswa(daftar_mahasiswa)

        with open(self.__nama_file, "w", encoding="utf-8") as file:
            file.write("=" * 60 + "\n")
            file.write("LAPORAN NILAI MAHASISWA\n")
            file.write("=" * 60 + "\n\n")

            if not daftar_mahasiswa:
                file.write("Belum ada data mahasiswa.\n")
            else:
                for nomor, mahasiswa in enumerate(
                    daftar_mahasiswa, start=1
                ):
                    file.write(f"DATA MAHASISWA KE-{nomor}\n")
                    file.write(str(mahasiswa))
                    file.write("\n")
                    file.write("-" * 60 + "\n")

        return self.__nama_file
