from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))
import data
import pandas as pd
m = pd.DataFrame(data.data)
print(m)
print('Задание 1:')
print(m.groupby('department')['salary'].mean())
print('Задание 2:')
print(m.groupby('department').aggregate(avg_salary=('salary', 'mean'),max_bonus=('bonus', 'max'),sotr = ('name', 'count')))
print('Задание 3:')
print(m.groupby('department')['salary'].mean())
print('Задание 4:')
print(m.groupby('department')['salary'].mean().sort_values(ascending=False))