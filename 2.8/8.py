import pandas as pd
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent/'2.7'))
m2_7 = __import__('7')
df1 = m2_7.df1
bd = m2_7.bd
df2 = df1
df2 ['revenue_rank'] = df2['revenue'].rank(method= 'dense',ascending=False)
df2 ['order_date'] = bd['order_date']
df2 = df2.sort_values(by=['revenue','order_date'], ascending=[False,True])
if __name__ == '__main__':
    print(df2[['revenue','order_date']])