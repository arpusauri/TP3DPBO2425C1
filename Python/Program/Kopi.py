from Minuman import Minuman

class Kopi(Minuman):
    # constructor
    def __init__(self, namaMinuman, hargaMinuman, jenisBean):
        super().__init__(namaMinuman, hargaMinuman)
        self.jenisBean = jenisBean

    # getters
    def get_jenisBean(self):
        return self.__jenisBean

    # setters
    def set_jenisBean(self, jenisBean):
        self.__jenisBean = jenisBean

    def tampilInfo(self):
        print("[ KOPI ]")
        print(f"Nama: {self.namaMinuman}")
        print(f"Harga: Rp {self.hargaMinuman}")
        print(f"Jenis Bean: {self.jenisBean}")
