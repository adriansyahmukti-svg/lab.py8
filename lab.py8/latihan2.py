nilai = [95, 90, 'A', 20, 100, 'B']

total = 0
jumlah_angka = 0

for n in nilai:
    try:
        total += n      
        jumlah_angka += 1
    except:
        
        continue


if jumlah_angka > 0:
    rata_rata = total / jumlah_angka
    print("Rata-rata nilai valid adalah:", rata_rata)
else:
    print("Tidak ada data angka yang valid.")
