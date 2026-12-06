import sqlite3
import time
import numpy as np
import pandas as pd
import sqlalchemy
bd = sqlalchemy.create_engine('sqlite:///9.db')
a = pd.DataFrame({
    'id':[1,2,3],
    'name':['Иван1','Иван2','Иван3'],
    'department':['Отдел1','Отдел2','Отдел3'],
    'salary':[1,2,3],
    'hire_date':['1111-01-01', '2222-02-02', '3333-03-03'],
    'sss':[1,2,3]
})
a.to_sql('employees', con=bd, index=False, if_exists='replace')
db = pd.read_sql_query('select id,name,department, salary, hire_date from employees where salary > 1', con=bd)
print(db)
db['Категория_зарплаты'] = np.where(db['salary'] > 2, 'SUPER', 'Norm')
db.to_sql('employeesX', con=bd, index=False, if_exists='replace')
print("Итог: ")
print(db)