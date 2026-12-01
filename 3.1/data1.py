import pandas as pd
data = {
    'id': [1,2,3],
    'name': ['Иван', 'Иван2', 'Иван3'],
    'age':[18,19,20],
    'salary': [1.1, 2.2, 3.3],
    'department': ['IT', 'IT2', 'IT3'],
    'hiredate': pd.to_datetime(['1111-01-11', '2222-02-21', '3333-03-31']),
    'is_active': [True, False, True]
}