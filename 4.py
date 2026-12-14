import pandas as pd
import numpy as np
import pyarrow as pa
letters = list('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
d = []
for _ in range(200000):
    if np.random.rand() < 0.15:
        d.append(None)
    else:
        a = ''.join(np.random.choice(letters, size = np.random.randint(20, 50)))
        d.append(a)

bd = pd.DataFrame({
    'id': np.arange(1, 200_001),
    'category': np.random.choice(['A', 'B', 'C', 'D'], size=200_000),
    'description': d,
    'value': np.random.uniform(0, 10, size=200_000),
})
bd.to_csv('lab_data.csv',index=False)
bd1 = pd.read_csv("lab_data.csv")
bd2 = pd.read_csv("lab_data.csv", dtype_backend="pyarrow")
print("Обычный:")
print(bd1.dtypes)
print(bd1.memory_usage(deep=True).sum()/(1024*1024))
print("Pyarrow:")
print(bd2.dtypes)
print(bd2.memory_usage(deep=True).sum()/(1024*1024))

