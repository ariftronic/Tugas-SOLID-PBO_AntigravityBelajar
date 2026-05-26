# ============================================================
# MAIN - Demo Perbandingan Kode Asli vs Kode Perbaikan
# Latihan Analisis Prinsip SOLID
# ============================================================

from kode_perbaikan import (
    Burung, Ikan, Kucing, Penguin,
    Kandang, KebunBinatang, PetugasKebersihan
)


def main():
    print("=" * 60)
    print("   DEMO KODE PERBAIKAN - PRINSIP SOLID TERPENUHI")
    print("=" * 60)

    # --- Membuat Kebun Binatang ---
    kebun = KebunBinatang("Kebun Binatang Ragunan")

    # --- Membuat Kandang-Kandang ---
    kandang_burung = Kandang("Kandang Burung")
    kandang_air = Kandang("Kandang Akuatik")
    kandang_mamalia = Kandang("Kandang Mamalia")

    # --- Tambah Hewan ke Kandang ---
    print("\n>> Menambahkan hewan ke kandang...\n")

    # Burung -> bisa terbang (sesuai kemampuannya)
    kandang_burung.tambah_hewan(Burung("Elang", "Burung Elang"))
    kandang_burung.tambah_hewan(Burung("Beo", "Burung Beo"))

    # Ikan -> bisa berenang (TIDAK dipaksa terbang!)
    kandang_air.tambah_hewan(Ikan("Nemo", "Ikan Badut"))
    kandang_air.tambah_hewan(Penguin("Skipper", "Penguin Kaisar"))

    # Kucing -> bisa berlari (TIDAK dipaksa terbang!)
    kandang_mamalia.tambah_hewan(Kucing("Kitty", "Kucing Persia"))

    # --- Tambah Kandang ke Kebun ---
    kebun.tambah_kandang(kandang_burung)
    kebun.tambah_kandang(kandang_air)
    kebun.tambah_kandang(kandang_mamalia)

    # --- Tampilkan Info ---
    kebun.info()

    # --- Rawat Semua Hewan ---
    kebun.rawat_semua_hewan()

    # --- Petugas Kebersihan (SRP) ---
    print(f"\n{'='*50}")
    print("Membersihkan Kandang")
    print(f"{'='*50}\n")
    petugas = PetugasKebersihan("Budi")
    petugas.bersihkan(kandang_burung)
    petugas.bersihkan(kandang_air)
    petugas.bersihkan(kandang_mamalia)

    # --- Demonstrasi OCP: Menambah hewan baru TANPA mengubah kode lama ---
    print(f"\n{'='*50}")
    print("OCP: Menambah Penguin tanpa mengubah kode yang ada")
    print(f"{'='*50}")
    print("Penguin adalah burung tapi TIDAK bisa terbang.")
    print("Kita cukup membuat class baru tanpa mengubah class lain.")
    print("-> Class Penguin(Hewan, BisaBerenang)")
    print("-> Penguin tidak mengimplementasikan BisaTerbang")
    print("-> Program tetap berjalan tanpa error!\n")


if __name__ == "__main__":
    main()
