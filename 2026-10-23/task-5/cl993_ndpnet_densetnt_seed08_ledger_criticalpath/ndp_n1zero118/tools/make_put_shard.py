"""Build scripts/test118_ndp_<NN>.sh: puts the programs of the NDPNet job and test_shard_ndp.py into dense_checks118_20261214/ndp07_test_<NN> and runs the test on the processor. Usage: make_put_shard.py <NN>"""
import base64, gzip, hashlib, io, sys, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[1]; nn = sys.argv[1]; C = '/home/thsxw/dense_checks118_20261214'; O = f'{C}/ndp07_test_{nn}'; L = '/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_dense_checks118'
F = {f'code/{n}': (H / 'code' / n).read_bytes() for n in ('n0_ledger_r5.py', 'run_ndp.py', 'check_ndp.py', 'nas_store.py', 'total_ndp.py')}; F['code/test_shard_ndp.py'] = (H / 'tools/test_shard_ndp.py').read_bytes(); F |= {f'lists/{p.name}': p.read_bytes().replace(b'\r\n', b'\n') for p in sorted((H / 'lists').glob('*.txt'))}; assert sum(k.startswith('lists/') for k in F) == 49 and not any(b'\r' in b for b in F.values()), [k for k, b in F.items() if b'\r' in b]
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as t:
    for k, b in sorted(F.items()): q = tarfile.TarInfo(k); q.size = len(b); q.mode = 0o644; t.addfile(q, io.BytesIO(b))
b64 = '\n'.join(base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode().split()); sums = ''.join(f'{hashlib.sha256(b).hexdigest()}  {k}\n' for k, b in sorted(F.items()))
t = f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1187 section 3 on 118: known-answer test of the programs of the NDPNet zero N1 job of seed 07, real weight on the processor, two windows, no labels. New folders only: {O} and {L}/ndp07_test_{nn}. Deletes nothing, no card.
set -eu; O={O}; D={L}/ndp07_test_{nn}; H=/home/thsxw/ndp_hours118_20261211; test -e $O && {{ echo REFUSED_exists; exit 1; }}; mkdir $O $O/tmp; base64 -d > $O/bundle.tgz <<'B64'
{b64}
B64
tar -xzf $O/bundle.tgz -C $O; cd $O; sha256sum -c --quiet - <<'SUMS' && echo DIGESTS_OK
{sums}d48928581c3706c246ce34207bdc7e8ac58dd1e2e8bf3ababcbf75278f2cecec  {C}/ndp07_inputs/formal_s0_20261007.npz
66d009f1ef2dfa59b8bbaf03e18a146d8ec6bdd042843eb96deb7aa7425c64e7  {C}/ndp07_inputs/formal_s0_20261007.json
6bfadb0329ab2de0f7bb7417088b9bb65935e6c862760f9ae531cf6b12e33f8e  /home/thsxw/ndpnet_womd_prep_20261202/formal_06_07/20261007/epoch32.ckpt
SUMS
sha256sum /home/thsxw/cl1147_118_abd/runs/a_20261007_p1/S0_0.sqlite
export CUDA_VISIBLE_DEVICES= TMPDIR=$O/tmp XDG_CACHE_HOME=$O/tmp XDG_CONFIG_HOME=$O/tmp MPLCONFIGDIR=$O/tmp TORCH_HOME=$O/tmp PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 N0_MAIN_ENTRY=$H/entry N0_SOURCES=$H/sources
set +e; nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B code/test_shard_ndp.py $O/code $O/work $D /home/thsxw/ndpnet_womd_prep_20261202/formal_06_07/20261007/epoch32.ckpt /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1 $O/lists/two.txt $O/lists {C}/ndp07_inputs/formal_s0_20261007.npz /home/thsxw/cl1147_118_abd/runs/a_20261007_p1/S0_0.sqlite 2>&1; echo "EXIT $?"
df -B1 --output=avail / | tail -1; du -sh $O $D; tail -2 /home/thsxw/dense_main118_20261214/job.log | cut -c1-200; date -Is
'''
(H / f'scripts/test118_ndp_{nn}.sh').open('xb').write(t.encode()); print(len(t), hashlib.sha256(t.encode()).hexdigest())
