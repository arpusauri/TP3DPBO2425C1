#ifndef MINUMAN_H
#define MINUMAN_H
#include <iostream>
using namespace std;

class Minuman {
protected:
    string namaMinuman;
    double hargaMinuman;

public:
    Minuman(string namaMinuman, double hargaMinuman) {
        this->namaMinuman = namaMinuman;
        this->hargaMinuman = hargaMinuman;
    }

    virtual void tampilInfo() {
        cout << "Minuman: " << namaMinuman << endl;
        cout << "Harga: Rp " << hargaMinuman << endl;
    }
};
#endif
