# ============================================================
# KODE PERBAIKAN - Memenuhi Semua Prinsip SOLID
# Latihan Analisis Prinsip SOLID
# ============================================================
# Kelompok:
#   1. Anggota 1 (NIM)
#   2. Anggota 2 (NIM)
#   3. Anggota 3 (NIM)
#   4. Anggota 4 (NIM)
#   5. Anggota 5 (NIM)
# ============================================================

from abc import ABC, abstractmethod


# ============================================================
# [S] SINGLE RESPONSIBILITY PRINCIPLE
# Setiap class hanya memiliki satu tanggung jawab.
# ============================================================

# ============================================================
# [I] INTERFACE SEGREGATION PRINCIPLE
# Interface dipisah berdasarkan kemampuan, sehingga class
# tidak dipaksa mengimplementasikan method yang tidak dibutuhkan.
# ============================================================


class Hewan(ABC):
    """
    Abstract base class untuk semua hewan.
    Hanya menyimpan data dasar dan method makan (semua hewan bisa makan).
    """

    def __init__(self, nama, jenis):
        self.nama = nama
        self.jenis = jenis

    @abstractmethod
    def makan(self):
        """Semua hewan pasti makan, tapi caranya berbeda-beda."""
        pass

    @abstractmethod
    def bersuara(self):
        """Semua hewan bisa bersuara."""
        pass


class BisaTerbang(ABC):
    """Interface untuk hewan yang bisa terbang."""

    @abstractmethod
    def terbang(self):
        pass


class BisaBerenang(ABC):
    """Interface untuk hewan yang bisa berenang."""

    @abstractmethod
    def berenang(self):
        pass


class BisaBerlari(ABC):
    """Interface untuk hewan yang bisa berlari."""

    @abstractmethod
    def berlari(self):
        pass


# ============================================================
# [O] OPEN/CLOSED PRINCIPLE
# Class terbuka untuk ekstensi (bisa menambah hewan baru)
# tapi tertutup untuk modifikasi (tidak perlu mengubah class
# yang sudah ada).
#
# [L] LISKOV SUBSTITUTION PRINCIPLE
# Setiap subclass bisa menggantikan parent-nya tanpa
# merusak program. Burung bisa terbang, Ikan bisa berenang,
# Kucing bisa berlari - sesuai kemampuan masing-masing.
# ============================================================


class Burung(Hewan, BisaTerbang):
    """Burung: bisa makan dan terbang."""

    def makan(self):
        print(f"{self.nama} ({self.jenis}) sedang makan biji-bijian.")

    def bersuara(self):
        print(f"{self.nama} ({self.jenis}) berkicau: Cuit cuit!")

    def terbang(self):
        print(f"{self.nama} ({self.jenis}) sedang terbang di angkasa.")


class Ikan(Hewan, BisaBerenang):
    """Ikan: bisa makan dan berenang (TIDAK bisa terbang)."""

    def makan(self):
        print(f"{self.nama} ({self.jenis}) sedang makan plankton.")

    def bersuara(self):
        print(f"{self.nama} ({self.jenis}) mengeluarkan gelembung: Blub blub!")

    def berenang(self):
        print(f"{self.nama} ({self.jenis}) sedang berenang di air.")


class Kucing(Hewan, BisaBerlari):
    """Kucing: bisa makan dan berlari (TIDAK bisa terbang)."""

    def makan(self):
        print(f"{self.nama} ({self.jenis}) sedang makan ikan.")

    def bersuara(self):
        print(f"{self.nama} ({self.jenis}) bersuara: Meong!")

    def berlari(self):
        print(f"{self.nama} ({self.jenis}) sedang berlari dengan cepat.")


class Penguin(Hewan, BisaBerenang):
    """Penguin: Burung tapi TIDAK bisa terbang, bisa berenang."""

    def makan(self):
        print(f"{self.nama} ({self.jenis}) sedang makan ikan kecil.")

    def bersuara(self):
        print(f"{self.nama} ({self.jenis}) bersuara: Honk honk!")

    def berenang(self):
        print(f"{self.nama} ({self.jenis}) sedang berenang di laut dingin.")


# ============================================================
# [D] DEPENDENCY INVERSION PRINCIPLE
# KebunBinatang bergantung pada abstraksi (KandangBase),
# bukan pada implementasi konkret (Kandang).
# ============================================================


class KandangBase(ABC):
    """Abstraksi untuk kandang - DIP."""

    @abstractmethod
    def tambah_hewan(self, hewan: Hewan):
        pass

    @abstractmethod
    def get_hewan_list(self) -> list:
        pass

    @abstractmethod
    def bersihkan_kandang(self):
        pass


class Kandang(KandangBase):
    """
    Implementasi konkret dari KandangBase.
    Single Responsibility: hanya mengelola daftar hewan dalam kandang.
    """

    def __init__(self, nama_kandang: str):
        self.nama_kandang = nama_kandang
        self._hewan_list = []

    def tambah_hewan(self, hewan: Hewan):
        self._hewan_list.append(hewan)
        print(f"  -> {hewan.nama} ditambahkan ke {self.nama_kandang}.")

    def get_hewan_list(self) -> list:
        return self._hewan_list

    def bersihkan_kandang(self):
        print(f"{self.nama_kandang} sudah dibersihkan.")


class PetugasKebersihan:
    """
    Single Responsibility: hanya bertanggung jawab membersihkan kandang.
    Dipisah dari class Kandang agar sesuai SRP.
    """

    def __init__(self, nama: str):
        self.nama = nama

    def bersihkan(self, kandang: KandangBase):
        print(f"Petugas {self.nama} membersihkan kandang...")
        kandang.bersihkan_kandang()


class KebunBinatang:
    """
    Mengelola kebun binatang.
    DIP: Bergantung pada abstraksi KandangBase, bukan class Kandang langsung.
    """

    def __init__(self, nama: str):
        self.nama = nama
        self._kandang_list: list[KandangBase] = []

    def tambah_kandang(self, kandang: KandangBase):
        self._kandang_list.append(kandang)

    def rawat_semua_hewan(self):
        """
        Merawat hewan sesuai kemampuan masing-masing.
        Tidak memaksa semua hewan melakukan hal yang sama.
        """
        print(f"\n{'='*50}")
        print(f"Merawat semua hewan di {self.nama}")
        print(f"{'='*50}")

        for kandang in self._kandang_list:
            for hewan in kandang.get_hewan_list():
                print(f"\n--- Merawat {hewan.nama} ---")
                hewan.makan()
                hewan.bersuara()

                # Lakukan aksi sesuai kemampuan hewan (ISP)
                if isinstance(hewan, BisaTerbang):
                    hewan.terbang()
                if isinstance(hewan, BisaBerenang):
                    hewan.berenang()
                if isinstance(hewan, BisaBerlari):
                    hewan.berlari()

    def info(self):
        """Menampilkan informasi kebun binatang."""
        total = sum(len(k.get_hewan_list()) for k in self._kandang_list)
        print(f"\n{'='*50}")
        print(f"Kebun Binatang: {self.nama}")
        print(f"Jumlah Kandang: {len(self._kandang_list)}")
        print(f"Total Hewan   : {total}")
        print(f"{'='*50}")
