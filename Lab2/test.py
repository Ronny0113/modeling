import numpy as np
import matplotlib.pyplot as plt

# Заданная функция
def custom_func(x):
    return x**2 + np.sin(x)

# Функция для разложения в ряд Маклорена
def maclaurin_series(x, order):
    result = np.zeros_like(x)
    for n in range(order + 1):
        result += (custom_func(0) * (x - 0)**n) / np.math.factorial(n)
    return result

# Значения x
x = np.linspace(-10, 10, 100)

# Разложение функции до порядка 4
order4 = maclaurin_series(x, 4)

# Построение графика ряда Маклорена
plt.figure(figsize=(12, 8))
plt.plot(x, custom_func(x), label='Исходная функция')
plt.plot(x, order4, label='Ряд Маклорена до порядка 4')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('Ряд Маклорена до порядка 4 для функции')
plt.legend()
plt.grid()
plt.show()