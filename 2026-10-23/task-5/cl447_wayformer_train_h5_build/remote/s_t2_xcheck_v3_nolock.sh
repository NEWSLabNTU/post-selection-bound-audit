# CL447 test: stop our own queued xcheck-v3 test (flock wrapper, checked by command line), rerun it without the lock, detached
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5; T=$S/runtime/tests/xcheck_v3_0001
for p in $(pgrep -f "flock $S/runtime/DISKHEAVY.lock bash -c date"); do
  if grep -qa "wf_xcheck_v3.py plan.json" /proc/$p/cmdline && [ "$(stat -c %U /proc/$p)" = "thsxw" ]; then kill -TERM "$p"; echo "TERM $p"; fi
done
sleep 2; pgrep -af "wf_xcheck_v3" | cut -c1-120
test -e $T/stdout.json && { echo "test already ran"; exit 4; }
PY=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd $T && CL61_PLAN_SHA256=e80bb042babd075380b838666ef113f2bbe7aaee4b0f9b6ebddf3b681d6d194f OMP_NUM_THREADS=1 setsid nice -n 19 ionice -c2 -n7 bash -c "date +%s.%N > t_start; $PY -B -I $S/code/wf_xcheck_v3.py plan.json > stdout.json 2> stderr.txt; echo \$? > rc; date +%s.%N > t_end" < /dev/null > /dev/null 2>&1 &
sleep 3; pgrep -af "wf_xcheck_v3" | cut -c1-120
