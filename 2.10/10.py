import pandas as pd
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent/'2.9'))
m2_7 = __import__('9')
df4 = m2_7.df3
bd = m2_7.bd
df4['duplicate_group_flag'] = df4.duplicated(subset = ['client_clean', 'order_date', 'product_clean'])
if __name__ == '__main__':
    print(df4[['revenue','duplicate_group_flag', 'client_clean', 'order_date', 'product_clean']])
df4 = df4.drop_duplicates(subset=['client_clean', 'order_date', 'product_clean'],keep='first')
if __name__ == '__main__':
    print(df4[['revenue', 'duplicate_group_flag']])
df4['order_id']= bd['order_id']
df4 = df4.sort_values(by='order_id', ascending=True)
if __name__ == '__main__':
    print(df4[['order_id','revenue', 'duplicate_group_flag']])