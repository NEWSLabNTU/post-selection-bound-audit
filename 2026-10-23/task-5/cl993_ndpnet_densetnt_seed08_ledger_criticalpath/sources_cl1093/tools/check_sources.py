"""CL1093 section 3, local checks S1-S3 and the extra rows X1-X3.
  python -B check_sources.py selftest <out txt>           stand-in record built from the manifest itself
  python -B check_sources.py real <out txt> <record>"""
import copy, datetime, hashlib, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent.parent; CP = H.parent; SEED1 = CP.parent / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger'
out = []; ok = []
def say(*a): out.append(' '.join(str(x) for x in a)); print(out[-1])
MAN = json.loads((SEED1 / 'prep133/manifest.txt').read_text(encoding='utf-8').splitlines()[0])
WANT = {k[len('sources/'):]: v for k, v in MAN['files'].items() if k.startswith('sources/')}; ENV = MAN['compiled_graph_extensions']
RULE = ('.py', '.pyx', '.yaml', '.so', '.pb', '.sh')  # the suffixes prep133/manifest.sh records
LEFT = re.compile(r'densetnt/formal/native/(utils_cython\.c|build/temp\.linux-x86_64-3\.10/utils_cython\.o)')  # made by the build in setup_compatible.txt, not recorded
LAUNCH = json.loads((SEED1 / 'dense06_terminal_sample/retry_r2/full_launch.txt').read_text(encoding='utf-8').splitlines()[0])
assert LAUNCH['seed'] == 20261006 and LAUNCH['model'] == 'densetnt'; T0 = datetime.datetime.fromisoformat(LAUNCH['time']).timestamp()
iso = lambda t: datetime.datetime.fromtimestamp(t, datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='seconds')


def parse(t):
    st = {}
    for l in t.splitlines():
        if l.startswith('STAT\t'):
            _, y, size, m, c, p, link = l.split('\t'); st[p] = dict(type=y, size=int(size), m=float(m), c=float(c), link=link)
    return dict(stat=st, sha={p: d for d, p in re.findall(r'^SHA (\w{64})  \./(.*)$', t, re.M)}, env={p: d for d, p in re.findall(r'^ENV (\w{64})  (/.*)$', t, re.M)},
                envstat={p: (float(m), float(c)) for m, c, p in re.findall(r'^ENVSTAT (\S+) (\S+) (/.*)$', t, re.M)}, numpy=re.findall(r'^NUMPY files (\d+) newest_mtime (\S+) newest_ctime (\S+)$', t, re.M), done=len(re.findall(r'^END ', t, re.M)))


def evaluate(x):
    st = x['stat']; files = {p for p, s in st.items() if s['type'] == 'f'}; rule = {p for p in files if p.endswith(RULE)}; other = sorted(files - rule); odd = [p for p in other if not LEFT.fullmatch(p)]
    late = sorted(p for p in files if st[p]['m'] >= T0); dirs = [p for p, s in st.items() if s['type'] == 'd']; links = [p for p, s in st.items() if s['type'] not in 'fd']
    newest = max(st[p]['m'] for p in files); newc = max(s['c'] for s in st.values()); newd = max(st[p]['m'] for p in dirs)
    n = x['numpy'][0]
    return [('S1 digests equal to the manifest', not [p for p in WANT if p in x['sha'] and x['sha'][p] != WANT[p]], [p for p in WANT if p in x['sha'] and x['sha'][p] != WANT[p]], []),
            ('S1 files of the manifest that are missing', not set(WANT) - set(x['sha']), sorted(set(WANT) - set(x['sha'])), []),
            ('S1 extra files of a recorded kind', not rule - set(WANT), sorted(rule - set(WANT)), []),
            ('S1 extra files of other kinds, beyond the two build leftovers', not odd and not links, odd + links, []),
            ('S1 every file has a digest', files == set(x['sha']), len(set(x['sha'])), len(files)),
            ('S2 files not older than the 06 launch', not late, late, []), ('S2 newest modification time of a file', newest < T0, iso(newest), 'before ' + iso(T0)),
            ('E1 environment digests in the manifest', x['env'] == ENV, len([p for p in ENV if x['env'].get(p) == ENV[p]]), len(ENV)),
            ('X1 newest inode change time, files and folders', newc < T0, iso(newc), 'before ' + iso(T0)), ('X2 newest folder modification time', newd < T0, iso(newd), 'before ' + iso(T0)),
            ('X3 numpy folder: newest modification and change time', max(float(n[1]), float(n[2])) < T0, [int(n[0]), iso(float(n[1])), iso(float(n[2]))], 'before ' + iso(T0))]


