#ifndef DESSERT_H
#define DESSERT_H
#include "Makanan.h"

class Dessert : public Makanan {
private:
    string suhuPenyajian;

public:
    Dessert(string namaMakanan, double hargaMakanan, string suhuPenyajian)
        : Makanan(namaMakanan, hargaMakanan) {
        this->suhuPenyajian = suhuPenyajian;
    }

    void tampilInfo() override {
        cout << "[ DESSERT ]" << endl;
        cout << "Nama: " << namaMakanan << endl;
        cout << "Harga: Rp " << hargaMakanan << endl;
        cout << "Suhu Penyajian: " << suhuPenyajian << endl;
    }
};
#endif
