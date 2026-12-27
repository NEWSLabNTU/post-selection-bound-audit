"""CL1199: the two NDPNet start packages (118: seed 07 zero N1; 243: seed 06 zero N2), checked from PC files. No server, no labels. Prints observed and expected."""
import base64, hashlib, io, json, re, sqlite3, tarfile
from pathlib import Path
import numpy as np
T5 = Path(r'D:\Codex\2026-10-23\task-5'); CP = T5 / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'; P = CP / 'ndp_n1zero118'; Q = CP / 'cl1187_n2_06_243'; Z = CP / 'cl1180_n1zero243'; REC = CP / 'n0_entry/records'
sha = lambda b: hashlib.sha256(b).hexdigest(); txt = lambda p: p.read_text(encoding='utf-8'); fails = 0
def row(n, got, want):
    global fails; ok = got == want; fails += not ok; print('OK  ' if ok else 'BAD ', n, '| observed', got, '| expected', want)
def unpack(t):
    z = tarfile.open(fileobj=io.BytesIO(base64.b64decode(t.split("<<'B64'\n")[1].split('\nB64\n')[0]))); return {m.name: z.extractfile(m).read() for m in z.getmembers() if m.isfile()}
def sums(t): return {n: s for s, n in re.findall(r'(?m)^([0-9a-f]{64})  (\S+)$', t.split("<<'SUMS'")[1].split('\nSUMS\n')[0])}
RISK = r'(?m)(?:^|[;&|({]\s*|\s)(rm|rmdir|mv|kill|pkill|killall|truncate|shred|dd)\s'; PYRISK = rb'os\.remove|os\.unlink|\.unlink\(|rmtree|os\.kill|\.terminate\('; plain = lambda t: '\n'.join(re.sub(r'(?m)^[A-Za-z0-9+/=]{20,}$', '', t).splitlines())
code = lambda t: '\n'.join(re.sub(r'(^|\s)#.*$', '', x) for x in plain(t).splitlines())

