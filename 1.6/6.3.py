import numpy as np
a = np.array([10, 20, 30, 40, 50, 60])
m = np.arange(12).reshape(3, 4)
print(a)
print(m)
print(a[::][::2])
print(m[[0,1,2],[1,3,0]])
print(m[[0,2]][:,[1,3]])