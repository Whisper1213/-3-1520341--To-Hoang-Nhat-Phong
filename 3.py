import sqlite3
import pandas as pd
import sqlalchemy
bd = sqlalchemy.create_engine('sqlite:///lab.db')
a = pd.DataFrame({
    'id':[1,2,3],
    'name':['Иван1','Иван2','Иван3'],
    'department':['Отдел1','Отдел2','Отдел3'],
    'salary':[1,2,3],
    'hire_date':['1111-01-01', '2222-02-02', '3333-03-03'],
})
a.to_sql('employees', con=bd, index=False, if_exists='replace')
aa = pd.read_sql_table('employees', con=bd)
print(aa)
aaa = pd.read_sql_query('select * from employees', con=bd)
print(aaa)