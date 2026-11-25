import time
import numpy as np
import scipy
cr = scipy.sparse.random(4000,4000,density=0.05,format='csr')
m = cr.toarray()
print('Обычная матрица занимает:',m.nbytes)
print('CSR занимает:',cr.data.nbytes + cr.indices.nbytes + cr.indptr.nbytes)
v = np.random.rand(4000)
t0 = time.time()
mm = m @ v
t1 = time.time()
print("Время матрицы на вектор:", t1-t0)
t0 = time.time()
mmm = cr @ v
t1 = time.time()
print("Время CSR на вектор:", t1-t0)