set -eu
# CL1138: hangs wait_241.py into tmux on 241. ONLY after 科研（8） approved wait_241.py, run_241.sh and PACKAGE_SHA256_241.txt by digest. Starts no forward pass itself.
umask 077
R=/home/thsxw/mtr_formal_241/cl1138_gpu1; PKG_SHA=18d3688d77e924d3abe215ecb510ce9fcacf4c9a5af24b386dbe3d288dd2cf82
echo "ARM_START $(date -Iseconds)"; cd "$R/pkg"
[ "$(sha256sum < PACKAGE_SHA256.txt | cut -d' ' -f1)" = "$PKG_SHA" ]; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo PACKAGE_OK
grep -q '^PREFLIGHT_OK seed 20261006' "$R/preflight.log"; [ -s "$R/ref_cert/CERT_WINDOWS_32.json" ]; [ ! -e "$R/run_s06" ]; [ ! -e "$R/out" ]; [ ! -e "$R/wait.log" ]
! tmux has-session -t "=mtr06_gpu1_wait" 2>/dev/null
tmux new-session -d -s mtr06_gpu1_wait -c "$R/pkg" "/usr/bin/python3 -I -B wait_241.py 2>&1 | tee $R/wait.log"
for i in $(seq 1 20); do [ -s "$R/wait.log" ] && break; sleep 1; done; sleep 3; cat "$R/wait.log"
p=$(sed -n 's/.* W_ARMED pid \([0-9]*\) .*/\1/p' "$R/wait.log" | head -n 1); ps -o pid,lstart,args -p "$p"; echo "ARM_END $(date -Iseconds)"
