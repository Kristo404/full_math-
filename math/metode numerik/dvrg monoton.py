import numpy as np
import matplotlib.pyplot as plt

# Definisikan fungsi g(x)
def g(x):
    return x**2 + 1

# Iterasi titik tetap
x0 = 2
iterations = 3
x_values = [x0]
for i in range(iterations):
    x_values.append(g(x_values[-1]))

# Plot fungsi dan proses iterasi
x_range = np.linspace(0, 700, 1000)
plt.figure(figsize=(10, 6))
plt.plot(x_range, g(x_range), label='g(x) = x² + 1', color='blue')
plt.plot(x_range, x_range, label='y = x', color='red', linestyle='--')

# Plot panah iterasi
for i in range(len(x_values)-1):
    plt.arrow(x_values[i], x_values[i], 0, x_values[i+1] - x_values[i],
              head_width=10, head_length=15, fc='green', ec='green', linestyle=':')
    plt.arrow(x_values[i], x_values[i+1], x_values[i+1] - x_values[i], 0,
              head_width=10, head_length=15, fc='green', ec='green', linestyle=':')

plt.scatter(x_values, [0]*len(x_values), color='purple', zorder=5)
plt.title('Divergensi Monoton: Iterasi Titik Tetap g(x) = x² + 1')
plt.xlabel('x')
plt.ylabel('g(x)')
plt.legend()
plt.grid(True)
plt.show()