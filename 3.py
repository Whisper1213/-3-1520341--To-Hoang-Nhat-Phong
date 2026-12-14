import pandas as pd
import pyarrow as pa
import time

t0  = time.time()
a = pa.table({
    "int": pa.array([1, 2, 3], type=pa.int64()),
    "string": pa.array(['1', '2', '3'], type=pa.string()),
    "timestamp": pa.array([t0, t0 +1, t0 + 2], type=pa.timestamp('us')),
    "bool": pa.array([True, False, True], type=pa.bool_()),
})

p = a.to_pandas(types_mapper=pd.ArrowDtype)
p1 = a.to_pandas()
print(p)
print(p.dtypes)
print(p1)
print(p1.dtypes)

buf = pa.BufferOutputStream()
with pa.ipc.new_stream(buf, a.schema) as q:
    q.write_table(a)

with pa.ipc.open_stream(buf.getvalue()) as q:
     r = q.read_all().to_pandas(types_mapper=pd.ArrowDtype)

print(r)