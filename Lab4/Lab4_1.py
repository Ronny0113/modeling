import numpy as np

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

# Определяем гессиан функции
def hessian(x):
    z = x[1]
    d2fdx2 = -np.sin(x[0]) * np.exp(np.sin(x[0]))
    d2fdz2 = -np.cos(z)
    d2fdxdz = 0
    return np.array([[d2fdx2, d2fdxdz], [d2fdxdz, d2fdz2]])

# Функция для реализации метода Ньютона
def newton_method(x0, tolerance=1e-6, max_iter=100):
    x = x0
    for i in range(max_iter):
        grad_x = grad(x)
        hess_x = hessian(x)
        delta_x = np.linalg.solve(hess_x, -grad_x)
        x_new = x + delta_x
        if np.linalg.norm(x_new - x) < tolerance:
            return x_new
        x = x_new
    raise ValueError("Метод не сходится")

# Начальное приближение
x0 = np.array([0.5, 0.5])

# Решаем задачу оптимизации
solution = newton_method(x0)

print("Оптимальное значение x:", solution[0])
print("Оптимальное значение y:", func(solution))
print("Оптимальное значение z:", solution[1])
