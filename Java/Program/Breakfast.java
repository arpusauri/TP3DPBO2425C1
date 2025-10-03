public class Breakfast extends Makanan {
    private String waktuPenyajian;

    public Breakfast(String namaMakanan, double hargaMakanan, String waktuPenyajian) {
        super(namaMakanan, hargaMakanan);
        this.waktuPenyajian = waktuPenyajian;
    }

    @Override
    public void tampilInfo() {
        System.out.println("[ BREAKFAST ]");
        System.out.println("Nama: " + namaMakanan);
        System.out.println("Harga: Rp " + hargaMakanan);
        System.out.println("Waktu Penyajian: " + waktuPenyajian);
    }
}
