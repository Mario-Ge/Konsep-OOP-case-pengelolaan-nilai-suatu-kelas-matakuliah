from math import isfinite

from mahasiswa import Mahasiswa
from kalkulasi_nilai import KalkulasiNilai
from PengelolaMahasiswa import PengelolaMahasiswa
from laporan_nilai import LaporanNilai
from penyimpanan_file import PenyimpananFile


# ==================================================
# FUNGSI INPUT DATA
# ==================================================

def InputTeks(pesan):
    """Meminta input teks yang tidak boleh kosong."""

    while True:
        nilai = input(pesan).strip()

        if nilai != "":
            return nilai

        print("Input tidak boleh kosong! Silakan ulangi.")


def InputNilai(pesan):
    """Meminta input nilai numerik antara 0 sampai 100."""

    while True:
        try:
            nilai = float(input(pesan))

            if not isfinite(nilai):
                print("Nilai harus berupa angka yang valid!")
                continue

            if not 0 <= nilai <= 100:
                print("Nilai harus berada antara 0 sampai 100!")
                continue

            return nilai

        except ValueError:
            print("Input harus berupa angka! Silakan ulangi.")


# ==================================================
# FUNGSI TAMPILAN
# ==================================================

def TampilkanMenu():
    """Menampilkan menu utama."""

    print("\n" + "=" * 55)
    print("APLIKASI PENGELOLAAN NILAI MAHASISWA".center(55))
    print("=" * 55)

    print("1. Input Data Mahasiswa")
    print("2. Tampilkan Semua Data Mahasiswa")
    print("3. Cari Mahasiswa Berdasarkan NIM")
    print("4. Seleksi Mahasiswa Lulus")
    print("5. Seleksi Mahasiswa Tidak Lulus")
    print("6. Seleksi Berdasarkan Grade")
    print("7. Hitung Statistik Nilai")
    print("8. Simpan Data ke File Teks")
    print("9. Keluar")

    print("=" * 55)


def TampilkanHasilSeleksi(daftar, judul):
    """Menampilkan hasil seleksi mahasiswa."""

    print("\n" + "=" * 65)
    print(judul.center(65))
    print("=" * 65)

    if not daftar:
        print("Tidak ada mahasiswa yang sesuai dengan kriteria.")
    else:
        for mahasiswa in daftar:
            print(
                f"NIM: {mahasiswa.GetNim()} | "
                f"Nama: {mahasiswa.GetNama()} | "
                f"Nilai: {mahasiswa.GetNilaiAkhir():.2f} | "
                f"Grade: {mahasiswa.GetGrade()} | "
                f"Status: {mahasiswa.GetStatusKelulusan()}"
            )

        print("-" * 65)
        print(f"Jumlah mahasiswa ditemukan: {len(daftar)}")

    print("=" * 65)


# ==================================================
# MENU 1 - INPUT DATA MAHASISWA
# ==================================================

def MenuInputMahasiswa(pengelola, kalkulasi):
    print("\n=== INPUT DATA MAHASISWA ===")

    # Memeriksa NIM agar tidak duplikat.
    while True:
        nim = InputTeks("NIM             : ")

        if pengelola.CariMahasiswa(nim) is None:
            break

        print(f"NIM {nim} sudah terdaftar! Masukkan NIM lain.")

    nama = InputTeks("Nama Mahasiswa  : ")
    mata_kuliah = InputTeks("Mata Kuliah     : ")

    nilai_tugas = InputNilai("Nilai Tugas     : ")
    nilai_uts = InputNilai("Nilai UTS       : ")
    nilai_uas = InputNilai("Nilai UAS       : ")

    try:
        # Membuat objek mahasiswa dan memvalidasi data input.
        mahasiswa = Mahasiswa(
            nim,
            nama,
            mata_kuliah,
            nilai_tugas,
            nilai_uts,
            nilai_uas
        )

        # Memproses nilai menggunakan objek KalkulasiNilai.
        kalkulasi.ProsesNilai(mahasiswa)

        # Menambahkan mahasiswa yang sudah diproses ke pengelola.
        pengelola.TambahMahasiswa(mahasiswa)

        print("\nData mahasiswa berhasil ditambahkan!")
        print("\n=== HASIL PENGOLAHAN NILAI ===")
        print(mahasiswa)

    except (TypeError, ValueError) as error:
        print("Gagal menambahkan data:", error)


# ==================================================
# MENU 3 - PENCARIAN MAHASISWA
# ==================================================

