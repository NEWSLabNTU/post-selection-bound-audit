"""CL1091 item 6: which input root the forward passes of the three ledgers used, from launch records and receipts, on the PC only.
Usage: python -B check_input_root.py <out txt>"""
import hashlib, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent.parent; CP = H.parent
PREP = CP.parent / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/prep133'
W = '/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203'
sha = lambda b: hashlib.sha256(b).hexdigest(); out = []; ok = []


def say(*a): out.append(' '.join(str(x) for x in a)); print(out[-1])
def check(name, obs, exp): ok.append(obs == exp); say('PASS' if obs == exp else 'FAIL', name, '| observed', obs, '| expected', exp)


def root(text):
    """value of --inputs on the exec line, with W taken from the same file"""
    w, = re.findall(r'^W=(\S+)$', text, re.M); line, = re.findall(r'^exec .*$', text, re.M)
    return re.findall(r'--inputs "([^"]+)"', line)[0].replace('$W', w)


rec = (CP / 'n0_entry/records/dense08_final_133_01.txt').read_text(encoding='utf-8')
launch = json.loads(re.findall(r'^launch\.json: (\{.*\})$', rec, re.M)[0])
wrap = (CP / 'dense08_ledger/scripts_r2/run_ledger_08_root.sh').read_bytes()
entry = (CP / 'dense08_ledger/entry_s08/predict_ledger_133.py').read_bytes()
check('08 wrapper on the PC = wrapper digest in the launch record', sha(wrap), launch['wrapper_sha256'])
check('08 entry on the PC = entry digest in the launch record', sha(entry), launch['entry_sha256']['predict_ledger_133.py'])
check('08 input root', root(wrap.decode()), W + '/native_v1')
receipts = {s: json.loads((H / f'receipts/receipt_{s}.json').read_bytes()) for s in (20261006, 20261007, 20261008)}
check('08 receipt adapter = that entry', receipts[20261008]['adapter_sha256'], sha(entry))
heredoc = re.findall(r"run_ledger_133\.sh\" <<'SH'\n(.*?)^SH$", (PREP / 'adapt.sh').read_bytes().decode(), re.S | re.M)[0]
pre = json.loads([l for l in (CP / 'dense07_concurrency/records/server_07_preflight.txt').read_text(encoding='utf-8').splitlines() if l.startswith('{')][0])
check('06 and 07 wrapper text on the PC = wrapper read on 133 before 07 started', sha(heredoc.encode()), pre['entry']['run_ledger_133.sh']['sha256'])
check('06 and 07 input root', root(heredoc), W + '/native_v1')
for s, r in receipts.items():
    check(f'{s} receipt action table = windows.jsonl read in {W}/native_v1 before 07 started', r['action_table_sha256'], pre['windows_jsonl']['sha256'])
code = entry.decode()
check('entry refuses another windows.jsonl', code.count("assert sha(args.inputs/'windows.jsonl')=='" + pre['windows_jsonl']['sha256'] + "'"), 1)
check('entry checks every history file against windows.jsonl', code.count("raw=gzip.decompress((args.inputs/row['payload']).read_bytes());assert hashlib.sha256(raw).hexdigest()==row['payload_sha256']"), 1)
bad = wrap.replace(b'"$W/native_v1"', b'"$N/native_v1"'); other = root(bad.decode())
good = sha(bad) != launch['wrapper_sha256'] and other != W + '/native_v1'; ok.append(good)
say('CONTROL wrapper with another input root: digest and root', 'both differ as required' if good else 'NOT AS REQUIRED')
say('RESULT', 'PASS' if all(ok) else 'FAIL'); Path(sys.argv[1]).open('xb').write(('\n'.join(out) + '\n').encode()); raise SystemExit(0 if all(ok) else 1)
