from pathlib import Path
import time
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent/'3.1'))
sys.path.append(str(Path(__file__).resolve().parent.parent/'3.2'))
import pandas as pd
import data1
m = pd.DataFrame(data1.data)
print(m)
m.to_parquet('sn.parquet', compression='snappy', engine='pyarrow')
m.to_parquet('gz.parquet', compression='gzip', engine='pyarrow')
m.to_parquet('br.parquet', compression='brotli', engine='pyarrow')
print('CSV: 176')
print('snappy: ',Path("sn.parquet").stat().st_size)
print('gzip: ',Path("gz.parquet").stat().st_size)
print('brotli: ',Path("br.parquet").stat().st_size)
st = time.time()
cs = pd.read_csv(str(Path(__file__).resolve().parent.parent/ '3.2' / '1.1.csv'))
print('Время csv:', time.time() - st)
st1 = time.time()
a = pd.read_parquet('sn.parquet')
print('Время parquet:', time.time() - st1)
b = pd.read_parquet('gz.parquet', columns=['hiredate','is_active','name'])
print(b)
print(a.dtypes)