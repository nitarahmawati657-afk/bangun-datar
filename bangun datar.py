nama = input("Masukkan Nama Anda:")
def luaspersegi(sisi):
    return sisi * sisi
def kelilingpersegi(sisi):
    return 4 * sisi
def luas_persegi_panjang(panjang, lebar):
    return panjang * lebar
def keliling_persegi_panjang(panjang, lebar):
    return 2 * (panjang + lebar)
def luas_segitiga(alas, tinggi):
    return 0.5 * alas * tinggi
def keliling_segitiga(sisi1, sisi2, sisi3):
    return sisi1 + sisi2 + sisi3
def luas_lingkaran(r):
        pi = 3,14
        return pi * r * r
def keliling_lingkaran(r):
    pi = 3.14
    return 2 * pi * r

print(nama,", SELAMAT DATANG DI PROGRAM BANGUN DATAR")

daftar_bangun_datar = ["Persegi", "Persegi Panjang", "Segitiga", "Lingkarang"]

i = 0
while i < len(daftar_bangun_datar):
    print(daftar_bangun_datar[i])
    i += 1
pilihan = int(input("Masukan Pilihan Anda (1-4):"))

while True:
    if pilihan == 1:
        sisi = int (input("Masukan Sisi Persegi: "))
        print("Luas Persegi adalah:", luaspersegi(sisi))
        print("keliling Persegi adalah:", kelilingpersegi(sisi))

    elif pilihan == 2:
        panjang = int(input("Masukkan panjang: "))
        lebar = int(input("Masukkan lebar: "))
        print("Luas Persegi Panjang adalah:", luas_persegi_panjang(panjang, lebar))
        print("Keliling Persegi Panjang adalah:", keliling_persegi_panjang(panjang, lebar))


    elif pilihan == 3:
        alas = int(input("Masukkan alas segitiga: "))
        tinggi = int(input("Masukkan tinggi segitiga: "))
        sisi1 = int(input("Masukkan sisi pertama: "))
        sisi2 = int(input("Masukkan sisi kedua: "))
        sisi3 = int(input("Masukkan sisi ketiga: "))
        print("Luas Segitiga adalah:", luas_segitiga(alas, tinggi))
        print("Keliling Segitiga adalah:", keliling_segitiga(sisi1, sisi2, sisi3))


    elif pilihan == 4:
        r = int(input("Masukkan jari-jari lingkaran: "))
        print("Luas Lingkaran adalah:", luas_lingkaran(r))
        print("Keliling Lingkaran adalah:", keliling_lingkaran(r))

    else:
        print("Pilihan tidak tersedia")

    lagi = input("Apakah Anda Ingin Menghitung Lagi? (y/n):")

    if(lagi == "y"):
        print("Silahkan Jalankan Program Ulang")
        continue
    else:
        print("Terima Kasih", nama)
        break