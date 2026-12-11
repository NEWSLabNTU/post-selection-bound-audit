set -eu
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
"$PY" -I -B - <<'PYEOF'
import json
from pathlib import Path
T = Path('/mnt/evo/thsxw/cl436_a_dev35_02')
status = T/'run/run/STATUS.json'
if status.is_file() and status.resolve() == status:
    seeds = json.loads(status.read_bytes())['seeds']
    allowed = {'preflight','access','complete','failed','stopped','refused'}
    print(json.dumps({'reader_states':{s:{'state':seeds[s]['state'],'time':seeds[s]['time']}
                      for s in ('20261006','20261007','20261008')
                      if s in seeds and seeds[s]['state'] in allowed}},sort_keys=True))
else:
    print('reader_status_absent')
PYEOF
