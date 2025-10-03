#ifndef MENU_H
#define MENU_H
#include <iostream>
#include <vector>
#include "Makanan.h"
#include "Minuman.h"
using namespace std;

class Menu {
private:
    string namaMenu;
    vector<Makanan*> daftarMakanan;
    vector<Minuman*> daftarMinuman;

public:
    Menu(string namaMenu) {
        this->namaMenu = namaMenu;
    }

    void tambahMakanan(Makanan* m) {
        daftarMakanan.push_back(m);
    }

    void tambahMinuman(Minuman* d) {
        daftarMinuman.push_back(d);
    }

    void tampilkanMenu() {
        cout << "===== " << namaMenu << " =====" << endl;

        cout << "\n--- DAFTAR MAKANAN ---" << endl;
        if (daftarMakanan.empty()) {
            cout << "  (Belum ada makanan)" << endl;
        } else {
            for (int i = 0; i < daftarMakanan.size(); i++) {
                cout << "\n" << (i+1) << ". " << endl;
                daftarMakanan[i]->tampilInfo();
            }
        }

        cout << "\n--- DAFTAR MINUMAN ---" << endl;
        if (daftarMinuman.empty()) {
            cout << "  (Belum ada minuman)" << endl;
        } else {
            for (int i = 0; i < daftarMinuman.size(); i++) {
                cout << "\n" << (i+1) << ". " << endl;
                daftarMinuman[i]->tampilInfo();
            }
        }
        cout << "====================\n" << endl;
    }
};
#endif
