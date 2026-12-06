import sqlite3
import time
import numpy as np
import pandas as pd
import sqlalchemy
df = pd.DataFrame({
    'id': np.arange(1, 200_001),
    'type': np.random.choice(['click', 'view', 'purchase', 'login'], 200_000),
    's': np.random.uniform(10.0, 1000.0, 200_000).round(2),
})
bd = sqlalchemy.create_engine('sqlite:///6.db')

t0 = time.time()
df.to_sql('1', con=bd, index=False, if_exists='replace')
t1 = time.time()
print('Дефолтное время: ',t1-t0)

t0 = time.time()
df.to_sql('2', con=bd, index=False, if_exists='replace', method="multi", chunksize=200)
t1 = time.time()
print('multi время: ',t1-t0)

t0 = time.time()
db = sqlite3.connect('6.db')
cur = db.cursor()
cur.execute("DROP TABLE IF EXISTS t3")
cur.execute("CREATE TABLE t3 (id INTEGER, type TEXT, s REAL)")
cur.executemany("INSERT INTO t3 VALUES (?, ?, ?)", df.itertuples(index=False, name=None))
db.commit()
db.close()
t1 = time.time()
print('Нативное время: ', t1-t0)


t0 = time.time()
df.to_sql('3', con=bd, index=False, if_exists='append')
t1 = time.time()
print('Время append: ',t1-t0)
t0 = time.time()
df.to_sql('3', con=bd, index=False, if_exists='replace')
t1 = time.time()
print('Время replace: ',t1-t0)