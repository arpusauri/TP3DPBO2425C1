class Menu:
    # constructor
    def __init__(self, namaMenu):
        self.namaMenu = namaMenu
        self.daftarMakanan = []
        self.daftarMinuman = []

    def tambahMakanan(self, makanan):
        self.daftarMakanan.append(makanan)

    def tambahMinuman(self, minuman):
        self.daftarMinuman.append(minuman)

    def hapusMakanan(self, index):
        if 0 <= index < len(self.daftarMakanan):
            self.daftarMakanan.pop(index)
        else:
            print("Index tidak valid!")

    def hapusMinuman(self, index):
        if 0 <= index < len(self.daftarMinuman):
            self.daftarMinuman.pop(index)
        else:
            print("Index tidak valid!")

    def tampilkanMenu(self):

        print(f"====={self.namaMenu}=====")

        print("\n--- DAFTAR MAKANAN ---")
        if not self.daftarMakanan:
            print("  (Belum ada makanan)")
        else:
            for i, m in enumerate(self.daftarMakanan, start=1):
                print(f"\n{i}. ", end="")
                m.tampilInfo()

        print("\n--- DAFTAR MINUMAN ---")
        if not self.daftarMinuman:
            print("  (Belum ada minuman)")
        else:
            for i, d in enumerate(self.daftarMinuman, start=1):
                print(f"\n{i}. ", end="")
                d.tampilInfo()

        print("\n====================\n")
