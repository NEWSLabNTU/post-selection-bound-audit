set -eu
# CL1154 section 2: hangs wait_241_s08.py into tmux on 241. ONLY after 科研（8） approved the package list by digest. Starts no forward pass itself.
umask 077
R=/home/thsxw/mtr_formal_241/cl1138_gpu1/s08; echo "ARM_START $(date -Iseconds)"; cd "$R/pkg"
[ "$(sha256sum < PACKAGE_SHA256_R3.txt | cut -d" " -f1)" = "0cf702c83d1739412ae6fd435ecce377aea264c64d38a93b9f5b0741352dca1d" ]; [ ! -e PACKAGE_SHA256_v1_0ed171e9.txt ]; mv -n PACKAGE_SHA256.txt PACKAGE_SHA256_v1_0ed171e9.txt; cp PACKAGE_SHA256_R3.txt PACKAGE_SHA256.txt   # CL1172: the list with the two new programs
[ "$(sha256sum < PACKAGE_SHA256.txt | cut -d' ' -f1)" = "0cf702c83d1739412ae6fd435ecce377aea264c64d38a93b9f5b0741352dca1d" ]; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo PACKAGE_OK
grep -q '^PREFLIGHT_OK seed 20261008' "$R/preflight.log"; grep -q '^TREE_RC 0 ' "$R/prepare_job.log"; [ ! -e "$R/run_s08" ]; [ ! -e "$R/out" ]; [ ! -e "$R/wait.log" ]; [ ! -e "$R/ROWS_S08.json" ]
! tmux has-session -t "=mtr08_gpu1_wait" 2>/dev/null
tmux new-session -d -s mtr08_gpu1_wait -c "$R/pkg" "/usr/bin/python3 -I -B wait_241_s08.py 2>&1 | tee $R/wait.log"
for i in $(seq 1 20); do [ -s "$R/wait.log" ] && break; sleep 1; done; sleep 3; cat "$R/wait.log"
p=$(sed -n 's/.* W_ARMED pid \([0-9]*\) .*/\1/p' "$R/wait.log" | head -n 1); ps -o pid,lstart,args -p "$p"; echo "ARM_END $(date -Iseconds)"
