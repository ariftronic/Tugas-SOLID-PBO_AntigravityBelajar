from abc import ABC, abstractmethod

class Karyawan(ABC):
    def __init__(self, nama, gaji, skor_kinerja):
        self.nama = nama
        self.gaji = gaji
        self.skor_kinerja = skor_kinerja

    @abstractmethod
    def hitung_bonus(self):
        pass

class KaryawanTetap(Karyawan):
    def hitung_bonus(self):
        if self.skor_kinerja >= 80:
            return 0.20 * self.gaji
        return 0

class KaryawanKontrak(Karyawan):
    def hitung_bonus(self):
        if self.skor_kinerja >= 85:
            return 0.10 * self.gaji
        return 0

class KaryawanFreelance(Karyawan):
    def hitung_bonus(self):
        if self.skor_kinerja >= 90:
            return 500000
        return 0

def proses_bonus(daftar_karyawan):
    print("=== Laporan Bonus Karyawan ===")
    for karyawan in daftar_karyawan:
        bonus = karyawan.hitung_bonus()
        print(f"Nama: {karyawan.nama} dengan Bonus: Rp {int(bonus)}")

daftar_karyawan_perusahaan = [
    KaryawanTetap("Andi", 5000000, 85),
    KaryawanKontrak("Budi", 4000000, 80),
    KaryawanFreelance("Citra", 3000000, 95)
]

proses_bonus(daftar_karyawan_perusahaan)