def MenuCariMahasiswa(pengelola):
    print("\n=== CARI MAHASISWA ===")

    nim = InputTeks("Masukkan NIM: ")
    mahasiswa = pengelola.CariMahasiswa(nim)

    if mahasiswa is not None:
        print("\nData mahasiswa ditemukan!")
        print("-" * 40)
        print(mahasiswa)
    else:
        print("\nMahasiswa dengan NIM tersebut tidak ditemukan.")


# ==================================================
# MENU 7 - STATISTIK NILAI
# ==================================================

def MenuStatistik(laporan, daftar_mahasiswa):
    print("\n=== STATISTIK NILAI KELAS ===")

    statistik = laporan.HitungStatistik(daftar_mahasiswa)

    if statistik["jumlah_mahasiswa"] == 0:
        print("Belum ada data mahasiswa untuk dihitung.")
        return

    print("-" * 45)
    print("Jumlah Mahasiswa       :", statistik["jumlah_mahasiswa"])
    print("Rata-rata Nilai        :", statistik["rata_rata"])
    print("Nilai Tertinggi        :", statistik["nilai_tertinggi"])
    print("Nilai Terendah         :", statistik["nilai_terendah"])
    print("Jumlah Mahasiswa Lulus :", statistik["jumlah_lulus"])
    print("Jumlah Tidak Lulus     :", statistik["jumlah_tidak_lulus"])
    print("-" * 45)


# ==================================================
# PROGRAM UTAMA
# ==================================================

def main():
    # Membuat objek untuk setiap tanggung jawab.
    pengelola = PengelolaMahasiswa()
    kalkulasi = KalkulasiNilai()
    laporan = LaporanNilai()
    penyimpanan = PenyimpananFile()

    print("\nSelamat Datang di Aplikasi Pengelolaan Nilai Mahasiswa!")

    while True:
        TampilkanMenu()
        pilihan = input("Pilih Menu [1-9]: ").strip()

        # Menu 1: Input data mahasiswa.
        if pilihan == "1":
            MenuInputMahasiswa(pengelola, kalkulasi)

        # Menu 2: Tampilkan seluruh data.
        elif pilihan == "2":
            laporan.TampilkanSemuaData(
                pengelola.GetDaftarMahasiswa()
            )

        # Menu 3: Cari mahasiswa berdasarkan NIM.
        elif pilihan == "3":
            MenuCariMahasiswa(pengelola)

        # Menu 4: Seleksi mahasiswa lulus.
        elif pilihan == "4":
            hasil = pengelola.SeleksiMahasiswa("status", "Lulus")
            TampilkanHasilSeleksi(hasil, "DAFTAR MAHASISWA LULUS")

        # Menu 5: Seleksi mahasiswa tidak lulus.
        elif pilihan == "5":
            hasil = pengelola.SeleksiMahasiswa("status", "Tidak Lulus")
            TampilkanHasilSeleksi(
                hasil,
                "DAFTAR MAHASISWA TIDAK LULUS"
            )

        # Menu 6: Seleksi berdasarkan grade.
        elif pilihan == "6":
            print("\n=== SELEKSI BERDASARKAN GRADE ===")
            print("Grade tersedia: A, B, C, D, E")

            grade = InputTeks("Masukkan Grade: ").upper()

            try:
                hasil = pengelola.SeleksiMahasiswa("grade", grade)
                TampilkanHasilSeleksi(
                    hasil,
                    f"DAFTAR MAHASISWA GRADE {grade}"
                )
            except ValueError as error:
                print("Seleksi gagal:", error)

        # Menu 7: Hitung statistik nilai.
        elif pilihan == "7":
            MenuStatistik(
                laporan,
                pengelola.GetDaftarMahasiswa()
            )

        # Menu 8: Simpan data ke file.
        elif pilihan == "8":
            try:
                daftar_mahasiswa = pengelola.GetDaftarMahasiswa()
                nama_file = penyimpanan.SimpanData(daftar_mahasiswa)

                print("\nData berhasil disimpan!")
                print("Nama file :", nama_file)
                print("Jumlah data :", len(daftar_mahasiswa))

            except (OSError, TypeError, ValueError) as error:
                print("Gagal menyimpan data:", error)

        # Menu 9: Keluar dari program.
        elif pilihan == "9":
            print("\nTerima kasih telah menggunakan aplikasi.")
            print("Program selesai.")
            break

        # Input menu tidak valid.
        else:
            print("\nPilihan tidak valid! Silakan pilih menu 1-9.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram dihentikan oleh pengguna.")
