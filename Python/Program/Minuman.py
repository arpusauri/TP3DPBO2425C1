class Minuman:
    # constructor
    def __init__(self, namaMinuman, hargaMinuman):
        self.namaMinuman = namaMinuman
        self.hargaMinuman = hargaMinuman

    # getters
    def get_namaMinuman(self):
        return self.__namaMinuman
    def get_hargaMinuman(self):
        return self.__hargaMinuman

    # setters
    def set_namaMinuman(self, namaMinuman):
        self.__namaMinuman = namaMinuman
    def set_hargaMinuman(self, hargaMinuman):
        self.__hargaMinuman = hargaMinuman

    def tampilInfo(self):
        print(f"Minuman: {self.namaMinuman}")
        print(f"Harga: Rp {self.hargaMinuman}")
