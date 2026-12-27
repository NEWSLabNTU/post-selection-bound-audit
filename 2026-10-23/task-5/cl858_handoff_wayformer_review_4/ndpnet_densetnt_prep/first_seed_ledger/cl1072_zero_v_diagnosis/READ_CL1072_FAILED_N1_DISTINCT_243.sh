nvidia-smi --query-gpu=index,memory.free --format=csv,noheader,nounits
set -eu
CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 python3 -B - <<'PY'
from pathlib import Path
import sqlite3, collections, json
p=Path('/home/thsxw/ndpnet_noise_CL1017_33_a01/s06/zero/0001/N1_0.sqlite')
c=sqlite3.connect(p.as_uri()+'?mode=ro',uri=True,timeout=3)
try:
 c.execute('PRAGMA query_only=ON')
 rows=c.execute('SELECT top_index,xy30,scores FROM rows').fetchall()
 assert len(rows)==899,(len(rows),899)
 assert all(type(t) is int and type(x) is bytes and type(s) is bytes and len(x)==2880 and len(s)==48 for t,x,s in rows)
 def counts(xs):
  c=collections.Counter(xs)
  return dict(distinct=len(c),frequency_to_patterns=dict(sorted(collections.Counter(c.values()).items())),most_common_rows=max(c.values()))
 print('CL1072_FAILED_N1_DISTINCT',json.dumps(dict(row_count=len(rows),joint=counts(rows),top=counts(t for t,x,s in rows),xy=counts(x for t,x,s in rows),score=counts(s for t,x,s in rows)),sort_keys=True))
finally:c.close()
PY
