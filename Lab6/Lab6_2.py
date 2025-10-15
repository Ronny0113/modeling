import numpy as np  # Импорт библиотеки NumPy под псевдонимом np для работы с массивами и математическими операциями.
import matplotlib.pyplot as plt  # Импорт модуля pyplot из библиотеки matplotlib. Этот модуль предоставляет функциональность для создания различных типов графиков и визуализации данных.

# Определение функции
def function(x, z):
    return np.cos(z) + np.exp(np.sin(x))


# Градиент функции
def gradient(x, z):
    grad_x = np.cos(x) * np.exp(np.sin(x))
    grad_z = 2 * z
    return grad_x, grad_z


# Простейший метод сопряженных градиентов
def conjugate_gradient_descent(x_init, z_init, num_iterations):
    x = x_init
    z = z_init
    trajectory = [(x, z)]
    grad_x, grad_z = gradient(x, z)
    d_x, d_z = -grad_x, -grad_z
    for _ in range(num_iterations):
        # Вычисляем шаг
        step_size = 0.1
        # Обновляем приближение
        x += step_size * d_x
        z += step_size * d_z
        trajectory.append((x, z))
        # Вычисляем градиент функции в новой точке
        grad_x_new, grad_z_new = gradient(x, z)
        # Вычисляем коэффициент бета по формуле Полака-Рибьера
        beta = (grad_x_new * (grad_x_new - grad_x) + grad_z_new * (grad_z_new - grad_z)) / (grad_x ** 2 + grad_z ** 2)
        # Обновляем направление
        d_x, d_z = -grad_x_new + beta * d_x, -grad_z_new + beta * d_z
        grad_x, grad_z = grad_x_new, grad_z_new
    return trajectory


# Задаем начальную точку и количество итераций
x_init = 0.0
z_init = 1.0
num_iterations = 100

# Получаем траекторию спуска
trajectory = conjugate_gradient_descent(x_init, z_init, num_iterations)

# Построение поверхности функции
x_range = np.linspace(-3, 3, 100)
z_range = np.linspace(-3, 3, 100)
X, Z = np.meshgrid(x_range, z_range)
Y = function(X, Z)

# Визуализация
fig = plt.figure(figsize=(12, 8))
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Z, Y, cmap='viridis', alpha=0.8)
ax.set_xlabel('X')
ax.set_ylabel('Z')
ax.set_zlabel('Y')
ax.set_title('Поверхностный график функции x = (sin y) * ln(|y| + 0.01)', fontsize=14)

# Построение траектории спуска
trajectory = np.array(trajectory)
ax.plot(trajectory[:, 0], trajectory[:, 1], function(trajectory[:, 0], trajectory[:, 1]), color='r', marker='o',
        label='Оптимальный план')

ax.legend()

plt.show()
