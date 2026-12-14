import pandas as pd
import pyarrow as pa

bd = pd.read_csv("lab_data.csv",dtype_backend = 'pyarrow')
db = pa.Table.from_pandas(bd)
print(db.schema)
print('Строк:',db.num_rows)

filtr = db.filter((pa.compute.field("value") > 0)&(pa.compute.field("category") != 'D'))
agg = filtr.group_by('category').aggregate([('value','mean')])
print(agg)
a = agg.to_pandas(types_mapper=pd.ArrowDtype)
print(a)
print(a.dtypes)