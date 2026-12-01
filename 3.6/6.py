import time
from pathlib import Path
import sys
import pandas as pd
sys.path.append(str(Path(__file__).resolve().parent.parent / '3.1'))
import data1
m = pd.DataFrame(data1.data)
formats = {
    'CSV': {
        'file': 'm.csv',
        'write': lambda d, f: d.to_csv(f, index=False),
        'read': lambda f: pd.read_csv(f)
    },
    'JSON (records)': {
        'file': 'm.json',
        'write': lambda d, f: d.to_json(f, orient='records'),
        'read': lambda f: pd.read_json(f, orient='records')
    },
    'Parquet (snappy)': {
        'file': 'm.parquet',
        'write': lambda d, f: d.to_parquet(f, compression='snappy', engine='pyarrow'),
        'read': lambda f: pd.read_parquet(f)
    },
    'HDF5 (fixed)': {
        'file': 'm.h5',
        'write': lambda d, f: d.to_hdf(f, key='data', mode='w', format='fixed'),
        'read': lambda f: pd.read_hdf(f, key='data')
    }
}

results = []

for fmt_name, ops in formats.items():
    file_path = Path(ops['file'])

    t0 = time.time()
    ops['write'](m, file_path)
    write_time = time.time() - t0

    t0 = time.time()
    _ = ops['read'](file_path)
    read_time = time.time() - t0

    size_kb = file_path.stat().st_size / 1024

    results.append({
        'Формат': fmt_name,
        'Размер (КБ)': round(size_kb, 2),
        'Время записи (сек)': round(write_time, 4),
        'Время чтения (сек)': round(read_time, 4)
    })

report_df = pd.DataFrame(results)
print(report_df.to_string(index=False))
print('какой формат выбрать для аналитики?','Parquet ')
print('Для обмена данными?','Обмен небольшими данными: CSV, а стандарт JSON')
print('Для научных расчётов?','HDF5')
