import numpy as np
import pandas as pd
import dask.dataframe
import time
a = pd.DataFrame({
    'a': np.arange(1,5_000_001,dtype="int64"),
    'b': np.random.choice(['a','b','c'],size=5_000_000),
})
a.to_parquet('7.parquet')
bd = dask.dataframe.read_parquet('7.parquet', blocksize = '10MB')
filtr = bd[bd['a']>2_000_000].groupby('b').count()
t0 = time.time()
filtr = filtr.compute()
t1= time.time()
print('Dask')
print(filtr)
print(t1 - t0)
print('pandas')
t0 = time.time()
db = pd.read_parquet('7.parquet')
db = db[db['a']>2_000_000].groupby('b').count()
t1= time.time()
print(db)
print(t1 - t0)