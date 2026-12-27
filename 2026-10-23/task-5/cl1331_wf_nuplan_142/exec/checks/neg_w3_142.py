"""142, inside tmux, venv310 -I -B, CUDA_VISIBLE_DEVICES=''. W3 on the real runner, before return 08.
usage: neg_w3_142.py WALK_ROOT OUT.json
  a  permit whose prior digest of s20261007 has one character changed    -> exit 2, no access record
  b  right permit, an s20261008 stop is present                          -> exit 2, no access record
  c  rule between two chain steps: intact -> True, exit code 2 -> False, done digest changed -> False
Failed records are moved by retire.py, which is exercised here as well."""
import json, os, subprocess, sys
from pathlib import Path

root, out = Path(sys.argv[1]), Path(sys.argv[2])
os.umask(0o077)
sys.path.insert(0, str(root / 'service'))
sys.path.insert(1, str(root / 'code'))
import cards, phase142
name = 'send_s20261008'
r = cards.release()
res = {}


def attempt(prior, tell):
    pin = cards.transfer_permit('s20261008', prior, '0' * 63 + '1', r['transfer_limit_bytes']['s20261008'])
    cards.new(cards.EX / (name + '.card.json'), dict(stage='s20261008', phase=name, spec={}, permit_sha256=pin, project_pin=None, prior_pins=None))
    p = subprocess.run([sys.executable, '-I', '-B', str(root / 'service/phase142.py'), name], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    res[tell] = dict(exit=p.returncode, access=(root / (name + '.access.json')).exists(), done=(root / (name + '.done.json')).exists(),
                     reason=p.stdout.decode().splitlines()[0])
    q = subprocess.run([sys.executable, '-I', '-B', str(root / 'service/retire.py'), name, 'planned W3 refusal ' + tell], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    res[tell]['retired'] = q.stdout.decode().strip()


good = cards.pins(r, cards.ORDER)
bad = dict(good)
bad['s20261007'] = ('0' if good['s20261007'][0] != '0' else '1') + good['s20261007'][1:]
attempt(bad, 'a_prior_one_character')
stop = root / 's20261008.stop.json'
cards.new(stop, dict(status='STOP', phase='s20261008', note='planned W3 case'))
attempt(good, 'b_stop_present')
os.rename(stop, out.parent / 'planned_stop_s20261008.json')
fake = root / 'neg_w3_ex'
fake.mkdir(mode=0o700)
keep = phase142.EX
res['c_intact'] = phase142.passed('s20261007')
x = cards.load(keep / 's20261007.exit.json')
phase142.EX = fake
(fake / 's20261007.exit.json').write_text(json.dumps(dict(x, exit=2)))
res['c_exit_2'] = phase142.passed('s20261007')
(fake / 's20261007.exit.json').write_text(json.dumps(dict(x, done_sha256=bad['s20261007'])))
res['c_done_changed'] = phase142.passed('s20261007')
res['c_no_exit_record'] = phase142.passed('s20261008_absent')
cards.new(out, res)
print('JSON ' + json.dumps(res), flush=True)
