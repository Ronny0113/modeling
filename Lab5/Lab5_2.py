import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Определяем функцию
def func(x, z):
    return np.cos(z) + np.exp(np.sin(x))

# Определяем градиент функции
def grad(x, z):
    dfdx = np.cos(x) * np.exp(np.sin(x))
    dfdz = -np.sin(z)
    return np.array([dfdx, dfdz])

# Градиентный спуск с постоянной скоростью
def gradient_descent_const(x0, z0, learning_rate=0.01, num_iter=1000):
    x, z = x0, z0
    x_history = [x]
    z_history = [z]
    y_history = [func(x, z)]

    for i in range(num_iter):
        dx, dz = grad(x, z)
        x -= learning_rate * dx
        z -= learning_rate * dz
        x_history.append(x)
        z_history.append(z)
        y_history.append(func(x, z))

    return x_history, z_history, y_history

# Градиентный спуск с уменьшающейся скоростью
def gradient_descent_decr(x0, z0, learning_rate=1.0, decay_rate=0.99, num_iter=1000):
    x, z = x0, z0
    x_history = [x]
    z_history = [z]
    y_history = [func(x, z)]
    lr = learning_rate

    for i in range(num_iter):
        dx, dz = grad(x, z)
        x -= lr * dx
        z -= lr * dz
        x_history.append(x)
        z_history.append(z)
        y_history.append(func(x, z))
        lr *= decay_rate

    return x_history, z_history, y_history

# Построение поверхности и траектории спуска
def plot_surface_and_trajectory(x_history, z_history, y_history, title):
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')

    # Построение поверхности
    x = np.linspace(-5, 5, 100)
    z = np.linspace(-5, 5, 100)
    X, Z = np.meshgrid(x, z)
    Y = func(X, Z)
    ax.plot_surface(X, Z, Y, rstride=1, cstride=1, cmap='viridis', alpha=0.5)

    # Построение траектории спуска
    ax.plot(x_history, z_history, y_history, 'r-', lw=2, label='Trajectory')
    ax.set_xlabel('x')
    ax.set_ylabel('z')
    ax.set_zlabel('y')
    ax.set_title(title)
    ax.legend()
    plt.show()

# Начальное приближение
x0, z0 = 1.0, 1.0

# Градиентный спуск с постоянной скоростью
x_const, z_const, y_const = gradient_descent_const(x0, z0)
plot_surface_and_trajectory(x_const, z_const, y_const, 'Gradient Descent with Constant Learning Rate')

# Градиентный спуск с уменьшающейся скоростью
x_decr, z_decr, y_decr = gradient_descent_decr(x0, z0)