#!/usr/bin/env bash
# CL807 seed 08, plan 99f6dbe6 row S4: start the S4 job detached in the test root after checking the bound bytes.
set -eu
T=/tmp3/thsxw_wf/cl807/s08_shard_test_r1
wave='df238b6f0d7b119aa1b567859d988041f6d17275dc6af85d098b8b7e6b5fae16'
echo "=== date"; date -Iseconds
printf '%s  %s\n' \
    "$wave" "$T/WAVE.json" \
    '0545e0fb192c632cdf972b77ce2440029825d2848f3c754d86564ade27240741' "$T/bundle/cl807_wayformer_noise_production/code/run_cl807_s08.py" \
    '7bcde2f59f15e33f052cd6bdb9eafbdaa23104e8fc71011a7cedb678452b3324' "$T/bundle/cl807_wayformer_noise_production/code/cl807_shard_records.py" \
    '3b738a193f795c2481bf0d3661297796059045fec4c0ea4e93722f45f161fdbd' "$T/tools/s4_job.sh" \
    'a19f48df79d274e548ac27b8cdb72dbb252570a0ecacc51972d3e0cbbe554679' "$T/tools/s4_single_reference.py" \
    '352813562f34630cb1ba45f1fe053864512b262b992682b0bf75d7ec353217ad' "$T/tools/s4_compare.py" \
    '66f6317daec952cdc8c8749c21c342d616661d1c3ad41956e2c21aefd8ade689' "$T/tools/test_cl807_shard_records_r3.py" | sha256sum -c
free=$(df -B1 --output=avail "$T" | tail -n 1)
test "$free" -ge 1000000000000
test ! -e "$T/s4"
mkdir "$T/s4"
cd "$T/s4"
nohup /usr/bin/bash --noprofile --norc "$T/tools/s4_job.sh" "$wave" </dev/null > "$T/s4/job.stdout" 2> "$T/s4/job.stderr" &
pid=$!
printf '%s\n' "$pid" > "$T/s4/job.pid"
printf 'CL807_S08_S4_STARTED pid=%s free=%s wave=%s\n' "$pid" "$free" "$wave"
sleep 2
ps -o pid,ppid,stat,etimes,args --ppid "$pid" | cut -c1-200
