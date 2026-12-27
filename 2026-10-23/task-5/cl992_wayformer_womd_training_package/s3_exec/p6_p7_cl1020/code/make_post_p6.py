"""make_post_p6.py RELEASE_DIR : the CPU preflight script and one placing script per release draft (none is run by this)."""
import hashlib, sys
from pathlib import Path
R = Path(sys.argv[1])
P7 = '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
def new(name, text):
    with (R / name).open('xb') as h: h.write(text.encode())
    print(hashlib.sha256(text.encode()).hexdigest(), name)
def put(path, raw):
    return f"open('{path}', 'xb').write(bytes.fromhex('{raw.hex()}'))\n"
raw = (R / 'PREFLIGHT_PARAMS_S06.json').read_bytes()
new('preflight_241.sh', f"""# after P6 lands: strict load of the moved checkpoint and 8 windows on the CPU; no GPU, no prediction stored
set -u
nvidia-smi
date '+%F %T %z'
{PY} -I -B - <<'PY'
{put(P7 + '/preflight_s06.json', raw)}PY
cd {P7}
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 TMPDIR=/tmp
nice -n 19 {PY} -B -s code_s06/preflight_cpu.py {P7}/preflight_s06.json {hashlib.sha256(raw).hexdigest()} 8
echo "PREFLIGHT_RC $?"
date '+%F %T %z'
""")
for tag in ('A_NO_PROCESS', 'B_OURS_ABSENT_FREE'):
    doc, side = ((R / f'RELEASE_DRAFT_{tag}.json{x}').read_bytes() for x in ('', '.sha256'))
    new(f'place_release_{tag}_241.sh', f"""# only after the coordinator's release names this draft: put it at the agreed place (refuses an existing file)
set -u
nvidia-smi
{PY} -I -B - <<'PY'
{put(P7 + '/RELEASE/RELEASE_P7_S06.json', doc)}{put(P7 + '/RELEASE/RELEASE_P7_S06.json.sha256', side)}PY
echo "PLACE_RC $?"
( cd {P7}/RELEASE && sha256sum -c RELEASE_P7_S06.json.sha256 )
sleep 65
tail -n 3 {P7}/waiter_s06/events.jsonl
date '+%F %T %z'
""")
