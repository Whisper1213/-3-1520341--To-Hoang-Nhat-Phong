import numpy as np

m = np.random.randint(10,size = 36).reshape((6,6))
print(m)
print("Срез:")
print(m[1:4,0:3])
print("Главная диагональ:")
print(np.diagonal(m))
print("Узор:")
r, c = np.indices(m.shape)
m[(r+c)%2==1] = 0
print(m)