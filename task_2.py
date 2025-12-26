import matplotlib.pyplot as plt
import numpy as np
import scipy.integrate as spi
import random

def f(x):
    return x ** 2

a = 0
b = 2

x = np.linspace(-0.5, 2.5, 400)
y = f(x)

fig, ax = plt.subplots()

ax.plot(x, y, 'r', linewidth=2)

ix = np.linspace(a, b)
iy = f(ix)
ax.fill_between(ix, iy, color='gray', alpha=0.3)

ax.set_xlim([x[0], x[-1]])
ax.set_ylim([0, max(y) + 0.1])
ax.set_xlabel('x')
ax.set_ylabel('f(x)')

ax.axvline(x=a, color='gray', linestyle='--')
ax.axvline(x=b, color='gray', linestyle='--')
ax.set_title('Графік інтегрування f(x) = x^2 від ' + str(a) + ' до ' + str(b))
plt.grid()
plt.show()

def monte_carlo(f, a, b, max_f, N):
    points = [(random.uniform(a, b), random.uniform(a, max_f)) for _ in range(N)]
    inside_points = [point for point in points if point[1] <= f(point[0])]
    
    N = len(points)
    M = len(inside_points)

    S = (b - a) * max_f
    Sm = S * (M / N)

    return Sm

MC_result = monte_carlo(f, a, b, f(b), 150000)
result, error = spi.quad(f, a, b)

print(f"MC: {MC_result}, Integral spi.quad: {result}") # MC: 2.6650666666666667, Integral spi.quad: 2.666666666666667