public class Teh extends Minuman {
    private String jenisDaun;

    public Teh(String namaMinuman, double hargaMinuman, String jenisDaun) {
        super(namaMinuman, hargaMinuman);
        this.jenisDaun = jenisDaun;
    }

    @Override
    public void tampilInfo() {
        System.out.println("[ TEH ]");
        System.out.println("Nama: " + namaMinuman);
        System.out.println("Harga: Rp " + hargaMinuman);
        System.out.println("Jenis Daun: " + jenisDaun);
    }
}
