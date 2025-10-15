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

# Количество интервалов
n_intervals = [10, 20, 50, 100, 200]

# Вычисление интеграла различными методами
def left_rectangles(n):
    x = np.linspace(a, b, n+1)
    dx = (b-a)/n
    return dx * np.sum(f(x[:-1]))

def right_rectangles(n):
    x = np.linspace(a, b, n+1)
    dx = (b-a)/n
    return dx * np.sum(f(x[1:]))

def midpoint_rectangles(n):
    x = np.linspace(a, b, n+1)
    dx = (b-a)/n
    return dx * np.sum(f((x[:-1] + x[1:])/2))

def trapezoidal(n):
    x = np.linspace(a, b, n+1)
    dx = (b-a)/n
    return dx * (f(x[0]) + 2*np.sum(f(x[1:-1])) + f(x[-1])) / 2

def simpson(n):
    x = np.linspace(a, b, n+1)
    dx = (b-a)/n
    return dx * (f(x[0]) + 4*np.sum(f(x[1:-1:2])) + 2*np.sum(f(x[2:-2:2])) + f(x[-1])) / 3

# Вычисление и сохранение результатов
results = []
for n in n_intervals:
    left_result = left_rectangles(n)
    right_result = right_rectangles(n)
    midpoint_result = midpoint_rectangles(n)
    trapezoidal_result = trapezoidal(n)
    simpson_result = simpson(n)
    results.append((n, left_result, right_result, midpoint_result, trapezoidal_result, simpson_result))
    print(f"Для {n} интервалов:")
    print(f"Левые прямоугольники: {left_result:.6f}")
    print(f"Правые прямоугольники: {right_result:.6f}")
    print(f"Средние прямоугольники: {midpoint_result:.6f}")
    print(f"Метод трапеций: {trapezoidal_result:.6f}")
    print(f"Метод Симпсона: {simpson_result:.6f}")

# Построение графика погрешностей
x = [r[0] for r in results]
left_errors = [abs((r[1]-analytical_value)/analytical_value*100) for r in results]
right_errors = [abs((r[2]-analytical_value)/analytical_value*100) for r in results]
midpoint_errors = [abs((r[3]-analytical_value)/analytical_value*100) for r in results]
trapezoidal_errors = [abs((r[4]-analytical_value)/analytical_value*100) for r in results]
simpson_errors = [abs((r[5]-analytical_value)/analytical_value*100) for r in results]

plt.figure(figsize=(10, 6))
plt.plot(x, left_errors, '-o', label='Левые прямоугольники')
plt.plot(x, right_errors, '-o', label='Правые прямоугольники')
plt.plot(x, midpoint_errors, '-o', label='Средние прямоугольники')
plt.plot(x, trapezoidal_errors, '-o', label='Метод трапеций')
plt.plot(x, simpson_errors, '-o', label='Метод Симпсона')
plt.xlabel('Количество интервалов')
plt.ylabel('Относительная погрешность, %')
plt.title('График погрешностей')
plt.legend()
plt.show()