"""CL1148: scripts/arm118_full_03.sh from arm118_full_02.sh's digest list: the first start ended with exit 8 in the common arrays; two corrected programs are put in, then wait_full.sh resume. New file only."""
import hashlib, re
from pathlib import Path
H = Path(__file__).resolve().parents[1]; a = (H / 'scripts/arm118_full_02.sh').read_text(encoding='utf-8'); lists = re.findall(r"<<'SUMS'\n(.*?)SUMS\n", a, re.S); assert len(lists) == 2
new = {n: hashlib.sha256((H / 'code_06' / n).read_bytes()).hexdigest() for n in ('dense_input.py', 'ego_arrays.py')}; old = {}
def swap(t):
    for n, d in new.items():
        m = re.search(rf'^([0-9a-f]{{64}})  code/{n}$', t, re.M); old[n] = m[1]; t = t.replace(m[0], f'{d}  code/{n}')
    return t
full, code = map(swap, lists)
f = H / 'scripts/arm118_full_03.sh'
f.open('x', newline='\n', encoding='utf-8').write(f'''nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118: go on after the first start (11:14:03, approval CL1167) ended with exit 8 before any forward: a data check of mine refused right data.
# Puts two corrected programs in (dense_input.py, ego_arrays.py), keeps the first ones under first_start_0/, checks every digest, then starts wait_full.sh resume in tmux cl1148_full. wait_full.sh and full_job.sh are the approved bytes. Deletes nothing.
set -eu
J=/home/thsxw/cl1148_ctrain; O=/mnt/renegade/thsxw/cl1148_ctrain/full_v1; echo "START $(date -Is)"; cd "$J"
if test -e first_start_0 || tmux has-session -t "=cl1148_full" 2>/dev/null || test -e YIELD; then echo "REFUSED: gone on before, session present or YIELD"; exit 1; fi
tail -1 full.log | grep -q 'ALL_END densetnt rc=8 ndpnet rc=8 tables rc=not_run' || {{ echo "REFUSED: the first start did not end as expected"; exit 1; }}
n=$(find "$O" -type f 2>/dev/null | wc -l); if test "$n" != 0; then echo "REFUSED: $n files in full_v1"; exit 1; fi
sha256sum -c --quiet <<'SUMS'
{old['dense_input.py']}  code/dense_input.py
{old['ego_arrays.py']}  code/ego_arrays.py
{new['dense_input.py']}  diag/code_06/dense_input.py
{new['ego_arrays.py']}  diag/code_06/ego_arrays.py
SUMS
mkdir first_start_0; mv SUMS_FULL code/dense_input.py code/ego_arrays.py first_start_0/; cp diag/code_06/dense_input.py diag/code_06/ego_arrays.py code/
sha256sum -c --quiet <<'SUMS'
{full}SUMS
echo "DIGESTS_OK 18 files"
cat > SUMS_FULL <<'SUMS'
{code}SUMS
tmux new-session -d -s cl1148_full "bash $J/code/wait_full.sh resume >> $J/full.log 2>&1"
sleep 25; tail -8 full.log; tmux ls; bash code/wait_full.sh check; echo "END $(date -Is)"
''')
print(hashlib.sha256(f.read_bytes()).hexdigest(), f.name, old, new)
