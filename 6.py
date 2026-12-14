import pandas as pd
import pyarrow as pa
import numpy as np
import pyarrow.parquet
bd = pd.DataFrame({
    "order_id": np.arange(1, 300_001, dtype="int64"),
    "region": np.random.choice(["North", "South", "West", "East"], size=300_000),
    "order_date": pd.to_datetime("2023-01-01")+pd.to_timedelta(np.random.randint(1, 731,size=300_000),unit="D"),
    "amount": np.random.random(300_000)*1000,
    "customer": np.char.add("cust_", np.arange(1, 300_001).astype(str)),
})
bd['year'] = bd['order_date'].dt.year
print(bd)
a = pa.Table.from_pandas(bd)
##pa.parquet.write_to_dataset(a, "./sales_parquet",partition_cols=["region", "year"],)
db = pd.read_parquet("./sales_parquet", filters=[("region","==","North"), ("amount",">",500)])
db1 = pa.dataset.dataset("./sales_parquet", format="parquet",partitioning="hive")
print("До фильтра:", len(list(db1.get_fragments())))
print("После:", len(list(db1.get_fragments(filter=(pa.dataset.field("region") == "North")))))
db1 = db1.to_table(filter = (pa.dataset.field("region") == "North") & (pa.dataset.field("amount") > 500))
db1 = db1.to_pandas(types_mapper=pd.ArrowDtype)
print(len(db))
print(len(db1))