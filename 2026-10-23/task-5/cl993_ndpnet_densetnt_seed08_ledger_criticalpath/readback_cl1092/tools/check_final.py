"""CL1092 section 3, local checks R1-R4. Run the unchanged dense07 tools/check_readback.py on each record first and pass its output.
  python -B check_final.py selftest <out txt>
  python -B check_final.py real <out txt> <06 record> <06 check_readback output> <07 record> <07 check_readback output>"""
import copy, hashlib, json, re, shlex, sys
from pathlib import Path
H = Path(__file__).resolve().parent.parent; CP = H.parent
out = []; ok = []
names = lambda t: [re.sub(r'^(PASS|FAIL) ', '', x.strip().replace('remote PASS ', 'remote: ').replace('remote FAIL ', 'remote: ')).split(': observed')[0] for x in t.splitlines() if re.match(r'\s*(remote )?(PASS|FAIL) ', x)]
REF = names((CP / 'dense08_ledger/server_tmux_20261213/CHECK_READBACK_FINAL_02.txt').read_text(encoding='utf-8'))
def say(*a): out.append(' '.join(str(x) for x in a)); print(out[-1])


def evaluate(x):
    """facts of one seed -> [(property, good, observed, expected)]"""
    j = x['json']; first = [c for c in j['checks'] if c['name'] == 'rows for the first window']
    head = {k: v for k, v in x['receipt'].items() if k not in ('predictions', 'sqlite_bytes', 'prediction_sha256')}
    return [('R1 check items = those of the 08 final readback', names(x['check']) == REF, len(names(x['check'])), len(REF)),
            ('R1 every check passed', j['result'] == 'PASS' and x['check'].splitlines()[-1] == 'RESULT PASS' and 'FAIL' not in x['check'], x['check'].splitlines()[-1], 'RESULT PASS'),
            ('R1 rows of the first window', [j['rows_found']] + [c['observed'] for c in first] == [962, 962], j['rows_found'], 962),
            ('R2 folder listing before = after', x['ls_before'] == x['ls_after'] and len(x['ls_after']) == 5, x['ls_after'][2:], x['ls_before'][2:]),
            ('R3 size and time before = after = digest table', x['before'] == x['after'] == x['table'], x['after'], x['table']),
            ('R4 header read from the ledger = receipt', j['metadata'] == head, sorted(k for k in set(head) | set(j['metadata']) if head.get(k) != j['metadata'].get(k)), [])]


def changed(x):
    def ed(f): y = copy.deepcopy(x); f(y); return y
    def drop(y): y['check'] = '\n'.join(l for l in y['check'].splitlines() if 'metadata adapter_sha256' not in l)
    def rows(y): y['json']['rows_found'] = 961
    def extra(y): y['ls_after'].append('-rw-r--r-- 1 thsxw users 0 2026-12-13 14:00:00.000000000 +0800 predictions.sqlite-shm')
    def ns(y): y['after'] = re.sub(r'(\d) (\+0800)$', lambda m: str((int(m.group(1)) + 1) % 10) + ' ' + m.group(2), y['after'])
    def ck(y): s = y['json']['metadata']['checkpoint_sha256']; y['json']['metadata']['checkpoint_sha256'] = ('0' if s[0] != '0' else '1') + s[1:]
    return [('R1', 'one check item missing', ed(drop)), ('R1', '961 rows', ed(rows)), ('R2', 'one new file', ed(extra)), ('R3', 'time changed by 1 ns', ed(ns)), ('R4', 'one digit of the checkpoint digest', ed(ck))]


def judge(data):
    for seed, x in data.items():
        for n, g, o, e in evaluate(x): ok.append(g); say('PASS' if g else 'FAIL', seed, n, '| observed', o, '| expected', e)
        for prop, what, y in changed(x):
            bad = sorted({n[:2] for n, g, _, _ in evaluate(y) if not g}); g = bad == [prop]; ok.append(g)
            say('CONTROL', seed, prop, what + ':', bad, 'as required' if g else 'NOT AS REQUIRED')


