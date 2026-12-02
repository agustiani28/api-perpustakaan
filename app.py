# app.py
# Server API (backend) yang menerima request dan membalas dalam format JSON

from flask import Flask, jsonify, request
from perpustakaan import Perpustakaan

app = Flask(__name__)
perpustakaan = Perpustakaan()


def respon_error(pesan, kode):
    """Format pesan error yang seragam untuk semua endpoint."""
    return jsonify({"status": "gagal", "pesan": pesan}), kode


def ambil_json():
    """Mengambil body JSON. Mengembalikan None jika kosong atau formatnya salah."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return None
    return data


@app.route("/", methods=["GET"])
def beranda():
    return jsonify({
        "pesan": "Selamat datang di API Perpustakaan",
        "endpoint": [
            "GET /buku",
            "GET /buku/<id>",
            "POST /buku",
            "PUT /buku/<id>",
            "DELETE /buku/<id>",
            "GET /statistik",
        ],
    }), 200


@app.route("/buku", methods=["GET"])
def lihat_semua_buku():
    return jsonify({"status": "sukses", "data": perpustakaan.semua_buku()}), 200


@app.route("/buku/<int:id_buku>", methods=["GET"])
def lihat_buku(id_buku):
    buku = perpustakaan.cari_buku(id_buku)
    if buku is None:
        return respon_error(f"Buku dengan id {id_buku} tidak ditemukan", 404)
    return jsonify({"status": "sukses", "data": buku.to_dict()}), 200


@app.route("/buku", methods=["POST"])
def tambah_buku():
    data = ambil_json()
    if data is None:
        return respon_error("Body request harus berupa JSON yang valid", 400)

    try:
        hasil = perpustakaan.tambah_buku(data)
        return jsonify({"status": "sukses", "pesan": "Buku berhasil ditambahkan", "data": hasil}), 201
    except ValueError as e:
        # Kesalahan dari input pengguna, misalnya judul kosong
        return respon_error(str(e), 400)
    except Exception:
        # Kesalahan tak terduga di server
        return respon_error("Terjadi kesalahan di server", 500)


@app.route("/buku/<int:id_buku>", methods=["PUT"])
def ubah_buku(id_buku):
    data = ambil_json()
    if not data:
        return respon_error("Tidak ada data yang dikirim untuk diubah", 400)

    try:
        hasil = perpustakaan.ubah_buku(id_buku, data)
        if hasil is None:
            return respon_error(f"Buku dengan id {id_buku} tidak ditemukan", 404)
        return jsonify({"status": "sukses", "pesan": "Buku berhasil diubah", "data": hasil}), 200
    except ValueError as e:
        return respon_error(str(e), 400)
    except Exception:
        return respon_error("Terjadi kesalahan di server", 500)


@app.route("/buku/<int:id_buku>", methods=["DELETE"])
def hapus_buku(id_buku):
    berhasil = perpustakaan.hapus_buku(id_buku)
    if not berhasil:
        return respon_error(f"Buku dengan id {id_buku} tidak ditemukan", 404)
    return jsonify({"status": "sukses", "pesan": f"Buku dengan id {id_buku} berhasil dihapus"}), 200


@app.route("/statistik", methods=["GET"])
def statistik():
    return jsonify({"status": "sukses", "data": perpustakaan.statistik()}), 200


# Penanganan error umum untuk seluruh aplikasi
@app.errorhandler(404)
def halaman_tidak_ada(e):
    return respon_error("Endpoint tidak ditemukan", 404)


@app.errorhandler(405)
def metode_salah(e):
    return respon_error("Metode HTTP tidak diizinkan untuk endpoint ini", 405)


@app.errorhandler(500)
def error_server(e):
    return respon_error("Terjadi kesalahan di server", 500)


if __name__ == "__main__":
    # host 0.0.0.0 supaya nanti bisa diakses dari luar container Docker
    app.run(host="0.0.0.0", port=5000)