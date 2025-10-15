import numpy as np
import matplotlib.pyplot as plt


# Задаем функцию и интервал
def custom_func(y):
    return np.sin(y) * np.log(np.abs(y) + 0.01)


x = np.linspace(-10, 10, 1000)

ya = custom_func(x)

# Аналитическое решение производной
x_prime_analytical = np.cos(x) * np.log(np.abs(x) + 0.01) + np.sin(x) * 1 / (np.abs(x) + 0.01) * np.sign(x)

# Численное решение левосторонней производной
h = 1
x_prime_left = (custom_func(x) - custom_func(x - h)) / h

# Численное решение правосторонней производной
x_prime_right = (custom_func(x + h) - custom_func(x)) / h

# Численное решение центральной производной
x_prime_central = (custom_func(x + h) - custom_func(x - h)) / (2 * h)

# Строим графики
plt.figure(figsize=(12, 8))
#plt.plot(y, x, label='Функция x=(sin(y)*ln(|y|+0,01))', color='blue')
plt.plot(x, x_prime_analytical, label='Аналитическое решение производной', color='red')
plt.plot(x, x_prime_left, label='Левосторонняя производная', linestyle=':', color='green')
plt.plot(x, x_prime_right, label='Правосторонняя производная', linestyle=':', color='purple')
plt.plot(x, x_prime_central, label='Центральная производная', linestyle=':', color='orange')
plt.legend()
plt.xlabel('y')
plt.ylabel('x')
plt.title(f'Графики функции производных с шагом {h}')
plt.grid()
plt.show()
