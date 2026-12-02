# models.py
# Berisi class Buku dan BukuDigital (konsep OOP)


class Buku:
    """Class induk untuk data buku."""

    def __init__(self, id_buku, judul, penulis, tahun, stok):
        # Encapsulation: atribut dibuat private (diawali __)
        self.__id_buku = id_buku
        self.__judul = judul
        self.__penulis = penulis
        self.__tahun = tahun
        self.__stok = stok

    # Getter: cara aman membaca atribut private
    def get_id(self):
        return self.__id_buku

    def get_judul(self):
        return self.__judul

    def get_stok(self):
        return self.__stok

    # Setter dengan validasi: stok tidak boleh negatif
    def set_stok(self, stok_baru):
        if stok_baru < 0:
            raise ValueError("Stok tidak boleh negatif")
        self.__stok = stok_baru

    def ubah_data(self, judul=None, penulis=None, tahun=None):
        if judul:
            self.__judul = judul
        if penulis:
            self.__penulis = penulis
        if tahun:
            self.__tahun = tahun

    def jenis(self):
        return "Buku Cetak"

    def to_dict(self):
        """Mengubah objek menjadi dictionary agar bisa dikirim sebagai JSON."""
        return {
            "id": self.__id_buku,
            "judul": self.__judul,
            "penulis": self.__penulis,
            "tahun": self.__tahun,
            "stok": self.__stok,
            "jenis": self.jenis(),
        }


class BukuDigital(Buku):
    """Inheritance: BukuDigital mewarisi semua atribut dan method dari Buku."""

    def __init__(self, id_buku, judul, penulis, tahun, stok, ukuran_mb):
        super().__init__(id_buku, judul, penulis, tahun, stok)
        self.__ukuran_mb = ukuran_mb

    # Polymorphism: method jenis() ditulis ulang dengan hasil berbeda
    def jenis(self):
        return "Buku Digital"

    def to_dict(self):
        data = super().to_dict()
        data["ukuran_mb"] = self.__ukuran_mb
        return data