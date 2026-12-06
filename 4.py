import sqlite3
import pandas as pd
import sqlalchemy
import time

bd = sqlalchemy.create_engine('sqlite:///Students.db')

t0 = time.time()
a = sqlalchemy.text('select * from Students where Student_name = :a').bindparams(a='Иван')
db = pd.read_sql_query(a, con=bd)
print(db)
mem = db.memory_usage(deep=True).sum()
t1 = time.time()
print('Время: ',t1-t0)
print('Память: ',mem)

tt0 = time.time()
b = pd.read_sql_table('Students', con=bd)
db1 = b[b['Student_name']=='Иван']
print(db1)
mem1 = b.memory_usage(deep=True).sum()
tt1 = time.time()
print('Время: ',tt1-tt0)
print('Память: ',mem1)