def script_check():
    """R1 and R2 on the script itself: the body after the open call is byte for byte the 08 one; opened read-only and immutable; no command that writes."""
    s = (H / 'scripts/readback0607_final_01.sh').read_bytes().decode(); body = next(a for a in shlex.split(s, comments=True) if a.startswith('import datetime'))
    b8 = (CP / 'dense08_ledger/scripts_r2/readback08_root.sh').read_bytes().decode().replace('\r\n', '\n').split("<<'PY'\n")[1].split('\nPY\n')[0] + '\n'
    cut = 'c.row_factory = sqlite3.Row\n'; same = body.split(cut)[1] == b8.split(cut)[1]
    diff = [(a, b) for a, b in zip(b8.splitlines(), body.splitlines()) if a != b]; shell = s.replace(shlex.quote(body), '')
    cmds = [l for l in shell.splitlines() if not l.startswith('#')]; w = re.compile(r'[^&]>|\b(tee|rm|mv|cp|mkdir|touch|dd|ln|chmod|truncate|install|rsync|scp|kill|sudo|sqlite3|nohup|tmux)\b|sed -i')
    pyw = re.compile(r"write|open\((?!')|unlink|rename|\bexecute\('(?!select)"); hits = [l for l in cmds if w.search(l)] + [l for l in body.splitlines() if pyw.search(l)]
    for n, g, o, e in (('R1 checks and everything after the open call identical to the 08 script', same, same, True), ('R1 lines changed against the 08 script', len(diff) == 3 and len(body.splitlines()) == len(b8.splitlines()), len(diff), 3),
                       ('R2 opened read-only and immutable', body.count("?mode=ro&immutable=1'") == 1 and body.count('sqlite3.connect') == 1, body.count('immutable=1'), 1), ('R2 lines that could write', not hits, hits, [])):
        ok.append(g); say('PASS' if g else 'FAIL', 'script', n, '| observed', o, '| expected', e)
    for a, b in diff: say('  08:', a); say('  now:', b)


def stand_in():
    meta = dict(model='densetnt', seed=20261006, checkpoint_sha256='a' * 64); st = '100 2026-12-07 11:22:51.724223645 +0800'
    ls = ['total 1', 'd x .', '- eval.1', '- 100 predictions.sqlite', '- receipt.json']
    return {'stand-in': dict(json=dict(result='PASS', rows_found=962, metadata=meta, checks=[dict(name='rows for the first window', observed=962)]), receipt=dict(**meta, predictions=1, sqlite_bytes=100, prediction_sha256='b'),
            check='\n'.join(('  remote PASS ' + n[8:] if n.startswith('remote: ') else 'PASS ' + n) + ': observed 1 expected 1' for n in REF) + '\nRESULT PASS', ls_before=ls, ls_after=list(ls), before=st, after=st, table=st)}


def real(args):
    data = {}
    table = {r.split('\t')[0]: r.split('\t') for r in (CP / 'receipts_cl1091/LEDGER_DIGESTS_CL1091.tsv').read_text(encoding='utf-8').splitlines()[1:]}
    for seed, rec, chk in (('20261006', *args[:2]), ('20261007', *args[2:])):
        t = Path(rec).read_text(encoding='utf-8'); one = lambda rx: re.findall(rx, t, re.M)[0]
        assert re.search(r'^PC_END .* EXIT 0$', t, re.M) and one(r'^NOW \S+ HOST \S+ SEED (\d+)$') == seed
        path = table[seed][2]; strip = lambda s: s[:-len(' ' + path)] if s.endswith(' ' + path) else 'other path'
        data[seed] = dict(json=json.loads(one(r'^(\{.*\})$')), check=Path(chk).read_text(encoding='utf-8').rstrip('\n'), receipt=json.loads((CP / table[seed][10]).read_bytes()),
                          ls_before=re.findall(r'^BEFORE_LS (.*(?<! \.\.))$', t, re.M), ls_after=re.findall(r'^AFTER_LS (.*(?<! \.\.))$', t, re.M), before=strip(one(r'^BEFORE (.*)$')), after=strip(one(r'^AFTER (.*)$')),
                          table=table[seed][3] + ' ' + table[seed][4].replace('T', ' ').replace('+0800', ' +0800'))
        assert data[seed]['json']['seed'] == int(seed) and data[seed]['json']['script'] == 'readback0607_final_01.sh'
    return data


assert not Path(sys.argv[2]).exists()
say('TOOL', hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), 'MODE', sys.argv[1], 'check items in the 08 final readback', len(REF)); script_check()
judge(stand_in() if sys.argv[1] == 'selftest' else real(sys.argv[3:]))
say('RESULT', 'PASS' if all(ok) else 'FAIL'); Path(sys.argv[2]).open('xb').write(('\n'.join(out) + '\n').encode()); raise SystemExit(0 if all(ok) else 1)
