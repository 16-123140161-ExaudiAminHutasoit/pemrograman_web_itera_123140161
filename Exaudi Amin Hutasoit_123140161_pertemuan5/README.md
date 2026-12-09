# Laporan Praktikum Pemrograman Web - Pertemuan 5: Python OOP

## Identitas Mahasiswa
- **Nama Lengkap** : Exaudi Amin Hutasoit
- **NIM**          : 123140161
- **Program Studi**: Teknik Informatika
- **Mata Kuliah**  : Praktikum Pemrograman Web (Pertemuan 5 - Python OOP)
- **Institusi**    : Institut Teknologi Sumatera (ITERA)

---

## 1. Deskripsi Program
Program ini merupakan implementasi **Sistem Manajemen Perpustakaan Sederhana** yang dibangun dengan menerapkan 4 pilar utama Object-Oriented Programming (OOP) dalam bahasa Python:
1. **Abstraction**: Diterapkan pada abstract class `LibraryItem` dengan modul bawaan `abc` (`ABC` dan `@abstractmethod`). Kelas ini berfungsi sebagai kontrak acuan yang mewajibkan subclass mengimplementasikan method `get_info()`.
2. **Inheritance**: Subclass `Book` dan `Magazine` mewarisi atribut dan perilaku dari superclass `LibraryItem` melalui pemanggilan `super().__init__(item_id, judul)`.
3. **Encapsulation**: Atribut status peminjaman (`__is_dipinjam`) serta koleksi perpustakaan (`__koleksi`) dan daftar pinjaman (`__daftar_pinjaman`) diproteksi dengan access modifier private dan dikontrol aksesnya melalui dekorator `@property` dan `@is_dipinjam.setter`.
4. **Polymorphism**: Mengimplementasikan method overriding pada method `get_info()` di class `Book` dan `Magazine`, sehingga setiap objek menampilkan representasi informasinya masing-masing secara seragam saat katalog dipanggil.

---

## 2. Struktur Berkas

```text
Exaudi Amin Hutasoit_123140161_pertemuan5/
├── latihan/
│   ├── 01_everything_is_object.py   # Hands-on pembuktian "Everything in Python is an Object"
│   ├── 01_procedural_vs_oop.py      # Studi komparasi pendekatan prosedural vs OOP
│   ├── 02_class_object.py           # Implementasi atribut class, instance, dan dunder method
│   ├── 03_inheritance.py            # Pewarisan tunggal & multiple inheritance beserta MRO
│   ├── 04_encapsulation.py          # Enkapsulasi, access modifier, name mangling, dan @property
│   ├── 05_polymorphism.py           # Polimorfisme, duck typing, dan operator overloading
│   └── 06_abstract_class.py         # Abstract Base Class (ABC) dan enforcement interface
├── tugas_perpustakaan/
│   ├── library_item.py              # Abstract class LibraryItem serta subclass Book dan Magazine
│   ├── member.py                    # Class Member untuk entitas anggota dan pencatatan sirkulasi
│   ├── library.py                   # Class Library untuk mengelola katalog, pencarian, dan sirkulasi
│   └── main.py                      # Skrip eksekusi pengujian sistem perpustakaan
├── run.bat                          # Pintasan eksekusi sekali klik (CMD)
├── run.ps1                          # Pintasan eksekusi sekali klik (PowerShell)
├── .gitignore                       # Mengabaikan cache __pycache__, virtual env, dan editor files
└── README.md                        # Dokumentasi dan laporan praktikum
```

---

## 3. Panduan Menjalankan Program

Untuk menjalankan program pengujian sistem perpustakaan:
```bash
cd tugas_perpustakaan
python main.py
```

Atau dari direktori utama:
```bash
python tugas_perpustakaan/main.py
```

---

## 4. Screenshot / Hasil Pengujian

```text
============================================================
             SISTEM MANAJEMEN PERPUSTAKAAN
============================================================

=== MENAMBAHKAN ITEM ===
Berhasil menambahkan: Pemrograman Python
Berhasil menambahkan: Dasar Pemrograman OOP
Berhasil menambahkan: Teknologi Digital

=== KATALOG AWAL ===
============================================================
                 KATALOG PERPUSTAKAAN ITERA
============================================================
[Buku] BK001 | Pemrograman Python | Penulis: Budi Santoso
[Buku] BK002 | Dasar Pemrograman OOP | Penulis: Siti Rahma
[Majalah] MG001 | Teknologi Digital | Edisi: November 2026
============================================================

=== PENCARIAN ITEM ===
Pencarian 'BK002': [Buku] BK002 | Dasar Pemrograman OOP | Penulis: Siti Rahma
Pencarian 'Teknologi': [Majalah] MG001 | Teknologi Digital | Edisi: November 2026
Pencarian 'Tidak Ada': Item tidak ditemukan.

=== PEMINJAMAN ITEM ===
Exaudi berhasil meminjam: Pemrograman Python
Status peminjaman: True

Daftar pinjaman Exaudi:
- [Buku] BK001 | Pemrograman Python | Penulis: Budi Santoso

=== KATALOG SETELAH PEMINJAMAN ===
============================================================
                 KATALOG PERPUSTAKAAN ITERA
============================================================
[Buku] BK002 | Dasar Pemrograman OOP | Penulis: Siti Rahma
[Majalah] MG001 | Teknologi Digital | Edisi: November 2026
============================================================

=== PENGEMBALIAN ITEM ===
Exaudi berhasil mengembalikan: Pemrograman Python
Status peminjaman: False

=== KATALOG SETELAH PENGEMBALIAN ===
============================================================
                 KATALOG PERPUSTAKAAN ITERA
============================================================
[Buku] BK001 | Pemrograman Python | Penulis: Budi Santoso
[Buku] BK002 | Dasar Pemrograman OOP | Penulis: Siti Rahma
[Majalah] MG001 | Teknologi Digital | Edisi: November 2026
============================================================
```

---

## 5. Kesimpulan

Praktikum ini berhasil menerapkan konsep OOP Python melalui sistem perpustakaan sederhana. Penggunaan class, inheritance, encapsulation, polymorphism, dan abstraction membuat kode lebih terstruktur dan mudah dikembangkan.
