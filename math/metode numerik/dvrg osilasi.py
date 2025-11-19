import numpy as np
import matplotlib.pyplot as plt

# Fungsi iterasi
def g(x):
    return -0.25*x + 1.25  # -1/4 x + 5/4

# Domain untuk plot
x = np.linspace(0, 2, 400)
y = g(x)

# Titik awal iterasi
x0 = 0
N = 10  # jumlah iterasi
xn = x0

# Plot fungsi g(x) dan garis y=x
plt.figure(figsize=(6,6))
plt.plot(x, y, 'b', label=r"$g(x)=-\tfrac{1}{4}x+\tfrac{5}{4}$")
plt.plot(x, x, 'k--', label="y=x")

# Cobweb plot
for i in range(N):
    x_next = g(xn)
    # garis vertikal
    plt.plot([xn, xn], [xn, x_next], 'r')
    # garis horizontal
    plt.plot([xn, x_next], [x_next, x_next], 'r')
    xn = x_next

# Format plot
plt.title("Iterasi Titik Tetap: Konvergen Osilasi ke x*=1")
plt.xlabel("x")
plt.ylabel("g(x)")
plt.legend()
plt.grid(True)
plt.axis([0,2,0,2])
plt.show()
