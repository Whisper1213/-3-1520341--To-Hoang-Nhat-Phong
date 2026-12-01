import pandas as pd
from pathlib import Path
import json
data = {
    'a': [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ],
    'b': [
        [11, 12, 13],
        [14, 15, 16],
        [17, 18, 19]
    ],
}
m = pd.DataFrame(data)
print(m)
m.to_json('rec.json', orient='records')
m.to_json('col.json', orient='columns')
m.to_json('ind.json', orient='index')
m.to_json('spl.json', orient='split')
print('records: ',Path("rec.json").stat().st_size)
print('columns: ',Path("col.json").stat().st_size)
print('index: ',Path("ind.json").stat().st_size)
print('split: ',Path("spl.json").stat().st_size)
with open('rec.json', 'r', encoding='utf-8') as f:
    bd = json.load(f)
bd = pd.json_normalize(bd)
print(bd)