import numpy as np

m = np.memmap('big.dat',dtype=np.float32,shape=(50000,200),mode='r')
mi = 2
ma = -1
s = 0
shet = 40000000
for i in range(50000):
    a = m[i]
    if a.min()<mi:
        mi = a.min()
    if a.max()>ma:
        ma = a.max()
    s += a.sum()
print("Минимальное: ",mi)
print("Максимальное: ",ma)
print("Среднее:",s/shet)