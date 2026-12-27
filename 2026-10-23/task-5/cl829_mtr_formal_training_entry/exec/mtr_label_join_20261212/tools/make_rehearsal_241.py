"""Self-contained launcher of the synthetic label-join rehearsal on 241 (CPU).  usage: python -B tools/make_rehearsal_241.py R1 RUN_NAME
Carries R1/code as a tar, the stand-in maker, the checker and the registered sentences cut from the frozen registration by line."""
import base64
import gzip
import hashlib
import io
import json
import re
import sys
import tarfile
from pathlib import Path

H = Path(__file__).resolve().parent.parent
T5 = H.parent.parent.parent
rel, run = sys.argv[1], sys.argv[2]
sha = lambda b: hashlib.sha256(b).hexdigest()
reg = (T5 / 'cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md').read_bytes()
assert sha(reg) == '739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87'
lines = reg.decode('utf-8').splitlines()
plan = (T5 / 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md').read_bytes().decode('utf-8')


def quote(start):
    hit = [x[2:].strip() for x in lines if x.startswith('> ' + start)]
    assert len(hit) == 1, (start, len(hit))
    return hit[0]


def position(i):
    hit = [x[3:].strip() for x in lines if x.startswith('%d. {Zero | Δ} lies' % i)]
    assert len(hit) == 1
    x = hit[0]
    sides = [x.replace('{below | above}', s) for s in ('below', 'above')] if i == 1 else [x]
    zero = [s.replace('{Zero | Δ}', 'Zero').replace('{zero | Δ}', 'zero') for s in sides]
    return zero if i == 1 else zero + [x.replace('{Zero | Δ}', 'Δ').replace('{zero | Δ}', 'Δ')]


header = re.search(r'common header “(Held-out population: [^”]*)”', plan).group(1)
single = re.search(r'“(Only the \{day-resampling / cluster\}[^”]*)”', plan).group(1)
single = single.replace('{day-resampling / cluster}', '{ok}').replace('{missing_band}', '{missing}').replace('{failure_reason}', '{reason}')
text = dict(header=header, primary=quote('Across the {D}'), secondary=quote('On the same vehicle-days'), bands=quote('Two nominal 98.75%'),
            positions={k: position(i) for k, i in (('i', 1), ('ii', 2), ('iii', 3), ('iv', 4))}, single=single,
            single_limit_day=re.search(r'“(this band assumes independent vehicle-days)”', plan).group(1),
            single_limit_cluster=re.search(r'“(this band alone does not support a directional statement)”', plan).group(1))
files = {'registered_text.json': json.dumps(text, ensure_ascii=False, sort_keys=True, indent=1).encode('utf-8'), 'make_standins.py': (H / 'tools/make_standins.py').read_bytes(),
         'check_join.py': (H / 'tools/check_join.py').read_bytes()}
for p in sorted((H / rel / 'code').rglob('*')):
    if p.is_file():
        files['code/' + p.relative_to(H / rel / 'code').as_posix()] = p.read_bytes()
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as tar:
    for name in sorted(files):
        info = tarfile.TarInfo(name)
        info.size = len(files[name])
        tar.addfile(info, io.BytesIO(files[name]))
packed = gzip.compress(buf.getvalue(), mtime=0)
b64 = base64.b64encode(packed).decode()
body = '\n'.join(b64[i:i + 100] for i in range(0, len(b64), 100))
sums = ''.join('%s  %s\n' % (sha(files[n]), n) for n in sorted(files))
out = '''nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
B=/home/thsxw/cl829_mtr_label_join
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Is
df -BG --output=avail /home | tail -1
mkdir -p $B
mkdir $B/%s
cd $B/%s
base64 -d > pack.tar.gz <<'EOF_B'
%s
EOF_B
echo '%s  pack.tar.gz' | sha256sum -c
mkdir pack
tar -xzf pack.tar.gz -C pack
cat > SUMS <<'EOF_S'
%sEOF_S
(cd pack && sha256sum -c --quiet ../SUMS && echo FILES_OK)
which strace
$PY -c 'import h5py, scipy, numpy; print("VERSIONS", h5py.__version__, scipy.__version__, numpy.__version__)'
cat > run.sh <<'EOF_R'
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
date -Is
$1 -B pack/make_standins.py $PWD/pack/code $PWD/world && $1 -B pack/check_join.py $PWD/pack/code $PWD/world $PWD/pack/registered_text.json
echo RC $?
date -Is
echo REHEARSAL_END
EOF_R
setsid nohup nice -n 10 bash run.sh $PY > RUN.log 2>&1 < /dev/null &
echo "PID $!"
for i in $(seq 1 25); do sleep 4; grep -q REHEARSAL_END RUN.log && break; done
cat RUN.log
''' % (run, run, body, sha(packed), sums)
name = 'remote/rehearse_%s.sh' % run
(H / name).open('xb').write(out.encode('utf-8'))
(H / 'remote' / ('read_%s.sh' % run)).open('xb').write(('nvidia-smi --query-gpu=index,memory.used --format=csv,noheader\ndate -Is\ncat /home/thsxw/cl829_mtr_label_join/%s/RUN.log\n' % run).encode())
for n in (name, 'remote/read_%s.sh' % run):
    print(sha((H / n).read_bytes()), n)
print(json.dumps(text, ensure_ascii=True)[:1500])
