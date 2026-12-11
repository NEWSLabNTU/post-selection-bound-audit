set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$W/runtime/dense06_np1264" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$W/entry"
"$W/venv/bin/python" -B - <<'PY'
import json,hashlib,sqlite3,datetime
from pathlib import Path
import numpy as np
from shared_actions import actions
w=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203');o=w/'sample_densetnt_20261006_terminal_r2';db=o/'predictions.sqlite'
r=json.loads((o/'receipt.json').read_text());e=json.loads((o/'rehearsal.json').read_text())
index=next(json.loads(x) for x in (w/'native_v1/windows.jsonl').read_text().splitlines() if json.loads(x)['window_id']=='637f20cafde22ff8')
expected={k:(ids,out,inc) for k,ids,out,inc in actions(index,True)}
assert set(expected)=={'S0','D:1','R:1:0','O:1'}
c=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True);c.row_factory=sqlite3.Row
rows=c.execute('select * from predictions').fetchall();assert len(rows)==4
meta={x[0]:json.loads(x[1]) for x in c.execute('select key,value from metadata')}
assert meta['rehearsal'] is True
summary=[]
for x in rows:
 k=x['action']; ids,out,inc=expected.pop(k)
 assert x['model']=='densetnt' and x['seed']==20261006 and x['checkpoint_sha256']=='3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce'
 assert x['window_id']==index['window_id'] and x['sdc_id']==2406 and x['anchor']==20
 assert json.loads(x['consumed_ids'])==ids and x['outgoing']==out and x['incoming']==inc
 xy=np.frombuffer(x['xy60'],dtype='<f8').reshape(6,60,2);scores=np.frombuffer(x['scores'],dtype='<f8')
 assert scores.shape==(6,) and np.isfinite(xy).all() and np.isfinite(scores).all()
 assert x['top_index']==int(scores.argmax())
 evidence=next(y for y in e if y['action']==k)
 assert x['xy60']==np.asarray(evidence['xy60'],dtype='<f8').tobytes() and x['scores']==np.asarray(evidence['scores'],dtype='<f8').tobytes()
 assert evidence['consumed_ids']==ids and evidence['top_index']==x['top_index']
 summary.append(dict(action=k,outgoing=out,incoming=inc,top_index=x['top_index'],consumed_ids=ids,scores=scores.tolist(),xy_shape=list(xy.shape)))
assert not expected
c.close();h=hashlib.sha256(db.read_bytes()).hexdigest();assert h==r['prediction_sha256'] and db.stat().st_size==r['sqlite_bytes'] and r['predictions']==4
print(json.dumps(dict(result='PASS',time=datetime.datetime.now().astimezone().isoformat(),receipt=r,rows=summary,directory=str(o)),indent=2))
PY
