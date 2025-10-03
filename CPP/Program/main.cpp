#include <iostream>
#include "Menu.h"
#include "Breakfast.h"
#include "Dessert.h"
#include "Kopi.h"
#include "Teh.h"
using namespace std;

int main() {
    cout << "\n=== SISTEM MENU RESTORAN ===" << endl;

    Menu menuRestoran("Menu Restoran");

    // Buat objek
    Breakfast nasiGoreng("Nasi Goreng Spesial", 25000, "06:00 - 10:00");
    Breakfast bubur("Bubur Ayam", 15000, "05:00 - 09:00");

    Dessert esKrim("Es Krim Vanilla", 20000, "Dingin");
    Dessert pancake("Pancake Coklat", 30000, "Hangat");

    Kopi kopiLatte("Caffe Latte", 25000, "Arabica");
    Kopi espresso("Espresso", 20000, "Robusta");

    Teh tehHijau("Green Tea", 15000, "Sencha");
    Teh tehHitam("Black Tea", 12000, "Ceylon");

    cout << "\n--- Sebelum menambahkan Menu ---" << endl;
    menuRestoran.tampilkanMenu();

    // Tambah data
    menuRestoran.tambahMakanan(&nasiGoreng);
    menuRestoran.tambahMakanan(&bubur);
    menuRestoran.tambahMakanan(&esKrim);
    menuRestoran.tambahMakanan(&pancake);

    menuRestoran.tambahMinuman(&kopiLatte);
    menuRestoran.tambahMinuman(&espresso);
    menuRestoran.tambahMinuman(&tehHijau);
    menuRestoran.tambahMinuman(&tehHitam);

    cout << "\n--- Sesudah menambahkan Menu ---" << endl;
    menuRestoran.tampilkanMenu();

    cout << "\n=== Program Selesai ===" << endl;
    return 0;
}
