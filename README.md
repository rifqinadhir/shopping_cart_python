# **Interactive Shopping Cart Console Application**

---

## Overview
Program ini merupakan aplikasi shopping cart sederhana berbasis Command Line Interface (CLI) menggunakan Python. User dapat menambahkan barang, menghapus barang, melihat isi keranjang, dan menghitung total belanja. Program berjalan secara interaktif menggunakan fungsi dan loop, serta melakukan validasi input untuk mencegah error.

---

## File Description
- shopping_cart.py: Script utama yang berisi seluruh fungsi (tambah, hapus, tampilkan keranjang, total belanja, menu utama) dan logika program.
- running_program: Berisi contoh tampilan output saat program shopping cart dijalankan oleh user

---

## Features / Steps
Features / Steps
1. Menambahkan Barang
- User memasukkan nama dan harga barang.
- Validasi: harga harus berupa angka.
	
2. Menghapus Barang
- User memasukkan nama barang yang ingin dihapus.
- Jika barang tidak ada → muncul pesan “Barang tidak ditemukan”.
	
3. Menampilkan Isi Keranjang
- Menampilkan seluruh barang dan harga dalam keranjang.
- Jika kosong → tampil pesan “Keranjang belanja kosong”.

4. Menghitung Total Belanja
- Menjumlahkan seluruh harga barang dalam keranjang.

5.	Menu Utama (Interaktif)
- Menggunakan while True agar program berjalan terus sampai user memilih Exit.

---

## Program Structure
- keranjang_user (dictionary) → Menyimpan barang (key) dan harga (value).
- Fungsi-fungsi utama:
  - tambah_barang()
  - hapus_barang()
  - tampilkan_keranjang()
  - total_belanja()
  - menu_utama()
  - if __name__ == "__main__": menu_utama() untuk menjalankan program.

---

## Example Output
Menu
1. Menambah Barang
2. Hapus Barang
3. Tampilkan Barang di Keranjang
4. Lihat Total Belanja
5. Exit

---

## Tools & Technologies
- Python

---

## 👤 Author
Rifqi Nadhir Aziz
