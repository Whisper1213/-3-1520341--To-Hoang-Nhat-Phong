from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent/'3.1'))
import pandas as pd
import data1
m = pd.DataFrame(data1.data)
print(m)
magg = m.agg(
    avg_salary=('salary', 'mean'),
    max_salary=('salary', 'max'),
    min_salary=('salary', 'min'),
)
m.to_hdf('hd1.h5', key='m', mode='w')
magg.to_hdf('hd1.h5', key='magg', mode='a')
a = pd.read_hdf('hd1.h5', 'magg')
print(a)
m.to_hdf('hd2.h5', key='m', mode='w', format='table',data_columns=True)
print("fixed:", Path('hd1.h5').stat().st_size)
print("table:", Path('hd2.h5').stat().st_size)
m1 = pd.read_hdf('hd2.h5', 'm',where='salary>1.1')
print(m1)
print('CSV: 176')
print("table:", Path('hd2.h5').stat().st_size)
