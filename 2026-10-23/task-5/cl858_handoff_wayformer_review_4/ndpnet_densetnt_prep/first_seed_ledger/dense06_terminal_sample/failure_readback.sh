date -Is
python3 -B - <<'PY'
from pathlib import Path
import json,sqlite3
p=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/sample_densetnt_20261006_terminal')
r=dict(path=str(p),exists=p.exists(),files=[x.name for x in p.iterdir()] if p.exists() else [],database_exists=(p/'predictions.sqlite').exists())
if r['database_exists']:
 c=sqlite3.connect((p/'predictions.sqlite').as_uri()+'?mode=ro',uri=True);r['rows']=c.execute('select count(*) from predictions').fetchone()[0];c.close()
else:r['committed_rows']=0
print(json.dumps(r))
PY
