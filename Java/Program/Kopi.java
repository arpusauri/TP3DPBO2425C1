public class Kopi extends Minuman {
    private String jenisBean;

    public Kopi(String namaMinuman, double hargaMinuman, String jenisBean) {
        super(namaMinuman, hargaMinuman);
        this.jenisBean = jenisBean;
    }

    @Override
    public void tampilInfo() {
        System.out.println("[ KOPI ]");
        System.out.println("Nama: " + namaMinuman);
        System.out.println("Harga: Rp " + hargaMinuman);
        System.out.println("Jenis Bean: " + jenisBean);
    }
}
