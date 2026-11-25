from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))
import data
import pandas as pd
m = pd.DataFrame(data.data)
print(m)
print('Задание 1:')
print(m.isna().sum())
print('Задание 2:')
m ['salary']= m['salary'].fillna(m.groupby('department')['salary'].transform('mean')+1)
print(m[['name','salary']])
print('Задание 3:')
m ['bonus'] = m['bonus'].fillna(0)
print(m)
print('Задание 4:')
m = m.dropna(subset=['salary'])
print(m)