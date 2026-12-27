"""Builds scripts/deploy118_03.sh (programs, lists and configuration of the third version into JC/round03, and its tests; nothing is armed) and scripts/start118_03.sh (the production start, only after approval). Tests: r4 and r7 on the same two windows with the real model (same rows, same displacements); r4 on a window where it stops; t01 six windows where r4 stops plus small ones: all pass; t02 an entry that adds dx to y must stop as MISMATCH."""
import base64, hashlib, io, json, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; D = CP / 'cl1187_dense_checks'; JC = '/home/thsxw/dense_checks118_20261214'; J = JC + '/round03'; Z = '/home/thsxw/dense_n1zero118_20261213'; N = '/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1'; CK = '/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_20261006/last.pt'; sha = lambda b: hashlib.sha256(b).hexdigest()
F = {f'code/{n}': (H / 'code' / n).read_bytes() for n in ('n0_ledger_r7.py', 'n0_landed_check_r4.py', 'n0_checks_r7.py', 'kd_in_memory_02.py', 'total_checks_02.py', 'run_checks_02.py')}; F['code/n0_marker_readback_r2.py'] = (D / 'code/n0_marker_readback_r2.py').read_bytes()
L = {p.name: p.read_bytes() for p in (D / 'outputs/lists_pc').iterdir()}; assert len(L) == 145; LS = {f'lists/{k}': v for k, v in L.items()}; assert all(sha(L[x.split()[1]]) == x.split()[0] for x in L['LIST'].decode().splitlines())
base = dict(job=J, marker_root=J + '/marker', inputs=N, entry=Z + '/entry', sources=Z + '/sources', python=['nice', '-n', '19', '/home/thsxw/cl820/cl823/venv/bin/python'], arms='main:0,N1:0,N1b:0,N2:0,N1:0.1,N1b:0.1,N2:0.01,N2:0.1', deltas='0.1', main_runs='/home/thsxw/dense_main118_20261214/runs', main_ref=0.016980383296358318, slow=1.15, rate_every_s=600, poll_s=5, stagger_s=4, retry_s=300, digests={k: sha(v) for k, v in {**F, **LS}.items()})
def test(name, entry, lists):
    T = f'{J}/tests/{name}'; out = {f'tests/{name}/{k}': v for k, v in {**F, 'code/n0_ledger_r7.py': entry}.items()}; ls = b''
    for i, w in enumerate(lists): b = ('\n'.join(w) + '\n').encode(); out[f'tests/{name}/lists/c{i:03d}.txt'] = b; ls += f'{sha(b)}  c{i:03d}.txt {len(w)} 0\n'.encode()
    out[f'tests/{name}/lists/LIST'] = ls; c = {**base, 'job': T, 'marker_root': T + '/marker', 'windows_expected': sum(map(len, lists)), 'rate_every_s': 60, 'retry_s': 1, 'stagger_s': 1, 'poll_s': 1, 'digests': {k[len(f'tests/{name}/'):]: sha(v) for k, v in out.items()}}
    out[f'tests/{name}/config.json'] = json.dumps(c, indent=1).encode(); out[f'tests/{name}/WORKERS'] = b'4\n'; return out
W = json.loads((D / 'outputs/TEST_WINDOWS.json').read_text()); SIX = ['a1bdf5c2af01557a', 'c7df0c167768db70', '46a12cf2da1fdda8', 'fa1c86622e13fc98', '2f80f518f809b6f7', '22e74fd4242da47d']; assert not set(SIX) & set(W[0] + W[1]); e = F['code/n0_ledger_r7.py'].decode(); a = 's.center_y = float(np.float64(s.center_y) + np.float64(dy))'; assert e.count(a) == 1
same = '''import json, sqlite3, sys
import numpy as np
a, b = sys.argv[1:3]; n = [0, 0, 0]; bad = []
for arm in ('N1_0.1', 'N1b_0.1', 'N2_0.01', 'N2_0.1'):
    p, q = (sqlite3.connect(f'file:{x}/{arm}.sqlite?mode=ro', uri=True) for x in (a, b)); r = [list(c.execute('SELECT * FROM rows')) for c in (p, q)]; l = [list(c.execute('SELECT * FROM landed')) for c in (p, q)]; n[0] += len(r[0]); n[1] += len(l[0]); r[0] == r[1] or bad.append(arm + ' rows')
    for x, y in zip(*l): u, v = np.frombuffer(x[3], '<f4').astype('<f8'), np.frombuffer(y[3], '<f8'); n[2] += int(np.isfinite(v).sum()); (x[:3] == y[:3] and np.array_equal(u, v, equal_nan=True)) or bad.append(arm + ' landed')
    len(l[0]) == len(l[1]) or bad.append(arm + ' landed count')
print('SAME_R4_R7', 'PASS' if not bad and min(n) > 0 else 'FAIL', 'rows', n[0], 'landed rows', n[1], 'values', n[2], bad[:5]); sys.exit(bool(bad))
'''
tree = {**F, **LS, 'config.json': json.dumps(base, indent=1).encode(), 'WORKERS': b'8\n', **test('t01', F['code/n0_ledger_r7.py'], [SIX[:2], SIX[2:], W[0], W[1]]), **test('t02', e.replace(a, a.replace('(dy)', '(dx)')).encode(), W[:1]), 'tests/same.py': same.encode(), 'tests/n0_ledger_r4.py': (D / 'code/n0_ledger_r4.py').read_bytes(), 'tests/two.txt': (CP / 'dense_n1zero118/shards/cpu_two.txt').read_bytes(), 'tests/one.txt': (SIX[0] + '\n').encode()}; assert not any(b'\r' in v for v in tree.values())
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:gz') as t:
    for k, v in sorted(tree.items()): i = tarfile.TarInfo(k); i.size = len(v); i.mode = 0o644; t.addfile(i, io.BytesIO(v))
