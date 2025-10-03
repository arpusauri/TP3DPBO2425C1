#ifndef TEH_H
#define TEH_H
#include "Minuman.h"

class Teh : public Minuman {
private:
    string jenisDaun;

public:
    Teh(string namaMinuman, double hargaMinuman, string jenisDaun)
        : Minuman(namaMinuman, hargaMinuman) {
        this->jenisDaun = jenisDaun;
    }

    void tampilInfo() override {
        cout << "[ TEH ]" << endl;
        cout << "Nama: " << namaMinuman << endl;
        cout << "Harga: Rp " << hargaMinuman << endl;
        cout << "Jenis Daun: " << jenisDaun << endl;
    }
};
#endif
