"""CL1092 section 4: the 06/07 adapter against the 08 adapter, line by line, and whether the difference can reach the stored coordinates or scores.
Reads files on the PC only. Usage: python -B compare_adapters.py <out txt (new)>"""
import ast, difflib, hashlib, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent.parent; CP = H.parent; PREP = CP.parent / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/prep133'
OLD, NEW = PREP / 'predict_ledger_133.py', CP / 'dense08_ledger/entry_s08/predict_ledger_133.py'
out = []; ok = []
def say(*a): out.append(' '.join(str(x) for x in a)); print(out[-1])
def chk(n, o, e): ok.append(o == e); say('PASS' if o == e else 'FAIL', n, '| observed', o, '| expected', e)
sha = lambda b: hashlib.sha256(b).hexdigest()


def verdict(a, b):
    """-> list of reasons why the change from a to b could reach the output (empty = it cannot)"""
    bad = []; ta, tb = ast.parse(a), ast.parse(b)
    get = lambda t: [n for n in ast.walk(t) if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id == 'expected_order']
    da, db = get(ta), get(tb)
    if len(da) != 1 or len(db) != 1: return ['table not assigned exactly once']
    va, vb = ast.literal_eval(da[0].value), ast.literal_eval(db[0].value)
    if any(vb.get(k) != v for k, v in va.items()): bad.append('an entry of 06 or 07 changed')
    if set(vb) - set(va) != {20261008}: bad.append('added entries are not exactly 20261008')
    db[0].value = da[0].value
    if ast.dump(ta) != ast.dump(tb): bad.append('something outside the table changed')
    uses = [n for n in ast.walk(tb) if isinstance(n, ast.Name) and n.id == 'expected_order' and isinstance(n.ctx, ast.Load)]
    asserts = [n for n in ast.walk(tb) if isinstance(n, ast.Assert)]; inside = [u for u in uses if any(u in list(ast.walk(x.test)) for x in asserts)]
    if len(uses) != 1 or len(inside) != 1: bad.append('table used outside one assertion')
    loop = min(n.lineno for n in ast.walk(tb) if isinstance(n, ast.With) and 'inference_mode' in ast.dump(n)); opened = min(n.lineno for n in ast.walk(tb) if isinstance(n, ast.Call) and ast.dump(n.func).find("attr='connect'") > 0)
    if uses and not uses[0].lineno < opened < loop: bad.append('assertion not before the database and the forward loop')
    return bad


a, b = OLD.read_bytes(), NEW.read_bytes(); R = lambda s: json.loads((CP / f'receipts_cl1091/receipts/receipt_{s}.json').read_bytes())['adapter_sha256']
say('OLD (06, 07) pc', OLD.relative_to(CP.parent).as_posix(), '| 133 /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/entry/predict_ledger_133.py'); say('NEW (08) pc', NEW.relative_to(CP.parent).as_posix(), '| 133 /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/entry_s08/predict_ledger_133.py')
chk('06 receipt names the old file', R('20261006'), sha(a)); chk('07 receipt names the old file', R('20261007'), sha(a)); chk('08 receipt names the new file', R('20261008'), sha(b))
A, B = a.decode(), b.decode(); d = list(difflib.unified_diff(A.splitlines(), B.splitlines(), 'entry/predict_ledger_133.py (06, 07)', 'entry_s08/predict_ledger_133.py (08)', lineterm='', n=0))
say('--- ADAPTER DIFF, no context'); [say(x) for x in d]; say('--- END')
chk('adapter lines removed and added', [sum(x.startswith('-') for x in d[2:]), sum(x.startswith('+') for x in d[2:])], [1, 1]); chk('adapter line numbers', d[2], '@@ -53 +53 @@'); chk('number of lines old and new', [len(A.splitlines()), len(B.splitlines())], [125, 125])
say('the only use, line 54:', B.splitlines()[53].strip())
chk('reasons why the change could reach the output', verdict(A, B), [])
for what, c in (('argmax made argmin in the 08 file', B.replace('scores.argmax()', 'scores.argmin()')), ('a digit of the 06 entry changed', B.replace("20261006:'0ac5", "20261006:'1ac5")),
                ('table used in the forward loop', B.replace('count+=1', 'count+=len(expected_order)-2')), ('a second seed added', B.replace('{20261006:', "{20261009:'0',20261006:"))):
    assert c != B; v = verdict(A, c); ok.append(bool(v)); say('CONTROL', what + ':', v, 'as required' if v else 'NOT AS REQUIRED')
rec = (CP / 'n0_entry/records/deploy_entry_s08_01.txt').read_text(encoding='utf-8'); S, N = (json.loads(re.findall(rf'^{k} (.*)$', rec, re.M)[0]) for k in ('SOURCE', 'ENTRY_S08'))
chk('entry folders on 133 at 12-11 20:32: files that differ', sorted(k for k in set(S) | set(N) if S.get(k) != N.get(k)), ['predict_ledger_133.py', 'run_ledger_133.sh']); chk('entry folders: number of files', [len(S), len(N)], [8, 8])
w = (PREP / 'adapt.sh').read_bytes().decode().replace('\r\n', '\n').split("run_ledger_133.sh\" <<'SH'\n")[1].split('\nSH\n')[0] + '\n'; n = (CP / 'dense08_ledger/scripts_r2/run_ledger_08_root.sh').read_bytes().decode()
chk('06/07 start script = the one in the 133 entry folder', sha(w.encode()), S['run_ledger_133.sh']); chk('08 start script = digest in its launch record', sha(n.encode()) in (CP / 'n0_entry/records/dense08_final_133_01.txt').read_text(encoding='utf-8'), True)
wd = list(difflib.unified_diff(w.splitlines(), n.splitlines(), 'run_ledger_133.sh (06, 07)', 'run_ledger_08_root.sh (08)', lineterm='', n=0)); say('--- START SCRIPT DIFF, no context'); [say(x) for x in wd]; say('--- END')
norm = lambda t: t.replace('N=/var/tmp/thsxw_dense08_root_20261211\n', '').replace('$N/', '$W/').replace('|20261008)', ')').replace('$W/entry_s08', '$W/entry')
chk('start scripts equal after taking out the new root, the seed and the entry folder name', norm(n) == norm(w), True); chk('control: another inputs folder is seen', norm(n.replace('native_v1', 'native_v2')) == norm(w), False)
say('RESULT', 'PASS' if all(ok) else 'FAIL'); Path(sys.argv[1]).open('xb').write(('\n'.join(out) + '\n').encode()); raise SystemExit(0 if all(ok) else 1)
