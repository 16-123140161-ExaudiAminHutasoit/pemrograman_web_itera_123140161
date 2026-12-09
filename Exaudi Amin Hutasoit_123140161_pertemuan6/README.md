# Aplikasi RESTful API Manajemen Mahasiswa & Matakuliah (Pyramid Framework)

## Identitas Praktikan
- **Nama Lengkap**: Exaudi Amin Hutasoit
- **NIM**: 123140161
- **Kelas Praktikum**: RB

## Deskripsi Singkat
Aplikasi ini adalah RESTful API berbasis **Pyramid Framework** (Python) dengan **PostgreSQL** sebagai basis data relasional, **SQLAlchemy ORM** untuk pemetaan objek-relasional, serta **Alembic** untuk manajemen migrasi skema basis data. Aplikasi menyediakan operasi CRUD lengkap untuk dua entitas: **Mahasiswa** (`/api/mahasiswa`) dan **Matakuliah** (`/api/matakuliah`).

## Struktur Direktori
```
Exaudi Amin Hutasoit_123140161_pertemuan6/
├── development.ini
├── production.ini
├── setup.py
├── README.md
├── .gitignore
└── pyramid_mahasiswa/
    ├── __init__.py
    ├── routes.py
    ├── alembic/
    │   ├── env.py
    │   └── versions/
    ├── models/
    │   ├── __init__.py
    │   ├── meta.py
    │   ├── mahasiswa.py
    │   └── matakuliah.py
    ├── scripts/
    │   ├── __init__.py
    │   └── initialize_db.py
    └── views/
        ├── __init__.py
        ├── default.py
        ├── mahasiswa.py
        └── matakuliah.py
```

## Langkah Instalasi & Menjalankan Aplikasi

### 1. Persiapan Virtual Environment & Dependensi
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install --upgrade pip setuptools
pip install -e ".[testing]"
pip install psycopg2-binary
```

### 2. Konfigurasi Database PostgreSQL
Masuk ke shell `psql`:
```powershell
& "C:\Program Files\PostgreSQL\16\bin\psql.exe" -U postgres
```
Jalankan perintah SQL berikut di dalam prompt `postgres=#`:
```sql
CREATE DATABASE pyramid_mahasiswa;
CREATE USER pyramid_user WITH ENCRYPTED PASSWORD 'pyramid_pass';
GRANT ALL PRIVILEGES ON DATABASE pyramid_mahasiswa TO pyramid_user;
\c pyramid_mahasiswa
GRANT ALL ON SCHEMA public TO pyramid_user;
\q
```

Pastikan `development.ini` memiliki baris koneksi berikut:
```ini
sqlalchemy.url = postgresql://pyramid_user:pyramid_pass@localhost:5432/pyramid_mahasiswa
```

### 3. Migrasi Database (Alembic) & Seeding Data Awal
```powershell
alembic -c development.ini revision --autogenerate -m "create mahasiswa and matakuliah tables"
alembic -c development.ini upgrade head
python -m pyramid_mahasiswa.scripts.initialize_db development.ini
```

### 4. Menjalankan Server Development
```powershell
pserve development.ini --reload
```
Server berjalan di `http://localhost:6543`.

## Daftar Endpoint RESTful API

### Mahasiswa
| Method | Endpoint | Deskripsi |
| --- | --- | --- |
| `GET` | `/api/mahasiswa` | Mengambil seluruh data mahasiswa |
| `GET` | `/api/mahasiswa/{id}` | Mengambil detail mahasiswa berdasarkan ID |
| `POST` | `/api/mahasiswa` | Menambahkan data mahasiswa baru |
| `PUT` | `/api/mahasiswa/{id}` | Memperbarui data mahasiswa berdasarkan ID |
| `DELETE` | `/api/mahasiswa/{id}` | Menghapus data mahasiswa berdasarkan ID |

### Matakuliah
| Method | Endpoint | Deskripsi |
| --- | --- | --- |
| `GET` | `/api/matakuliah` | Mengambil seluruh data matakuliah |
| `GET` | `/api/matakuliah/{id}` | Mengambil detail matakuliah berdasarkan ID |
| `POST` | `/api/matakuliah` | Menambahkan data matakuliah baru (`kode_mk`, `nama_mk`, `sks > 0`, `semester > 0`) |
| `PUT` | `/api/matakuliah/{id}` | Memperbarui data matakuliah berdasarkan ID |
| `DELETE` | `/api/matakuliah/{id}` | Menghapus data matakuliah berdasarkan ID |

## Pengujian API (cURL)

### Mahasiswa
```bash
# READ ALL
curl -X GET http://localhost:6543/api/mahasiswa

# READ ONE
curl -X GET http://localhost:6543/api/mahasiswa/1

# CREATE
curl -X POST http://localhost:6543/api/mahasiswa \
  -H "Content-Type: application/json" \
  -d '{"nim":"67890","nama":"Ahmad Fadli","jurusan":"Teknik Elektro","tanggal_lahir":"2001-11-05","alamat":"Jl. Mawar No. 10, Surabaya"}'

# UPDATE
curl -X PUT http://localhost:6543/api/mahasiswa/1 \
  -H "Content-Type: application/json" \
  -d '{"jurusan":"Informatika Medis","alamat":"Jl. Dipati Ukur No. 88, Bandung"}'

# DELETE
curl -X DELETE http://localhost:6543/api/mahasiswa/3
```

### Matakuliah
```bash
# READ ALL
curl -X GET http://localhost:6543/api/matakuliah

# READ ONE
curl -X GET http://localhost:6543/api/matakuliah/1

# CREATE
curl -X POST http://localhost:6543/api/matakuliah \
  -H "Content-Type: application/json" \
  -d '{"kode_mk":"IF4010","nama_mk":"Kecerdasan Buatan","sks":3,"semester":5}'

# UPDATE
curl -X PUT http://localhost:6543/api/matakuliah/1 \
  -H "Content-Type: application/json" \
  -d '{"nama_mk":"Algoritma & Struktur Data Lanjut","sks":4}'

# DELETE
curl -X DELETE http://localhost:6543/api/matakuliah/4
```

## Bukti Pengujian (Screenshot)

### 1. Pengujian Endpoint Mahasiswa
![Pengujian REST API Mahasiswa](screenshots/pengujian_mahasiswa.png)

### 2. Pengujian Endpoint Matakuliah
![Pengujian REST API Matakuliah](screenshots/pengujian_matakuliah.png)
