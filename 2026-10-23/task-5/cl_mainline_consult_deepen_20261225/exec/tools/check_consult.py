"""usage: check_consult.py pre|post   Acceptance checks A1-A5. Sends nothing: the send script is only exercised with a stubbed api."""
import contextlib, hashlib, importlib.util, io, json, os, re, subprocess, sys, tempfile
from pathlib import Path
EX = Path(__file__).resolve().parents[1]; T5 = EX.parents[1]
Q_SHA = '30e6adffdbed30f9dc2e971e3d8028eb991ebbb737f70da9b7470d3540b01a24'      # dispatch C01
SCAN_SHA = '462831facedaf5d97404bcc046afed81f2bcd2054ae711dad34d1d26e4deb827'   # dispatch C15
SEND_SHA = '73974bba58d9fe1b1f4bfd7ee6ba2b08b016cf663aec3ed57a4055372533de9c'   # dispatch C07
PARAMS = {'model': 'gpt-6.3-astra', 'reasoning': {'effort': 'max'}, 'max_output_tokens': 120000, 'background': True}  # dispatch section 3
SCAN = T5/'cl_mainline_consult_three_models_20261223/exec/tools/scan_package.py'
SEND = T5/'cl_mainline_mtr_scope_20261221/consult.py'
sha = lambda b: hashlib.sha256(b).hexdigest()
fails = 0
def show(name, obs, exp):
    global fails
    ok = obs == exp; fails += not ok
    print(name, '| observed', obs, '| expected', exp, '|', 'OK' if ok else 'FAIL', flush=True)
def a1(q): return sha(q) == Q_SHA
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
show('consult.py line 31 is the cap change only', new[30] == old[30].replace('max_output_tokens=100000', 'max_output_tokens=120000'), True)
show('A1 packet copy sha', sha(q), Q_SHA); show('A1 dispatched packet sha', sha((EX.parent/'QUESTION.md').read_bytes()), Q_SHA)
show('A2 request parameters and body', a2(rb, q), True)
if mode == 'pre':
    show('A1 violation: one byte changed', a1(bytes([q[0] ^ 1]) + q[1:]), False)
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
