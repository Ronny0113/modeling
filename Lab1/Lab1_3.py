import numpy as np
import matplotlib.pyplot as plt


# Задаем функцию и интервал
def custom_func(y):
    return np.sin(y) * np.log(np.abs(y) + 0.01)


x = np.linspace(-5, 5, 1000)

y = custom_func(x)

# Аналитическое решение производной
x_prime_analytical = np.cos(x) * np.log(np.abs(x) + 0.01) + np.sin(x) * 1 / (np.abs(x) + 0.01) * np.sign(x)

# Разные шаги для вычисления производных
hs = [1, 0.1, 0.01, 0.001, 0.0001]

errors = []
for h in hs:
    # Численное решение центральной производной
    x_prime_central = (custom_func(x + h) - custom_func(x - h)) / (2 * h)

    # Оценка погрешности
    error = np.abs(x_prime_analytical - x_prime_central)
    errors.append(error)

# Построение зависимости погрешностей от координаты
plt.figure(figsize=(12, 8))
for i, h in enumerate(hs):
    plt.plot(x, errors[i], label=f'h = {h}')
plt.xlabel('y')
plt.ylabel('Погрешность')
plt.title('Зависимость погрешности вычисления центральной производной от координаты')
plt.legend()
plt.grid()
plt.show()