import numpy as np

def f(x):
    return 1/x - 1/x**2 - 1/x**3

a = 5 # начальное значение
b = 10 # конечное значение
n = 100 # число шагов

h = (b - a) / n # шаг
x = np.linspace(a, b, n+1) # массив значений x
y = np.zeros_like(x) # массив значений y
y[0] = 0 # начальное значение y

for i in range(n):
    k1 = h * f(x[i])
    k2 = h * f(x[i] + h/2)
    k3 = h * f(x[i] + h)
    y[i+1] = y[i] + (k1 + 4*k2 + k3) / 6

print(f"Численное значение интеграла: {y[-1]:.6f}")
