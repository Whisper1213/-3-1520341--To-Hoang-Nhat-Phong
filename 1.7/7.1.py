import numpy as np
m = np.memmap('big.dat',dtype=np.float32,shape=(50000,200),mode='w+')
razmer = m.nbytes
print(razmer, "bytes")
for i in range(50000):
    for j in range(200):
        m[i, j] = np.random.rand()
m.flush()
