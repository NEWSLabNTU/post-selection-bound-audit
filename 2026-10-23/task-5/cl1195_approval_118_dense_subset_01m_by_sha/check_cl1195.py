"""CL1195: the start package of the DenseTNT 0.1 m subset on 118, checked from PC files. No server. Prints observed and expected."""
import base64, hashlib, io, json, re, tarfile
from pathlib import Path
T5 = Path(r'D:\Codex\2026-10-23\task-5'); CP = T5 / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'; R = CP / 'dense_subset118'; REC = CP / 'n0_entry/records'
sha = lambda b: hashlib.sha256(b).hexdigest(); fails = 0
def row(n, got, want):
    global fails; ok = got == want; fails += not ok; print('OK  ' if ok else 'BAD ', n, '| observed', got, '| expected', want)
def unpack(t):
    z = tarfile.open(fileobj=io.BytesIO(base64.b64decode(t.split("<<'B64'\n")[1].split('\nB64\n')[0]))); return {m.name: z.extractfile(m).read() for m in z.getmembers() if m.isfile()}
def sums(t): return {n: s for s, n in re.findall(r'(?m)^([0-9a-f]{64})  (\S+)$', t.split("<<'SUMS'")[1].split('\nSUMS\n')[0])}
arm = (R / 'scripts/arm118_subset_02.sh').read_text(encoding='utf-8'); A, S = unpack(arm), sums(arm); rel = {k: v for k, v in S.items() if not k.startswith('/')}
row('arm bundle files equal SUMS', {k: sha(v) for k, v in A.items()} == rel, True); row('arm entries in SUMS', (len(S), len(rel)), (126, 106))
def pc(k): return CP / 'cl1187_landed_f4' / k if k.endswith('n0_ledger_r7.py') else R / 'shards' / k[6:] if k.startswith('lists/') else R / k
row('arm bundle files differing from the PC copies', [k for k, v in A.items() if pc(k).read_bytes() != v], [])
row('entry in the bundle is r7', S['code/n0_ledger_r7.py'][:16], 'd5cd644b1dd6e799')
W = [w for k, v in A.items() if re.match(r'lists/t\d\d\.txt$', k) for w in v.decode().split()]
Z = [w for k in range(12) for w in (CP / f'dense_n1zero118/shards/s{k:02d}.txt').read_text().split()]
row('96 lists hold every window once', (len([k for k in A if re.match(r'lists/t\d\d\.txt$', k)]), len(W), len(set(W)), set(W) == set(Z)), (96, 5858, 5858, True))
job = A['code/subset_job.sh'].decode(); allsh = job + ''.join((R / f'scripts/{n}').read_text(encoding='utf-8') for n in ('again118_subset_02.sh', 'yield118_subset_02.sh', 'progress118_subset_02.sh', 'baseline_main118_118_subset_02.sh', 'baseline_reader133_118_subset_02.sh')) + re.sub(r'(?m)^[A-Za-z0-9+/=]{40,}$', '', arm)
row('risky commands in the job and the six scripts', re.findall(r'(?m)(?:^|[;&|({]\s*|\s)(rm|rmdir|mv|kill|pkill|killall|truncate|shred|dd)\s', allsh), [])
row('deleting or killing calls in the programs', [k for k, v in A.items() if k.endswith('.py') and re.search(rb'os\.remove|os\.unlink|\.unlink\(|rmtree|os\.kill|\.terminate\(', v)], [])
tr = json.loads(A['code/TRIAL.json']); row('trial was run with the programs of the bundle', all(S[f'code/{n}'] == d for n, d in tr['code'].items()), True)
raw = (REC / 'cl1187_subset_trial_01').read_text(encoding='utf-8'); row('trial digests in the raw card record', [k for k, v in tr['rows_sha256'].items() if f'"{k}": "{v}"' not in raw], [])
# the strings the job waits for, against what the approved zero N2 programs write
tn = (CP / 'dense_n2zero118/code/total_n2.py').read_text(encoding='utf-8'); nj = (CP / 'dense_n2zero118/code/n2zero_job.sh').read_text(encoding='utf-8')
t = json.dumps({**{str(s): dict(rows=3150786, bitwise_equal=3150786, gate_v=dict(rows_not_equal=0, windows_not_equal=0, first_choice_differs=0, max_m=0.0), bytes=1, shards=[dict(run='a')]) for s in (1, 2, 3)}, **dict(bad=[], one_shard_missing='fails as required', exit=0)}, indent=1)
row('gate V strings in a total of that form', (t.count('"rows_not_equal": 0,'), t.count('"bitwise_equal": 3150786,'), '"exit": 0' in t), (3, 3, True))
row('total_n2 writes fields in that order', 'bitwise_equal=sum(' in tn and 'gate_v=dict(rows_not_equal=' in tn and 'json.dumps(res, indent=1)' in tn, True)
row('end line of the N2 job has the waited form', 'log "JOB_END lanes rc $r0 $r1 shards done $n of 36 total rc=$rt free ' in nj and ' JOB_END lanes rc 0 0 shards done 36 of 36 total rc=0 ' in job, True)
# the rehearsal: the stand-in arm script differs only where listed
rh = (R / 'scripts/rehearse118_subset_01.sh').read_text(encoding='utf-8'); sa = base64.b64decode(rh.split("/arm.sh <<'B64X'\n")[1].split('B64X\n')[0]).decode(); B = unpack(sa)
row('files the rehearsal replaced', sorted(k for k in A if A[k] != B.get(k)), ['code/TRIAL.json', 'code/subset_job.sh', 'lists/t00.txt', 'lists/t01.txt', 'lists/t02.txt'])
p, q = job.splitlines(), B['code/subset_job.sh'].decode().splitlines(); row('job lines the rehearsal replaced', [i + 1 for i, (x, y) in enumerate(zip(p, q)) if x != y] if len(p) == len(q) else 'length', [9, 10, 13, 14])
c = (REC / 'cl1187_state118_02').read_text(encoding='utf-8'); row('input checks passed and not passed by 15:50', (len(re.findall(r'(?m) ptu rc=0 PASS ', c)), re.findall(r'not PASS: (\d+)', c)), (8, ['0']))
n = (CP / 'cl1147_118_abd/outputs/NUMBERS_ABD_01.txt').read_text(encoding='utf-8'); row('rows per s with 1, 2, 3 processes a card', re.findall(r'(?m)^D \d processes per_s (\S+)', n), ['86.13', '132.47', '77.21'])
print('FORWARDS', json.loads((R / 'shards/LISTS.json').read_text())['forwards_per_seed'], 'hours three seeds at 0.01698 s, four processes', round(3 * 12294492 * .01698 / 4 / 3600, 1), 'at 132.47 a card', round(3 * 12294492 / 264.94 / 3600, 1))
print('RESULT', 'PASS' if not fails else 'FAIL', 'bad rows', fails)
