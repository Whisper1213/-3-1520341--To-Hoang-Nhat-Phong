import sqlite3
import numpy as np
import pandas as pd
import time

bd = sqlite3.connect('7.db')
cur = bd.cursor()
cur.execute("DROP INDEX IF EXISTS ss")
cur.execute(" DROP TABLE IF EXISTS t")
cur.execute("create table t (id integer primary key autoincrement, s integer not null, type text not null)")
df = pd.DataFrame({
    's': np.random.randint(1, 10, 100),
    'type': np.random.choice(['click', 'view', 'purchase', 'login'], 100),
})
cur.executemany("insert into t (s, type) VALUES (?, ?);",df.itertuples(index=False, name=None))
bd.commit()
t0 = time.time()
a = pd.read_sql('select * from t where s = 9', bd)
print(a)
t1 = time.time()
print('Время без индекса',t1-t0)

t0 = time.time()
cur.execute("create index ss on t (s)")
bd.commit()
a = pd.read_sql('select * from t where s = 9', bd)
print(a)
t1 = time.time()
print('Время с индексом',t1-t0)
bd.close()