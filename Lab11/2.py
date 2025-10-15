import numpy as np

def f(x):
    return 1/x - 1/x**2 - 1/x**3

a = 5 # начальное значение
b = 10 # конечное значение
n = 100 # число шагов

h = (b - a) / n # шаг
x = np.linspace(a, b, n+1) # массив значений x
y = np.zeros_like(x) # массив значений y
y[-1] = 0 # начальное значение y

for i in range(n-1, -1, -1):
    y[i] = y[i+1] + h * f((x[i] + x[i+1]) / 2)

print(f"Численное значение интеграла: {y[0]:.6f}")