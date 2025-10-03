public class Minuman {
    protected String namaMinuman;
    protected double hargaMinuman;

    public Minuman(String namaMinuman, double hargaMinuman) {
        this.namaMinuman = namaMinuman;
        this.hargaMinuman = hargaMinuman;
    }

    public void tampilInfo() {
        System.out.println("Minuman: " + namaMinuman);
        System.out.println("Harga: Rp " + hargaMinuman);
    }
}
