public class Makanan {
    protected String namaMakanan;
    protected double hargaMakanan;

    public Makanan(String namaMakanan, double hargaMakanan) {
        this.namaMakanan = namaMakanan;
        this.hargaMakanan = hargaMakanan;
    }

    public void tampilInfo() {
        System.out.println("Makanan: " + namaMakanan);
        System.out.println("Harga: Rp " + hargaMakanan);
    }
}
