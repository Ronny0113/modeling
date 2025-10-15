import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 1/x - 1/x**2 - 1/x**3

def euler_method(a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b, n+1)
    y = np.zeros_like(x)
    y[0] = 0

    for i in range(n):
        y[i+1] = y[i] + h * f(x[i])

    return y[-1]

def modified_euler_method(a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b, n+1)
    y = np.zeros_like(x)
    y[0] = 0

    for i in range(n):
        k1 = h * f(x[i])
        k2 = h * f(x[i] + h/2)
        k3 = h * f(x[i] + h)
        y[i + 1] = y[i] + (k1 + 4 * k2 + k3) / 6

    return y[-1]

def adams_bashforth_method(a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b, n+1)
    y = np.zeros_like(x)
    y[0] = 0
    y[1] = y[0] + h * f(x[0])

    for i in range(2, n+1):
        k1 = h * f(x[i-1])
        k2 = h * f(x[i-2])
        y[i] = y[i-1] + (3*k1 - k2) / 2

    return y[-1]

def runge_kutta_method(a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b, n+1)
    y = np.zeros_like(x)
    y[0] = 0

    for i in range(n):
        k1 = h * f(x[i])
        k2 = h * f(x[i] + h/2)
        k3 = h * f(x[i] + h/2)
        k4 = h * f(x[i] + h)
        y[i+1] = y[i] + (k1 + 2*k2 + 2*k3 + k4) / 6

    return y[-1]

def inverse_euler_method(a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b, n+1)
    y = np.zeros_like(x)
    y[-1] = 0

    for i in range(n-1, -1, -1):
        y[i] = y[i+1] + h * f((x[i] + x[i+1]) / 2)

    return y[0]

a = 5 # начальное значение
b = 10 # конечное значение
n_values = [10, 50, 100, 500, 1000] # различные числа шагов

analytical_value = 0.578147

methods = [
    ('Метод Эйлера', euler_method),
    ('Модифицированный метод Эйлера', modified_euler_method),
    ('Метод Адамса-Бошфорта', adams_bashforth_method),
    ('Метод Рунге-Кутта 4-го порядка', runge_kutta_method),
    ('Обратный метод Эйлера', inverse_euler_method)
]

plt.figure(figsize=(10, 6))

for name, method in methods:
    errors = []
    for n in n_values:
        numerical_value = method(a, b, n)
        error = abs(numerical_value - analytical_value) / analytical_value * 100
        errors.append(error)
    plt.plot(n_values, errors, label=name)
    print(f"{name}: Численное значение = {method(a, b, 1000):.6f}, Погрешность = {errors[-1]:.2f}%")

plt.xlabel('Число шагов')
plt.ylabel('Погрешность, %')
plt.title('Погрешность различных численных методов')
plt.legend()
plt.grid()
plt.show()