from abc import ABC, abstractmethod


class Pembayaran(ABC):
    def __init__(self, nominal):
        self.nominal = nominal


    @abstractmethod
    def hitung_total(self):
        pass




class EWallet(Pembayaran):
    def __init__(self, nominal, biaya_admin):
        super().__init__(nominal)
        self.biaya_admin = biaya_admin


    def hitung_total(self):
        return self.nominal + self.biaya_admin




pay = EWallet(100000, 2000)
print(pay.hitung_total())