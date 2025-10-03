from Menu import Menu
from Breakfast import Breakfast
from Dessert import Dessert
from Kopi import Kopi
from Teh import Teh

print("\n=== SISTEM MENU RESTORAN ===")

# Membuat Menu
menuRestoran = Menu("Menu Restoran")

# Membuat objek Breakfast
nasiGoreng = Breakfast("Nasi Goreng Spesial", 25000, "06:00 - 10:00")
bubur = Breakfast("Bubur Ayam", 15000, "05:00 - 09:00")

# Membuat objek Dessert
esKrim = Dessert("Es Krim Vanilla", 20000, "Dingin")
pancake = Dessert("Pancake Coklat", 30000, "Hangat")

# Membuat objek Kopi
kopiLatte = Kopi("Caffe Latte", 25000, "Arabica")
espresso = Kopi("Espresso", 20000, "Robusta")

# Membuat objek Teh
tehHijau = Teh("Green Tea", 15000, "Sencha")
tehHitam = Teh("Black Tea", 12000, "Ceylon")

# Menampilkan menu lengkap
print("\n--- Sebelumm menambahkan Menu ---")
menuRestoran.tampilkanMenu()

# Menambahkan ke Menu
menuRestoran.tambahMakanan(nasiGoreng)
menuRestoran.tambahMakanan(bubur)
menuRestoran.tambahMakanan(esKrim)
menuRestoran.tambahMakanan(pancake)

menuRestoran.tambahMinuman(kopiLatte)
menuRestoran.tambahMinuman(espresso)
menuRestoran.tambahMinuman(tehHijau)
menuRestoran.tambahMinuman(tehHitam)

# Menampilkan menu lengkap
print("\n--- Sesudah menambahkan Menu ---")
menuRestoran.tampilkanMenu()

print("\n=== Program Selesai ===")
