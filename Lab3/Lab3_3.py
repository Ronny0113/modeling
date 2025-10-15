import numpy as np
import matplotlib.pyplot as plt

# Определяем функцию
def f(x):
    return (np.sin(x) * np.log(abs(x) + 0.01))

# Метод секущих
def secant_method(f, x0, x1, tol=1e-6, max_iter=100):
    for i in range(max_iter):
        f0 = f(x0)
        f1 = f(x1)
        if abs(f1 - f0) < tol:
            return x1
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        x0, x1 = x1, x2
    print("Максимальное число итераций достигнуто")
    return x2

# Находим четыре корня
root1 = secant_method(f, -2, -1)
root2 = secant_method(f, 0, 1)
root3 = secant_method(f, 2, 3)
root4 = secant_method(f, 4, 5)

# Создаем массив значений x для построения графика
x = np.linspace(-5, 5, 1000)

# Строим график функции
plt.figure(figsize=(8, 6))
plt.plot(x, f(x))

# Отображаем корни на графике
plt.scatter([root1, root2, root3, root4], [0, 0, 0, 0], color='r', marker='o', s=50)

# Добавляем легенду
plt.legend(['y = (sin x) * ln(|x| + 0.01)', 'Корни функции'])
plt.axhline(0, color='black', linestyle='--')
plt.axvline(0, color='black', linestyle='--')
# Настраиваем оси и отображаем график
plt.xlabel('x')
plt.ylabel('y')
plt.grid()
plt.show()