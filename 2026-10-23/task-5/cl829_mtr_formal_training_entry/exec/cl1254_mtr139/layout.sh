set -eu
date -Is
A=/var/tmp/thsxw_mtr_womd07_139_20261210
B=/var/tmp/thsxw_mtr_womd08_139_20261212
cd $A
W=shared/code/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work
M=shared/src/unitraj/models/mtr/MTR.py
sed -n '100,133p' "$W/entry.py"
sed -n '31,90p' "$W/mtr_adapter.py"
sed -n '162,210p;619,647p' "$M"
grep -n 'PointNet' "$M"
grep -nE '^(class|    def forward)|self\..*mlp' shared/src/unitraj/models/mtr/polyline_encoder.py || true
/usr/bin/python3 -IB - <<'PY'
import json
a=json.load(open('config_s07_a0008.json'))['fields']
print(list(a['bound_source_sha256']['value'])[:30])
print(a['method_yaml'],a['upstream_config_yaml'],a['required_process_env'])
PY
