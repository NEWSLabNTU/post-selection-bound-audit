set -eu
# CL1154 section 2: hangs wait_241_s08.py into tmux on 241. ONLY after 科研（8） approved the package list by digest. Starts no forward pass itself.
umask 077
R=/home/thsxw/mtr_formal_241/cl1138_gpu1/s08; echo "ARM_START $(date -Iseconds)"; cd "$R/pkg"
[ "$(sha256sum < PACKAGE_SHA256_R4.txt | cut -d" " -f1)" = "17f0fda74a3671aaec4f76c40aad9514c88311b71c875d6916bb8e5fd3b03a2a" ]; [ ! -e PACKAGE_SHA256_v1_0ed171e9.txt ]; mv -n PACKAGE_SHA256.txt PACKAGE_SHA256_v1_0ed171e9.txt; cp PACKAGE_SHA256_R4.txt PACKAGE_SHA256.txt   # CL1172: the list with the two new programs
[ "$(sha256sum < PACKAGE_SHA256.txt | cut -d' ' -f1)" = "17f0fda74a3671aaec4f76c40aad9514c88311b71c875d6916bb8e5fd3b03a2a" ]; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo PACKAGE_OK
grep -q '^PREFLIGHT_OK seed 20261008' "$R/preflight.log"; grep -q '^TREE_RC 0 ' "$R/prepare_job.log"; [ ! -e "$R/run_s08" ]; [ ! -e "$R/out" ]; [ ! -e "$R/wait.log" ]; [ ! -e "$R/ROWS_S08.json" ]
! tmux has-session -t "=mtr08_gpu1_wait" 2>/dev/null
tmux new-session -d -s mtr08_gpu1_wait -c "$R/pkg" "bash /home/thsxw/mtr_formal_241/cl1138_gpu1/s08_wait_r2/wait_rounds_s08.sh 2>&1 | tee $R/wait.log"
for i in $(seq 1 20); do [ -s "$R/wait.log" ] && break; sleep 1; done; sleep 3; cat "$R/wait.log"
p=$(sed -n 's/.* W_ARMED pid \([0-9]*\) .*/\1/p' "$R/wait.log" | head -n 1); ps -o pid,lstart,args -p "$p"; echo "ARM_END $(date -Iseconds)"
