# API Perpustakaan

Proyek RESTful API sederhana untuk mengelola data buku perpustakaan, dibuat dengan Python Flask dan dijalankan menggunakan Docker.

## Identitas Mahasiswa
- **Nama:** Agustiani Ambarwati
- **NIM:** (2371020048)
- **Kelas:** (7c)
- **Kelompok Kompre:** (kelompok 1)

## Tautan
- **Repositori GitHub:** https://github.com/agustiani28/api-perpustakaan
- **Video Tutorial:** ([isi link Google Drive](https://drive.google.com/drive/folders/1n_t8lFbiTe8r9UYe-7X4dnbeJTufult_))

## Fitur
- Melihat semua buku dan detail buku
- Menambah, mengubah, dan menghapus buku
- Statistik jumlah judul dan total stok
- Validasi input dan error handling (400, 404, 405, 500)

## Struktur Proyek
| File | Keterangan |
|---|---|
| `models.py` | Class `Buku` dan `BukuDigital` (encapsulation, inheritance, polymorphism) |
| `perpustakaan.py` | Logika pengelolaan data (list, dictionary, percabangan, perulangan) |
| `app.py` | Endpoint REST API dan error handling |
| `Dockerfile` | Resep untuk membuat image Docker |
| `requirements.txt` | Daftar library (Flask) |

## Endpoint API
| Metode | Endpoint | Fungsi |
|---|---|---|
| GET | `/buku` | Menampilkan semua buku |
| GET | `/buku/<id>` | Menampilkan satu buku |
| POST | `/buku` | Menambah buku |
| PUT | `/buku/<id>` | Mengubah buku |
| DELETE | `/buku/<id>` | Menghapus buku |
| GET | `/statistik` | Ringkasan data |

Contoh body JSON untuk POST:
```json
{"judul": "Negeri 5 Menara", "penulis": "A. Fuadi", "tahun": 2009, "stok": 4}
```

## Cara Menjalankan

### Tanpa Docker
```
pip install -r requirements.txt
python app.py
```

### Dengan Docker
```
docker build -t api-perpustakaan .
docker run -p 5000:5000 api-perpustakaan
```

Buka `http://localhost:5000/buku` di browser.