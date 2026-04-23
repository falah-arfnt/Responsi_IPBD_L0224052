# Responsi IPBD - Scraping Berita

## Deskripsi
Project ini melakukan scraping berita, menyajikan data melalui API, dan menyimpan ke database menggunakan Airflow.

## Tools
- Python
- FastAPI
- Airflow (Docker)
- SQLite

## Cara Menjalankan

### 1. Jalankan API
uvicorn api:app --reload

### 2. Jalankan Airflow
docker compose up

### 3. Akses Airflow
http://localhost:8080

## Endpoint API
GET /Berita

## Hasil
Data berhasil disimpan dalam database `scrp_berita.db`