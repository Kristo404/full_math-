import numpy as np
import matplotlib.pyplot as plt

# Definisi fungsi g(x)
def g(x):
    return np.cos(x)

# Inisialisasi
x0 = 0.5
N = 10   # jumlah iterasi
x = [x0]

# Iterasi titik tetap
for i in range(N):
    x.append(g(x[-1]))

# ------------------------------
# Plot 1: Konvergensi Iterasi
# ------------------------------
plt.figure(figsize=(8,4))
plt.plot(range(len(x)), x, 'o-', label='Iterasi x_n')
plt.axhline(np.cos(x[-1]), color='r', linestyle='--', label='Perkiraan x*')
plt.title("Konvergensi Titik Tetap (g(x)=cos(x))")
plt.xlabel("Iterasi n")
plt.ylabel("x_n")
plt.legend()
plt.grid(True)
plt.show()

# ------------------------------
# Plot 2: Cobweb Diagram
# ------------------------------
xx = np.linspace(0,1,400)
plt.figure(figsize=(6,6))
plt.plot(xx, g(xx), label='y = cos(x)')
plt.plot(xx, xx, label='y = x')

# Cobweb
xn = x0
for k in range(1, len(x)):
    x_next = x[k]
    plt.plot([xn, xn], [xn, x_next], 'k-')   # garis vertikal
    plt.plot([xn, x_next], [x_next, x_next], 'k-') # garis horizontal
    xn = x_next

plt.title("Cobweb Diagram Titik Tetap (x0=0.5)")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.grid(True)
plt.show()
