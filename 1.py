import pandas as pd
import numpy as np
import time
bd = pd.DataFrame({
    'a': np.random.choice(['a1', 'a2', 'a3', 'a4'], size=1_000_000),
    'b': np.random.choice(['b1', 'b2', 'b3', 'b4'], size=1_000_000),
    'c': np.random.choice(['c1', 'c2', 'c3', 'c4'], size=1_000_000),
})
print(bd.dtypes,':', bd.memory_usage(deep=True).sum()/1024)
bd_a = bd.convert_dtypes(dtype_backend='pyarrow')
print(bd_a.dtypes,':',bd_a.memory_usage(deep=True).sum()/1024)

t0 = time.time()
a = bd.groupby(['a']).count()
t1 = time.time()
print('Объект:',t1-t0)

t0 = time.time()
b = bd_a.groupby(['a']).count()
t1 = time.time()
print('Arrow:',t1-t0)