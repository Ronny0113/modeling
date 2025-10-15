import math
import matplotlib.pyplot as plt
import numpy as np


def f(x):
    return (math.sin(x) * math.log(abs(x) + 0.01))


def bisection(f, a, b, tol=1e-9, max_iter=100):
    """
    Метод бисекции для нахождения корня уравнения f(x) = 0 на отрезке [a, b]
    """
    if f(a) * f(b) >= 0:
        print("Функция должна принимать противоположные знаки на концах отрезка")
        return None

    c = a
    for i in range(max_iter):
        c = (a + b) / 2
        if abs(f(c)) < tol:
            return c
        elif f(a) * f(c) < 0:
            b = c
        else:
            a = c

    print("Максимальное число итераций достигнуто")
    return c


# Находим четыре корня методом бисекции в пределах от -5 до 5
roots = []
for a in np.arange(-5, 5, 0.1):
    b = a + 0.1
    root = bisection(f, a, b)
    if root is not None:
        roots.append(root)
        if len(roots) == 4:
            break

print("Корни уравнения:")
for i, root in enumerate(roots):
    print(f"Корень {i + 1}: {root}")

# Строим график функции и отмечаем корни
x = np.linspace(-5, 5, 1000)
y = [f(xi) for xi in x]

plt.figure(figsize=(8, 6))
plt.plot(x, y, label='y = (sin x) * ln(|x| + 0.01)')
plt.axhline(y=0, color='k', linestyle='--')
plt.axvline(x=0, color='k', linestyle='--')

# Отмечаем корни на графике точками
root_x = [root for root in roots]
root_y = [0 for _ in roots]
plt.scatter(root_x, root_y, color='r', marker='o', label='Корни')

plt.xlabel('x')
plt.ylabel('y')
plt.title('График функции y = (sin x) * ln(|x| + 0.01)')
plt.legend()
plt.grid()
plt.show()