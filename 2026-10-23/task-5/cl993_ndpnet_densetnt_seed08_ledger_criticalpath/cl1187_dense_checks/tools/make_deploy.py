"""Builds scripts/deploy118_02.sh: new programs (K and D in memory) and configuration into the job folder, whose first version (K on the NAS, ended by me at 14:04) stays under first_version; then the tests t01 (YIELD, go on, all pass, total), t02 (an entry that adds dx to y: must stop as MISMATCH), t03 (an entry that raises OSError: three tries, then exit 4) and seed_free. Nothing is armed."""
import base64, hashlib, io, json, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[1]; J = '/home/thsxw/dense_checks118_20261214'; O = '/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_dense_checks118'; Z = '/home/thsxw/dense_n1zero118_20261213'; N = '/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1'; sha = lambda b: hashlib.sha256(b).hexdigest()
F = {f'code/{n}': (H / 'code' / n).read_bytes() for n in ('n0_checks_r6.py', 'n0_ledger_r4.py', 'n0_marker_readback_r2.py', 'n0_landed_check_r3.py', 'make_lists.py', 'run_checks.py', 'total_checks.py', 'seed_free.py', 'kd_in_memory.py')}; L = (H / 'outputs/lists_pc/LIST').read_bytes(); src = H.parent
base = dict(job=J, marker_root=J + '/marker', inputs=N, entry=Z + '/entry', sources=Z + '/sources', python=['nice', '-n', '19', '/home/thsxw/cl820/cl823/venv/bin/python'], arms='main:0,N1:0,N1b:0,N2:0,N1:0.1,N1b:0.1,N2:0.01,N2:0.1', deltas='0.1', main_runs='/home/thsxw/dense_main118_20261214/runs', main_ref=None, slow=1.15, rate_every_s=600, poll_s=5, stagger_s=4, retry_s=300,
            digests={**{k: sha(v) for k, v in F.items()}, 'lists/LIST': sha(L), **{l.split()[1]: l.split()[0] for l in ()}})
for l in L.decode().splitlines(): d, n = l.split()[:2]; base['digests'][f'lists/{n}'] = d
def test(name, entry, lists, **kw):
    T = f'{J}/tests02/{name}'; f = {**F, 'code/n0_ledger_r4.py': entry}; out = {f'tests02/{name}/{k}': v for k, v in f.items()}; ls = b''
    for i, w in enumerate(lists): b = ('\n'.join(w) + '\n').encode(); out[f'tests02/{name}/lists/c{i:03d}.txt'] = b; ls += f'{sha(b)}  c{i:03d}.txt {len(w)} 0\n'.encode()
    out[f'tests02/{name}/lists/LIST'] = ls; c = {**base, 'job': T, 'marker_root': T + '/marker', 'windows_expected': sum(map(len, lists)), 'rate_every_s': 20, 'retry_s': 1, 'stagger_s': 1, 'poll_s': 1, **kw, 'digests': {k[len(f'tests02/{name}/'):]: sha(v) for k, v in out.items()}}
    out[f'tests02/{name}/config.json'] = json.dumps(c, indent=1).encode(); out[f'tests02/{name}/WORKERS'] = b'2\n'; return out
W = json.loads((H / 'outputs/TEST_WINDOWS.json').read_text()); e = F['code/n0_ledger_r4.py'].decode(); a = 's.center_y = float(np.float64(s.center_y) + np.float64(dy))'; assert e.count(a) == 1; b = '            xy, scores = marker_output(row[\'window_id\'], key)'; assert e.count(b) == 1, e.count(b)
tree = {**F, 'config.json': json.dumps(base, indent=1).encode(), 'WORKERS': b'12\n', **test('t01', F['code/n0_ledger_r4.py'], W), **test('t02', e.replace(a, a.replace('(dy)', '(dx)')).encode(), W[:1]), **test('t03', e.replace(b, "            raise OSError('stand-in: the rows cannot be stored')").encode(), W[:1]), 'tests02/eight.txt': ('\n'.join(W[0] + W[1]) + '\n').encode()}
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:gz') as t:
    for k, v in sorted(tree.items()): i = tarfile.TarInfo(k); i.size = len(v); i.mode = 0o644; t.addfile(i, io.BytesIO(v))
B = buf.getvalue(); s = f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1187 section 2 item 2 on 118: second version of the all-window check job (K and D in memory, nothing on the NAS) and its tests (CPU, 8 small windows). Starts no production run. Deletes nothing.
set -eu
J={J}; O={O}; N={N}; PY="nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B"; echo "cores $(nproc --all) allowed $(grep Cpus_allowed_list /proc/self/status | cut -f2)"; test -e $J/first_version && {{ echo REFUSED_moved_before; exit 1; }}; test -z "$(pgrep -u "$(id -u)" -f "$J/")" || {{ echo REFUSED_running; exit 1; }}; mkdir $J/first_version; mv -n $J/code $J/config.json $J/WORKERS $J/tests $J/bundle.tgz $J/first_version/
base64 -d > $J/bundle_02.tgz <<'B64'
{base64.encodebytes(B).decode()}B64
echo "{sha(B)}  $J/bundle_02.tgz" | sha256sum -c; tar -xzf $J/bundle_02.tgz -C $J; echo "{sha(L)}  $J/lists/LIST" | sha256sum -c; (cd $J/lists; awk '{{{{print $1"  "$2}}}}' LIST | sha256sum -c --quiet && echo LISTS_OK)
cmp $J/code/n0_ledger_r4.py /home/thsxw/dense_main118_20261214/code/n0_ledger_r4.py && echo ENTRY_SAME_AS_MAIN; for f in registered_pool.py shared_actions.py womd_roster.py scenario_descriptor_set.pb; do cmp {Z}/entry/$f /home/thsxw/dense_s0pre118_20261213/entry/$f && echo SAME $f; done
set +e; r() {{ echo "== $1: $2"; $PY $J/tests02/$1/code/run_checks.py $J/tests02/$1/config.json 2>&1 | cut -c1-700; echo "EXIT ${{PIPESTATUS[0]}}"; }}
touch $J/tests02/t01/YIELD; r t01 "YIELD there: 91"; mv $J/tests02/t01/YIELD $J/tests02/t01/YIELD_before; r t01 "must pass: 0"; r t02 "an entry that adds dx to y: 3"; cat $J/tests02/t02/MISMATCH; r t03 "an entry that cannot store: 4"
export N0_MAIN_ENTRY={Z}/entry N0_SOURCES={Z}/sources CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; $PY $J/code/seed_free.py $J/code/n0_ledger_r4.py $N $J/tests02/eight.txt $J/tests02/seed_free_scratch $J/tests02/seed_free.json | tail -1; du -sh $O $J
'''
(H / 'scripts/deploy118_02.sh').open('xb').write(s.encode()); print(sha(json.dumps(base, indent=1).encode()), len(B), len(s))
