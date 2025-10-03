# TP3DPBO2425C1
Saya Arya Purnama Sauri dengan NIM 2408521 mengerjakan Tugas Praktikum 3 dalam mata kuliah Desain Pemrograman Berbasis Objek untuk keberkahanNya maka saya tidak melakukan kecurangan seperti yang telah dispesifikasikan. Aamiin

# Desain Diagram Program
<img width="1156" height="792" alt="DesainTP3 drawio" src="https://github.com/user-attachments/assets/a03f5fcd-1c0a-4a6f-b22d-d178604ed6ab" />

# Penjelasan Atribut dan Methods
### 1. Menu
   Atribut :
   * Vector daftarMakanan : untuk menyimpan data data daftar makanan restoran
   * Vector daftarMinuman : untuk menyimpan data data daftar minuman restoran
   * String namaMenu : untuk menyimpan nama menu

   Methods :
   1. tambahMakanan() : untuk menambahkan data makanan
   2. tambahMinuman() : untuk menambahkan data minuman
   3. hapusMakanan() : untuk menghapus data makanan pada daftar makanan
   4. hapusMinuman() : untuk menghapus data minuman pada daftar minuman
   5. tampilkanMenu() : untuk menampilkan semua daftar menu makanan & minuman

### 2. A) Makanan
   Atribut :
   * String namaMakanan : Untuk menyimpan data nama makanan
   * Double hargaMakanan : Untuk menyimpan data harga makanan

   Methods :
   1. getNamaMakanan() : untuk read data nama makanan
   2. getHargaMakanan() : untuk read data harga makanan
   3. setNamaMakanan() : untuk ubah data nama makanan
   4. setHargaMakanan() : untuk ubah data harga makanan
   5. tampilInfo() : untuk menampilkan data makanan

### 2. B) Minuman
   Atribut :
   * String namaMinuman : untuk menyimpan data nama minuman
   * Double hargaMinuman : untuk menyimpan data harga minuman
   
   Methods :
   1. getNamaMinuman() : untuk read data nama minuman
   2. getHargaMinuman() : untuk read data harga minuman
   3. setNamaMinuman() : untuk ubah data nama minuman
   4. setHargaMinuman() : untuk ubah data harga minuman
   5. tampilInfo() : untuk menampilkan data minuman

### 3. A) Breakfast
   Atribut :
   * String waktuPenyajian : untuk menyimpan data waktu penyajian yang terbatas untuk breakfast (e.g 06:00-10:00)

   Methods :
   1. getWaktuPenyajian() : untuk read data waktuPenyajian
   2. setWaktuPenyajian() : untuk ubah data waktuPenyajin
   3. tampilInfo() : untuk menampilkan data breakfast

### 3. B) Dessert
   Atribut :
   * String suhuPenyajian : untuk menyimpan data waktu suhu makanan nya (e.g es krim = dingin)

   Methods :
   1. getSuhuPenyajian() : untuk read data suhuPenyajian
   2. setSuhuPenyajian() : untuk ubah data suhuPenyajin
   3. tampilInfo() : untuk menampilkan data dessert

### 3. C) Kopi
   Atribut :
   * String jenisBean : untuk menyimpan data jenis bean yang digunakan pada kopi

   Methods :
   1. getJenisBean() : untuk read data suhuPenyajian
   2. setJenisBean() : untuk ubah data suhuPenyajin
   3. tampilInfo() : untuk menampilkan data kopi

### 3. D) Teh 
   Atribut :
   * String jenisDaun : untuk menyimpan data jenis daun yang digunakan pada teh

   Methods :
   1. getJenisDaun() : untuk read data suhuPenyajian
   2. setJenisDaun() : untuk ubah data suhuPenyajin
   3. tampilInfo() : untuk menampilkan data teh

# Penjelasan Desain Program (Tema: Restoran)
### Composite
Pada restoran tentunya akan ada menu yang bisa pelanggan pesan, biasanya menu terdiri dari menu untuk makanan dan menu untuk minuman, maka dari itu.
Pada program ini class Menu memliki hubungan has-a dengan class Makanan dan class Minuman. Dan mereka memiliki hubungan yang kuat dan saling terikat karena restoran pada umumnya (bukan khusus seperti coffee shop) SELALU memiliki menu makanan dan minuman. 

### Hierarchical Inheritance
Dalam Program ini terdapat hierarchical inheritance pada Class Makanan dan Class Minuman dimana Makanan dan Minuman adalah sebuah parent class untuk menentukan jenis makanan/minuman, misalnya pada Class Makanan memiliki 2 child class Breakfast dan Dessert, sedangkan untuk class Minuman memiliki 2 child class Kopi dan Teh.

# Alur Program (pada python)
1. Gambar 1
<img src="https://github.com/user-attachments/assets/1b4d98da-26c5-4afb-9d01-9d308af1d145" />

2. Gambar 2
<img src="https://github.com/user-attachments/assets/427cc70d-2465-4392-9d0e-0d8196ecf196" />

3. Gambar 3
<img src="https://github.com/user-attachments/assets/4e88b6b6-855b-4976-a41c-c492f86c7070" />


# Dokumentasi
1. C++
   * <img src="https://github.com/user-attachments/assets/50b64fac-6c8f-4d31-88da-40a4b4caa799" />
   * <img src="https://github.com/user-attachments/assets/6ca4bcde-96fe-41e2-9ae0-d33d683988f7" />
   * <img src="https://github.com/user-attachments/assets/844d233a-70f2-4e01-ae41-57201a5cde0e" />

3. Java
   * <img src="https://github.com/user-attachments/assets/65484529-b62d-4cf0-bad2-66eb7cea5f07" />
   * <img src="https://github.com/user-attachments/assets/3dfb67cb-b0f0-468c-9e65-b4077ff507e3" />
   * <img src="https://github.com/user-attachments/assets/cf68356a-2ede-456e-817e-cb5b900f5afb" />

4. Python
   * <img src="https://github.com/user-attachments/assets/b2dbc5e3-df5b-4109-8030-d7f38e029fbb" />
   * <img src="https://github.com/user-attachments/assets/2790f330-b11c-40c5-9744-71da3cf9f874" />
   * <img src="https://github.com/user-attachments/assets/62ee80f8-355b-4b0a-ba47-32088553ad13" />
