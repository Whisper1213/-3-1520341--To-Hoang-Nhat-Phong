import pandas as pd
import pyarrow as pa
import numpy as np

a = pd.Series([1,None,3,None,5], dtype="int64[pyarrow]")
b = pd.Series(['1',None,'3',None,'5'], dtype="string[pyarrow]")
b1 = pd.Series(['1',None,'3',None,'5'], dtype=pd.ArrowDtype(pa.string()))
print(b)
print(b1)

bd = pd.DataFrame({
    'a': np.random.choice(['a1', 'a2', 'a3', 'a4'], size=1_000_000),
    'b': np.random.choice(['b1', 'b2', 'b3', 'b4'], size=1_000_000),
    'c': np.random.choice(['c1', 'c2', 'c3', 'c4'], size=1_000_000),
})
bd.to_parquet('2.parquet',index=False)
db = pd.read_parquet('2.parquet',dtype_backend="pyarrow")
print(db)
print(db.dtypes)

bd1 = pd.DataFrame({
    'a': pd.Series([1,None,3,None,5], dtype="int64[pyarrow]"),
    'b':pd.Series(['1',None,'3',None,'5'], dtype="string[pyarrow]")
})
bd1.to_parquet('2!.parquet',index=False)
db1 = pd.read_parquet('2!.parquet',dtype_backend="pyarrow")
print(db1)
print(db1.dtypes)