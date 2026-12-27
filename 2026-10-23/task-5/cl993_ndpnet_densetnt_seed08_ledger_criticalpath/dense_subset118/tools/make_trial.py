"""Build scripts/trial118_card_<NN>.sh: the two trial windows through the whole path (forwards, checks, lab drive) with the real model, seed 06, twice on each card of 118. Usage: make_trial.py <NN>"""
import base64, gzip, hashlib, io, sys, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; nn = sys.argv[1]; O = f'/home/thsxw/dense_checks118_20261214/subset_trial_{nn}'; D = f'/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_dense_subset118/trial_{nn}'; Z = '/home/thsxw/dense_n1zero118_20261213'; h = lambda b: hashlib.sha256(b).hexdigest()
F = {f'code/{n}': (H / 'code' / n).read_bytes() for n in ('run_shard.py', 'check_pos.py', 'nas_store.py', 'same_as_trial.py')}; F['code/n0_ledger_r7.py'] = (CP / 'cl1187_landed_f4/code/n0_ledger_r7.py').read_bytes(); F['two.txt'] = (H / 'shards/two.txt').read_bytes(); assert not any(b'\r' in b for b in F.values())
F['make_trial_json.py'] = b'''"""TRIAL.json from the four records: the rows of each arm must be the same in both runs of a card and on both cards."""
import json, sys
from pathlib import Path
R = {n: json.loads(Path(f'rec/{n}.json').read_text()) for n in ('gpu0_a', 'gpu0_b', 'gpu1_a', 'gpu1_b')}; d = {n: {a: v['rows_sha256'] for a, v in r['stored'].items()} for n, r in R.items()}
for n, r in R.items(): print('RUN', n, 'exit', r['exit'], 'card GiB at most', round(r['card_bytes_reserved_at_most'] / 2 ** 30, 2), r['seconds'], json.dumps(r['arms']), 'negatives', len(r['negatives']), set(r['negatives'].values()), 'reached', r['reached'])
print('SAME_CARD', d['gpu0_a'] == d['gpu0_b'], d['gpu1_a'] == d['gpu1_b'], 'SAME_ACROSS_CARDS', d['gpu0_a'] == d['gpu1_a'])
ok = all(r['exit'] == 0 and len(r['stored']) == 4 for r in R.values()) and len({json.dumps(x, sort_keys=True) for x in d.values()}) == 1
if ok: Path('TRIAL.json').open('x').write(json.dumps(dict(rows_sha256=d['gpu0_a'], windows=Path('two.txt').read_text().split(), seed=20261006, records=sorted(R), code=R['gpu0_a']['code']), indent=1)); print(Path('TRIAL.json').read_text())
print('TRIAL', 'PASS' if ok else 'FAIL'); sys.exit(not ok)
'''
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as t:
    for k, b in sorted(F.items()): q = tarfile.TarInfo(k); q.size = len(b); q.mode = 0o644; t.addfile(q, io.BytesIO(b))
b64 = '\n'.join(base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode().split()); sums = ''.join(f'{h(b)}  {k}\n' for k, b in sorted(F.items()))
t = f'''nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1187 section 2 item 6 and CL1192 section 3 on 118: card trial of the 0.1 m reading subset, two windows, 234 forwards a run, seed 06, no labels; twice on each card, beside the main rewrite. New folders only. Deletes nothing.
set -eu; O={O}; D={D}; Z={Z}; test -e $O && {{ echo REFUSED_exists; exit 1; }}; test -e $D && {{ echo REFUSED_drive_folder_exists; exit 1; }}; grep -q " /home/thsxw/labdrive_home fuse.sshfs " /proc/self/mounts || {{ echo REFUSED_not_mounted; exit 1; }}
for g in 0 1; do [ "$(nvidia-smi -i $g --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 4000 ] || {{ echo REFUSED_card_memory; exit 1; }}; done
mkdir $O $O/tmp $O/rec $O/runs; mkdir -p $D; base64 -d > $O/bundle.tgz <<'B64'
{b64}
B64
tar -xzf $O/bundle.tgz -C $O; cd $O; sha256sum -c --quiet - <<'SUMS' && echo DIGESTS_OK
{sums}SUMS
export TMPDIR=$O/tmp XDG_CACHE_HOME=$O/tmp XDG_CONFIG_HOME=$O/tmp MPLCONFIGDIR=$O/tmp TORCH_HOME=$O/tmp CUDA_CACHE_PATH=$O/tmp PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 N0_MAIN_ENTRY=$Z/entry N0_SOURCES=$Z/sources
one() {{ # card name uuid run
  printf '{{"entry_dir": "%s", "acts_dir": "%s", "seed": 20261006, "checkpoint": "%s", "weight": "%s", "inputs": "%s", "windows": "%s", "device": "cuda:0", "run": "%s", "final": "%s", "record": "%s", "entry_limit_s": 900, "table": "%s", "baseline": "trial"}}\\n' $O/code $Z/entry /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_20261006/last.pt 3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1 $O/two.txt $O/runs/$1_$3 $D/$1_$3 $O/rec/$1_$3.json 7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90 > $O/$1_$3.spec.json
  CUDA_VISIBLE_DEVICES=$2 /home/thsxw/cl820/cl823/venv/bin/python -B $O/code/run_shard.py $O/$1_$3.spec.json > $O/$1_$3.log 2>&1; echo "$(date -Is) RC $1_$3 $?"
}}
set +e; date -Is; ( one gpu0 GPU-24d17003-cd42-7adc-fa80-2da689e6f151 a; one gpu0 GPU-24d17003-cd42-7adc-fa80-2da689e6f151 b ) & ( one gpu1 GPU-911e7491-9515-5b40-860a-2a3e24c60be8 a; one gpu1 GPU-911e7491-9515-5b40-860a-2a3e24c60be8 b ) & sleep 25; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader; wait
grep -h "Error\\|FAIL\\|UNEQUAL\\|HOLDING" $O/*.log | head; export CUDA_VISIBLE_DEVICES=; /home/thsxw/cl820/cl823/venv/bin/python -B make_trial_json.py; echo "EXIT $?"; sha256sum TRIAL.json; ls -l $D; tail -2 /home/thsxw/dense_main118_20261214/job.log | cut -c1-200; date -Is
'''
(H / f'scripts/trial118_card_{nn}.sh').open('xb').write(t.encode()); print(len(t), h(t.encode()))
