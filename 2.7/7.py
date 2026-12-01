from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))
import pandas as pd
bd = pd.read_csv("../orders.csv")
df1 = pd.DataFrame({
    'client_clean': bd['client'].astype(str).str.strip().str.title(),
    'city_clean': bd['city'].astype(str).str.strip().str.title(),
    'category_clean': bd['category'].astype(str).str.strip().str.lower(),
    'product_clean': bd['product'].astype(str).str.strip().str.upper(),
    'revenue':(bd['qty']*bd['price']*(1-bd['discount'])).round(2)
})
if __name__ == '__main__':
    print(df1)