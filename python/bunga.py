import matplotlib.pyplot as plt
import numpy as np

# Buat array yang berisi koordinat x dan y dari setiap kelopak bunga
theta = np.linspace(0, 2*np.pi, 100)
r = np.sqrt(theta)
x = r*np.cos(theta)
y = r*np.sin(theta)

# Buat plot dan atur ukuran
fig, ax = plt.subplots(figsize=(6, 6))

# Buat plot untuk setiap kelopak bunga dan atur warna
ax.plot(x, y, color='red')
ax.plot(-x, y, color='red')
ax.plot(y, x, color='green')
ax.plot(-y, x, color='green')
ax.axis('off')

# Tampilkan plot
plt.show()
