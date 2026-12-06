import numpy as np
import pandas as pd
import sqlalchemy
import time
import tracemalloc
bd = sqlalchemy.create_engine('sqlite:///events.db')
"""df = pd.DataFrame({
    'event_id': np.arange(1, 2_000_001),
    'type': np.random.choice(['click', 'view', 'purchase', 'login'], 2_000_000),
    's': np.random.uniform(10.0, 1000.0, 2_000_000).round(2)
})
df.to_sql('events', con=bd, if_exists='replace', index=False, chunksize=500_000)
del df"""

tracemalloc.start()
t0 = time.time()
a = pd.read_sql("select * from events", con=bd)
db1 = a.groupby('type')['s'].agg(['count'])
t1 = time.time()
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
del a
print("Время агрегации вне SQL ")
print('Время: ',t1-t0)
print('Память: ',peak/1024)
tracemalloc.start()
tt0 = time.time()
b = pd.read_sql("select type, count(s) as count from events group by type", con=bd)
tt1 = time.time()
_, peakk = tracemalloc.get_traced_memory()
tracemalloc.stop()
del b
print("Время агрегации внутри SQL")
print('Время: ',tt1-tt0)
print('Память: ',peakk/1024)
print("Чтение по частям")
db = pd.read_sql("select * from events", con=bd, chunksize=100_000)
c = [chunk.groupby('type')['s'].agg(['count']) for chunk in db]
dbb = pd.concat(c).groupby('type').sum()
print(dbb)