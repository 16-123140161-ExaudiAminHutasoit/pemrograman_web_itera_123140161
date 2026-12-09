# ==============================================================================
# Berkas     : main.py
# Modul      : Tugas Sistem Manajemen Perpustakaan
# Penulis    : Exaudi Amin Hutasoit (NIM: 123140161)
# Deskripsi  : Skrip pengujian Sistem Manajemen Perpustakaan sesuai format
#              laporan praktikum.
# ==============================================================================

from library_item import Book, Magazine
from library import Library
from member import Member


def main():
    print("============================================================")
    print("             SISTEM MANAJEMEN PERPUSTAKAAN")
    print("============================================================\n")

    perpus = Library()

    # 1. Menambahkan Item
    print("=== MENAMBAHKAN ITEM ===")
    buku1 = Book("BK001", "Pemrograman Python", "Budi Santoso")
    buku2 = Book("BK002", "Dasar Pemrograman OOP", "Siti Rahma")
    majalah1 = Magazine("MG001", "Teknologi Digital", "November 2026")

    perpus.tambah_item(buku1)
    perpus.tambah_item(buku2)
    perpus.tambah_item(majalah1)

    # 2. Menampilkan Katalog Awal
    print("\n=== KATALOG AWAL ===")
    perpus.tampilkan_katalog()

    # 3. Pencarian Item
    print("\n=== PENCARIAN ITEM ===")
    print(f"Pencarian 'BK002': {perpus.cari_item('BK002')}")
    print(f"Pencarian 'Teknologi': {perpus.cari_item('Teknologi')}")
    print(f"Pencarian 'Tidak Ada': {perpus.cari_item('Tidak Ada')}")

    # 4. Peminjaman Item
    print("\n=== PEMINJAMAN ITEM ===")
    member = Member("Exaudi")
    perpus.pinjam_item("BK001", member)

    print(f"\nDaftar pinjaman {member.nama}:")
    for item in member.daftar_pinjaman:
        print(f"- {item.get_info()}")

    print("\n=== KATALOG SETELAH PEMINJAMAN ===")
    perpus.tampilkan_katalog()

    # 5. Pengembalian Item
    print("\n=== PENGEMBALIAN ITEM ===")
    perpus.kembalikan_item("BK001", member)

    print("\n=== KATALOG SETELAH PENGEMBALIAN ===")
    perpus.tampilkan_katalog()


if __name__ == "__main__":
    main()
