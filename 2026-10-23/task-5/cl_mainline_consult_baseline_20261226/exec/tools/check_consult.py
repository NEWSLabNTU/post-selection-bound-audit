"""usage: check_consult.py pre|post   Acceptance checks A1-A5. Sends nothing: the send script is only exercised with a stubbed api."""
import contextlib, hashlib, importlib.util, io, json, os, re, subprocess, sys, tempfile
from pathlib import Path
EX = Path(__file__).resolve().parents[1]; T5 = EX.parents[1]
Q_SHA = json.loads((EX/'records/BUILD_RECORD.json').read_bytes().decode('utf-8'))['package_sha256']      # packet as built
SCAN_SHA = '462831facedaf5d97404bcc046afed81f2bcd2054ae711dad34d1d26e4deb827'   # dispatch C13
SEND_SHA = '73974bba58d9fe1b1f4bfd7ee6ba2b08b016cf663aec3ed57a4055372533de9c'   # dispatch C12
PARAMS = {'model': 'gpt-6.3-astra', 'reasoning': {'effort': 'max'}, 'max_output_tokens': 120000, 'background': True}  # dispatch section 3
SCAN = T5/'cl_mainline_consult_three_models_20261223/exec/tools/scan_package.py'
SEND = T5/'cl_mainline_mtr_scope_20261221/consult.py'
sha = lambda b: hashlib.sha256(b).hexdigest()
fails = 0
def show(name, obs, exp):
    global fails
    ok = obs == exp; fails += not ok
    print(name, '| observed', obs, '| expected', exp, '|', 'OK' if ok else 'FAIL', flush=True)
