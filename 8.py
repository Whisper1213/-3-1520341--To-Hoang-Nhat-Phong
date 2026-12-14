import time
import pandas as pd
import modin.config

modin.config.Engine.put("dask")
modin.config.CpuCount.put(1)
modin.config.Memory.put(1024 * 1024 * 1024)

import modin.pandas as mpd

if __name__ == "__main__":
    t0 = time.perf_counter()
    a = pd.read_parquet('7.parquet')
    a = a[a['a'] > 2_000_000].groupby('b').mean()
    t1 = time.perf_counter()
    print(a)
    print(t1- t0)

    t0 = time.perf_counter()
    b = mpd.read_parquet('7.parquet')
    b = b[b['a'] > 2_000_000].groupby('b').mean()
    t1 = time.perf_counter()
    print(b)
    print(t1- t0)
