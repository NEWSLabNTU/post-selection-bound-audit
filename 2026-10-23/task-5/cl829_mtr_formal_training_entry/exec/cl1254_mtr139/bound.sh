set -eu
date -Is
A=/var/tmp/thsxw_mtr_womd07_139_20261210
B=/var/tmp/thsxw_mtr_womd08_139_20261212
cd $A
W=shared/code/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work
M=shared/src/unitraj/models/mtr/MTR.py
sha256sum full_inputs/BUILD_RECEIPT.json full_inputs/INPUT.json full_inputs/SELECTION.json runtime/bin/python run_s07.sh "$B/run_s08_139_r2.sh"
sed -n '115,139p' "$W/entry.py"
grep -nE 'bound_source|chain|check_route' shared/entry_evo/mtr_runtime.py | head -25
/usr/bin/python3 -IB - <<'PY'
import json,pathlib
for f,h in json.load(open('config_s07_a0008.json'))['fields']['bound_source_sha256']['value'].items():
 p=pathlib.Path('shared/src')/f
 if p.is_file():print('PIN',h,p.resolve())
PY
