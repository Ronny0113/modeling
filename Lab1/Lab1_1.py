import numpy as np
import matplotlib.pyplot as plt

y = np.linspace(-10, 10, 100)

x = (np.sin(y) * np.log(np.abs(y) + 0.01))

plt.plot(y, x)
plt.xlabel('y')
plt.ylabel('x')
plt.title('График функции')
plt.grid(True)
plt.show()