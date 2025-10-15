import numpy as np

# Генерация синтетических данных
np.random.seed(42)
n_samples = 1000
X = np.random.uniform(-5, 5, size=(n_samples, 2))
y_true = np.cos(X[:, 1]) + np.exp(np.sin(X[:, 0]))

# Разделение данных на обучающую и тестовую выборки
n_test = int(0.2 * n_samples)
indices = np.random.permutation(n_samples)
test_indices = indices[:n_test]
train_indices = indices[n_test:]

X_train, X_test = X[train_indices], X[test_indices]
y_train, y_test = y_true[train_indices], y_true[test_indices]

# Функция для вычисления среднеквадратичной ошибки (MSE)
def mse(y_true, y_pred):
    return np.mean((y_true - y_pred) ** 2)

# Функция для линейной регрессии с регуляризацией Ridge
def ridge_regression(X, y, lambda_val):
    n_features = X.shape[1]
    I = np.eye(n_features)
    w = np.linalg.solve(X.T @ X + lambda_val * I, X.T @ y)
    return w

# Функция для подбора lambda_min и lambda_max
def find_lambda_range(X_train, y_train, X_test, y_test, lambda_min=0.001, lambda_max=10, num_intervals=10, precision=0.001):
    best_lambda_min, best_lambda_max = lambda_min, lambda_max
    best_mse = float('inf')

    while (lambda_max - lambda_min) > precision:
        intervals = np.linspace(lambda_min, lambda_max, num_intervals)
        for i in range(num_intervals - 1):
            lambda_range = (intervals[i], intervals[i + 1])
            mse_range = []
            for lambda_val in np.linspace(lambda_range[0], lambda_range[1], 10):
                w = ridge_regression(X_train, y_train, lambda_val)
                y_pred = X_test @ w
                mse_range.append(mse(y_test, y_pred))
            interval_mse = min(mse_range)
            if interval_mse < best_mse:
                best_mse = interval_mse
                best_lambda_min, best_lambda_max = lambda_range

        lambda_min, lambda_max = best_lambda_min, best_lambda_max

    return best_lambda_min, best_lambda_max

# Подбор lambda_min и lambda_max
lambda_min, lambda_max = find_lambda_range(X_train, y_train, X_test, y_test)
print(f"Оптимальный диапазон lambda: [{lambda_min}, {lambda_max}]")
