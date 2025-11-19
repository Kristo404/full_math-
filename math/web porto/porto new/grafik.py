import numpy as np
import matplotlib.pyplot as plt

# Definisi fungsi
def f(x):
    return x**3 - 4*x + 1

# Batas awal
a = 0
b = 2
toleransi = 0.001
iterasi = 0

# List untuk menyimpan hasil tiap iterasi
hasil_iterasi = []

while (b - a) / 2 > toleransi:
    c = (a + b) / 2
    hasil_iterasi.append(c)
    if f(c) == 0:
        break
    elif f(a) * f(c) < 0:
        b = c
    else:
        a = c
    iterasi += 1

akar = c
print(f"Akar hampiran = {akar:.4f}")
print(f"Jumlah iterasi = {iterasi}")

# Grafik fungsi dan titik akar
x = np.linspace(-2, 3, 100)
y = f(x)
plt.plot(x, y, label='f(x)')
plt.axhline(0, color='black', linewidth=1)
plt.axvline(akar, color='red', linestyle='--', label=f'Akar ≈ {akar:.4f}')
plt.title('Grafik Metode Bagi Dua')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.grid(True)
plt.show()
