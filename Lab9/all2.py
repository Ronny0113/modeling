import matplotlib.pyplot as plt
import numpy as np


def f(x):
    return 1 / x - 1 / x ** 2 - 1 / x ** 3


a = 5
b = 10
analit_value = 0.578147


def left_rect(n):
    h = (b - a) / n
    result = 0
    for i in range(n):
        x = a + i * h
        result += f(x)
    return result * h


def right_rect(n):
    h = (b - a) / n
    result = 0
    for i in range(1, n + 1):
        x = a + i * h
        result += f(x - h)
    return result * h


def mid_rect(n):
    h = (b - a) / n
    result = 0
    for i in range(n):
        x = a + (i + 0.5) * h
        result += f(x)
    return result * h


def trapezoid(n):
    h = (b - a) / n
    result = 0
    for i in range(n):
        x1 = a + i * h
        x2 = a + (i + 1) * h
        result += (f(x1) + f(x2)) / 2
    return result * h


def simpson(n):
    h = (b - a) / n
    result = f(a) + f(b)
    for i in range(1, n):
        k = i % 2
        x = a + i * h
        if k == 0:
            result += 2 * f(x)
        else:
            result += 4 * f(x)
    return result * h / 3


n_values = [5, 10, 20, 50, 100]
errors_left = []
errors_right = []
errors_mid = []
errors_trap = []
errors_simp = []

for n in n_values:
    print(f"Left rectangle with {n} intervals: {left_rect(n)}")
    errors_left.append(abs(analit_value - left_rect(n)))

    print(f"Right rectangle with {n} intervals: {right_rect(n)}")
    errors_right.append(abs(analit_value - right_rect(n)))

    print(f"Midpoint rectangle with {n} intervals: {mid_rect(n)}")
    errors_mid.append(abs(analit_value - mid_rect(n)))

    print(f"Trapezoid with {n} intervals: {trapezoid(n)}")
    errors_trap.append(abs(analit_value - trapezoid(n)))

    print(f"Simpson's rule with {n} intervals: {simpson(n)}")
    errors_simp.append(abs(analit_value - simpson(n)))

plt.plot(n_values, errors_left, label='Left Rectangle')
plt.plot(n_values, errors_right, label='Right Rectangle')
plt.plot(n_values, errors_mid, label='Midpoint Rectangle')
plt.plot(n_values, errors_trap, label='Trapezoid')
plt.plot(n_values, errors_simp, label='Simpson')
plt.legend()
plt.xlabel("Number of intervals")
plt.ylabel("Error")
plt.title("Errors vs Number of Intervals")
plt.show()