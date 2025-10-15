import numpy as np
from sklearn.linear_model import Ridge
from sklearn.model_selection import train_test_split
from sklearn.model_selection import GridSearchCV

# Генерация синтетических данных
np.random.seed(42)
n_samples = 1000
X = np.random.uniform(-5, 5, size=(n_samples, 2))
y_true = np.cos(X[:, 1]) + np.exp(np.sin(X[:, 0]))

# Разделение данных на обучающую и тестовую выборки
X_train, X_test, y_train, y_test = train_test_split(X, y_true, test_size=0.2, random_state=42)

# Создание модели Ridge
ridge = Ridge()

# Определение диапазона значений lambda
lambda_range = np.logspace(-3, 2, 50)
param_grid = {'alpha': lambda_range}

# Поиск оптимального lambda с помощью GridSearchCV
grid_search = GridSearchCV(ridge, param_grid, cv=5, scoring='neg_mean_squared_error')
grid_search.fit(X_train, y_train)

# Вывод оптимального диапазона lambda
best_lambda_min = grid_search.best_params_['alpha']
best_lambda_max = grid_search.best_params_['beta']
print(f"Оптимальное значение lambda: {best_lambda_min}, {best_lambda_max}")