import sqlite3
import time
import numpy as np
import pandas as pd
import duckdb

df = pd.DataFrame({
    'id': np.arange(1, 200_001),
    'type': np.random.choice(['click', 'view', 'purchase', 'login'], 200_000),
    's': np.random.uniform(10.0, 1000.0, 200_000).round(2),
})

df.to_parquet("8.parquet", index=False)
t0 = time.time()
bd = duckdb.connect('8.parquet')
db = bd.execute("select type, count(*) from '8.parquet' group by type")
print(db.df())
t1 = time.time()
print('Время Duck',t1-t0)
print("Время pandas -> SQLite -> pandas = 0.5409560203552246")