B = buf.getvalue(); smi = 'nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader\n'; s = smi + f'''# CL1187 section 2 item 2 on 118: third version of the all-window checks, against entry r7, and its tests (CPU, few windows). New folder {J}. Starts no production run. Deletes nothing.
set -eu
JC={JC}; J={J}; N={N}; PY="nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B"; test -e $J && {{ echo REFUSED_exists; exit 1; }}; grep -q " JOB_END rc=3 MISMATCH " $JC/job.log || {{ echo "REFUSED the first job has not ended"; tail -2 $JC/job.log; exit 1; }}; mkdir $J
base64 -d > $J/bundle_03.tgz <<'B64'
{base64.encodebytes(B).decode()}B64
echo "{sha(B)}  $J/bundle_03.tgz" | sha256sum -c; tar -xzf $J/bundle_03.tgz -C $J; (cd $J/lists; awk '{{print $1"  "$2}}' LIST | sha256sum -c --quiet && echo LISTS_OK); mkdir $J/tests/tmp
export N0_MAIN_ENTRY={Z}/entry N0_SOURCES={Z}/sources CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 TMPDIR=$J/tests/tmp XDG_CACHE_HOME=$J/tests/tmp XDG_CONFIG_HOME=$J/tests/tmp MPLCONFIGDIR=$J/tests/tmp TORCH_HOME=$J/tests/tmp; set +e
for v in r4 r7; do p=$J/tests/n0_ledger_r4.py; [ $v = r7 ] && p=$J/code/n0_ledger_r7.py; $PY $p --model densetnt --seed 20261006 --checkpoint {CK} --inputs $N --output $J/tests/real_$v --arms N1:0.1,N1b:0.1,N2:0.01,N2:0.1 --windows $J/tests/two.txt --device cpu > $J/tests/real_$v.log 2>&1; echo "real model, two windows, $v EXIT $?"; done; $PY $J/tests/same.py $J/tests/real_r4 $J/tests/real_r7
$PY $J/tests/n0_ledger_r4.py --model densetnt --seed 20261006 --inputs $N --output $J/tests/stops_r4 --arms N1:0.1 --windows $J/tests/one.txt --predictor marker > $J/tests/stops_r4.log 2>&1; echo "r4 on a window where it stops EXIT $? $(tail -1 $J/tests/stops_r4.log)"
r() {{ echo "== $1: $2"; $PY $J/tests/$1/code/run_checks_02.py $J/tests/$1/config.json 2>&1 | cut -c1-900; echo "EXIT ${{PIPESTATUS[0]}}"; }}
r t01 "must pass: 0"; r t02 "an entry that adds dx to y: 3"; cat $J/tests/t02/MISMATCH; du -sh $J; date -Is
'''
(H / 'scripts/deploy118_03.sh').open('xb').write(s.encode()); st = smi + f'''# CL1187 section 2 item 2 on 118: production start (or start again) of the all-window checks against entry r7, CPU only, lowest priority. Refuses while a MISMATCH or a YIELD file is there. Deletes nothing.
set -eu; J={J}; test -e $J/MISMATCH && {{ echo REFUSED_MISMATCH; cat $J/MISMATCH; exit 1; }}; test -e $J/YIELD && {{ echo REFUSED_YIELD; exit 1; }}; tmux has-session -t "=cl1187_checks03" 2>/dev/null && {{ echo REFUSED_running; exit 1; }}
echo "{sha(json.dumps(base, indent=1).encode())}  $J/config.json" | sha256sum -c; echo "{sha(F['code/run_checks_02.py'])}  $J/code/run_checks_02.py" | sha256sum -c
tmux new-session -d -s cl1187_checks03 "/home/thsxw/cl820/cl823/venv/bin/python -B $J/code/run_checks_02.py $J/config.json >> $J/job.log 2>&1"; sleep 45; cut -c1-220 $J/job.log; tmux ls; free -g | head -2; df -B1 --output=avail / | tail -1
'''
(H / 'scripts/start118_03.sh').open('xb').write(st.encode())
for n in ('deploy118_03.sh', 'start118_03.sh'): b = (H / 'scripts' / n).read_bytes(); print(sha(b), n, len(b))
(H / 'PLAN_DIGESTS_R7_01.txt').open('x', newline='\n').write(''.join(f'{sha(v)}  {k}\n' for k, v in F.items()) + f'{sha(json.dumps(base, indent=1).encode())}  config.json\n')
