# CL471 start, step 0 addition (ruling 9.1): is the budget backend on 142 the local one?  Read-only; constructing a backend does no IO.
nvidia-smi -L > /dev/null
date -Iseconds
W=/home/thsxw/wf_train
G=$W/configs/gate2b_s1_pin.json
echo "### shas"
sha256sum $G $W/tools/make_config.py $W/entry/entry_budget.py $W/entry/train_entry.py
echo "### gate config lines: $G"
grep -n -A2 '"ledger_endpoint"' $G
grep -n -A4 '"local_budget"' $G
echo "### generator lines: $W/tools/make_config.py"
grep -nE "'ledger_endpoint': None|'local_budget': \{" $W/tools/make_config.py
echo "### backend lines: $W/entry/entry_budget.py"
sed -n '484,489p' $W/entry/entry_budget.py | nl -ba -v484
sed -n '199,201p' $W/entry/entry_budget.py | nl -ba -v199
echo "### what the gate run really settled with: $W/logs/gate2b_s1_pin.out"
grep -n -o '"state": "LOCAL_SETTLED"' $W/logs/gate2b_s1_pin.out
echo "### backend chosen by the deployed code for that config"
/home/thsxw/cl464/venv310/bin/python -B - <<'PY'
import json
import sys
sys.path.insert(0, '/home/thsxw/wf_train/entry')
import entry_budget
doc = json.load(open('/home/thsxw/wf_train/configs/gate2b_s1_pin.json'))
v = {k: f.get('value') for k, f in doc['fields'].items()}
b = entry_budget.backend_for('train', v, v['output_dir'])
print('BACKEND class=%s ledger_endpoint=%r local_budget=%r' % (type(b).__name__, v['ledger_endpoint'], v['local_budget']))
PY
echo "END_BACKEND"
