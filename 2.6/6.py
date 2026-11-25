from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))
import data
import pandas as pd
m = pd.DataFrame(data.data)
print(m)
print("Задание 1")
m['total_comp'] = m['salary'].fillna(0) + m['bonus'].fillna(0)
print(m.sort_values('total_comp', ascending=False).head(3))
print("Задание 2")
print(m.groupby('department').aggregate(avg_salary=('salary', 'mean'),avg_bonus=('bonus', 'mean')))
print("Задание 3")
m['bol_75']= m['salary']>75000
print(m.groupby('department').aggregate(sotr_bol_75=('bol_75', 'sum'),dolya = ('bol_75', 'mean')))
