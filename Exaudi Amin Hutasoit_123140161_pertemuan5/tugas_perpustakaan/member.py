# ==============================================================================
# Berkas     : member.py
# Modul      : Tugas Sistem Manajemen Perpustakaan
# Penulis    : Exaudi Amin Hutasoit (NIM: 123140161)
# Deskripsi  : Implementasi Class Member untuk entitas anggota perpustakaan
#              dengan enkapsulasi pada daftar item yang dipinjam.
# ==============================================================================

from typing import List
from library_item import LibraryItem


class Member:
    """
    Class Member merepresentasikan anggota perpustakaan.
    Daftar pinjaman dienkapsulasi menggunakan atribut private __daftar_pinjaman.
    """

    def __init__(self, nama: str, member_id: str = "M001"):
        self.nama: str = nama
        self._member_id: str = member_id
        # Private attribute: daftar item yang sedang dipinjam
        self.__daftar_pinjaman: List[LibraryItem] = []

    # Property getter untuk membaca daftar pinjaman secara aman
    @property
    def daftar_pinjaman(self) -> List[LibraryItem]:
        return self.__daftar_pinjaman

    def pinjam(self, item: LibraryItem) -> bool:
        """Meminjam item jika sedang tidak dipinjam orang lain"""
        if not item.is_dipinjam:
            item.is_dipinjam = True
            self.__daftar_pinjaman.append(item)
            return True
        return False

    def kembalikan(self, item: LibraryItem) -> bool:
        """Mengembalikan item dan memperbarui status peminjaman"""
        if item in self.__daftar_pinjaman:
            item.is_dipinjam = False
            self.__daftar_pinjaman.remove(item)
            return True
        return False
