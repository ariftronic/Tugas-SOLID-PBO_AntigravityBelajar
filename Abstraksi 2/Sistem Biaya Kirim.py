from abc import ABC, abstractmethod

class Pengiriman(ABC):
    def __init__(self, berat_kg):
        self.berat_kg = berat_kg

    @abstractmethod
    def hitung_biaya(self):
        pass

class Reguler(Pengiriman):
    def hitung_biaya(self):
        return 10000 * self.berat_kg

class Express(Pengiriman):
    def __init__(self, berat_kg, tambahan):
        super().__init__(berat_kg)
        self.tambahan = tambahan

    def hitung_biaya(self):
        return (12000 * self.berat_kg) + self.tambahan

class Instant(Pengiriman):
    def __init__(self, berat_kg, jarak_km):
        super().__init__(berat_kg)
        self.jarak_km = jarak_km

    def hitung_biaya(self):
        return (15000 * self.berat_kg) + (2000 * self.jarak_km)

daftar = [
    Reguler(2),
    Express(2, 5000),
    Instant(1, 8)
]

for layanan in daftar:
    print(layanan.hitung_biaya())