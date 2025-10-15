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

# Количество точек и экспериментов
n_points = [10, 20, 50, 100, 200, 400]
m_values = [10, 100, 1000, 10000, 100000]

# Вычисление интеграла методом Монте-Карло
def monte_carlo(n, m):
    results = []
    for _ in range(m):
        x = np.random.uniform(a, b, n)
        result = (b-a) * np.mean(f(x))
        results.append(result)
    return np.mean(results)

# Вычисление и сохранение результатов
results = []
for n in n_points:
    for m in m_values:
        mc_result = monte_carlo(n, m)
        error = abs((mc_result - analytical_value) / analytical_value * 100)
        results.append((n, m, mc_result, error))
        print(f"Для {n} точек и {m} экспериментов:")
        print(f"Метод Монте-Карло: {mc_result:.6f}")
        print(f"Относительная погрешность: {error:.2f}%")

# Построение графика погрешностей
x = [r[0] for r in results]
y = [r[1] for r in results]
errors = [r[3] for r in results]

plt.figure(figsize=(10, 6))
plt.scatter(x, y, c=errors, cmap='viridis')
plt.colorbar(label='Относительная погрешность, %')
plt.xlabel('Количество точек')
plt.ylabel('Количество экспериментов')
plt.title('График погрешностей метода Монте-Карло')
plt.show()