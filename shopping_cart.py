# DIctionary Untuk menyimpan daftar nama barang dan harga barang di keranjang
keranjang_user = {}

def tambah_barang():
    '''
    Fungsi ini digunakan untuk menambahkan barang ke keranjang belanja.

    User diminta memasukkan nama dan harga barang. Jika pada harga barang yang dimasukkan
    bukan angka maka akan muncul pesan "Harus berupa angka. Coba lagi ya."
    '''
    nama_barang = input("Masukkan nama barang: ")
    try:
        harga_barang = float(input("Masukkan harga barang: "))
        keranjang_user[nama_barang] = harga_barang
        print(f'Barang "{nama_barang}" berhasil dimasukkan ke keranjang')
    except ValueError:
        print("Harus berupa angka. Coba lagi ya")

def hapus_barang():
    '''
    Fungsi ini digunakan untuk menghapus barang dari keranjang.

    User diminta memasukkan nama barang yang ingin dihapus.
    Jika barang tidak ada, akan muncul pesan "Barang tidak ditemukan".
    '''
    nama_barang = input("Masukkan nama barang yang ingin dihapus: ")
    if nama_barang in keranjang_user:
        del keranjang_user[nama_barang]
        print(f'Barang "{nama_barang}" berhasil dihapus di keranjang belanja')
    else:
        print(f"Barang tidak ditemukan")

def tampilkan_keranjang():
    '''
    Fungsi ini digunakan unutk menamilkan daftar barang yang sudah dimasukkan ke dalam keranjang

    Jika keranjang belanja kosong, akan muncul pesan "Keranjang belanja kosong".
    '''
    if keranjang_user:
        print("Barang di Keranjang: ")
        for i, (nama_barang, harga_barang) in enumerate(keranjang_user.items()):
            print(f"{i}. {nama_barang} - {harga_barang:.2f}")
    else:
        print("Keranjang belanja kosong")

def total_belanja():
    '''
    Fungsi ini digunakan untuk menghitung semua total belanja yang ada di keranjang.
    '''
    total_harga = sum(keranjang_user.values())
    print(f"Total belanja: Rp {total_harga:.2f}")

def menu_utama():
    '''
    Fungsi ini digunakan untuk menjalankan menu utama.

    Menampilkan semua menu utama dan menjalankan fitur-fitur sesuai dengan pilihan user.
    Menggunakan while loop agar user dapat terus berinteraksi dengan program sampai user pilih menu exit.
    '''
    print("Selamat Datang di Keranjang Belanja Toko Makmur!")
    while True:
        print("\nMenu")
        print("1. Menambah Barang")
        print("2. Hapus Barang")
        print("3. Tampilkan Barang di Keranjang")
        print("4. Lihat Total Belanja")
        print("5. Exit")

        pilihan = input("\nPilihan: ")
        if pilihan == "1":
            tambah_barang()
        elif pilihan == "2":
            hapus_barang()
        elif pilihan == "3":
            tampilkan_keranjang()
        elif pilihan == "4":
            total_belanja()
        elif pilihan == "5":
            print("Sampai Jumpa! Terima kasih sudah belanja di Toko Makmur.")
            break
        else:
            print("Pilihannya salah. Coba lagi ya.")

# Untuk menjalankan program
if __name__ == "__main__":
    menu_utama()
