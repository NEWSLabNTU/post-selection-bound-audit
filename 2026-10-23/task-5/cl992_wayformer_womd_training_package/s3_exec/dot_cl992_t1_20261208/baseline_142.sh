#!/usr/bin/env bash
nvidia-smi
set -euo pipefail
date -Is
base=/tmp3/thsxw_wf/formal_v3_2
p=/tmp3/thsxw_wf/womd_v1
cd "$base"
printf '%s\n' "Read-only check of named training launcher, three prior configs, and declared identity inputs"
sha256sum -c <<'EOS'
efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884  /home/thsxw/wf_train/entry/entry_launcher.py
6bd4536d89f50b72e5f5052b103ac8956b2059294d95581dfd2f1f231217d2fe  configs/formal-s20261006-v1.json
0d9290bed72cbec7d29416a3c045fb565056639d83f94c0089e8bb5b1813830c  configs/formal-s20261007-v1.json
c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b  configs/formal-s20261008-v1.json
EOS
/usr/bin/python3 -I -S -B - <<'PY'
import json
from pathlib import Path
s=json.loads(Path('daemon_state.json').read_text())
for key, row in sorted(s.get('launch_records',{}).items()):
    if key in ('formal-s20261006-v1','formal-s20261007-v1','formal-s20261008-v1'):
        print('BASELINE_LAUNCH_RECORD', key, json.dumps({k:row[k] for k in ('config','config_sha256','seed','card','version') if k in row},sort_keys=True))
PY
printf '%s\n' BOUND_ENTRY_LAUNCHER
grep -nE 'other train_entry|mode =|child =|os.execve' /home/thsxw/wf_train/entry/entry_launcher.py
for seed in 20261006 20261007 20261008; do
  printf 'BEGIN_CONFIG_%s\n' "$seed"
  cat "configs/formal-s$seed-v1.json"
  printf '\nEND_CONFIG_%s\n' "$seed"
done
printf '%s\n' CL992_T1_BASELINES_OK
