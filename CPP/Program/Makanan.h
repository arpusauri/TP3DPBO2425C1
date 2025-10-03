#ifndef MAKANAN_H
#define MAKANAN_H
#include <iostream>
using namespace std;

class Makanan {
protected:
    string namaMakanan;
    double hargaMakanan;

public:
    Makanan(string namaMakanan, double hargaMakanan) {
        this->namaMakanan = namaMakanan;
        this->hargaMakanan = hargaMakanan;
    }

    virtual void tampilInfo() {
        cout << "Makanan: " << namaMakanan << endl;
        cout << "Harga: Rp " << hargaMakanan << endl;
    }
};
#endif
