import numpy as np
x = np.random.randn(1000)
print(np.sum(x>1))
x1 = x
x1[np.where(x1<0)] = 0
print("Все отрицательные элементы равны 0")
print(x1)
for i in range(1, len(x) - 1):
    if x[i-1] * x[i+1] < 0:
        x[i] = 0
print("Все элементы с соседями разных знаков:")
print(x)