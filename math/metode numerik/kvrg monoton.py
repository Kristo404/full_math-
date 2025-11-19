import numpy as np
import matplotlib.pyplot as plt

# Definisikan fungsi
def g(x):
    return np.sqrt(x + 2)

# Implementasi metode iterasi titik tetap
def fixed_point_iteration(g, x0, n_iterations):
    x_values = [x0]
    for i in range(n_iterations):
        x_next = g(x_values[-1])
        x_values.append(x_next)
    return x_values

# Parameter
x0 = 1.0  # Tebakan awal
n_iter = 7  # Jumlah iterasi

# Hitung iterasi
iterations = fixed_point_iteration(g, x0, n_iter)

# Buat data untuk plotting
x = np.linspace(0, 3, 400)
y_g = g(x)
y_x = x

# Plotting
plt.figure(figsize=(10, 8))

# Plot fungsi g(x) dan garis y=x
plt.plot(x, y_g, label='$g(x) = \sqrt{x + 2}$', linewidth=2)
plt.plot(x, y_x, label='$y = x$', linewidth=2)

# Plot proses iterasi
for i in range(len(iterations)-1):
    # Garis vertikal
    plt.plot([iterations[i], iterations[i]],
             [iterations[i], iterations[i+1]],
             'r--', linewidth=1.5)
    # Garis horizontal
    plt.plot([iterations[i], iterations[i+1]],
             [iterations[i+1], iterations[i+1]],
             'r--', linewidth=1.5)
    # Titik iterasi
    plt.plot(iterations[i], iterations[i], 'ko', markersize=8)

# Titik akhir
plt.plot(iterations[-1], iterations[-1], 'ko', markersize=8, label='Iterasi')

# Titik tetap
plt.plot(2, 2, 'go', markersize=10, label='Titik Tetap (2,2)')

# Anotasi
plt.text(x0-0.1, -0.1, '$x_0$', fontsize=12)
for i in range(1, len(iterations)):
    plt.text(iterations[i]-0.1, iterations[i]-0.1, f'$x_{i}$', fontsize=12)

plt.xlabel('x')
plt.ylabel('y')
plt.title('Metode Iterasi Titik Tetap: $x = \sqrt{x + 2}$')
plt.legend()
plt.grid(True, alpha=0.3)
plt.axis('equal')
plt.xlim(0.5, 2.5)
plt.ylim(0.5, 2.5)
plt.show()

# Tampilkan nilai iterasi
print("Nilai iterasi:")
for i, val in enumerate(iterations):
    print(f"x_{i} = {val:.10f}")