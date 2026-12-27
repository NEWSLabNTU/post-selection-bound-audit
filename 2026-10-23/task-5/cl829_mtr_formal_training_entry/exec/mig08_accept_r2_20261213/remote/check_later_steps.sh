nvidia-smi --query-gpu=index,memory.used --format=csv
date -Is
echo "== old chain state folder (the launcher marker would be launch_called)"
ls -la --time-style=full-iso /tmp3/thsxw_mtr_formal/mtr0708_chain/state_08
test ! -e /tmp3/thsxw_mtr_formal/mtr0708_chain/state_08/launch_called && echo OLD_CHAIN_LAUNCHER_NEVER_CALLED
grep -c LAUNCH_CALL /tmp3/thsxw_mtr_formal/mtr0708_chain/state_08/chain.log
ls /tmp3/thsxw_mtr_formal/runs
echo "== later steps"
/usr/bin/python3 -I -S -B - <<'PYEOF'
"""Read-only: the paths that the acceptance program itself will use AFTER ref_c in real mode, against the installed configurations.
Covers resume comparison, native_a, native_b, native description, timing.
usage (142): python3 -I -S -B - < check_later_steps.py      (paths fixed; writes nothing)"""
import importlib.util
import json
from pathlib import Path

A = Path('/tmp3/thsxw_mtr_formal/mig08_acceptance_20261213')
A1 = Path('/tmp3/thsxw_mtr_formal/mig08_acceptance_20261206')
REFC = Path('/tmp3/thsxw_mtr_formal/mig08_accept_rehearsal_r2/refc_new/ref_c/s2_bound.json')
spec = importlib.util.spec_from_file_location('acc', str(A / 'tools/accept_mig08.py'))
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)
r = M.Run(A / 'state', 'real', None)
bad = 0


def row(name, ok, note=''):
    global bad
    bad += not ok
    print('PASS' if ok else 'FAIL', name, note)


val = lambda doc, k: doc['fields'][k]['value']
row('program root is the new folder', M.ROOT == A, str(M.ROOT))
for arm in ('ref_a', 'ref_b', 'native_a', 'native_b', 'timing_non_strict'):
    doc = json.loads((A / arm / 's2_bound.json').read_bytes())
    row('%s: folder the program reads = output folder of the configuration' % arm, str(r.runs(arm)) == val(doc, 'output_dir'), val(doc, 'output_dir'))
    row('%s: launcher, index file, registration, control folder exist' % arm, all(Path(p).exists() for p in (A / arm / 'entry/entry_launcher.py', val(doc, 'segment')['sample_indices_file']['path'], doc['mtr']['registration']['path'], Path(doc['mtr']['mount_status_path']).parent)))
    row('%s: lab-drive folder exists and lies in the new folder' % arm, Path(doc['mtr']['replica']['path']).is_dir() and doc['mtr']['replica']['path'].endswith('mig08_acceptance_20261213/' + arm), doc['mtr']['replica']['path'])
    row('%s: device is the MIG instance' % arm, val(doc, 'required_process_env')['CUDA_VISIBLE_DEVICES'] == M.MIG)
for arm in ('native_a', 'native_b', 'timing_non_strict'):
    row('%s: output folder still absent' % arm, not r.runs(arm).exists())
c = json.loads(REFC.read_bytes())
row('ref_c: attempt folder name the program compares = name prepare_c writes', Path(val(c, 'output_dir')).name == r.runs('ref_c').name and r.runs('ref_c').parent == A / 'ref_a/runs', str(r.runs('ref_c')))
row('compare program and its import folder exist', (A / 'tools/compare_acceptance.py').is_file() and (A / 'ref_a/entry').is_dir())
for n in ('parameter_names.json', 'timing_rank0.jsonl', 'step_log_rank0.jsonl'):
    f = sorted((A1 / 'ref_a/runs/cl829-nuplan-mig08-ref_a-a').glob('runs/*/' + n))
    row('a finished MIG arm of the first acceptance wrote %s where the program looks' % n, len(f) == 1, str([x.stat().st_size for x in f]))
f, = (A1 / 'ref_a/runs/cl829-nuplan-mig08-ref_a-a').glob('runs/*/timing_rank0.jsonl')
q = M.Run(A / 'state', 'real', None)
q.runs = lambda arm: A1 / 'ref_a/runs/cl829-nuplan-mig08-ref_a-a'
t = q.timing('native_a')
row('timing reader works on that file', 'error' not in t and t['rows'] > 0, json.dumps(t)[:300])
print('RESULT', 'PASS' if not bad else 'FAIL %d' % bad)
PYEOF
echo "== accept.log"; cut -c1-300 /tmp3/thsxw_mtr_formal/mig08_acceptance_20261213/state/accept.log
date -Is
