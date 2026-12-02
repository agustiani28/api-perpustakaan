# app.py
# Server API (backend) yang menerima request dan membalas dalam format JSON

from flask import Flask, jsonify, request
from perpustakaan import Perpustakaan

app = Flask(__name__)
perpustakaan = Perpustakaan()


@app.route("/", methods=["GET"])
def beranda():
    return jsonify({
        "pesan": "Selamat datang di API Perpustakaan",
        "endpoint": [
            "GET /buku",
            "GET /buku/<id>",
            "POST /buku",
            "GET /statistik",
        ],
    }), 200


@app.route("/buku", methods=["GET"])
def lihat_semua_buku():
    return jsonify({"status": "sukses", "data": perpustakaan.semua_buku()}), 200


@app.route("/buku/<int:id_buku>", methods=["GET"])
def lihat_buku(id_buku):
    buku = perpustakaan.cari_buku(id_buku)
    return jsonify({"status": "sukses", "data": buku.to_dict()}), 200


@app.route("/buku", methods=["POST"])
def tambah_buku():
    data = request.get_json()
    hasil = perpustakaan.tambah_buku(data)
    return jsonify({"status": "sukses", "pesan": "Buku berhasil ditambahkan", "data": hasil}), 201


@app.route("/statistik", methods=["GET"])
def statistik():
    return jsonify({"status": "sukses", "data": perpustakaan.statistik()}), 200


if __name__ == "__main__":
    # host 0.0.0.0 supaya nanti bisa diakses dari luar container Docker
    app.run(host="0.0.0.0", port=5000)