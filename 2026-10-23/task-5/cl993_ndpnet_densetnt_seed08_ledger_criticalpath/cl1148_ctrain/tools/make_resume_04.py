"""CL1148: code_07/full_job.sh (one line differs from the approved job: the NDPNet start check reads trial_05) and scripts/arm118_full_04.sh (puts it in, then wait_full.sh resume). New files only."""
import base64, hashlib, re
from pathlib import Path
H = Path(__file__).resolve().parents[1]; sha = lambda b: hashlib.sha256(b).hexdigest(); job = (H / 'code/full_job.sh').read_bytes().decode(); assert sha(job.encode()).startswith('7af8e884')
a = '''    step "start_check_$M" "$H/code/start_check.py" "$M" "$TRIAL" || exit $?\n'''; assert job.count(a) == 1
b = '''    [ "$M" = ndpnet ] && TRIAL=trial_05   # the same 66 records on the CPU with the card's rule for a capped neighbour search\n'''
new = job.replace(a, b + a).encode(); (H / 'code_07/full_job.sh').write_bytes(new)
arm = (H / 'scripts/arm118_full_03.sh').read_text(encoding='utf-8'); lists = re.findall(r"<<'SUMS'\n(.*?)SUMS\n", arm, re.S); assert len(lists) == 3
old, d = sha(job.encode()), sha(new); full, code = (t.replace(f'{old}  code/full_job.sh', f'{d}  code/full_job.sh') for t in lists[1:]); assert d in full and d in code and old not in full + code
rec = (H.parent / 'n0_entry/records/cl1148_ref_05').read_text(encoding='utf-8'); ref = re.findall(r'^([0-9a-f]{64}  /mnt/renegade/thsxw/cl1148_ctrain/trial_05/\S+)$', rec, re.M); assert len(ref) == 4
f = H / 'scripts/arm118_full_04.sh'
f.open('x', newline='\n', encoding='utf-8').write(f'''nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118: go on after the second start (12:09:09): DenseTNT ended well, NDPNet's on-card start check refused the card's 66 records because its CPU reference takes other neighbours where a search meets its cap.
# Puts one corrected file in (full_job.sh: the NDPNet start check reads trial_05, same limits), keeps the approved one under second_start_0/, checks every digest, then starts wait_full.sh resume in tmux cl1148_full. Finished roots are skipped after a digest check. Deletes nothing.
set -eu
J=/home/thsxw/cl1148_ctrain; O=/mnt/renegade/thsxw/cl1148_ctrain/full_v1; echo "START $(date -Is)"; cd "$J"
if test -e second_start_0 || tmux has-session -t "=cl1148_full" 2>/dev/null || test -e YIELD; then echo "REFUSED: gone on before, session present or YIELD"; exit 1; fi
tail -1 full.log | grep -q 'ALL_END densetnt rc=0 ndpnet rc=1 tables rc=not_run' || {{ echo "REFUSED: the second start did not end as expected"; exit 1; }}
n=$(find "$O/pred/ndpnet" "$O/tables" -type f 2>/dev/null | wc -l); if test "$n" != 0; then echo "REFUSED: $n NDPNet or table files in full_v1"; exit 1; fi
mkdir second_start_0; mv SUMS_FULL code/full_job.sh second_start_0/
echo {base64.b64encode(new).decode()} | base64 -d > code/full_job.sh
sha256sum -c --quiet <<'SUMS'
{full}{chr(10).join(ref)}
SUMS
echo "DIGESTS_OK {len((full.strip()).splitlines()) + 4} files"
cat > SUMS_FULL <<'SUMS'
{code}SUMS
tmux new-session -d -s cl1148_full "bash $J/code/wait_full.sh resume >> $J/full.log 2>&1"
sleep 25; tail -8 full.log; tmux ls; bash code/wait_full.sh check; echo "END $(date -Is)"
''')
print(sha(f.read_bytes()), f.name); print(d, 'code_07/full_job.sh')
t = (H / 'tools/test_wait_full.py').read_text(encoding='utf-8')
for x, y in (("(H / 'code' / f).read_text(encoding='utf-8')", "src(f).read_bytes().decode()"), ("(H / 'code' / f).read_bytes()", "src(f).read_bytes()"), ("\ndef make(name,", "\nsrc = lambda f: next(p for p in (H / 'code_07' / f, H / 'code' / f) if p.exists())      # the files the resumed run will use\n\n\ndef make(name,"),
             ("case('06_start_check_before_full'", "case('06b_reference_of_each_model', ['start_check.py densetnt trial_03', 'start_check.py ndpnet trial_05'], sorted(x.split(' |')[0] for x in c if x.startswith('start_check')))\n    case('06_start_check_before_full'")):
    assert t.count(x) == 1, x; t = t.replace(x, y)
(H / 'tools/test_wait_full_04.py').write_bytes(t.encode())
