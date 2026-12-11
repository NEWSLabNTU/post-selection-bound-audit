#!/usr/bin/env bash
# CL807 seed 07, plan b6928f96 row S4: start the S4 job detached in the test root after checking the bound bytes.
set -eu
T=/tmp3/thsxw_wf/cl807/s07_shard_test_r1
wave='8d718771c42098519e62c25e5d19c2fb0c2a750d3e28fdb0ba2e762952176e48'
echo "=== date"; date -Iseconds
printf '%s  %s\n' \
    "$wave" "$T/WAVE.json" \
    'ee11728638acb624e1f75d73220f4fbd5c4e4719f5210c651f8e3caac6fe0722' "$T/bundle/cl807_wayformer_noise_production/code/run_cl807_s07.py" \
    '7bcde2f59f15e33f052cd6bdb9eafbdaa23104e8fc71011a7cedb678452b3324' "$T/bundle/cl807_wayformer_noise_production/code/cl807_shard_records.py" \
    '275b16dc50ac83c1d1c14c4ba5d2bdcc227bde0e2bdedc8cc6bc6375d9c18837' "$T/tools/s4_job.sh" \
    '72dab7292d1e0b360314bac7189b55134f6b7aec7c5ce4e8513e95258e564719' "$T/tools/s4_single_reference.py" \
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
printf 'CL807_S07_S4_STARTED pid=%s free=%s wave=%s\n' "$pid" "$free" "$wave"
sleep 2
ps -o pid,ppid,stat,etimes,args --ppid "$pid" | cut -c1-200
