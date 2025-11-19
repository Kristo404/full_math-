# Input tahun dari pengguna
tahun = int(input("Masukkan tahun: "))

# Cek tahun kabisat
if (tahun % 400 == 0):
    print(f"{tahun} adalah tahun kabisat.")
elif (tahun % 4 == 0) and (tahun % 100 != 0):
    print(f"{tahun} adalah tahun kabisat.")
else:
    print(f"{tahun} bukan tahun kabisat.")
