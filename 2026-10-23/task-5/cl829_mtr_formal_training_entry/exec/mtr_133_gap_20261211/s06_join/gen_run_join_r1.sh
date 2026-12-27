#!/usr/bin/env bash
# writes run_join_241_r1.sh: places the join program and its config on 241, runs the stand-in cases, then starts one detached
# CPU job at nice 19 / idle I/O: join -> the original acceptance (womd_production_s06.py verify_certificate).
set -eu; cd "$(dirname "$0")"; S=$(sha256sum < join_s06_cert_r1.py | cut -c1-64)
{ cat <<'H'
set -eu
# On 241, CPU only, no card, no labels. Reads the original seed-06 certificate folder and the NAS parts of 133; writes only
# the new folders s06_join_20261212 and production_s06_joined_20261212.
umask 077; R=/home/thsxw/mtr_formal_241/throughput06_20261206; J=$R/s06_join_20261212; O=$R/production_s06_joined_20261212; P=$R/production_s06_gpu0_20261209
NAS=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205; PY=/home/thsxw/cl870_mtr_5090_short/venv/bin/python
echo "NOW $(date -Iseconds)"; df -B1 --output=avail,target /home/thsxw | tail -n 1; [ "$(df -B1 --output=avail /home/thsxw | tail -n 1 | tr -d ' ')" -ge 300000000000 ]
[ ! -e "$O" ]; [ ! -e "$P/certificate/LEDGER.jsonl" ]; ! pgrep -u "$(id -un)" -f 'womd_production_s06' > /dev/null
echo 'c982acf726d8bd61f37ea6aa67f76a863f8bfff925fc8fc8cd6f6d7f1afed692  '$R/code/derived/womd_production_s06.py | sha256sum -c --quiet -
ls "$NAS/s06_133_tail_5109_5858_20261210/archive" | head -n 6; sha256sum "$P/certificate/HEADER.json" "$P/certificate/RUN_IDENTITY.json"
mkdir "$J"; cd "$J"
cat > join_s06_cert_r1.py <<'JOINPY'
H
cat join_s06_cert_r1.py; echo JOINPY; echo "echo '$S  join_s06_cert_r1.py' | sha256sum -c -"
cat <<'H'
cat > CONFIG.json <<JSON
{"inputs": "$R/inputs_full_s06_20261209", "input_sha256": "a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390",
 "selection_sha256": "630de8a26781af773940f4c108bb6bab512b44056e968cdc1b889b0d5084b34e", "windows": 5858, "actions": 3150786, "seed": 20261006,
 "checkpoint_sha256": "37d9a05ed8f5405be951cd0afd3c4fdd3b0aee9eb7f7b412c3d86d9562b487b9", "prefix": "$P/certificate",
 "cl131_tools": "$R/code/cl131_post_seed2_tools/tools",
 "evidence": "2026-12-10: ordinals 615-618 (1440 actions) computed on 133 and compared with the shards of 241, mismatch 0 (MTR06_CERT_REPLAY_133_RESULT_20261210.txt)",
 "parts": [{"host": "241", "range": [0, 718], "path": "$P/certificate"},
  {"host": "133", "range": [718, 1527], "path": "$NAS/s06_133_middle_stage_20261210/computed/w0719-1527"},
  {"host": "133", "range": [1527, 2371], "path": "$NAS/s06_133_middle_stage_20261210/computed/w1528-2371"},
  {"host": "133", "range": [2371, 3214], "path": "$NAS/s06_133_middle_stage_20261210/computed/w2372-3214"},
  {"host": "133", "range": [3214, 4061], "path": "$NAS/s06_133_middle_stage_20261210/computed/w3215-4061"},
  {"host": "133", "range": [4061, 4977], "path": "$NAS/s06_133_middle_stage_20261210/computed/w4062-4977"},
  {"host": "133", "range": [4977, 5108], "path": "$NAS/s06_133_middle_stage_20261210/computed/w4978-5108"},
  {"host": "133", "range": [5108, 5858], "path": "$NAS/s06_133_tail_5109_5858_20261210/archive"}]}
JSON
"$PY" -I -B join_s06_cert_r1.py selftest "$J/selftest" | cut -c1-110
cat > job.sh <<JOB
cd $J; export CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONHASHSEED=20261006 OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 CUDA_VISIBLE_DEVICES=
echo "JOB_START \$(date -Iseconds)"
"$PY" -I -B join_s06_cert_r1.py CONFIG.json "$O"; rc=\$?; echo "JOIN_EXIT \$rc \$(date -Iseconds)"; [ "\$rc" = 0 ] || exit "\$rc"
cd $R; "$PY" -B "$R/code/derived/womd_production_s06.py" verify_certificate "$R/inputs_full_s06_20261209" "$O"; rc=\$?; echo "VERIFY_EXIT \$rc \$(date -Iseconds)"; [ "\$rc" = 0 ] || exit "\$rc"
sha256sum "$O"/certificate/*.json "$O"/certificate/LEDGER.jsonl; find "$O/certificate/w" -name '*.npz' | wc -l
(cd "$P/certificate" && sha256sum HEADER.json RUN_IDENTITY.json; find w -name '*.npz' | wc -l; ls)
echo "JOB_DONE \$(date -Iseconds)"
JOB
nohup setsid nice -n 19 ionice -c 3 bash job.sh > job.log 2>&1 < /dev/null &
sleep 20; cat "$J/job.log"; echo RUN_JOIN_END
H
} > run_join_241_r1.sh
bash -n run_join_241_r1.sh; sha256sum join_s06_cert_r1.py run_join_241_r1.sh gen_run_join_r1.sh
