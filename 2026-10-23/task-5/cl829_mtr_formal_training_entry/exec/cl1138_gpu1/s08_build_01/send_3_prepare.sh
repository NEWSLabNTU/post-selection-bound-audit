set -eu
# CL1154 section 2, on 241, after the 32 formal shards of seed 08 arrived (send_2_*.sh): one detached CPU job at nice 19: rehearsal of the waiter with a stand-in program, links
# and digests of seed 08 (prepare_tree_s08.py), CPU preflight of the model. Uses no card memory, arms nothing, writes only below cl1138_gpu1/s08.
umask 077
R=/home/thsxw/mtr_formal_241/cl1138_gpu1/s08; cd "$R/pkg"; [ "$(sha256sum < PACKAGE_SHA256.txt | cut -d' ' -f1)" = "0ed171e9acfba9cf93902f12fd58c0aa1a2d9cd8181bd8093404ba81625ef7a6" ]; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; [ ! -e "$R/prepare_job.log" ]; [ ! -e "$R/rt08" ]
cat > "$R/prepare_job.sh" <<'JOB'
R=/home/thsxw/mtr_formal_241/cl1138_gpu1/s08; cd "$R/pkg"; echo "JOB_START $(date -Iseconds)"
/usr/bin/python3 -I -B rehearse_wait_s08.py "$R/rehearsal_01" real; echo "REHEARSAL_RC $? $(date -Iseconds)"
/usr/bin/python3 -I -B prepare_tree_s08.py "$R"; echo "TREE_RC $? $(date -Iseconds)"
bash preflight_241_s08.sh; echo "JOB_DONE $(date -Iseconds)"
JOB
nohup setsid nice -n 19 ionice -c 3 bash "$R/prepare_job.sh" > "$R/prepare_job.log" 2>&1 < /dev/null &
echo "PREPARE_SENT $(date -Iseconds)"
