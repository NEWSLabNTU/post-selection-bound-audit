"""Build scripts/test243_switch_<NN>.sh: the switch, its stand-in tests and the check of real N2 rows with the new configuration, on 243, CPU, under tests/t06_<NN> of the N1 job folder. Also PLAN_DIGESTS_<NN>.txt. Usage: make_test.py <NN>"""
import base64, gzip, hashlib, io, sys, tarfile, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]; T5 = H.parents[1]; nn = sys.argv[1]; h = lambda b: hashlib.sha256(b).hexdigest(); ap = T5 / 'cl1185_approval_243_n1zero_frames_and_118_plan/files'
F = {'switch_n2_06.sh': H / 'code/switch_n2_06.sh', 'config_N2_06.json': H / 'code/config_N2_06.json', 'again243_n1_02.sh': ap / 'again243_n1_02.sh', 'test_switch.py': H / 'tools/test_switch.py', 'ACCEPTANCE_PLAN_CL1187_N2_06.md': H / 'ACCEPTANCE_PLAN_CL1187_N2_06.md'}; F = {k: v.read_bytes() for k, v in F.items()}; assert h(F['again243_n1_02.sh']) == '1f6fdc31' + h(F['again243_n1_02.sh'])[8:] and not any(b'\r' in b for b in F.values())
sums = ''.join(f'{h(b)}  {k}\n' for k, b in sorted(F.items())); (H / f'PLAN_DIGESTS_{nn}.txt').open('x', newline='\n').write(f'recorded {time.strftime("%Y-%m-%dT%H:%M:%S%z")} before the run\n{sums}')
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as t:
    for k, b in sorted(F.items()): q = tarfile.TarInfo(k); q.size = len(b); q.mode = 0o644; t.addfile(q, io.BytesIO(b))
b64 = '\n'.join(base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode().split())
s = f'''nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1187 section 4 on 243: stand-in tests of the switch N1 -> N2 of seed 06, and check_zero.py with the new configuration on N2 rows that exist already (CPU forwards of 12-14). CPU, no card, no labels. Writes only under tests/t06_{nn}.
set -eu
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203; T=$J/tests/t06_{nn}; test -e $T && {{ echo REFUSED_exists; exit 1; }}; mkdir $T; date -Is; base64 -d > $T/bundle.tgz <<'B64'
{b64}
B64
cd $T; tar -xzf bundle.tgz; sha256sum -c --quiet - <<'SUMS' && echo DIGESTS_OK
{sums}SUMS
(cd $J; sha256sum -c --quiet SUMS && echo JOB_SUMS_OK); echo "17e7cb3053b2e4925d9e23a62ebf91b623411d780c5392416ff40a55860ec457  $J/code/config_N1_02.json" | sha256sum -c
set +e; export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 TMPDIR=$J/tmp OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1; PY="$A/venv/bin/python -B"
k() {{ nice -n 10 $PY $J/code/check_zero.py $T/config_N2_06.json $1 $J/lists/$2.txt $J/tests/t01/cpu_r5t $T/$3.json $T/$3.npz | cut -c1-900; echo "EXIT_$3 ${{PIPESTATUS[0]}} (want $4)"; }}
k 20261006 cpu_small real_rows 0; k 20261007 cpu_small other_seed 2; k 20261006 card_two other_list 2
grep -cE '^  "(over_1e3_rows|over_1e3_rows_first30|top_differs_rows|failing_windows)": 0,$' $T/real_rows.json; $PY $J/code/runner.py $T/config_N2_06.json check | cut -c1-260
nice -n 10 $PY $T/test_switch.py $T/standin $J/code/runner.py $T/switch_n2_06.sh $T/again243_n1_02.sh $J/code/config_N1_02.json $T/config_N2_06.json 2>&1; echo "EXIT_TEST $?"; tmux ls; tail -2 $J/job_N1.log | cut -c1-200; date -Is
'''
(H / f'scripts/test243_switch_{nn}.sh').open('xb').write(s.encode()); print(sums, h(s.encode()), len(s))