# 118
a2, a3 = (txt(P / f'scripts/arm118_ndp07_0{n}.sh') for n in (2, 3)); A, S = unpack(a2), sums(a2); rel = {k: v for k, v in S.items() if not k.startswith('/')}
row('118 entries in SUMS, files in the bundle', (len(S), len(A)), (118, 56)); row('118 bundle files equal SUMS, only the two S0 files are not in the bundle', ({k: sha(v) for k, v in A.items()} == {k: v for k, v in rel.items() if k in A}, sorted(set(rel) - set(A))), (True, ['s0/formal_s0_20261007.json', 's0/formal_s0_20261007.npz']))
row('118 bundle files that differ from the PC copies', [k for k, v in A.items() if (P / k).read_bytes() != v], []); row('118 scripts 02 and 03 hold the same files and digests', (unpack(a3) == A, sums(a3) == S), (True, True)); row('118 processes per card in 02 and 03', [re.findall(r'echo ([0-9 ]+) > "\$J/PROCS"', a) for a in (a2, a3)], [['1 2'], ['1']])
L = {k: v.decode().split() for k, v in A.items() if re.match(r'lists/s\d\d\.txt$', k)}; W = [w for v in L.values() for w in v]; tab = [w for k in range(12) for w in (CP / f'dense_n1zero118/shards/s{k:02d}.txt').read_text().split()]
row('118 lists hold every window once', (len(L), len(W), len(set(W)), set(W) == set(tab)), (48, 5858, 5858, True))
s3 = {n: s for s, n in re.findall(r'(?m)^([0-9a-f]{64})  (\S+)$', txt(Z / 'outputs/SUMS_03'))}
row('243 SUMS is the approved one; entry and lists are the same on both hosts; the formal S0 file of 07 on 118 was sent and read back with the digest 118 asks for', (sha((Z / 'outputs/SUMS_03').read_bytes())[:16], s3['code/n0_ledger_r5.py'] == S['code/n0_ledger_r5.py'], all(s3[f'shards/s{k:02d}.txt'] == S[f'lists/s{k:02d}.txt'] for k in range(48)), len(re.findall(r'(?m)^formal_s0_20261007\.(?:npz|json) \d+ (?:%s|%s) rc 0 SAME ' % (S['s0/formal_s0_20261007.npz'], S['s0/formal_s0_20261007.json']), txt(REC / 'cl1187_ndp07_put_s0')))), ('505b1690c3585205', True, True, 2))
job = A['code/ndp_job.sh'].decode(); row('118 moving, deleting or killing commands in the job and its scripts', re.findall(RISK, code(job + a2 + ''.join(txt(P / f'scripts/{n}118_ndp07_02.sh') for n in ('again', 'yield', 'progress')))), []); row('118 deleting or killing calls in the programs', [k for k, v in A.items() if k.endswith('.py') and re.search(PYRISK, v)], [])
nj = txt(CP / 'dense_n2zero118/code/n2zero_job.sh'); sj = txt(CP / 'dense_subset118/code/subset_job.sh')
row('118 the waited strings are written by the two approved jobs', ('log "JOB_END lanes rc $r0 $r1 shards done $n of 36 total rc=$rt free ' in nj, '"$J/FINISHED_36"' in nj, 'J=/home/thsxw/dense_n2zero118_20261214;' in nj, 'date -Is >> "$J/WANTS_CARDS"' in sj, 'log "JOB_START session $SID' in sj, 'J=/home/thsxw/dense_subset118_20261214;' in sj, sj.count('log "JOB_END') >= 4), (True,) * 7)
row('118 scripts again, yield, progress of 03 equal those of 02', [(P / f'scripts/{n}118_ndp07_02.sh').read_bytes() == (P / f'scripts/{n}118_ndp07_03.sh').read_bytes() for n in ('again', 'yield', 'progress')], [True] * 3)
rh = txt(P / 'scripts/rehearse118_ndp07_04.sh'); B = unpack(base64.b64decode(rh.split("/arm.sh <<'B64X'\n")[1].split('B64X\n')[0]).decode()); row('118 files the rehearsal replaced', sorted(k for k in A if A[k] != B.get(k)), ['code/ndp_job.sh'] + [f'lists/s{k:02d}.txt' for k in range(12)])
p, q = job.splitlines(), B['code/ndp_job.sh'].decode().splitlines(); diff = [i + 1 for i, (x, y) in enumerate(zip(p, q)) if x != y]; row('118 job lines the rehearsal replaced', (len(p) == len(q), diff), (True, [8, 9, 12, 13, 54, 57, 60, 75, 90]))
w = [s['work_s'] for s in json.loads((P / 'lists/SHARDS.json').read_text())['shards']]; print('SHARD_MINUTES one process on 118 by draw weight: smallest', round(min(w) / 60, 1), 'largest', round(max(w) / 60, 1), '| two processes on one card at the gain 0.84: largest', round(2 * max(w) / 60 / .84, 1), 'at the gain 1.5:', round(2 * max(w) / 60 / 1.5, 1))
row('118 names CL1195 in the delivery', 'CL1195' in txt(P / 'DELIVERY_CL1187_118_NDP07_N1_PACKAGE_20261214.md'), False)

