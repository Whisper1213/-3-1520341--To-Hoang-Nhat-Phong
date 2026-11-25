import time
import numpy as np
import scipy
n = 2000
densities = [0.001, 0.005, 0.01, 0.05, 0.1, 0.2, 0.5, 1.0]
v = np.random.random(n)
fl = True
print(f"{'Плотность':<10} | {'Матрица (мс)':<12} | {'CSR (мс)':<12}")
for i in range(len(densities)):
    cr = scipy.sparse.random(n,n,density=densities[i],format='csr')
    A = cr.toarray()
    t0 = time.perf_counter()
    mm = A @ v
    t1 = time.perf_counter()
    tr0 = time.perf_counter()
    mmm = cr @ v
    tr1 = time.perf_counter()
    if ((tr1 - tr0) > (t1-t0)) and fl:
        fl = False
        print("Здесь CSR становится медленнее, чем обычная матрица")
    print(f'{densities[i]:<10} | {t1-t0:<12.10f} | {tr1-tr0:<12.10f}')