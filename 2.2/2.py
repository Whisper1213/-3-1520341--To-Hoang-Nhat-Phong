from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))
import data
import pandas as pd
m = pd.DataFrame(data.data)
print(m)
print('Задание 1:')
print(m.loc[m['department'] == 'IT',['name','salary']])
print('Задание 2:')
print(m.iloc[:3,:2])
print('Задание 3:')
print(m.loc[m['salary'] > 70000,])
print('Задание 4:')
m['total_comp'] = m['salary'] + m['bonus'].fillna(0)
print(m)
print('Задание 5:')
m = m.drop(columns = ['hire_date'])
print(m)