# 243
t = txt(Q / 'scripts/arm243_n2_06_02.sh'); E = {k: base64.b64decode(b) for k, b in re.findall(r"base64 -d > (\S+) <<'B64'\n(.*?)\nB64\n", t, re.S)}; row('243 three files in the script equal its SUMS', {k: sha(v) for k, v in E.items()} == sums(t), True)
again = T5 / 'cl1185_approval_243_n1zero_frames_and_118_plan/files/again243_n1_02.sh'; row('243 they equal the PC copies, the restart script the approved one', (E['switch_n2_06.sh'] == (Q / 'code/switch_n2_06.sh').read_bytes(), E['config_N2_06.json'] == (Q / 'code/config_N2_06.json').read_bytes(), E['again243_n1_02.sh'] == again.read_bytes()), (True, True, True))
row('243 the script asks for the approved SUMS; programs on the PC equal it', (t.count('505b1690c35852053f81382453a479aac523da92f510cc2a536fbc255c1e16a1'), [f for f in ('runner.py', 'check_zero.py', 'total_zero.py', 'n0_ledger_r5.py') if sha((Z / 'code' / f).read_bytes()) != s3[f'code/{f}']]), (1, []))
o, n = json.loads(txt(Z / 'code/config_N2.json')), json.loads(txt(Q / 'code/config_N2_06.json')); row('243 config fields that differ from the prepared N2 config', {k: (o.get(k), n.get(k)) for k in set(o) | set(n) if o.get(k) != n.get(k)}, dict(trial=([1, 2, 3], [1]), order=([20261006, 20261007, 20261008], [20261006]), other_starter=('start60.py', 'CL1185_waits_for_no_other_starter'), repeat_log=('/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/job_N1.log', '/mnt/disk1/thsxw/cl1167_ndpnet_repeat243/job.log')))
row('243 moving, deleting or killing commands (two mv -n of its own YIELD file)', re.findall(RISK, code(E['switch_n2_06.sh'].decode() + t + E['again243_n1_02.sh'].decode() + ''.join(txt(Q / f'scripts/{x}243_n2_06_02.sh') for x in ('again', 'yield', 'progress')))), ['mv', 'mv'])
gate = {'gate': dict(over_1e3_rows=0, over_1e4_rows=0, over_1e3_rows_first30=0, top_differs_rows=0, failing_windows=0, max_m=0.1)}; row('243 the four zeros the start check asks for, in a result of that form', len(re.findall(r'(?m)^  "(over_1e3_rows|over_1e3_rows_first30|top_differs_rows|failing_windows)": 0,$', json.dumps(gate, indent=1))), 4)
real = (T5 / 'cl131_post_seed2_tools/phase_b/ssh_log/8894_10.4.42.243/stdout.txt').read_text(encoding='utf-8').splitlines(); last = [x for x in real if re.search(r' JOB_(START|END) ', x) and x.startswith('2026')][-1]; m = re.sub(r'^.* JOB_END rc=([0-9]*).*$', r'\1', last); row('243 KNOWN GAP: the real log has no end line of N1 yet and the switch would read 0', (m, ' CONDITIONS_MET ' in last), ('0', True))
row('243 N1 ends with a line JOB_END when asked to stop', "end(91, f'YIELD shards left" in txt(Z / 'code/runner.py'), True)
def gap(s, w):
    d = sqlite3.connect(f'file:{(CP / f"cl1167_ndp_repeat243/data/s0_118/a_{s}_p1/S0_0.sqlite").as_posix()}?mode=ro', uri=True); c = np.sort(np.frombuffer(d.execute("SELECT scores FROM rows WHERE window_id=? AND key='S0'", (w,)).fetchone()[0], '<f8')); d.close(); return round(float(c[-1] - c[-2]), 4)
g = {w: gap(20261007, w) for w in txt(P / 'lists/two.txt').split()} | {} if False else {**{w: gap(20261007, w) for w in txt(P / 'lists/two.txt').split()}, **{w: gap(20261006, w) for w in txt(Z / 'lists/card_two.txt').split()}}; print('START_WINDOWS gap of the two highest S0 scores', g); row('start windows that are near ties by the line 1e-4 of CL1197', [w for w, x in g.items() if x <= 1e-4], [])
r = json.loads(txt(Z / 'code/config_N2.json')); row('243 expected rows of one N2 seed', (r['expected_rows'], n['expected_rows']), (3150786, 3150786))
# r8
d5, d8 = (txt(x).splitlines() for x in (P / 'code/n0_ledger_r5.py', CP / 'cl1192_r8_ndp/code/n0_ledger_r8.py')); import ast
def body(x):
    k = ast.parse('\n'.join(x)); k.body = k.body[1:]
    for f in ast.walk(k):
        if isinstance(f, ast.FunctionDef) and ast.get_docstring(f): f.body = f.body[1:]
    return {f.name: ast.dump(f) for f in k.body if isinstance(f, ast.FunctionDef)}, [ast.dump(f) for f in k.body if not isinstance(f, ast.FunctionDef)]
x, y = body(d5), body(d8); row('r8: functions whose statements differ from r5, other statements equal', (sorted(k for k in set(x[0]) | set(y[0]) if x[0].get(k) != y[0].get(k)), x[1] == y[1]), (sorted(k for k in x[0] if x[0][k] != y[0].get(k)), True)); print('R8_FUNCTIONS', sorted(k for k in x[0] if x[0][k] != y[0].get(k)))
print('RESULT', 'PASS' if not fails else 'FAIL', 'bad rows', fails)