def changed(x):
    def ed(f): y = copy.deepcopy(x); f(y); return y
    k = 'densetnt/formal/native/modeling/vectornet.py'; f = dict(type='f', size=1, m=1.0, c=1.0, link='')
    def digit(y): y['sha'][k] = ('0' if y['sha'][k][0] != '0' else '1') + y['sha'][k][1:]
    def more(y): y['stat']['densetnt/formal/extra.py'] = f; y['sha']['densetnt/formal/extra.py'] = 'a' * 64
    def pyc(y): y['stat']['densetnt/formal/x.pyc'] = f; y['sha']['densetnt/formal/x.pyc'] = 'a' * 64
    def less(y): del y['stat'][k], y['sha'][k]
    def late(y): y['stat'][k]['m'] = T0 + 1
    def env(y): p = sorted(ENV)[0]; y['env'][p] = ('0' if y['env'][p][0] != '0' else '1') + y['env'][p][1:]
    def swap(y): y['stat'][k]['c'] = T0 + 1
    return [('S1', 'one digit of one digest', digit), ('S1', 'one more .py file', more), ('S1', 'one more .pyc file', pyc), ('S1', 'one file less', less), ('S2', 'one file modified 1 s after the launch', late),
            ('E1', 'one digit of an environment digest', env), ('X1', 'one file replaced later with its old time kept', swap)], ed


def script_check(text, quiet=False):
    """lines of the remote script that could write; stderr redirections and pipes into sed, sort, tail, wc are no writes"""
    w = re.compile(r'(?<![0-9&])>|\b(tee|rm|mv|cp|mkdir|touch|dd|ln|chmod|chown|truncate|install|rsync|scp|kill|sudo|python|sqlite3|nohup|tmux|mktemp)\b|sed -i|-delete|-exec|-fprint|sort -o')
    return [l for l in text.splitlines() if not l.startswith('#') and w.search(l)]


def judge(x):
    assert x['done'] == 1 and len(x['numpy']) == 1
    for n, g, o, e in evaluate(x): ok.append(g); say('PASS' if g else 'FAIL', n, '| observed', o, '| expected', e)
    other = sorted(p for p, s in x['stat'].items() if s['type'] == 'f' and not p.endswith(RULE)); say('OUTSIDE THE MANIFEST RULE', len(other))
    for p in other: say('  ', p, x['stat'][p]['size'], 'bytes', iso(x['stat'][p]['m']), x['sha'].get(p))
    ks, ed = changed(x)
    base = {n for n, g, _, _ in evaluate(x) if not g}
    for prop, what, f in ks:
        bad = sorted({n[:2] for n, g, _, _ in evaluate(ed(f)) if not g and n not in base}); g = bad == [prop]; ok.append(g); say('CONTROL', prop, what + ':', bad, 'as required' if g else 'NOT AS REQUIRED')


assert not Path(sys.argv[2]).exists()
say('TOOL', hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), 'MODE', sys.argv[1], '| manifest source files', len(WANT), 'environment files', len(ENV), '| 06 launch', LAUNCH['time'])
s = (H / 'scripts/sources133_01.sh').read_bytes().decode(); hit = script_check(s); ok.append(not hit); say('PASS' if not hit else 'FAIL', 'S3 lines of the script that could write | observed', hit, '| expected []')
for add in ('echo x > "$W/sources/a"', 'touch "$W/sources/densetnt/formal/womd_dense.py"', 'find . -name x -delete'): h = script_check(s + add + '\n'); g = h == [add]; ok.append(g); say('CONTROL S3 line added:', h, 'as required' if g else 'NOT AS REQUIRED')
if sys.argv[1] == 'selftest':
    L = [f'STAT\td\t0\t{T0 - 9e4}\t{T0 - 9e4}\t\t']
    both = dict(WANT, **{'densetnt/formal/native/utils_cython.c': 'b' * 64}); L += [f'STAT\tf\t1\t{T0 - 1e5}\t{T0 - 9e4}\t{p}\t' for p in both] + [f'SHA {d}  ./{p}' for p, d in both.items()]
    L += [f'ENV {d}  {p}' for p, d in ENV.items()] + [f'NUMPY files 3 newest_mtime {T0 - 5} newest_ctime {T0 - 4}', 'END x']; judge(parse('\n'.join(L)))
else:
    t = Path(sys.argv[3]).read_text(encoding='utf-8'); assert re.search(r'^PC_END .* EXIT 0$', t, re.M) and hashlib.sha256(s.encode()).hexdigest() in t; judge(parse(t))
say('RESULT', 'PASS' if all(ok) else 'FAIL'); Path(sys.argv[2]).open('xb').write(('\n'.join(out) + '\n').encode()); raise SystemExit(0 if all(ok) else 1)
