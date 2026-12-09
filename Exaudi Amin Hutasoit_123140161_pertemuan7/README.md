# Tugas Praktikum Pertemuan 7 — Library REST API (SQLAlchemy, Alembic & Pyramid)

## Identitas Praktikan
- **Nama**: Exaudi Amin Hutasoit
- **NIM**: 123140161

---

## Deskripsi Arsitektur & Relasi 2 Model
Aplikasi backend **LibraryAPI** dibangun menggunakan **Python Pyramid**, **SQLAlchemy 2.0**, **Alembic**, **Marshmallow**, dan **PostgreSQL** dengan arsitektur berlapis (`Models`, `Schemas`, `Services`, `Views`, `Migration`).

### Relasi Model (`Author` & `Book` — One-to-Many)
1. **`Author` (`authors`)**: Menyimpan data penulis (`id`, `name`, `email` unik, `bio`, `is_active`, `created_at`, `updated_at`). Memiliki relasi `books = relationship('Book', back_populates='author', lazy='selectin')`.
2. **`Book` (`books`)**: Menyimpan data buku (`id`, `title`, `isbn` unik, `published_year`, `price`, `description`, `author_id`, `is_active`, `created_at`, `updated_at`). Memiliki foreign key `author_id = Column(Integer, ForeignKey('authors.id'), nullable=False)` dan relasi `author = relationship('Author', back_populates='books')`.

Setiap satu `Author` dapat memiliki banyak `Book` (**1-to-Many**), dan setiap `Book` merujuk ke satu `Author` yang aktif. Penghapusan menggunakan mekanisme **soft delete** (`is_active = False`).

---

## Daftar Endpoint REST API
| Method | Endpoint | Deskripsi | Status Sukses |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Health check API | `200 OK` |
| `GET` | `/api/v1/authors` | Mengambil semua author aktif | `200 OK` |
| `POST` | `/api/v1/authors` | Membuat author baru (cek duplikat email) | `201 Created` |
| `GET` | `/api/v1/authors/{id}` | Mengambil detail author berdasarkan ID | `200 OK` |
| `GET` | `/api/v1/authors/{id}/books` | Mengambil semua buku aktif milik author tertentu | `200 OK` |
| `PUT` | `/api/v1/authors/{id}` | Memperbarui data author secara parsial | `200 OK` |
| `DELETE` | `/api/v1/authors/{id}` | Soft delete author (`is_active = False`) | `204 No Content` |
| `GET` | `/api/v1/books` | Mengambil semua buku aktif beserta ringkasan author | `200 OK` |
| `POST` | `/api/v1/books` | Membuat buku baru (validasi `author_id` & cek ISBN unik) | `201 Created` |
| `GET` | `/api/v1/books/{id}` | Mengambil detail buku berdasarkan ID | `200 OK` |
| `PUT` | `/api/v1/books/{id}` | Memperbarui data buku secara parsial | `200 OK` |
| `DELETE` | `/api/v1/books/{id}` | Soft delete buku (`is_active = False`) | `204 No Content` |

---

## Langkah Instalasi & Konfigurasi `.env`

1. **Buat dan aktifkan virtual environment** (dari root folder `Exaudi Amin Hutasoit_123140161_pertemuan7`):
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

2. **Instal proyek dan dependensi**:
   ```powershell
   cd library_api
   ..\venv\Scripts\python.exe -m pip install -e ".[testing]"
   ..\venv\Scripts\python.exe -m pip install "sqlalchemy==2.0.36" "psycopg2-binary>=2.9.10" python-dotenv "marshmallow>=3.19.0,<4.0.0"
   ```

3. **Buat database PostgreSQL** (`library_api_db`):
   ```powershell
   psql -U postgres -h localhost -c "CREATE DATABASE library_api_db;"
   ```

4. **Konfigurasi file `.env`** di dalam folder `library_api/` (salin dari `.env.example`):
   ```env
   DB_USER=postgres
   DB_PASSWORD=postgres
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=library_api_db

   APP_SECRET=supersecretkey
   DEBUG=true
   ```

---

## Perintah Migrasi Alembic & Seeding Data Awal
Jalankan dari dalam folder `library_api/`:
```powershell
# Membuat migrasi (jika ada perubahan model)
..\venv\Scripts\python.exe -m alembic -c development.ini revision --autogenerate -m "Create author and book models"

# Menerapkan migrasi ke PostgreSQL
..\venv\Scripts\python.exe -m alembic -c development.ini upgrade head

# Mengisi data awal (seeding)
..\venv\Scripts\python.exe -m library_api.scripts.initialize_db
```

---

## Cara Menjalankan Server (`pserve`)
Jalankan dari dalam folder `library_api/`:
```powershell
..\venv\Scripts\python.exe -m pyramid.scripts.pserve development.ini
```
Server akan berjalan di `http://localhost:6543`.

---

## Cara Menjalankan Unit Test (`pytest`)
Jalankan dari dalam folder `library_api/`:
```powershell
..\venv\Scripts\python.exe -m pytest -v
```
Pengujian menggunakan database SQLite terisolasi sesuai `testing.ini` sehingga tidak mengganggu database PostgreSQL development.

---

## Hasil Pengujian (Screenshot)

### 1. Pengujian Endpoint CRUD (`GET`, `POST`, `PUT`, `DELETE`)
![Hasil Pengujian Endpoint CRUD](docs/hasil_crud_api.png)

### 2. Pengujian Unit Test (`pytest`)
![Hasil Pengujian Pytest](docs/hasil_pytest.png)

