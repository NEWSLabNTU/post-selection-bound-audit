#!/bin/bash
# CL966 segment A: build the deploy+launch script for 241 from exec/code (deterministic tar, base64 inline).
# Writes exec/remote/s03_deploy_launch_241.sh and exec/records/bundle_sha256.txt.  Local only; sends nothing.
set -eu
E="$(cd "$(dirname "$0")" && pwd)"
cd "$E/code"
FILES="d2_lib.py d2_compare.py d2_dayseries.py d2_synth_ref.py d2_f1.py d2_selftest_f1.py d2_selftest_server.py run_d2.sh rehearsal_a.sh f1_cluster_structure.json"
sha256sum $FILES | tr -d '*' > "$E/records/bundle_sha256.txt"
cp "$E/records/bundle_sha256.txt" SHA256SUMS.bundle
tar --sort=name --owner=0 --group=0 --numeric-owner --mtime=@0 --format=gnu -cf "$E/records/bundle.tar" $FILES SHA256SUMS.bundle
B64=$(base64 -w0 "$E/records/bundle.tar")
TSHA=$(sha256sum "$E/records/bundle.tar" | cut -c1-64)
OUT="$E/remote/s03_deploy_launch_241.sh"
{
cat <<'EOF'
# CL966 segment A: deploy the code bundle to /home/thsxw/cl131/cl966_d2/code and launch the rehearsal driver detached.
# Writes only under /home/thsxw/cl131/cl966_d2.  No GPU, no signals, no deletion.  Refuses if cl966_d2 already exists.
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv
free -g
date '+%F %T %z'
R=/home/thsxw/cl131/cl966_d2
AV=$(df -BG --output=avail /home/thsxw/cl131 | tail -1 | tr -dc 0-9)
echo "df avail GB on /home/thsxw/cl131: $AV (margin required: 2)"
if [ "$AV" -lt 2 ]; then echo "STOP: below margin"; exit 7; fi
if [ -e "$R" ]; then echo "STOP: $R exists"; exit 6; fi
mkdir -p "$R/code" "$R/rehearsal_a"
cd "$R/code"
base64 -d > bundle.tar <<'B64EOF'
EOF
echo "$B64"
cat <<EOF
B64EOF
echo "bundle tar sha256 expected $TSHA"
sha256sum bundle.tar
EOF
cat <<'EOF'
tar -xf bundle.tar
sha256sum -c SHA256SUMS.bundle || { echo "STOP: bundle sha mismatch"; exit 5; }
chmod 0555 *.py *.sh
ls -l "$R/code"
cd "$R/rehearsal_a"
nohup setsid bash "$R/code/rehearsal_a.sh" < /dev/null > "$R/rehearsal_a/driver.nohup" 2>&1 &
echo "launched driver pid $!"
sleep 5
cat "$R/rehearsal_a/driver.status" 2>/dev/null
ps -o pid,ppid,ni,etime,args -u thsxw | grep -E "rehearsal_a|d2_|cl162" | grep -v grep
date '+%F %T %z'
EOF
} > "$OUT"
sha256sum "$OUT"
echo "tar $TSHA"
