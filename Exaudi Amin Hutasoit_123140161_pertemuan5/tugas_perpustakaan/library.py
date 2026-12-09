# ==============================================================================
# Berkas     : library.py
# Modul      : Tugas Sistem Manajemen Perpustakaan
# Penulis    : Exaudi Amin Hutasoit (NIM: 123140161)
# Deskripsi  : Implementasi Class Library untuk mengelola koleksi item perpustakaan
#              dengan enkapsulasi pada atribut private __koleksi.
# ==============================================================================

from typing import List, Optional
from library_item import LibraryItem
from member import Member


class Library:
    """
    Class Library bertindak sebagai pengelola sistem perpustakaan.
    Koleksi item disimpan dalam atribut private __koleksi.
    """

    def __init__(self, nama: str = "PERPUSTAKAAN ITERA"):
        self.nama: str = nama
        # Private attribute: koleksi item dienkapsulasi
        self.__koleksi: List[LibraryItem] = []

    # Property getter untuk membaca daftar koleksi
    @property
    def koleksi(self) -> List[LibraryItem]:
        return self.__koleksi

    def tambah_item(self, item: LibraryItem):
        """Menambahkan item ke dalam koleksi perpustakaan"""
        self.__koleksi.append(item)
        print(f"Berhasil menambahkan: {item.judul}")

    def tampilkan_katalog(self):
        """Menampilkan seluruh item yang sedang tersedia di perpustakaan"""
        print("============================================================")
        print("                 KATALOG PERPUSTAKAAN ITERA")
        print("============================================================")
        for item in self.__koleksi:
            if not item.is_dipinjam:
                print(item.get_info())
        print("============================================================")

    def cari_item(self, keyword: str) -> str:
        """
        Mencari item berdasarkan ID atau substring judul.
        Mengembalikan representasi info item jika ditemukan, atau pesan tidak ditemukan.
        """
        keyword_lower = keyword.lower()
        for item in self.__koleksi:
            if keyword_lower == item.item_id.lower() or keyword_lower in item.judul.lower():
                return item.get_info()
        return "Item tidak ditemukan."

    def pinjam_item(self, item_id: str, member: Member):
        """Memproses peminjaman item oleh member"""
        for item in self.__koleksi:
            if item.item_id.lower() == item_id.lower():
                if member.pinjam(item):
                    print(f"{member.nama} berhasil meminjam: {item.judul}")
                    print(f"Status peminjaman: {item.is_dipinjam}")
                return
        print("Item tidak ditemukan.")

    def kembalikan_item(self, item_id: str, member: Member):
        """Memproses pengembalian item oleh member"""
        for item in self.__koleksi:
            if item.item_id.lower() == item_id.lower():
                if member.kembalikan(item):
                    print(f"{member.nama} berhasil mengembalikan: {item.judul}")
                    print(f"Status peminjaman: {item.is_dipinjam}")
                return
        print("Item tidak ditemukan.")
