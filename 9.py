import time
import pandas as pd
import dask.dataframe

t0 = time.time()
a = pd.read_parquet("7.parquet")
aa = a[a["a"] > 1_000_000].groupby("b").mean()
t1 = time.time()
print("Классика:")
print(aa)
print(t1-t0)
print(a.memory_usage(deep=True).sum() / (1024 ** 2),'MB')

t0 = time.time()
b = pd.read_parquet("7.parquet",dtype_backend="pyarrow")
bb = b[b["a"] > 1_000_000].groupby("b").mean()
t1 = time.time()
print("Pandas + PyArrow:")
print(bb)
print(t1-t0)
print(b.memory_usage(deep=True).sum() / (1024 ** 2),'MB')

t0 = time.time()
c = dask.dataframe.read_parquet("7.parquet", dtype_backend="pyarrow", blocksize="10MB")
cc = c[c["a"] > 1_000_000].groupby("b").mean().compute()
t1 = time.time()
print("Dask + PyArrow:")
print(cc)
print(t1-t0)
print(cc.memory_usage(deep=True).sum() / (1024 ** 2),'MB')