"""PC. Walk root walk_03 for the traced forward: release with line 30000, programs, history leg. On 142 the leg runs receive_history
alone, not the chain, so no forward can start untraced. usage: python trace_setup.py (after setup_walk.py walk03)"""
import json, sys
from pathlib import Path
EXEC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(EXEC / 'prog'))
import pump
box = EXEC / 'walk/walk03'
rel = json.loads((box / 'release.json').read_text())
assert rel['kind'] == 'WALK' and rel['truth_join'] is False
rel['minimum_free_MiB'] = 30000
cfg = json.loads((box / 'pump_r2.json').read_text())
cfg['release'] = str(box / 'release_r3.json')
for name, obj in (('release_r3.json', rel), ('pump_r3.json', cfg)):
    with open(box / name, 'xb') as f:
        f.write((json.dumps(obj, sort_keys=True, separators=(',', ':')) + '\n').encode())


class One(pump.Pump):
    def tmux(self, host, name, words):
        return super().tmux(host, name, words.replace('phase142.py chain', 'phase142.py receive_history'))


P = One(box / 'pump_r3.json')
assert P.c['root'] == {'142': '/tmp3/thsxw_wf/wf1206_walk_03', '241': '/home/thsxw/wf_nuplan_7b_walk_03'}
m = P.mounts()
print('mounts', m, flush=True)
assert set(m.values()) == {'up'}
P.deploy('142')
P.deploy('241')
ok = P.leg('project')
print('history leg', ok)
sys.exit(0 if ok else 2)
