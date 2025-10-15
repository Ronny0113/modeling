import numpy as np
import matplotlib.pyplot as plt


def analytical_solution(t):
    """Аналитическое решение для x(t), v(t), a(t)"""
    x = np.cosh(t)
    v = np.sinh(t)
    a = np.cosh(t)
    return x, v, a


def runge_kutta_4(x0, v0, dt, t_max):
    """Метод Рунге-Кутта IV порядка для численного интегрирования"""
    t = np.arange(0, t_max + dt, dt)
    n = len(t)
    x = np.zeros(n)
    v = np.zeros(n)
    a = np.zeros(n)

    # Начальные условия
    x[0] = x0
    v[0] = v0
    a[0] = np.cosh(0)

    # Шаги Рунге-Кутта IV порядка
    for i in range(1, n):
        k1_v = a[i - 1]
        k1_x = v[i - 1]

        k2_v = np.cosh(t[i - 1] + dt / 2)
        k2_x = v[i - 1] + k1_v * dt / 2

        k3_v = np.cosh(t[i - 1] + dt / 2)
        k3_x = v[i - 1] + k2_v * dt / 2

        k4_v = np.cosh(t[i - 1] + dt)
        k4_x = v[i - 1] + k3_v * dt

        v[i] = v[i - 1] + (k1_v + 2 * k2_v + 2 * k3_v + k4_v) * dt / 6
        x[i] = x[i - 1] + (k1_x + 2 * k2_x + 2 * k3_x + k4_x) * dt / 6
        a[i] = np.cosh(t[i])

    return t, x, v, a


# Параметры
x0 = 1.0  # Начальное значение x
v0 = 0.0  # Начальное значение v
dt = 0.1  # Шаг по времени
t_max = 10.0  # Максимальное время

# Численное решение
t, x_num, v_num, a_num = runge_kutta_4(x0, v0, dt, t_max)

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