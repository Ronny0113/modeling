import numpy as np


def f(x, y):
    return y ** 2 * np.exp(-x)


def nelder_mead(f, initial_simplex, tol=1e-6, max_iter=1000):
    alpha = 1
    beta = 0.5
    gamma = 2
    delta = 0.5

    n = len(initial_simplex[0]) - 1
    simplex = np.array(initial_simplex)

    for i in range(max_iter):
        values = [f(*point) for point in simplex]
        best_index = np.argmin(values)
        worst_index = np.argmax(values)

        centroid = np.mean([simplex[j] for j in range(n + 1) if j != worst_index], axis=0)
        reflection = centroid + alpha * (centroid - simplex[worst_index])

        if f(*reflection) < f(*simplex[best_index]):
            expansion = centroid + gamma * (reflection - centroid)
            if f(*expansion) < f(*reflection):
                simplex[worst_index] = expansion
            else:
                simplex[worst_index] = reflection
        else:
            if f(*reflection) < f(*simplex[worst_index]):
                simplex[worst_index] = reflection
            else:
                contraction = centroid + beta * (simplex[worst_index] - centroid)
                if f(*contraction) < f(*simplex[worst_index]):
                    simplex[worst_index] = contraction
                else:
                    for j in range(len(simplex)):
                        if j != best_index:
                            simplex[j] = simplex[best_index] + delta * (simplex[j] - simplex[best_index])

        if np.max(np.abs(simplex - simplex[best_index])) < tol:
            break

    best_point = simplex[np.argmin([f(*point) for point in simplex])]
    return best_point, f(*best_point)


initial_simplex = [[0, 2], [1, -2], [0, 1]]
best_point, min_value = nelder_mead(f, initial_simplex)
print("Лучшая точка:", best_point)
print("Минимальное значение:", min_value)