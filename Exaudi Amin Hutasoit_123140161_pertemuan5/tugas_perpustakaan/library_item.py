# ==============================================================================
# Berkas     : library_item.py
# Modul      : Tugas Sistem Manajemen Perpustakaan
# Penulis    : Exaudi Amin Hutasoit (NIM: 123140161)
# Deskripsi  : Implementasi Abstract Base Class LibraryItem beserta subclass
#              Book dan Magazine dengan Abstraction, Inheritance, Encapsulation,
#              dan Polymorphism.
# ==============================================================================

from abc import ABC, abstractmethod


# ==============================================================================
# 1. ABSTRACT BASE CLASS: LibraryItem
# ==============================================================================
class LibraryItem(ABC):
    """
    Abstract Base Class sebagai cetak biru untuk semua item di perpustakaan.
    Menerapkan konsep Abstraction dan Encapsulation.
    """

    def __init__(self, item_id: str, judul: str):
        # Protected attributes: diakses oleh subclass
        self._item_id: str = item_id
        self._judul: str = judul
        # Private attribute: hanya bisa diakses via property
        self.__is_dipinjam: bool = False

    # --------------------------------------------------------------------------
    # PROPERTY GETTER & SETTER (Encapsulation)
    # --------------------------------------------------------------------------
    @property
    def item_id(self) -> str:
        """Getter untuk membaca ID item"""
        return self._item_id

    @property
    def judul(self) -> str:
        """Getter untuk membaca judul item"""
        return self._judul

    @property
    def is_dipinjam(self) -> bool:
        """Getter status peminjaman item"""
        return self.__is_dipinjam

    @is_dipinjam.setter
    def is_dipinjam(self, status: bool):
        """Setter untuk memperbarui status peminjaman"""
        if not isinstance(status, bool):
            raise TypeError("Status peminjaman harus bertipe boolean (True/False)!")
        self.__is_dipinjam = status

    # --------------------------------------------------------------------------
    # ABSTRACT METHOD (Polymorphism & Abstraction Contract)
    # --------------------------------------------------------------------------
    @abstractmethod
    def get_info(self) -> str:
        """
        Abstract method yang wajib diimplementasikan oleh setiap subclass
        untuk mengembalikan format informasi spesifik masing-masing item.
        """
        pass

    def __str__(self) -> str:
        return self.get_info()


# ==============================================================================
# 2. SUBCLASS: Book (Mewarisi LibraryItem)
# ==============================================================================
class Book(LibraryItem):
    """
    Subclass Book yang mewarisi LibraryItem dengan atribut spesifik penulis.
    """

    def __init__(self, item_id: str, judul: str, penulis: str):
        # Memanggil constructor superclass
        super().__init__(item_id, judul)
        self.penulis: str = penulis

    # Implementasi Abstract Method (Method Overriding / Polymorphism)
    def get_info(self) -> str:
        return f"[Buku] {self._item_id} | {self._judul} | Penulis: {self.penulis}"


# ==============================================================================
# 3. SUBCLASS: Magazine (Mewarisi LibraryItem)
# ==============================================================================
class Magazine(LibraryItem):
    """
    Subclass Magazine yang mewarisi LibraryItem dengan atribut spesifik edisi.
    """

    def __init__(self, item_id: str, judul: str, edisi: str):
        # Memanggil constructor superclass
        super().__init__(item_id, judul)
        self.edisi: str = edisi

    # Implementasi Abstract Method (Method Overriding / Polymorphism)
    def get_info(self) -> str:
        return f"[Majalah] {self._item_id} | {self._judul} | Edisi: {self.edisi}"
