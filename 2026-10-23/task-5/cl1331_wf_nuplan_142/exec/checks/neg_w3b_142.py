"""142, walk root, tmux, venv310 -I -B. W3 on the real runner with the forward s20261007. No GPU use: every case ends before that.
usage: neg_w3b_142.py WALK_ROOT OUT.json
  a  permit whose prior digest of s20261006 has one character changed  -> exit 2, no access record
  b  right permit, an s20261007 stop is present                         -> exit 2, no access record
  c  rule between two chain steps: intact True, exit 2 False, done digest changed False, no exit record False
The records of the refused tries are moved into neg_w3b/, nothing is deleted."""
import json, os, subprocess, sys
from pathlib import Path

root, out = Path(sys.argv[1]), Path(sys.argv[2])
assert root.name.startswith('wf1206_walk_')
os.umask(0o077)
sys.path.insert(0, str(root / 'service'))
sys.path.insert(1, str(root / 'code'))
import cards, phase142
name, before = 's20261007', 's20261006'
r = cards.release()
res = {}
assert not any((root / (name + s)).exists() for s in ('.access.json', '.stop.json', '.done.json')) and not (cards.AUTH / (name + '.json')).exists()


def attempt(prior, tell):
    cards.compose(name, prior, local_history_done_sha256=cards.done_pin('receive_history'),
                  coordinator_clearance=r['coordinator_clearance'], minimum_free_MiB=r['minimum_free_MiB'])
    p = subprocess.run([sys.executable, '-I', '-B', str(root / 'service/phase142.py'), name], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       env=dict(os.environ, CUDA_VISIBLE_DEVICES=phase142.MIG, CUBLAS_WORKSPACE_CONFIG=':4096:8'))
    res[tell] = dict(exit=p.returncode, access=(root / (name + '.access.json')).exists(), done=(root / (name + '.done.json')).exists(),
                     reason=p.stdout.decode().splitlines()[0])
    box = out.parent / tell
    box.mkdir(mode=0o700)
    for q in [cards.AUTH / (name + '.json')] + sorted(cards.EX.glob(name + '.*')):
        os.rename(q, box / q.name)


good = cards.pins(r, cards.ORDER[:cards.ORDER.index(name)])
bad = dict(good)
bad[before] = ('0' if good[before][0] != '0' else '1') + good[before][1:]
attempt(bad, 'a_prior_one_character')
stop = root / (name + '.stop.json')
cards.new(stop, dict(status='STOP', phase=name, note='planned W3 case'))
attempt(good, 'b_stop_present')
os.rename(stop, out.parent / 'planned_stop_s20261007.json')
fake = out.parent / 'ex'
fake.mkdir(mode=0o700)
x = cards.load(phase142.EX / (before + '.exit.json'))
res['c_intact'] = phase142.passed(before)
phase142.EX = fake
(fake / (before + '.exit.json')).write_text(json.dumps(dict(x, exit=2)))
res['c_exit_2'] = phase142.passed(before)
(fake / (before + '.exit.json')).write_text(json.dumps(dict(x, done_sha256=bad[before])))
res['c_done_changed'] = phase142.passed(before)
res['c_no_exit_record'] = phase142.passed('s20261008')
res['left'] = sorted(p.name for p in root.glob(name + '*')) + sorted(p.name for p in cards.AUTH.glob(name + '*'))
cards.new(out, res)
print('LOG ' + json.dumps(res), flush=True)
