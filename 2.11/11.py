import pandas as pd
import numpy as np
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent/'2.10'))
m2_7 = __import__('10')
df5 = m2_7.df4
bd = m2_7.bd
df5['revenue_segment'] = pd.cut(df5['revenue'], bins=[0,1000,5000,20000,np.inf],labels=['low','medium','high','vip'],right=False)
df5['status_ru'] = bd['status'].map({
    'new': 'новый',
    'paid': 'оплачен',
    'shipped': 'отправлен',
    'cancelled': 'отменен',
    'returned': 'возврат',}
)
df5['promo_used'] = bd['promo_code'] != 'NO_PROMO'
if __name__ == '__main__':
    print(df5[['revenue','revenue_segment','status_ru','promo_used']])
    print(bd[['status','promo_code']])