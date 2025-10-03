public class Main {
    public static void main(String[] args) {
        System.out.println("\n=== SISTEM MENU RESTORAN ===");

        Menu menuRestoran = new Menu("Menu Restoran");

        // Buat objek
        Breakfast nasiGoreng = new Breakfast("Nasi Goreng Spesial", 25000, "06:00 - 10:00");
        Breakfast bubur = new Breakfast("Bubur Ayam", 15000, "05:00 - 09:00");

        Dessert esKrim = new Dessert("Es Krim Vanilla", 20000, "Dingin");
        Dessert pancake = new Dessert("Pancake Coklat", 30000, "Hangat");

        Kopi kopiLatte = new Kopi("Caffe Latte", 25000, "Arabica");
        Kopi espresso = new Kopi("Espresso", 20000, "Robusta");

        Teh tehHijau = new Teh("Green Tea", 15000, "Sencha");
        Teh tehHitam = new Teh("Black Tea", 12000, "Ceylon");

        System.out.println("\n--- Sebelum menambahkan Menu ---");
        menuRestoran.tampilkanMenu();

        // Tambah data
        menuRestoran.tambahMakanan(nasiGoreng);
        menuRestoran.tambahMakanan(bubur);
        menuRestoran.tambahMakanan(esKrim);
        menuRestoran.tambahMakanan(pancake);

        menuRestoran.tambahMinuman(kopiLatte);
        menuRestoran.tambahMinuman(espresso);
        menuRestoran.tambahMinuman(tehHijau);
        menuRestoran.tambahMinuman(tehHitam);

        System.out.println("\n--- Sesudah menambahkan Menu ---");
        menuRestoran.tampilkanMenu();

        System.out.println("\n=== Program Selesai ===");
    }
}
