from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent/'3.1'))
import pandas as pd
import data1
m = pd.DataFrame(data1.data)
print(m)
m.to_csv('1.1.csv')
m.to_csv('1.2.csv', index=False)
a = pd.read_csv('1.1.csv')
print(a.dtypes)
b = pd.read_csv('1.2.csv')
print(b.dtypes)
print('C индексами: ',Path("1.1.csv").stat().st_size)
print('Без: ',Path("1.2.csv").stat().st_size)
bd = pd.read_csv(
    '1.1.csv',
    usecols=['id', 'name', 'age', 'salary', 'department', 'hiredate', 'is_active'],
    dtype = {
        'id': 'int32',
        'name': 'string',
        'age': 'int32',
        'salary': 'float32',
        'department': 'category',
        'is_active': 'bool'
    },
    parse_dates=['hiredate']
)
