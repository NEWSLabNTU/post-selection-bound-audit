"""Build scripts/test118_shard_<NN>.sh: puts the programs of the subset job and test_shard_118.py into JC/subset_test_<NN>/code and runs the test on the processor. Usage: make_put_shard.py <NN>"""
import base64, gzip, hashlib, io, sys, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; nn = sys.argv[1]; O = f'/home/thsxw/dense_checks118_20261214/subset_test_{nn}'; L = '/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_dense_checks118'; Z = '/home/thsxw/dense_n1zero118_20261213'
F = {f'code/{n}': (H / 'code' / n).read_bytes() for n in ('run_shard.py', 'check_pos.py', 'nas_store.py', 'same_as_trial.py', 'total_subset.py')}; F['code/test_shard_118.py'] = (H / 'tools/test_shard_118.py').read_bytes(); F['code/n0_ledger_r7.py'] = (CP / 'cl1187_landed_f4/code/n0_ledger_r7.py').read_bytes(); F['code/n0_landed_check_r4.py'] = (CP / 'cl1187_landed_f4/code/n0_landed_check_r4.py').read_bytes()
F |= {f'lists/{p.name}': p.read_bytes() for p in sorted((H / 'shards').glob('t*.txt'))}; assert sum(k.startswith('lists/') for k in F) == 97 and not any(b'\r' in b for b in F.values()), [k for k, b in F.items() if b'\r' in b]
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as t:
    for k, b in sorted(F.items()): q = tarfile.TarInfo(k); q.size = len(b); q.mode = 0o644; t.addfile(q, io.BytesIO(b))
b64 = '\n'.join(base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode().split()); sums = ''.join(f'{hashlib.sha256(b).hexdigest()}  {k}\n' for k, b in sorted(F.items()) if k.startswith('code/'))
t = f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1187 section 2 item 6 on 118: known-answer test of the programs of the 0.1 m reading subset, real model on the processor, two windows, no labels. New folders only: {O} and {L}/subset_test_{nn}. Deletes nothing, no card.
set -eu; O={O}; D={L}/subset_test_{nn}; Z={Z}; test -e $O && {{ echo REFUSED_exists; exit 1; }}; mkdir $O $O/tmp; base64 -d > $O/bundle.tgz <<'B64'
{b64}
B64
tar -xzf $O/bundle.tgz -C $O; cd $O; sha256sum -c --quiet - <<'SUMS' && echo DIGESTS_OK
{sums}SUMS
export CUDA_VISIBLE_DEVICES= TMPDIR=$O/tmp XDG_CACHE_HOME=$O/tmp XDG_CONFIG_HOME=$O/tmp MPLCONFIGDIR=$O/tmp TORCH_HOME=$O/tmp PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 N0_MAIN_ENTRY=$Z/entry N0_SOURCES=$Z/sources
set +e; nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B code/test_shard_118.py $O/code $O/work $D /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_20261006/last.pt /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1 $O/lists/two.txt $Z/entry $O/lists 2>&1; echo "EXIT $?"
df -B1 --output=avail / | tail -1; du -sh $O $D; tail -3 /home/thsxw/dense_main118_20261214/job.log | cut -c1-200; date -Is
'''
(H / f'scripts/test118_shard_{nn}.sh').open('xb').write(t.encode()); print(len(t), hashlib.sha256(t.encode()).hexdigest())
