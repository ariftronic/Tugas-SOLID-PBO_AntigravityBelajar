from abc import ABC, abstractmethod
 
# Interface pertama: Switchable
class Switchable(ABC):
    @abstractmethod
    def turn_on(self):
        pass
     
    @abstractmethod
    def turn_off(self):
        pass
 
# Interface kedua: Adjustable
class Adjustable(ABC):
    @abstractmethod
    def increase_volume(self):
        pass
     
    @abstractmethod
    def decrease_volume(self):
        pass
 
# Subclass TV yang mewarisi dari kedua interface
class TV(Switchable, Adjustable):
    def __init__(self):
        self.is_on = False
        self.volume = 10
     
    def turn_on(self):
        if not self.is_on:
            self.is_on = True
            print("TV is now ON")
        else:
            print("TV is already ON")
 
    def turn_off(self):
        if self.is_on:
            self.is_on = False
            print("TV is now OFF")
        else:
            print("TV is already OFF")
 
    def increase_volume(self):
        if self.is_on:
            self.volume += 1
            print(f"Volume increased to {self.volume}")
        else:
            print("Cannot adjust volume. TV is OFF")
 
    def decrease_volume(self):
        if self.is_on:
            self.volume -= 1
            print(f"Volume decreased to {self.volume}")
        else:
            print("Cannot adjust volume. TV is OFF")
 
# Membuat objek TV dan menguji fungsionalitas
tv = TV()
 
# Menghidupkan TV
tv.turn_on()  # Output: TV is now ON
 
# Menaikkan volume
tv.increase_volume()  # Output: Volume increased to 11
 
# Menurunkan volume
tv.decrease_volume()  # Output: Volume decreased to 10
 
# Mematikan TV
tv.turn_off()  # Output: TV is now OFF
 
# Mencoba menaikkan volume saat TV mati
tv.increase_volume()  # Output: Cannot adjust volume. TV is OFF