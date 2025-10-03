from Minuman import Minuman

class Teh(Minuman):
    # constructor
    def __init__(self, namaMinuman, hargaMinuman, jenisDaun):
        super().__init__(namaMinuman, hargaMinuman)
        self.jenisDaun = jenisDaun

    # getters
    def get_jenisDaun(self):
        return self.__jenisDaun

    # setters
    def set_jenisDaun(self, jenisDaun):
        self.__jenisDaun = jenisDaun

    def tampilInfo(self):
        print("[ TEH ]")
        print(f"Nama: {self.namaMinuman}")
        print(f"Harga: Rp {self.hargaMinuman}")
        print(f"Jenis Daun: {self.jenisDaun}")
