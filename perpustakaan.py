# perpustakaan.py
# Berisi logika untuk mengelola data buku (tambah, lihat, cari, ubah, hapus)

from models import Buku, BukuDigital


class Perpustakaan:
    def __init__(self):
        # Struktur data: list untuk menyimpan objek buku
        self.__daftar_buku = []
        self.__id_berikutnya = 1
        self.__isi_data_awal()

    def __isi_data_awal(self):
        """Mengisi beberapa data contoh saat aplikasi pertama kali jalan."""
        data_awal = [
            {"judul": "Laskar Pelangi", "penulis": "Andrea Hirata", "tahun": 2005, "stok": 5},
            {"judul": "Bumi", "penulis": "Tere Liye", "tahun": 2014, "stok": 3},
            {"judul": "Belajar Python", "penulis": "Tim Penulis", "tahun": 2023,
             "stok": 10, "jenis": "digital", "ukuran_mb": 12.5},
        ]
        # Perulangan for untuk memasukkan setiap data
        for data in data_awal:
            self.tambah_buku(data)

    def __validasi_angka(self, nilai, nama_kolom):
        """Memastikan nilai berupa angka bulat dan tidak negatif."""
        if not isinstance(nilai, int) or isinstance(nilai, bool):
            raise ValueError(f"{nama_kolom} harus berupa angka")
        if nilai < 0:
            raise ValueError(f"{nama_kolom} tidak boleh negatif")
        return nilai

    def tambah_buku(self, data):
        judul = str(data.get("judul", "")).strip()
        penulis = str(data.get("penulis", "")).strip()

        # Percabangan if: validasi input kosong (operator logika "or")
        if judul == "" or penulis == "":
            raise ValueError("Judul dan penulis wajib diisi")

        tahun = self.__validasi_angka(data.get("tahun"), "Tahun")
        stok = self.__validasi_angka(data.get("stok", 0), "Stok")

        # Percabangan if-else: menentukan jenis buku
        if data.get("jenis") == "digital":
            ukuran = data.get("ukuran_mb", 0)
            buku = BukuDigital(self.__id_berikutnya, judul, penulis, tahun, stok, ukuran)
        else:
            buku = Buku(self.__id_berikutnya, judul, penulis, tahun, stok)

        self.__daftar_buku.append(buku)
        self.__id_berikutnya += 1  # operator aritmatika
        return buku.to_dict()

    def semua_buku(self):
        hasil = []
        for buku in self.__daftar_buku:
            hasil.append(buku.to_dict())
        return hasil

    def cari_buku(self, id_buku):
        for buku in self.__daftar_buku:
            if buku.get_id() == id_buku:  # operator perbandingan
                return buku
        return None

    def ubah_buku(self, id_buku, data):
        buku = self.cari_buku(id_buku)
        if buku is None:
            return None

        tahun = data.get("tahun")
        if tahun is not None:
            tahun = self.__validasi_angka(tahun, "Tahun")

        buku.ubah_data(data.get("judul"), data.get("penulis"), tahun)

        if "stok" in data:
            buku.set_stok(self.__validasi_angka(data["stok"], "Stok"))
        return buku.to_dict()

    def hapus_buku(self, id_buku):
        buku = self.cari_buku(id_buku)
        if buku is None:
            return False
        self.__daftar_buku.remove(buku)
        return True

    def statistik(self):
        """Menghitung ringkasan data menggunakan dictionary dan perulangan."""
        total_stok = 0
        per_jenis = {"Buku Cetak": 0, "Buku Digital": 0}  # dictionary

        for buku in self.__daftar_buku:
            total_stok += buku.get_stok()
            per_jenis[buku.jenis()] += 1

        return {
            "jumlah_judul": len(self.__daftar_buku),
            "total_stok": total_stok,
            "per_jenis": per_jenis,
        }