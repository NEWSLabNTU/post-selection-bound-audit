# Section 2 of note 7d7475b5 (research 11, 2026-12-25), step 4: the detached whole-file SHA-256 of step 3 did not start
# (sec2/ stayed empty, call #12114); launched again with the I/O class of the earlier diagnostic (best effort, level 7)
# and env -i, into hash_02.* in /home/thsxw/cl1329_deep_1225/sec2.  Digests and byte counts only.  Read-only on the
# streams; touches no other process; deletes nothing.
set -u
umask 077
S=/home/thsxw/cl1329_deep_1225/sec2
R=/home/thsxw/womd_recv_v1
CPUS=8,11,15,16,17,18,21,22
echo "STEP host $(hostname) $(date '+%F %T %z')"
if [ ! -d "$S" ] || [ -e "$S/hash_02.txt" ] || [ -e "$S/hash_02.start_ns" ]; then echo "STOP sec2 state"; exit 3; fi
LIST="$R/densetnt/densetnt_20261006_first30.bin $R/densetnt/densetnt_20261007_first30.bin $R/densetnt/densetnt_20261008_first30.bin $R/densetnt_b_cl1308/densetnt_20261006_first30.bin $R/densetnt_b_cl1308/densetnt_20261007_first30.bin $R/densetnt_b_cl1308/densetnt_20261008_first30.bin"
nohup setsid nice -n 19 ionice -c2 -n7 env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 bash -c 'date +%s%N > "$0/hash_02.start_ns"; for F in $1; do taskset -c "$2" sha256sum "$F" >> "$0/hash_02.txt"; echo "BYTES $(stat -c %s "$F") $F" >> "$0/hash_02.txt"; done; echo $? > "$0/hash_02.rc"; date +%s%N > "$0/hash_02.end_ns"' "$S" "$LIST" "$CPUS" > "$S/hash_02.log" 2>&1 < /dev/null &
sleep 8
ls -la "$S" | cut -c1-160
cat "$S/hash_02.log"
ps -eo pid,psr,ni,etime,args | grep -F "sha256sum /home/thsxw/womd_recv_v1/" | grep -v grep | cut -c1-160
date '+DATE %F %T %z'
