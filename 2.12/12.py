from email.policy import default

import pandas as pd
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent/'2.11'))
m2_7 = __import__('11')
df6 = m2_7.df5
bd = m2_7.bd
df6 ['priority'] = pd.Series('C',index=df6.index).case_when([
    ((bd['status'] == 'cancelled') | (bd['status'] == 'returned'),'archive'),
    ((df6['revenue'] >= 20000)& (bd['delivery_days'] <=3),'A'),
    (df6['revenue'] >= 5000,'B'),
    ]
)
print(df6[['revenue','priority']])
print(bd['status'])
df6['manager_email'] = bd['manager'].str.lower().str.replace(' ','.')+'@shop.ru'
print(df6[['manager_email']])
df6['final_comment'] = df6['client_clean'].astype(str)+':'+df6['priority'].astype(str)+','+df6['revenue_segment'].astype(str)
print(df6[['final_comment']])
df6.to_csv(Path(__file__).resolve().parent.parent/'orders_final.csv', encoding='utf-8')