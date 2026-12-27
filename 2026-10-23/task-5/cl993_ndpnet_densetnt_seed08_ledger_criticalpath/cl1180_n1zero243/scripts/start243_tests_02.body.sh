nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1180 on 243: the corrected stand-in test of the runner (test program only), CPU, tmux cl1180_test2. SUMS is replaced, the old one kept as SUMS_before_03.
set -eu
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; test -e "$J/bundle_03.tgz" && { echo REFUSED_exists; exit 1; }
base64 -d > "$J/bundle_03.tgz" <<'B64'
@@B64:outputs/bundle_03.tgz@@
B64
cd "$J"; tar --keep-old-files -xzf bundle_03.tgz; mv -n SUMS SUMS_before_03; mv -n SUMS_03 SUMS; sha256sum -c --quiet SUMS && echo SUMS_OK; sha256sum SUMS; mkdir tests/t02
tmux new-session -d -s cl1180_test2 "CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 TMPDIR=$J/tmp /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python -B $J/code/test_runner_02.py $J/tests/t02/standin $J/code/runner.py > $J/tests/t02/test_runner.txt 2>&1"; sleep 100; cat $J/tests/t02/test_runner.txt; echo ===; tail -20 $J/tests/t01.log
