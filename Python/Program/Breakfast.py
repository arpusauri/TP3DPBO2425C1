from Makanan import Makanan

class Breakfast(Makanan):
    # constructor
    def __init__(self, namaMakanan, hargaMakanan, waktuPenyajian):
        super().__init__(namaMakanan, hargaMakanan)
        self.waktuPenyajian = waktuPenyajian

    # getters
    def get_waktuPenyajian(self):
        return self.__waktuPenyajian

    # setters
    def set_waktuPenyajian(self, waktuPenyajian):
        self.__waktuPenyajian = waktuPenyajian

    def tampilInfo(self):
        print("[ BREAKFAST ]")
        print(f"Nama: {self.namaMakanan}")
        print(f"Harga: Rp {self.hargaMakanan}")
        print(f"Waktu Penyajian: {self.waktuPenyajian}")
