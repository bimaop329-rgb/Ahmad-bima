import pyarrow.parquet as pq, json; from httpfile import *; from concurrent.futures import ThreadPoolExecutor
F=[f'data/test-{i:05d}-of-00008.parquet' for i in range(8)]+[f'data/train-{i:05d}-of-00431.parquet' for i in range(431)]
def one(f):
    try:
        h=RF(B+f); h.seek(max(0,h.n-(1<<18))); h.read(1<<18); p=pq.ParquetFile(h); c=[x for x in p.schema_arrow.names if x in('name','category','metadata')]; z=[p.metadata.row_group(i).num_rows for i in range(p.num_row_groups)]
        return [(f,i,r['name'],r.get('category'),r.get('metadata') or {},z) for i,r in enumerate(p.read(columns=c).to_pylist())]
    except Exception as e: return [(f,-1,repr(e)[:120],None,{},[])]
with ThreadPoolExecutor(32) as ex: R=[r for l in ex.map(one,F) for r in l]
json.dump(R,open('idx.json','w'),default=str); print(len(R), sum(r[1]<0 for r in R)); print(R[0])
