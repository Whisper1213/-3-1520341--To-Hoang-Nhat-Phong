import pandas as pd
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent/'2.8'))
m2_7 = __import__('8')
df2 = m2_7.df2
bd = m2_7.bd
df3 = df2
df3['order_date'] = pd.to_datetime(df3['order_date'])
df3['order_year'] = df3['order_date'].dt.year
df3['order_month'] = df3['order_date'].dt.month
df3['order_quarter'] = df3['order_date'].dt.quarter
df3['order_weekday'] = df3['order_date'].dt.day_name()
df3['is_weekend'] = df3['order_date'].dt.day_of_week >= 5
df3['delivery_date'] = pd.to_timedelta(bd['delivery_days'],unit='day')+pd.to_datetime(bd['order_date'])
df3['days_to_month_end'] = df3['order_date'].dt.days_in_month - df3['delivery_date'].dt.day
if __name__ == '__main__':
    print(df3[['order_date','order_year','order_month','order_quarter']])
    print(df3[['order_date','order_weekday','is_weekend']])
    print(df3[['delivery_date','order_date']])
    print(bd['delivery_days'])
    print(df3[['days_to_month_end','delivery_date']])






