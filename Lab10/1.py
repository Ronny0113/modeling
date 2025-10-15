import numpy as np
import matplotlib.pyplot as plt

# Определение функции
def f(x):
    return (1/x) - (1/x**2) - (1/x**3)

# Аналитическое значение интеграла
analytical_value = 0.578147

# Границы интегрирования
a = 5
b = 10

# Количество точек
n_points = [10, 20, 50, 100, 200]

# Количество экспериментов
m_values = [100, 1000, 10000, 100000, 1000000]

# Вычисление интеграла методом Монте-Карло
def monte_carlo(n, m):
    x = np.random.uniform(a, b, n)
    return (b-a) * np.mean(f(x))

# Вычисление и сохранение результатов
results_n = []
results_m = []

# Зависимость от числа точек
for n in n_points:
    for m in m_values:
        mc_result = monte_carlo(n, m)
        error = abs((mc_result - analytical_value) / analytical_value * 100)
        results_m.append((m, mc_result, error))
        print(f"Для {m} экспериментов и {n} точек:")
        print(f"Метод Монте-Карло: {mc_result:.6f}")
        print(f"Относительная погрешность: {error:.2f}%")


# Зависимость от числа экспериментов


# Построение графиков погрешностей
plt.figure(figsize=(10, 6))

# График зависимости от числа точек
x = [r[0] for r in results_n]
errors_n = [r[2] for r in results_n]
plt.subplot(1, 2, 1)
plt.plot(x, errors_n, '-o')
plt.xlabel('Количество точек')
plt.ylabel('Относительная погрешность, %')
plt.title('График погрешностей от числа точек')

# График зависимости от числа экспериментов
x = [r[0] for r in results_m]
errors_m = [r[2] for r in results_m]
plt.subplot(1, 2, 2)
plt.plot(x, errors_m, '-o')
plt.xlabel('Количество экспериментов')
plt.ylabel('Относительная погрешность, %')
plt.title('График погрешностей от числа экспериментов')

plt.tight_layout()
plt.show()