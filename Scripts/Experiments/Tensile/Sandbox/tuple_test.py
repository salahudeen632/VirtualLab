import numpy as np

x = tuple(round(value, 4) for value in np.linspace(-0.01,0.01,3))
y = tuple(int(value) for value in np.linspace(1,5,4))
print(x)
print(y)

min = min(1,2,4)
print(min)