def linearSearch(array, cariNilai):
    for i in range(len(array)):
        if array[i] == cariNilai:
            return i
    return -1

# Contoh penggunaan
array = [0, 1, 2, 3, 4, 5]
nilai = int(input("Masukkan nilai yang ingin dicari: "))
result = linearSearch(array, nilai)

if (result != -1):
    print(f'Nilai {nilai} ditemukan pada indeks ke-{result}.')
else:
    print(f'Nilai {nilai} tidak ditemukan dalam array.')