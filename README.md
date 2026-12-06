# Aplikasi Pengelolaan Nilai Mahasiswa

Versi sederhana dengan pemisahan class, enkapsulasi, dan hanya menggunakan pustaka standar Python.

## Struktur file

```text
aplikasi_nilai_mahasiswa_sederhana/
├── administrasi.py
├── kalkulasi_nilai.py
├── konfigurasi_nilai.py
├── laporan_nilai.py
├── mahasiswa.py
├── penyimpanan_file.py
├── main.py
└── data_nilai_mahasiswa.txt
```

## Tanggung jawab setiap class

| File | Class | Tanggung jawab |
|---|---|---|
| `mahasiswa.py` | `Mahasiswa` | Menyimpan dan memvalidasi identitas serta komponen nilai mahasiswa. |
| `konfigurasi_nilai.py` | `KonfigurasiNilai` | Menyimpan konstanta bobot dan batas penilaian. |
| `kalkulasi_nilai.py` | `KalkulasiNilai` | Menghitung nilai akhir, menentukan grade, dan menentukan status kelulusan. |
| `PengelolaMahasiswa` | Menambah, mencari, dan menyeleksi data mahasiswa. |
| `laporan_nilai.py` | Menampilkan daftar mahasiswa dan menghitung statistik nilai. |
| `penyimpanan_file.py` | Menyimpan laporan nilai mahasiswa ke file teks. |
| `main.py` | Fungsi program | Menampilkan menu dan menghubungkan seluruh class. |

## Enkapsulasi

Project ini tetap menerapkan enkapsulasi dengan cara sederhana:

- Atribut internal menggunakan awalan dua garis bawah, misalnya `self.__nim`.
- Metode bantuan internal menggunakan awalan dua garis bawah, misalnya `__ValidasiData()`.
- Data dibaca melalui metode getter biasa, misalnya `GetNim()` dan `GetNilaiAkhir()`.
- Hasil perhitungan diatur melalui metode `AturHasilNilai()`.
- Daftar mahasiswa dibaca melalui `GetDaftarMahasiswa()`, yang mengembalikan salinan list agar list internal tidak dapat diubah langsung.

## Pustaka

Hanya menggunakan pustaka standar Python, yaitu `math.isfinite`. Tidak membutuhkan instalasi paket tambahan.

## Menjalankan aplikasi

Pastikan seluruh file berada dalam satu folder. Jalankan perintah berikut dari folder project:

```bash
python main.py
```

File `data_nilai_mahasiswa.txt` akan dibuat atau ditimpa ketika menu simpan data digunakan.