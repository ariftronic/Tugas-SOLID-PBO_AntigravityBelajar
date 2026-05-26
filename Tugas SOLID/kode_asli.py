# ============================================================
# KODE ASLI (SEBELUM PERBAIKAN)
# Latihan Analisis Prinsip SOLID
# ============================================================
# Kode ini BELUM memenuhi semua prinsip SOLID.
# Lihat file kode_perbaikan.py untuk versi yang sudah diperbaiki.
# ============================================================


class Hewan:
    def __init__(self, nama, jenis):
        self.nama = nama
        self.jenis = jenis

    def makan(self):
        print(f"{self.nama} sedang makan.")

    def terbang(self):
        print(f"{self.nama} sedang terbang.")


class Kandang:
    def __init__(self):
        self.hewan_list = []

    def tambah_hewan(self, hewan):
        self.hewan_list.append(hewan)

    def bersihkan_kandang(self):
        print("Kandang Dibersihkan.")


class KebunBinatang:
    def __init__(self):
        self.kandang = Kandang()

    def rawat_semua_hewan(self):
        for hewan in self.kandang.hewan_list:
            hewan.makan()
            hewan.terbang()


# ============================================================
# Demo kode asli
# ============================================================
if __name__ == "__main__":
    print("=" * 50)
    print("DEMO KODE ASLI (Belum SOLID)")
    print("=" * 50)

    kebun = KebunBinatang()
    kebun.kandang.tambah_hewan(Hewan("Elang", "Burung"))
    kebun.kandang.tambah_hewan(Hewan("Nemo", "Ikan"))   # Ikan tidak bisa terbang!
    kebun.kandang.tambah_hewan(Hewan("Kitty", "Kucing")) # Kucing tidak bisa terbang!

    kebun.rawat_semua_hewan()
    # Output: Semua hewan dipaksa "terbang" -> TIDAK LOGIS
