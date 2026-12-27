nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1192: entry r8 against r5, real NDPNet model, N1:0.1 and N1b:0.1 on two windows, processor only, no labels, no card. New folder only. Deletes nothing.
set -eu; C=/home/thsxw/dense_checks118_20261214; S=$C/r8_test_01; T=$C/r8_test_02; H=/home/thsxw/ndp_hours118_20261211; test -e $T && { echo REFUSED_exists; exit 1; }; mkdir $T $T/tmp; cd $S
sha256sum -c --quiet - <<'SUMS' && echo DIGESTS_OK
fe222068ef3b1f1a62c9a7c8156c5cc0739f87b43698a466d1e9db256a90607e  compare_r5_r8.py
f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a  n0_ledger_r5.py
29380a548a4afcb63d8ce16b4a5236594b84ea5ee3ea687acac70b38f29291ac  n0_ledger_r8.py
92b4773fb309d1aedc0789a6920d9f147eef492fc1f9d450f7a273f9394b6dd2  small.txt
31f24897ff8aeb6beffcd1e14378b5102a3e87ce2a43376b0147c2219a23934d  stops.txt
d8a23e041be37a190b53c0e13cf71685008071cd3f0e44176208fa53845ed56b  two.txt
SUMS
cd $T; export CUDA_VISIBLE_DEVICES= TMPDIR=$T/tmp XDG_CACHE_HOME=$T/tmp XDG_CONFIG_HOME=$T/tmp MPLCONFIGDIR=$T/tmp TORCH_HOME=$T/tmp PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 N0_MAIN_ENTRY=$H/entry N0_SOURCES=$H/sources; set +e
PY=/home/thsxw/cl820/cl823/venv/bin/python; K=/home/thsxw/ndpnet_womd_prep_20261202/formal_06_07/20261006/epoch32.ckpt; N=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1; sha256sum $K
e() { nice -n 19 timeout 840 $PY -B $S/n0_ledger_$1.py --model ndpnet --seed 20261006 --checkpoint $K --inputs $N --device cpu --output $T/real_$1 --windows $S/small.txt --arms N1:0.1,N1b:0.1 --keep-tail > $T/real_$1.log 2>&1; echo "ENTRY real_$1 exit $? $(tail -1 $T/real_$1.log | cut -c1-200)"; }
e r5 & e r8 & wait; $PY -B $S/compare_r5_r8.py real_r5 real_r8 2>&1 | tail -1; echo "EXIT_real_n1 ${PIPESTATUS[0]}"; date -Is
