#ifndef KOPI_H
#define KOPI_H
#include "Minuman.h"

class Kopi : public Minuman {
private:
    string jenisBean;

public:
    Kopi(string namaMinuman, double hargaMinuman, string jenisBean)
        : Minuman(namaMinuman, hargaMinuman) {
        this->jenisBean = jenisBean;
    }

    void tampilInfo() override {
        cout << "[ KOPI ]" << endl;
        cout << "Nama: " << namaMinuman << endl;
        cout << "Harga: Rp " << hargaMinuman << endl;
        cout << "Jenis Bean: " << jenisBean << endl;
    }
};
#endif