N = 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/'
SRC = [('Q', 'cl_mainline_consult_baseline_20261226/QUESTION_BASELINE_ROLE.md', 'bbcaf44cf30fef5bce49d5c3d7f039b393c960dc1aa68daf607c869de8e30d48'),
 ('A', 'cl_mainline_board6_20261225/MAINLINE_BOARD_6_20261225_r2.md', '8ec2c9c39402e90334ae2792e50fd11d5df0966a4b961f99c4c4e1cef3276c7e'),
 ('B', 'cl_mainline_board_dense_20261222/MAINLINE_BOARD_DENSE_20261222.md', '7319f78c11320798ed697062124839089bc4d5f1682ee20f9e3b9a5894c77c09'),
 ('C', 'cl_mainline_logic_20261222/RESEARCH_LOGIC_ONEPAGE_20261222_r2.md', 'c7bcdb204a74b05f3069f8b7051742858b7bc8e60ce93e2d4b68d3e3a7b526e2'),
 ('D', 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md', 'e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd'),
 ('E', 'cl_mainline_consult_baseline_20261226/materials/cl298_core.py', '9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468'),
 ('F', 'cl_mainline_consult_baseline_20261226/materials/cl259_core.py', 'cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae'),
 ('G', 'cl_mainline_owner_20261225/OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt', 'f5cce37e85981fbfcf80930237f75fc745fad27a2dfb118f1523a66144ee4efa'),
 ('H', 'cl_mainline_owner_20261225/OWNER_N6_BASELINE_ROLE_2351_20261225.txt', 'f9f85f1f9062d9f0212fb3f93212590b67e34607923145f355de33a4fec681e3')]  # dispatch C03-C10, C14
def a1(q):
    """problems found; [] = question and eight originals, in order, byte-identical except the logged placeholders of the logged lengths"""
    log = json.loads((EX/'records/BUILD_RECORD.json').read_bytes().decode('utf-8'))['replacements']
    parts = re.split(rb'^===== Material ([A-H]) =====\n', q, flags=re.M)
    got = [('Q', parts[0])] + [(parts[i].decode(), parts[i + 1]) for i in range(1, len(parts), 2)]
    if [t for t, _ in got] != [t for t, _, _ in SRC]: return ['order ' + ''.join(t for t, _ in got)]
    bad, used = [], 0
    for (t, body), (_, rel, want) in zip(got, SRC):
        raw = (T5/rel).read_bytes()
        if sha(raw) != want: bad.append(t + ' original sha')
        o, p = raw.split(b'\n'), body.split(b'\n')
        if len(o) != len(p): bad.append('%s line count %d vs original %d' % (t, len(p), len(o))); continue
        for n, (x, y) in enumerate(zip(o, p), 1):
            ent = [e for e in log if (e['material'], e['line']) == (t, n)]; used += len(ent)
            if not ent:
                if x != y: bad.append('%s line %d differs' % (t, n))
                continue
            bits = re.split(rb'(<path>|<host>|<user>)', y); it = iter(ent); rx = b''
            if len(bits) != 2 * len(ent) + 1: bad.append('%s line %d placeholder count' % (t, n)); continue
            for k, s in enumerate(bits): rx += re.escape(s) if k % 2 == 0 else b'[!-~]{%d}' % next(it)['length_before']
            if not re.fullmatch(rx, x): bad.append('%s line %d text around placeholder' % (t, n))
    if used != len(log): bad.append('log entries used %d of %d' % (used, len(log)))
    return bad
def a2(reqb, q):
    r = json.loads(reqb.decode('utf-8')); body = r.pop('input')
    return r == PARAMS and body.encode('utf-8') == q
def a3(path):
    p = subprocess.run([sys.executable, '-B', str(SCAN), str(path)], capture_output=True, env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    return p.returncode, p.stdout.decode('utf-8')
KEY = re.compile(rb'(?<![A-Za-z])sk-[A-Za-z0-9_-]{16,}|Bearer [A-Za-z0-9_-]{16,}')
def a4(files):  # names only, never the matched text
    k = os.environ['OPENAI_API_KEY'].encode()
    return sorted(n for n, b in files.items() if KEY.search(b) or k in b)
def tree(): return {str(p.relative_to(EX)): p.read_bytes() for p in EX.rglob('*') if p.is_file()}
def a5(prior_sent):  # run the real send code with api() stubbed; count creations
    s = importlib.util.spec_from_file_location('consult_copy', EX/'consult.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    posts = []
    def api(method, path, payload=None):
        if method == 'POST': posts.append(sha(payload))
        return dict(id='resp_stub', status='completed' if method == 'GET' else 'queued', model='stub', output=[dict(type='message', content=[dict(type='output_text', text='stub')])]), 'rid'
    m.api = api; m.time.sleep = lambda s: None
    with tempfile.TemporaryDirectory(dir=EX/'neg') as d:
        m.wd = Path(d)
        for n in ('QUESTION.md', 'request.json'): (m.wd/n).write_bytes((EX/n).read_bytes())
        if prior_sent: (m.wd/'SENT.json').write_text('{}')
        sys.argv = ['consult.py', 'start', sha((EX/'request.json').read_bytes())]
        err = 'none'
        with contextlib.redirect_stdout(io.StringIO()):
            try: m.main()
            except Exception as e: err = type(e).__name__
        return len(posts), err, (m.wd/'ANSWER.md').exists()
mode = sys.argv[1]
q = (EX/'QUESTION.md').read_bytes(); rb = (EX/'request.json').read_bytes()
show('bound scan script sha', sha(SCAN.read_bytes()), SCAN_SHA); show('bound send script sha', sha(SEND.read_bytes()), SEND_SHA)
old, new = SEND.read_text('utf-8').splitlines(), (EX/'consult.py').read_text('utf-8').splitlines()
d = [i + 1 for i, (x, y) in enumerate(zip(old, new)) if x != y]
show('consult.py lines changed', (len(old) == len(new), d), (True, [31]))
show('consult.py line 31: cap and byte-exact packet read only', new[30] == old[30].replace('max_output_tokens=100000', 'max_output_tokens=120000').replace("read_text(encoding='utf8')", "read_bytes().decode('utf8')"), True)
show('A1 packet sha as built', sha(q), Q_SHA); show('A1 differences from the originals beyond the logged placeholders', a1(q), [])
show('A2 request parameters and body', a2(rb, q), True)
show('A3 host names, account, server paths left (not in the scan rules)', len(re.findall(rb'newslab-server|thsxw|/home/|/tmp\d*/', q)), 0)
if mode == 'pre':
    L = q.split(b'\n'); k = L.index(b'===== Material C =====') + 20
    show('A1 violation: one original line dropped', a1(b'\n'.join(L[:k] + L[k + 1:])), ['C line count 110 vs original 111'])
    show('A1 violation: one byte added to one original line', a1(b'\n'.join(L[:k] + [L[k] + b'x'] + L[k + 1:])), ['C line 20 differs'])
    r = json.loads(rb.decode('utf-8')); r['max_output_tokens'] = 100000
    show('A2 violation: old cap', a2(json.dumps(r, ensure_ascii=False).encode('utf-8'), q), False)
    rc, out = a3(EX/'QUESTION.md'); print(out)
    show('A3 scan', (rc, out.strip().splitlines()[-1]), (0, 'RESULT CLEAN'))
    neg = EX/'neg/QUESTION_with_fake_address.md'
    if not neg.exists(): neg.write_bytes(q + b'x_10.0.0.9/stdout.txt\n')
    rc, out = a3(neg); show('A3 violation: planted fake address', (rc, out.strip().splitlines()[-1]), (1, 'RESULT STOP: do not send'))
    show('A4 files holding a key', a4(tree()), [])
    show('A4 violation: planted key-shaped text (in memory)', a4({'planted.txt': b'x sk-' + b'A' * 24}), ['planted.txt'])
    show('A5 stubbed start: creations, error, answer written', a5(False), (1, 'none', True))
    show('A5 violation: second start with SENT.json present', a5(True), (0, 'FileExistsError', False))
    show('nothing sent yet', [n for n in ('SENT.json', 'ACK.json', 'RECEIPT.json', 'ANSWER.md', 'PARTIAL.txt') if (EX/n).exists()], [])
else:
    S, K, R = (json.loads((EX/n).read_bytes().decode('utf-8')) for n in ('SENT.json', 'ACK.json', 'RECEIPT.json'))
    show('A1 sent body sha', S['body_sha'], Q_SHA); show('A2 sent request sha', S['request_sha'], sha(rb))
    show('A2 sent cap', S['cap'], 120000); show('A2 service cap', R['max_output_tokens'], 120000)
    show('A2 service effort', (R.get('reasoning') or {}).get('effort'), 'max'); print('service model', R['model'], '| sent', S['model'])
    show('A5 one response id', K['id'] == R['id'], True)
    show('A5 one receipt set', [len(list(EX.glob(g))) for g in ('SENT*.json', 'ACK*.json', 'RECEIPT*.json')], [1, 1, 1])
    show('A4 files holding a key', a4(tree()), [])
    a = (EX/R['file']).read_bytes(); show('answer sha', sha(a), R['body_sha']); show('answer bytes', len(a), R['bytes'])
    show('status', R['status'], 'completed'); show('truncation details', R['incomplete_details'], None); print('usage', json.dumps(R['usage']))
print('RESULT', 'PASS' if not fails else 'FAIL %d' % fails); sys.exit(bool(fails))
