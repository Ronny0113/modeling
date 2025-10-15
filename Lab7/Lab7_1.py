import numpy as np


# Целевая функция
def f(x, z):
    return np.cos(z) + np.exp(np.sin(x))


# Шаг 1: Инициализация
x0 = np.array([0.5, 0.5])  # Начальные значения переменных
alpha = 1.0  # Коэффициент отражения
beta = 2.0  # Коэффициент расширения
gamma = 0.5  # Коэффициент сжатия
delta = 0.5  # Коэффициент сокращения
tol = 1e-6  # Критерий останова

# Шаг 2: Создание симплекса
x1 = x0 + np.array([0.1, 0])
x2 = x0 + np.array([0, 0.1])
simplex = np.array([x0, x1, x2])

# Шаг 3: Вычисление значений целевой функции в вершинах симплекса
f_simplex = np.array([f(x, z) for x, z in simplex])

# Шаг 4: Итерационный процесс
while True:
    # Шаг 5: Сортировка вершин симплекса
    order = np.argsort(f_simplex)
    simplex = simplex[order]
    f_simplex = f_simplex[order]

    # Шаг 6: Вычисление центра тяжести
    x_bar = np.mean(simplex[:-1], axis=0)

    # Шаг 7: Отражение
    x_r = x_bar + alpha * (x_bar - simplex[-1])
    f_r = f(x_r[0], x_r[1])
    if f_simplex[0] <= f_r < f_simplex[-2]:
        simplex[-1] = x_r
        f_simplex[-1] = f_r
        continue

    # Шаг 8: Расширение
    if f_r < f_simplex[0]:
        x_e = x_bar + beta * (x_r - x_bar)
        f_e = f(x_e[0], x_e[1])
        if f_e < f_r:
            simplex[-1] = x_e
            f_simplex[-1] = f_e
            continue
        else:
            simplex[-1] = x_r
            f_simplex[-1] = f_r
            continue

    # Шаг 9: Сжатие или сокращение
    if f_r >= f_simplex[-2]:
        if f_r < f_simplex[-1]:
            x_c = x_bar + gamma * (x_r - x_bar)
        else:
            x_c = x_bar + gamma * (simplex[-1] - x_bar)
        f_c = f(x_c[0], x_c[1])
        if f_c < f_simplex[-1]:
            simplex[-1] = x_c
            f_simplex[-1] = f_c
            continue
        else:
            simplex = simplex[:-1]
            simplex = np.concatenate((simplex, [simplex[-1] - delta * (simplex[0] - simplex[-1])]), axis=0)
            f_simplex = np.concatenate((f_simplex[:-1], [f(simplex[-1][0], simplex[-1][1])]))

    # Проверка критерия останова
    if np.max(np.abs(simplex - np.mean(simplex, axis=0))) < tol:
        break

    # Вывод результатов
print(f"Оптимальное значение x: {simplex[0][0]}")
print(f"Оптимальное значение z: {simplex[0][1]}")
print(f"Оптимальное значение функции: {f(simplex[0][0], simplex[0][1])}")