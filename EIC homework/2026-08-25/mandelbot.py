import numpy as np
import matplotlib.pyplot as plt
x, y = np.meshgrid(np.linspace(-2, 1, 800), np.linspace(-1.5, 1.5, 800))
c = x + 1j*y
z = np.zeros_like(c)
for i in range(50): z = z**2 + c
plt.imshow(np.abs(z) < 2, cmap='hot', extent=[-2,1,-1.5,1.5])
plt.title("Mandelbrot Set")
plt.show()