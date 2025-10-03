class Makanan:
    # constructor
    def __init__(self, namaMakanan, hargaMakanan):
        self.namaMakanan = namaMakanan
        self.hargaMakanan = hargaMakanan

    # getters
    def get_namaMakanan(self):
        return self.__namaMakanan
    def get_hargaMakanan(self):
        return self.__hargaMakanan

    # setters
    def set_namaMakanan(self, namaMakanan):
        self.__namaMakanan = namaMakanan
    def set_hargaMakanan(self, hargaMakanan):
        self.__hargaMakanan = hargaMakanan

    def tampilInfo(self):
        print(f"Makanan: {self.namaMakanan}")
        print(f"Harga: Rp {self.hargaMakanan}")
