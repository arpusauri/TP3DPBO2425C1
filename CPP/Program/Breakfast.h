#ifndef BREAKFAST_H
#define BREAKFAST_H
#include "Makanan.h"

class Breakfast : public Makanan {
private:
    string waktuPenyajian;

public:
    Breakfast(string namaMakanan, double hargaMakanan, string waktuPenyajian)
        : Makanan(namaMakanan, hargaMakanan) {
        this->waktuPenyajian = waktuPenyajian;
    }

    void tampilInfo() override {
        cout << "[ BREAKFAST ]" << endl;
        cout << "Nama: " << namaMakanan << endl;
        cout << "Harga: Rp " << hargaMakanan << endl;
        cout << "Waktu Penyajian: " << waktuPenyajian << endl;
    }
};
#endif
