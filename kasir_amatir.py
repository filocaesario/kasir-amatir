print("=== KASIR AMATIR ===")

nama_barang = input("Masukkan nama barang: ")
harga = int(input("Masukkan harga barang: "))
jumlah = int(input("Masukkan jumlah barang: "))

subtotal = harga * jumlah

if subtotal >= 100000:
    diskon = 10
elif subtotal >= 50000:
    diskon = 5
else:
    diskon = 0

potongan = subtotal * diskon / 100
total_bayar = subtotal - potongan

uang_bayar = int(input("Masukkan uang yang dibayarkan: "))

if uang_bayar < total_bayar:
    print("\n Uang yang dibayarkan kurang. Transaksi dibatalkan.")
else:
    kembalian = uang_bayar - total_bayar

print("\n=== STRUK PEMBAYARAN ===")
print("Nama Barang: ", nama_barang)
print("Harga Barang: Rp", harga)
print("Jumlah Barang: ", jumlah)
print("Subtotal: Rp", subtotal)
print("Diskon: ", diskon, "%")
print("Potongan: Rp", potongan)
print("Total Bayar: Rp", total_bayar)
print("Uang Bayar: Rp", uang_bayar)
print("Kembalian: Rp", kembalian)
print("=== TERIMA KASIH ===")
