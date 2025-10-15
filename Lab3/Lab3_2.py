import math
import matplotlib.pyplot as plt
import numpy as np

def f(x):
    return (math.sin(x) * math.log(abs(x) + 0.01))

def f_derivative(x):
    return (math.cos(x) * math.log(abs(x) + 0.01)) + (math.sin(x) / (abs(x) + 0.01)) * (x / abs(x))

def newton_method(f, f_derivative, x0, tol=1e-6, max_iter=100):
    x = x0
    for i in range(max_iter):
        fx = f(x)
        if abs(fx) < tol:
            return x
        fx_derivative = f_derivative(x)
        if fx_derivative == 0:
            print("Производная равна нулю. Метод Ньютона не сходится.")
            return None
        x = x - fx / fx_derivative
    print("Максимальное число итераций достигнуто.")
    return x

# Определение начальных приближений для корней
x0_values = [-3, -1, 1, 3]

# Нахождение корней методом Ньютона
x_roots = []
for x0 in x0_values:
    root = newton_method(f, f_derivative, x0)
    if root is not None:
        x_roots.append(root)

# Построение графика функции
x = np.linspace(-5, 5, 1000)
y = [f(x_value) for x_value in x]

plt.figure(figsize=(8, 6))
plt.plot(x, y, label='y = (sin x) * ln(|x| + 0.01)')
plt.scatter(x_roots, [f(root) for root in x_roots], color='red', marker='o', label='Корни')
plt.axhline(0, color='black', linestyle='--')
plt.axvline(0, color='black', linestyle='--')
plt.xlabel('x')
plt.ylabel('y')
plt.title('График функции y = (sin x) * ln(|x| + 0.01)')
plt.legend()
plt.grid()
plt.show()