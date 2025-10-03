import java.util.ArrayList;

public class Menu {
    private String namaMenu;
    private ArrayList<Makanan> daftarMakanan;
    private ArrayList<Minuman> daftarMinuman;

    public Menu(String namaMenu) {
        this.namaMenu = namaMenu;
        this.daftarMakanan = new ArrayList<>();
        this.daftarMinuman = new ArrayList<>();
    }

    public void tambahMakanan(Makanan m) {
        daftarMakanan.add(m);
    }

    public void tambahMinuman(Minuman d) {
        daftarMinuman.add(d);
    }

    public void tampilkanMenu() {
        System.out.println("===== " + namaMenu + " =====");

        System.out.println("\n--- DAFTAR MAKANAN ---");
        if (daftarMakanan.isEmpty()) {
            System.out.println("  (Belum ada makanan)");
        } else {
            for (int i = 0; i < daftarMakanan.size(); i++) {
                System.out.println("\n" + (i+1) + ". ");
                daftarMakanan.get(i).tampilInfo();
            }
        }

        System.out.println("\n--- DAFTAR MINUMAN ---");
        if (daftarMinuman.isEmpty()) {
            System.out.println("  (Belum ada minuman)");
        } else {
            for (int i = 0; i < daftarMinuman.size(); i++) {
                System.out.println("\n" + (i+1) + ". ");
                daftarMinuman.get(i).tampilInfo();
            }
        }
        System.out.println("====================\n");
    }
}
