set -eu
date -Is
A=/var/tmp/thsxw_mtr_womd07_139_20261210
B=/var/tmp/thsxw_mtr_womd08_139_20261212
cd $A
W=shared/code/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work
M=shared/src/unitraj/models/mtr/MTR.py
sed -n '/class PointNetPolylineEncoder/,/return feature_result/p' shared/src/unitraj/models/mtr/MTR_utils.py | head -64
/usr/bin/python3 -IB - <<'PY'
import pathlib,hashlib,json
P=pathlib.Path
for s,base in [('07',P.cwd()),('08',P('/var/tmp/thsxw_mtr_womd08_139_20261212'))]:
 d=json.load(open(base/('config_s'+s+'_a000'+('8' if s=='07' else '4')+'.json')))['fields']
 print('BOUND',s,len(d['bound_source_sha256']['value']))
 for f,h in d['bound_source_sha256']['value'].items():
  if f.startswith('unitraj/models/mtr/') or f.endswith('.yaml'):
   p=P('shared/src')/f
   print('SOURCE',h,p)
PY
find "$A/runtime/bin" -maxdepth 1 -name python3.10 -type f -exec sha256sum {} +
find "$A/runtime/lib" "$A/shared/code" "$A/shared/repos" "$A/shared/src/unitraj/models/mtr" -type f \( -name '*.py' -o -name '*.so' -o -name '*.so.*' -o -name '*.pth' -o -name '*.pyc' \) -print0 | LC_ALL=C sort -z | xargs -0 sha256sum
