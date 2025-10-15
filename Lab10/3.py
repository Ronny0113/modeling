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
n_points = [100, 200, 1000, 10000]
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
all_results = []
for n in n_points:
    results = []
    for m in m_values:
        mc_result = monte_carlo(n, m)
        error = abs((mc_result - analytical_value) / analytical_value * 100)
        results.append((m, mc_result, error))
        print(f"Для {n} точек и {m} экспериментов:")
        print(f"Метод Монте-Карло: {mc_result:.6f}")
        print(f"Относительная погрешность: {error:.2f}%")
    all_results.append((n, results))

# Построение графиков погрешностей
fig, axes = plt.subplots(2, 2, figsize=(16, 10))
for i, (n, results) in enumerate(all_results):
    row, col = i // 2, i % 2
    x = [r[0] for r in results]
    errors = [r[2] for r in results]
    axes[row, col].plot(x, errors, '-o')
    axes[row, col].set_xlabel('Количество экспериментов')
    axes[row, col].set_ylabel('Относительная погрешность, %')
    axes[row, col].set_title(f"{n} точек")
plt.tight_layout()
plt.show()