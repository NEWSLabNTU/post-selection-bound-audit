"""make_memtest.py NAME TMUX RUNS_JSON -> scripts/memtest_NAME_241.sh: places the test and starts it once in tmux on 241 GPU0."""
import hashlib, json, sys
from pathlib import Path
D = Path(__file__).resolve().parents[1]
name, runs = sys.argv[1], json.loads(sys.argv[2])
W = '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
prog = (D / 'code/memtest/memtest_alloc.py').read_bytes()
cfg = json.dumps(dict(root=f'{W}/memtest_{name}', release=f'{W}/RELEASE/RELEASE_P7_S06.json', program=f'{W}/code_s06/ref_xy30.py',
                      program_sha256=hashlib.sha256((D / 'code/p7/ref_xy30.py').read_bytes()).hexdigest(), gpu_uuid='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f',
                      runs=[dict(name=a, batch=b, allocator='expandable_segments:True' if x else None, min_free_mib=m) for a, b, x, m in runs]), indent=1).encode()
t = f'''set -u
nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv
date '+%F %T %z'
df -B1 {W} | tail -1
R={W}/memtest_{name}
for x in $R $R.json $R.py; do if [ -e $x ]; then echo "STOP exists: $x"; exit 2; fi; done
{PY} -I -B - <<'PY'
for p, d in (('{W}/memtest_{name}.py', '{prog.hex()}'), ('{W}/memtest_{name}.json', '{cfg.hex()}')):
    open(p, 'xb').write(bytes.fromhex(d))
PY
tmux new-session -d -s wfp7_memtest_{name} "exec env TMPDIR=/tmp OMP_NUM_THREADS=4 nice -n 5 {PY} -B -s $R.py $R.json > $R.console.txt 2>&1"
sleep 20
cat $R.console.txt
date '+%F %T %z'
'''
out = D / f'scripts/memtest_{name}_241.sh'
out.open('xb').write(t.encode())
print(hashlib.sha256(out.read_bytes()).hexdigest(), out.name)
