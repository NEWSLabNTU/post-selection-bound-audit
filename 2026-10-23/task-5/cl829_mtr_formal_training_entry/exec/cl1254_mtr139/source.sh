set -eu
date -Is
A=/var/tmp/thsxw_mtr_womd07_139_20261210
B=/var/tmp/thsxw_mtr_womd08_139_20261212
cd $A
W=shared/code/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work
M=shared/src/unitraj/models/mtr/MTR.py
sha256sum $M $W/mtr_adapter.py $W/entry.py
grep -nE '^class |def forward|self\..*encoder|self\..*decoder|obj_trajs_feature|map_feature|batch_cnt|valid_mask|num_of' $M
grep -nE 'def |self.model|forward|astype' $W/mtr_adapter.py | head -70
grep -nE 'def run_window|adapter.forward|tensor_sha|astype|kept_ids' $W/entry.py | head -36
/usr/bin/python3 -IB - <<'PY'
import json
a=json.load(open('config_s07_a0008.json'))
print(list(a)[:30])
PY
