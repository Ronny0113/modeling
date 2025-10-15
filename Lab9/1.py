import numpy as np
import matplotlib.pyplot as plt


# Функция для вычисления интеграла
def f(x):
    return (1 / x) - (1 / x ** 2) - (1 / x ** 3)


# Метод левых прямоугольников
def left_rectangles(a, b, n):
    x = np.linspace(a, b, n + 1)
    dx = (b - a) / n
    integral = 0
    for i in range(n):
        integral += f(x[i]) * dx
    return integral


# Границы интегрирования
a = 5
b = 10

# Визуализация погрешностей
num_intervals = [10, 20, 50, 100, 200, 500, 1000]
integrals = []
errors = []

for n in num_intervals:
    integral = left_rectangles(a, b, n)
    integrals.append(integral)

    # Аналитическое решение
    analytical_solution = 0.578147
    error = abs(integral - analytical_solution)
    errors.append(error)

    print(f"Число интервалов: {n}, Интеграл: {integral:.6f}")

plt.figure(figsize=(10, 6))
plt.plot(num_intervals, errors)
plt.xlabel("Число интервалов")
plt.ylabel("Погрешность")
plt.title("График погрешностей")
plt.grid()
plt.show()