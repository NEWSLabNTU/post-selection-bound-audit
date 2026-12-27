nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1180 on 243: programs to the new job folder, then CPU tests in tmux cl1180_test: runner stand-ins, entry r5 against r4 on two small windows (CPU) and with the stand-in forward. No card. Writes only under J.
set -eu
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; test -e "$J/bundle_02.tgz" && { echo REFUSED_exists; exit 1; }
base64 -d > "$J/bundle_02.tgz" <<'B64'
@@B64:outputs/bundle_02.tgz@@
B64
cd "$J"; tar --keep-old-files -xzf bundle_02.tgz; sha256sum -c --quiet SUMS && echo SUMS_OK; sha256sum SUMS; mkdir -p tests
cat > tests/run_tests.sh <<'SH'
set -u
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203; R=/mnt/disk1/thsxw/cl1167_ndpnet_repeat243; PY=$A/venv/bin/python; T=$J/tests/$1; mkdir "$T"; mkdir -p "$J/tmp"
export CUDA_VISIBLE_DEVICES= TMPDIR="$J/tmp" XDG_CACHE_HOME="$J/tmp" XDG_CONFIG_HOME="$J/tmp" MPLCONFIGDIR="$J/tmp" TORCH_HOME="$J/tmp" PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 N0_MAIN_ENTRY="$A/entry" N0_SOURCES="$A/sources"
( nice -n 5 $PY -B $J/code/test_runner.py "$T/standin" $J/code/runner.py > "$T/test_runner.txt" 2>&1; echo "$(date -Is) TEST_RUNNER $? $(tail -1 "$T/test_runner.txt")" ) &
e() { o=$1; n=$2; shift 2; nice -n 5 $PY -B $n --model ndpnet --seed 20261006 --checkpoint $R/weights/20261006/epoch32.ckpt --inputs $A/native_v1 --device cpu --output "$T/$o" "$@" > "$T/$o.log" 2>&1 || echo "$(date -Is) $o FAILED $(tail -1 "$T/$o.log")"; }
R4=$R/code/n0_ledger_r4.py; R5=$J/code/n0_ledger_r5.py; sha256sum $R4 $R5
e mark_r4 $R4 --arms N1:0,N2:0,S0:0 --windows $J/lists/card_two.txt --predictor marker; e mark_r5t $R5 --arms N1:0,N2:0,S0:0 --windows $J/lists/card_two.txt --predictor marker --keep-tail; e mark_r5 $R5 --arms N1:0,N2:0,S0:0 --windows $J/lists/card_two.txt --predictor marker
$PY -B $J/code/compare_r4_r5.py "$T/mark_r4" "$T/mark_r5t" "$T/mark_r5" yes; echo "$(date -Is) MARKER $?"
e cpu_r4 $R4 --arms N1:0,N2:0,S0:0 --windows $J/lists/cpu_small.txt & e cpu_r5t $R5 --arms N1:0,N2:0,S0:0 --windows $J/lists/cpu_small.txt --keep-tail & e cpu_r5 $R5 --arms N1:0,N2:0,S0:0 --windows $J/lists/cpu_small.txt & wait
$PY -B $J/code/compare_r4_r5.py "$T/cpu_r4" "$T/cpu_r5t" "$T/cpu_r5" no; echo "$(date -Is) CPU_FORWARDS $?"; echo "$(date -Is) TESTS_END"
SH
tmux new-session -d -s cl1180_test "bash $J/tests/run_tests.sh t01 >> $J/tests/t01.log 2>&1"; sleep 2; tmux ls
