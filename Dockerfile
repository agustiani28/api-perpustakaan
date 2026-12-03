# Dockerfile
# Resep untuk membungkus aplikasi API Perpustakaan ke dalam container

# 1. Gunakan image Python versi ringan sebagai dasar
FROM python:3.13-slim

# 2. Tentukan folder kerja di dalam container
WORKDIR /app

# 3. Salin daftar library lalu install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Salin seluruh kode aplikasi ke dalam container
COPY . .

# 5. Beri tahu bahwa aplikasi berjalan di port 5000
EXPOSE 5000

# 6. Perintah yang dijalankan saat container dinyalakan
CMD ["python", "app.py"]