# Read-only (research 11, 2026-12-25): status of the detached whole-file hashing of section 2 step 3.
set -u
S=/home/thsxw/cl1329_deep_1225/sec2
echo "STEP host $(date '+%F %T %z')"
ls -la "$S" | cut -c1-160
for F in hash_01.start_ns hash_01.end_ns hash_01.rc; do [ -f "$S/$F" ] && echo "ADMIN $F $(cat "$S/$F")"; done
[ -f "$S/hash_01.txt" ] && cat "$S/hash_01.txt"
ps -eo pid,psr,ni,etime,args | grep -F "sha256sum /home/thsxw/womd_recv_v1/" | grep -v grep | cut -c1-160
date '+DATE %F %T %z'
