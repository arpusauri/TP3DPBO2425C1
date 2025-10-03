from Makanan import Makanan

class Dessert(Makanan):
    # constructor
    def __init__(self, namaMakanan, hargaMakanan, suhuPenyajian):
        super().__init__(namaMakanan, hargaMakanan)
        self.suhuPenyajian = suhuPenyajian

    # getters
    def get_suhuPenyajian(self):
        return self.__suhuPenyajian

    # setters
    def set_suhuPenyajian(self, suhuPenyajian):
        self.__suhuPenyajian = suhuPenyajian

    def tampilInfo(self):
        print("[ DESSERT ]")
        print(f"Nama: {self.namaMakanan}")
        print(f"Harga: Rp {self.hargaMakanan}")
        print(f"Suhu Penyajian: {self.suhuPenyajian}")
