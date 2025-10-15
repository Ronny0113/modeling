import numpy as np
import matplotlib.pyplot as plt

# Определяем функцию
def f(x):
    return (np.sin(x) * np.log(abs(x) + 0.01))

# Производная функции
def f_prime(x):
    return (np.cos(x) * np.log(abs(x) + 0.01)) + (np.sin(x) / (abs(x) + 0.01))

# Метод одной касательной (метод Ньютона)
def newton_method(f, f_prime, x0, tol=1e-6, max_iter=100):
    for i in range(max_iter):
        fx = f(x0)
        if abs(fx) < tol:
            return x0
        fx_prime = f_prime(x0)
        if fx_prime == 0:
            print("Производная равна нулю")
            return None
        x1 = x0 - fx / fx_prime
        if abs(x1 - x0) < tol:
            return x1
        x0 = x1
    print("Максимальное число итераций достигнуто")
    return x1

# Находим четыре корня
root1 = newton_method(f, f_prime, -2)
root2 = newton_method(f, f_prime, 0)
root3 = newton_method(f, f_prime, 2)
root4 = newton_method(f, f_prime, 4)

# Создаем массив значений x для построения графика
x = np.linspace(-5, 5, 1000)

# Строим график функции
plt.figure(figsize=(10, 6))
plt.plot(x, f(x))

# Отображаем корни на графике
plt.scatter([root1, root2, root3, root4], [0, 0, 0, 0], color='r', marker='o', s=50)

# Выбираем точку для построения касательной (например, root2)
x0 = root2
y0 = f(x0)
slope = f_prime(x0)

# Строим касательную
x_tan = np.linspace(x0 - 1, x0 + 1, 100)
y_tan = y0 + slope * (x_tan - x0)
plt.plot(x_tan, y_tan, '-', color='g', label='Касательная')

# Добавляем легенду
plt.legend(['y = (sin x) * ln(|x| + 0.01)', 'Корни функции', 'Касательная'])
plt.axhline(0, color='black', linestyle='--')
plt.axvline(0, color='black', linestyle='--')
# Настраиваем оси и отображаем график
plt.xlabel('x')
plt.ylabel('y')
plt.grid()
plt.show()