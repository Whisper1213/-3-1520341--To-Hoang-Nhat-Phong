from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))
import data
import pandas as pd
series = pd.Series([1,2,3],index=['a','b','c'])
print(series)
m = pd.DataFrame(data.data)
print(m)
print("Первые")
print(m.head(1),"\n",series.head(1))
print("Последние")
print(m.tail(1),"\n",series.tail(1))
print("Статистика")
print(m.describe(),"\n",series.describe())
