import time as t
import numpy as np
mc = np.array(np.random.randint(0,10,size=(3000,3000)),order='C')
mf = np.asfortranarray(mc)
print("C-order")
scr = 0
t0 = t.time()
for i in range(3000):
    for j in range(3000):
        scr += mc[i,j]
t1 = t.time()
print(scr)
print(f"Время подсчета по строкам: {t1-t0:.2f}")
scc = 0
t0 = t.time()
for i in range(3000):
    for j in range(3000):
        scc += mc[j,i]
t1 = t.time()
print(scc)
print(f"Время подсчета по столбцам: {t1-t0:.2f}")
print("F-order")
scr = 0
t0 = t.time()
for i in range(3000):
    for j in range(3000):
        scr += mf[i,j]
t1 = t.time()
print(scr)
print(f"Время подсчета по строкам: {t1-t0:.2f}")
scc = 0
t0 = t.time()
for i in range(3000):
    for j in range(3000):
        scc += mf[j,i]
t1 = t.time()
print(scc)
print(f"Время подсчета по столбцам: {t1-t0:.2f}")