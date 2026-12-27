# Section 2 of note 7d7475b5 (research 11, 2026-12-25), step 3, read-only except one new folder of research 11:
# (a) names one level under /home/thsxw/womd_recv_v1 and the contents of each densetnt_b_* folder (the private root the
#     DenseTNT first read bound, bridge/transfer.py lines 127-133); digests of the small manifest and window-index
#     files there and in the old densetnt folder;
# (b) a detached whole-file SHA-256 of the three old streams and of the B streams found, on research 11's cores at
#     the lowest I/O class, writing digests and byte counts only into /home/thsxw/cl1329_deep_1225/sec2/hash_01.txt.
# Touches no other process; deletes nothing.
set -u
umask 077
W=/home/thsxw/cl1329_deep_1225
R=/home/thsxw/womd_recv_v1
CPUS=8,11,15,16,17,18,21,22
echo "STEP host $(hostname) $(date '+%F %T %z')"
echo "LOAD $(cat /proc/loadavg)"
AV=$(df -Pk /home | awk 'NR==2{print $4}')
echo "HOME_AVAIL_KIB $AV"
if [ "$AV" -lt 10485760 ]; then echo "STOP disk"; exit 4; fi
echo "== a"
ls -la "$R" | cut -c1-160
for D in "$R"/densetnt_b_*; do
  [ -d "$D" ] || continue
  echo "B_FOLDER $D"
  ls -la "$D" | cut -c1-160
  for F in "$D"/densetnt_*_manifest.json "$D"/densetnt_*_windows.jsonl; do
    [ -f "$F" ] && echo "SMALL $(sha256sum "$F" | awk '{print $1}') $(stat -c %s "$F") $F"
  done
done
for F in "$R"/densetnt/densetnt_*_manifest.json "$R"/densetnt/densetnt_*_windows.jsonl; do
  echo "OLD_SMALL $(sha256sum "$F" | awk '{print $1}') $(stat -c %s "$F") $F"
done
echo "== b"
if [ -e "$W/sec2" ]; then echo "STOP sec2 exists"; exit 3; fi
mkdir -m 700 "$W/sec2"
LIST="$R/densetnt/densetnt_20261006_first30.bin $R/densetnt/densetnt_20261007_first30.bin $R/densetnt/densetnt_20261008_first30.bin"
for D in "$R"/densetnt_b_*; do
  for S in 20261006 20261007 20261008; do
    [ -f "$D/densetnt_${S}_first30.bin" ] && LIST="$LIST $D/densetnt_${S}_first30.bin"
  done
done
echo "HASH_LIST $LIST"
nohup setsid nice -n 19 ionice -c3 bash -c 'date +%s%N > "$0/hash_01.start_ns"; for F in $1; do taskset -c "$2" sha256sum "$F" >> "$0/hash_01.txt"; echo "BYTES $(stat -c %s "$F") $F" >> "$0/hash_01.txt"; done; echo $? > "$0/hash_01.rc"; date +%s%N > "$0/hash_01.end_ns"' "$W/sec2" "$LIST" "$CPUS" > /dev/null 2>&1 < /dev/null &
sleep 5
ps -eo pid,psr,ni,etime,args | grep -F "sha256sum $R/" | grep -v grep | cut -c1-160
date '+DATE %F %T %z'
