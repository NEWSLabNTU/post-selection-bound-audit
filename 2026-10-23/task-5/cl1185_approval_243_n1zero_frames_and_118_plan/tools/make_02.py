"""CL1185: derives config_N1_02.json, arm243_n1_02.sh and again243_n1_02.sh from the delivered CL1180 files by exact, single replacements.
Nothing else changes: no wait for the Wayformer subset starter; the arming script also reads the card trial's result. Writes new files only.
Usage: python -B make_02.py <CL1180 package folder> <new output folder>"""
import difflib, hashlib, sys
from pathlib import Path

src, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir()
WANT = {'code/config_N1.json': 'b6c1351b10b0ad3ec1a2592309ae572399566988be9ec7340edf5cd59c7fa948', 'scripts/arm243_n1_01.sh': 'dad1950a0ddbb4d5be1a3a08ed6431355b7ec09c89997341f6efec59f4a7786f', 'scripts/again243_n1_01.sh': None}
sha = lambda b: hashlib.sha256(b).hexdigest()


def read(name):
    b = (src / name).read_bytes(); got = sha(b); print('INPUT', name, got, 'expected', WANT[name] or '(printed only)')
    if WANT[name] and got != WANT[name]: raise SystemExit('STOP input digest')
    if b'\r' in b: raise SystemExit('STOP carriage return')
    return b.decode('utf-8')


def once(text, old, new, n=1):
    if text.count(old) != n: raise SystemExit(f'STOP {old[:60]!r} found {text.count(old)} times, expected {n}')
    return text.replace(old, new)


def write(name, old, new):
    b = new.encode('utf-8')
    with (out / name).open('xb') as f: f.write(b)
    d = list(difflib.unified_diff(old.splitlines(), new.splitlines(), 'delivered', name, lineterm='', n=0)); print('OUTPUT', name, sha(b), 'bytes', len(b)); print('\n'.join(x[:700] for x in d)); return sha(b)


c = read('code/config_N1.json'); cfg = write('config_N1_02.json', c, once(c, '"other_starter": "start60.py"', '"other_starter": "CL1185_waits_for_no_other_starter"'))
pin = f'echo "{cfg}  $J/code/config_N1_02.json" | sha256sum -c --quiet || {{ echo "REFUSED: config_N1_02.json is not the approved one"; exit 1; }}\n'

a = read('scripts/arm243_n1_01.sh')
n = once(a, 'runner.py $J/code/config_N1.json', 'runner.py $J/code/config_N1_02.json', 2)
n = once(n, 'if tmux has-session -t "=cl1180_n1"', pin + 'if tmux has-session -t "=cl1180_n1"')
trial = """python3 -B - $J/trial/card_two.json <<'PY'
import json, sys
d = json.load(open(sys.argv[1])); g = d['gate']; print('TRIAL_READING rows', d['rows'], 'expected', d['expected_rows'], 'exit', d['exit'], json.dumps(g), json.dumps(d['negatives']))
assert d['exit'] == 0 and d['rows'] == d['expected_rows'] == 589 and g['over_1e3_rows'] == 0 and g['top_differs_rows'] == 0 and len(d['negatives']) == 7 and set(d['negatives'].values()) == {'fails as required'}, 'REFUSED: the two-window card trial has a reading over the limit'
PY
"""
n = once(n, 'has not passed"; exit 1; }\n', 'has not passed"; exit 1; }\n' + trial); write('arm243_n1_02.sh', a, n)

g = read('scripts/again243_n1_01.sh')
n = once(g, 'runner.py $J/code/config_N1.json', 'runner.py $J/code/config_N1_02.json')
n = once(n, 'if tmux has-session -t "=cl1180_n1"', pin + 'if tmux has-session -t "=cl1180_n1"'); write('again243_n1_02.sh', g, n)
