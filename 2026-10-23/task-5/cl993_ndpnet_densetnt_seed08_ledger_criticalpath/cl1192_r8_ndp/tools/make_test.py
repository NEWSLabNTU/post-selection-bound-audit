"""Build scripts/test118_r8_<NN>.sh: r5 against r8 on 118, processor only, in dense_checks118_20261214/r8_test_<NN>. Also PLAN_DIGESTS_<NN>.txt. Usage: make_test.py <NN>"""
import base64, hashlib, sys, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; nn = sys.argv[1]; h = lambda b: hashlib.sha256(b).hexdigest()
F = {'n0_ledger_r5.py': (CP / 'cl1180_n1zero243/code/n0_ledger_r5.py').read_bytes(), 'n0_ledger_r8.py': (H / 'code/n0_ledger_r8.py').read_bytes(), 'compare_r5_r8.py': (H / 'code/compare_r5_r8.py').read_bytes(), 'small.txt': (CP / 'cl1180_n1zero243/lists/cpu_small.txt').read_bytes(), 'two.txt': (CP / 'cl1180_n1zero243/lists/card_two.txt').read_bytes(), 'stops.txt': b'a4a6b297b2657406\n'}; assert not any(b'\r' in b for b in F.values())
sums = ''.join(f'{h(b)}  {k}\n' for k, b in sorted(F.items())); (H / f'PLAN_DIGESTS_{nn}.txt').open('x', newline='\n').write(f'recorded {time.strftime("%Y-%m-%dT%H:%M:%S%z")} before the run\n{h((H / "ACCEPTANCE_PLAN_CL1192_R8.md").read_bytes())}  ACCEPTANCE_PLAN_CL1192_R8.md\n{sums}')
s = f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1192: entry r8 (landed displacement kept as float64) against r5 on 118, NDPNet, positive amplitudes, processor only, no labels, no card. New folder only. Deletes nothing.
set -eu; C=/home/thsxw/dense_checks118_20261214; T=$C/r8_test_{nn}; H=/home/thsxw/ndp_hours118_20261211; test -e $T && {{ echo REFUSED_exists; exit 1; }}; mkdir $T $T/tmp; cd $T
''' + ''.join(f"base64 -d > {k} <<'B64'\n{base64.encodebytes(b).decode()}B64\n" for k, b in F.items()) + f'''sha256sum -c --quiet - <<'SUMS' && echo DIGESTS_OK
{sums}SUMS
export CUDA_VISIBLE_DEVICES= TMPDIR=$T/tmp XDG_CACHE_HOME=$T/tmp XDG_CONFIG_HOME=$T/tmp MPLCONFIGDIR=$T/tmp TORCH_HOME=$T/tmp PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 N0_MAIN_ENTRY=$H/entry N0_SOURCES=$H/sources; set +e
PY=/home/thsxw/cl820/cl823/venv/bin/python; K=/home/thsxw/ndpnet_womd_prep_20261202/formal_06_07/20261006/epoch32.ckpt; N=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1; sha256sum $K
e() {{ o=$1; r=$2; l=$3; shift 3; nice -n 19 timeout 840 $PY -B $T/n0_ledger_$r.py --model ndpnet --seed 20261006 --checkpoint $K --inputs $N --device cpu --output $T/${{o}}_$r --windows $T/$l.txt "$@" > $T/${{o}}_$r.log 2>&1; echo "ENTRY ${{o}}_$r exit $? $(tail -1 $T/${{o}}_$r.log | cut -c1-200)"; }}
for r in r5 r8; do e real $r small --arms N2:0.01,N2:0.1 & e real_n1 $r stops --arms N1b:0.1 & done
ALL=N1:0.1,N1b:0.1,N2:0.01,N2:0.1; for l in two small stops; do for r in r5 r8; do e marker_$l $r $l --arms $ALL --predictor marker --keep-tail; done; done; wait
for o in real real_n1 marker_two marker_small marker_stops; do echo "== $o"; $PY -B compare_r5_r8.py ${{o}}_r5 ${{o}}_r8 2>&1 | tail -1; echo "EXIT_$o ${{PIPESTATUS[0]}}"; done
df -B1 --output=avail / | tail -1; du -sh $T; date -Is
'''
(H / f'scripts/test118_r8_{nn}.sh').open('xb').write(s.encode()); print(sums, h(s.encode()), len(s))
