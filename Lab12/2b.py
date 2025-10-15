import numpy as np
import matplotlib.pyplot as plt


def analytical_solution(t):
    """Аналитическое решение для x(t), v(t), a(t)"""
    x = np.cosh(t)
    v = np.sinh(t)
    a = np.cosh(t)
    return x, v, a


def stormer_verlet(x0, v0, dt, t_max):
    """Метод Стёрмера-Верле для численного интегрирования"""
    t = np.arange(0, t_max + dt, dt)
    n = len(t)
    x = np.zeros(n)
    v = np.zeros(n)
    a = np.zeros(n)

    # Начальные условия
    x[0] = x0
    v[0] = v0
    a[0] = np.cosh(0)

    # Первый шаг Стёрмера-Верле
    x[1] = x[0] + v[0] * dt + 0.5 * a[0] * dt ** 2
    a[1] = np.cosh(t[1])
    v[1] = v[0] + 0.5 * (a[0] + a[1]) * dt

    # Остальные шаги Стёрмера-Верле
    for i in range(2, n):
        a[i] = np.cosh(t[i])
        x[i] = x[i - 1] + v[i - 1] * dt + 0.5 * a[i - 1] * dt ** 2
        v[i] = v[i - 1] + 0.5 * (a[i - 1] + a[i]) * dt

    return t, x, v, a


# Параметры
x0 = 1.0  # Начальное значение x
v0 = 0.0  # Начальное значение v
dt = 0.1  # Шаг по времени
t_max = 10.0  # Максимальное время

# Численное решение
t, x_num, v_num, a_num = stormer_verlet(x0, v0, dt, t_max)

# Аналитическое решение
x_ana, v_ana, a_ana = analytical_solution(t)

# Построение графиков
plt.figure(figsize=(12, 8))

plt.subplot(311)
plt.plot(t, x_num, label='Численное решение x(t)')
plt.plot(t, x_ana, '--', label='Аналитическое решение x(t)')
plt.legend()
plt.xlabel('t')
plt.ylabel('x(t)')

plt.subplot(312)
plt.plot(t, v_num, label='Численное решение v(t)')
plt.plot(t, v_ana, '--', label='Аналитическое решение v(t)')
plt.legend()
plt.xlabel('t')
plt.ylabel('v(t)')

plt.subplot(313)
plt.plot(t, a_num, label='Численное решение a(t)')
plt.plot(t, a_ana, '--', label='Аналитическое решение a(t)')
plt.legend()
plt.xlabel('t')
plt.ylabel('a(t)')

plt.tight_layout()
plt.show()