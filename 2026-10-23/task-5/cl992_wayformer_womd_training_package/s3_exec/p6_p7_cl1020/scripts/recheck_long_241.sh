# Read-only. Rehearsal 04 checked its output 400 s after the release went back, while the stand-in chain still had 5 of its segments to go (my wait limit).
# The same check code (class Scene, check_props.py, left()) as unpacked for run 04 is applied, unchanged, to the output after the chain has ended.
nvidia-smi --query-gpu=index,memory.used --format=csv
date '+%F %T %z'
R=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/rehearsal_cl1038_04
sha256sum $R/tree/code/cl1038_rehearsal/rehearse_cl1038.py $R/tree/code/cl1038_rehearsal/check_props.py $R/console.txt $R/run/long/RUNS.jsonl $R/run/long/waiter_s06_later/EXIT.json
CUDA_VISIBLE_DEVICES='' /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - $R <<'PY'
import ast, datetime, hashlib, json, sys, threading, time
from pathlib import Path
R = Path(sys.argv[1])
ROOT = R / 'run'
H = R / 'tree/code/cl1038_rehearsal'
sys.path[:0] = [str(H), str(R / 'tree/code/cl1038')]
import card_step as S
import check_props as C
text = (H / 'rehearse_cl1038.py').read_text()
ok, lock = [], threading.Lock()
for node in ast.parse(text).body:
    if getattr(node, 'name', None) in ('check', 'sha', 'wait', 'Scene', 'left'):
        exec(compile(ast.Module([node], []), 'rehearse_cl1038.py', 'exec'))
s = Scene.__new__(Scene)
s.r = ROOT / 'long'
s.w = s.r / 'waiter_s06_later'
s.release = s.r / 'RELEASE/RELEASE_P7_S06_LATER.json'
assert (s.w / 'EXIT.json').is_file(), 'the chain has not ended'
s.all_good('l', 0)
check('z_no_program_left', left() == [], str(left())[:600])
print('RECHECK %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)))
runs = sorted(s.runs(), key=lambda r: r['start'])
for a, b in zip(runs, runs[1:]):
    print('GAP %s ends -> %s starts: %.1f s' % (a['name'], b['name'], b['start'] - a['end']))
for e in s.events():
    if e['kind'] in ('segment_start', 'segment_end', 'done'):
        print('EVENT', json.dumps(e, sort_keys=True))
PY
echo "RC $?"
date '+%F %T %z'
