import numpy as np
import matplotlib.pyplot as plt
import math

# Задаем функцию и интервал
def custom_func(y):
    return np.sin(y) * np.log(np.abs(y) + 0.01)


x = np.linspace(-10, 10, 100)

y = custom_func(x)

# Аналитическое решение производной
x_prime_analytical = np.cos(x) * np.log(np.abs(x) + 0.01) + np.sin(x) * 1 / (np.abs(x) + 0.01) * np.sign(x)

# Разные шаги для вычисления производных
hs = [1, 0.1, 0.01, 0.001, 0.0001]

errors = []
for h in hs:
    # Численное решение центральной производной
    x_prime_central = (custom_func(x + h) - custom_func(x - h)) / (2 * h)

    # Оценка погрешности
    error = np.abs(x_prime_analytical - x_prime_central)
    errors.append(error)

for h in hs:
    x_prime_left_edge = (custom_func(-10 + h) - custom_func(-10)) / h
    x_prime_right_edge = (custom_func(10) - custom_func(10 - h)) / h

    # Численные производные 2-го порядка
    x_prime_2nd = (custom_func(y + h) - 2 * custom_func(y) + custom_func(y - h)) / (h**2)
    x_prime_2nd_left_edge = (custom_func(-10 + h) - 2 * custom_func(-10) + custom_func(-10 - h)) / (h**2)
    x_prime_2nd_right_edge = (custom_func(10 + h) - 2 * custom_func(10) + custom_func(10 - h)) / (h**2)

    print(f"h = {h}")
    print("Левая граничная производная:", x_prime_left_edge)
    print("Правая граничная производная:", x_prime_right_edge)
    print("Численная производная 2-го порядка в точке -10:", x_prime_2nd_left_edge)
    print("Численная производная 2-го порядка в точке 10:", x_prime_2nd_right_edge)


# Функция для расчета производной по разностной схеме с 5 точками
def central_difference_2nd_order(y, h):
    return (-custom_func(y + 2*h) + 8*custom_func(y + h) - 8*custom_func(y - h) + custom_func(y - 2*h)) / (12*h)

# Расчет производной с использованием разностной схемы с 5 точками
x_prime_cd_2nd_order = central_difference_2nd_order(y, 0.01)

# Вывод результатов
print("------------------------------------------------------------")
print("Аналитическое решение производной 2-го порядка в точке -10:", x_prime_2nd_left_edge)
print("Численное решение производной 2-го порядка в точке -10 с использованием разностной схемы:", x_prime_cd_2nd_order[0])
print("Аналитическое решение производной 2-го порядка в точке 10:", x_prime_2nd_right_edge)
print("Численное решение производной 2-го порядка в точке 10 с использованием разностной схемы:", x_prime_cd_2nd_order[-1])

def maclaurin_series(x, order):
    result = np.zeros_like(x)
    for n in range(order + 1):
        result += (custom_func(x) * (x - 0)**n) / math.factorial(n)
    return result
# Разложение функции до различных порядков
order1 = maclaurin_series(x, 1)
order2 = maclaurin_series(x, 2)
order3 = maclaurin_series(x, 3)
order4 = maclaurin_series(x, 4)

# Построение графика функции с разложениями в ряд Маклорена
plt.figure(figsize=(12, 8))
plt.plot(x, custom_func(x), label='Исходная функция')
plt.plot(x, order1, label='Разложение до 1-го ненулевого значения')
plt.plot(x, order2, label='Разложение до 2-го ненулевого значения')
plt.plot(x, order3, label='Разложение до 3-го ненулевого значения')
plt.plot(x, order4, label='Разложение до 4-го ненулевого значения')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('Разложение функции в ряд Маклорена до различных порядков')
plt.legend()
plt.grid()
plt.show()
