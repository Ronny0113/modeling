import numpy as np
from scipy.optimize import newton_krylov

# Определяем функцию
def func(x):
    z = x[1]
    y = np.cos(z) + np.exp(np.sin(x[0]))
    return y

# Определяем градиент функции
def grad(x):
    z = x[1]
    dfdx = np.cos(x[0]) * np.exp(np.sin(x[0]))
    dfdz = -np.sin(z)
    return np.array([dfdx, dfdz])

# Начальное приближение
x0 = np.array([0.5, 0.5])

# Решаем задачу оптимизации
solution = newton_krylov(func, x0, grad)

print("Оптимальное значение x, z:", solution)
print("Оптимальное значение y:", func(solution))