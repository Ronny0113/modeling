import numpy as np # Импорт библиотеки NumPy под псевдонимом np для работы с массивами и математическими операциями.

# Определение функции
def function(x, z):
    return np.cos(z) + np.exp(np.sin(x))

# Градиент функции
def gradient(x, z):
    grad_x = np.cos(x) * np.exp(np.sin(x))
    grad_z = 2 * z
    return grad_x, grad_z

# Реализация метода градиентного спуска
def gradient_descent(x0, z0, max_iters, lr):
    x, z = x0, z0
    for _ in range(max_iters):
        grad_x, grad_z = gradient(x, z)
        x -= lr * grad_x
        z -= lr * grad_z
    return x, z

# Начальные значения переменных
x0, z0 = 1, 1
max_iters = 100  # максимальное количество итераций
lr = 0.1  # постоянный шаг

# Вызов функции для поиска оптимального значения
x_opt, z_opt = gradient_descent(x0, z0, max_iters, lr)

print(f"Минимум функции достигается в точке (x, z) = ({x_opt}, {z_opt})")
