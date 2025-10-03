public class Dessert extends Makanan {
    private String suhuPenyajian;

    public Dessert(String namaMakanan, double hargaMakanan, String suhuPenyajian) {
        super(namaMakanan, hargaMakanan);
        this.suhuPenyajian = suhuPenyajian;
    }

    @Override
    public void tampilInfo() {
        System.out.println("[ DESSERT ]");
        System.out.println("Nama: " + namaMakanan);
        System.out.println("Harga: Rp " + hargaMakanan);
        System.out.println("Suhu Penyajian: " + suhuPenyajian);
    }
}
