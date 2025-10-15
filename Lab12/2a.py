import numpy as np
import matplotlib.pyplot as plt

# Задаем параметры
t0 = 0.0  # Начальное время
t_end = 5.0  # Конечное время
h = 0.01  # Шаг интегрирования
N = int((t_end - t0) / h)  # Количество шагов

# Начальные условия
x0 = 1.0  # Начальное положение
v0 = 0.0  # Начальная скорость

# Вычисляем решение методом Стёрмера-Верле
t = np.linspace(t0, t_end, N+1)
x = np.zeros_like(t)
v = np.zeros_like(t)
a = np.zeros_like(t)

x[0] = x0
v[0] = v0
a[0] = np.cosh(t[0])

for i in range(1, N+1):
    a[i] = np.cosh(t[i])
    x[i] = x[i-1] + h * v[i-1] + 0.5 * h**2 * a[i-1]
    v[i] = v[i-1] + 0.5 * h * (a[i-1] + a[i])

# Вычисляем аналитическое решение
x_analytic = np.cosh(t)
v_analytic = np.sinh(t)
a_analytic = np.cosh(t)

# Построение графиков
plt.figure(figsize=(12, 6))

plt.subplot(2, 2, 1)
plt.plot(t, x, label='Численное')
plt.plot(t, x_analytic, label='Аналитическое')
plt.xlabel('t')
plt.ylabel('x(t)')
plt.title('Положение')
plt.legend()

plt.subplot(2, 2, 2)
plt.plot(t, v, label='Численное')
plt.plot(t, v_analytic, label='Аналитическое')
plt.xlabel('t')
plt.ylabel('v(t)')
plt.title('Скорость')
plt.legend()

plt.subplot(2, 2, 3)
plt.plot(t, a, label='Численное')
plt.plot(t, a_analytic, label='Аналитическое')
plt.xlabel('t')
plt.ylabel('a(t)')
plt.title('Ускорение')
plt.legend()

plt.subplot(2, 2, 4)
plt.plot(t, x - x_analytic, label='Погрешность')
plt.xlabel('t')
plt.ylabel('Погрешность')
plt.title('Погрешность')
plt.legend()

plt.tight_layout()
plt.show()