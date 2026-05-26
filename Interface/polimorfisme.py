#membuat class induk
class pengiriman:
  def biaya_antar(self):
    pass

#membuat class anak yang mengoverridea method biaya_antar
class KurirMotor(pengiriman):
  def biaya_antar(self):
    return "Biaya dkirim dengan motor"
  
class kurirMobil(pengiriman):
  def biaya_antar(self):
    return "Biaya dikirim dengan mobil"
  
class kurirKapal(pengiriman):
  def biaya_antar(self):
    return "Biaya Dikirim dengan kapal"
  
daftar_kurir = [KurirMotor(), kurirMobil(), kurirKapal()]

for kurir in daftar_kurir:
  print(kurir.biaya_antar())



  