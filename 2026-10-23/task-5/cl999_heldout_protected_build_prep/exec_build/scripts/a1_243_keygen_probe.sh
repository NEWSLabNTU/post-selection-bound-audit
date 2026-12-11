#!/bin/bash
# CL999B supplement 02, call A on 243 (writes only under cl999_build_rehearsal/v3/transfer; everything else read-only):
#  1 fm self-test; clock; df /mnt/disk1; openssl version
#  2 item 3: make the RSA-3072 key pair for the list transfer in v3/transfer (private key mode 600, never printed or
#    copied off this host); print the public key and its sha256
#  3 item 9: which section of the earlier status output (v2 rehearsal, launch_243.sh.in lines 54-59) held the line the
#    filter dropped: for each section, the line count and the protected-word line count (no line content)
#  4 item 7 precondition: the 12-05 directory is a readable directory (yes/no only; its entries are not listed)
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
R=$P/cl999_build_rehearsal/v3
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
cnt() { awk '{ l=tolower($0); n++; if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) d++ }
  END { printf "lines %d, protected-word lines %d\n", n+0, d+0 }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
{ echo "== clock"; date '+%F %T %z'; echo "== df"; df -B1 /mnt/disk1 2>&1; echo "== openssl"; openssl version 2>&1; } | fm
echo "== 2 transfer key pair in $R/transfer"
if [ -e "$R" ] || [ -L "$R" ]; then echo "STOP: $R exists"; exit 4; fi
mkdir -p "$R/transfer" && chmod 700 "$R" "$R/transfer" || { echo "STOP: mkdir"; exit 4; }
( umask 077; openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072 -out "$R/transfer/key.pem" 2>/dev/null ) || { echo "STOP: genpkey"; exit 4; }
openssl pkey -in "$R/transfer/key.pem" -pubout -out "$R/transfer/pub.pem" || { echo "STOP: pubout"; exit 4; }
echo "private key mode $(stat -c %a "$R/transfer/key.pem"), bytes $(stat -c %s "$R/transfer/key.pem")"
echo "public key sha256 $(sha256sum "$R/transfer/pub.pem" | cut -c1-64)"
echo "-- public key begins"; cat "$R/transfer/pub.pem"; echo "-- public key ends"
echo "== 3 sections of the v2 status output (counts only)"
J2=$P/cl999_build_rehearsal/v2/run; R2=$P/cl999_build_rehearsal/v2
echo "section header+markers: $( { echo "== after 240s: markers"; ls "$J2" | grep -E '\.done$|\.rc$|job_end|job_stopped' | tr '\n' ' '; echo; } | cnt)"
for f in job_stopped_at.txt params.txt resume.txt pre.out list.out allow.out extract.out maps_same.out maps_copy.out taskd.in taskd.out coverage.out sums.out delchk.out maps_after.out newer_after.txt controls.out job_end.txt; do
  [ -s "$J2/$f" ] && echo "section $f: $( { echo "-- $f"; tail -30 "$J2/$f"; } | cnt)"; done
for f in taskb.err taskd.err readers.err; do [ -s "$J2/$f" ] && echo "section tail $f: $( { echo "-- tail $f"; tail -8 "$J2/$f"; } | cnt)"; done
echo "section job process: $( { echo "-- job process"; ps -o pid,etime,ni,args -p "$(cat "$J2/job.pid")" 2>&1 | cut -c1-120; } | cnt)"
echo "section du: $( { echo "-- du"; du -sb "$R2" 2>&1; df -B1 /mnt/disk1; } | cnt)"
echo "== 4 the 12-05 directory"
D=$P/data/cache/gate_s_pilot_v0_1/published
echo "directory: $([ -d "$D" ] && echo yes || echo no), readable and enterable: $([ -r "$D" ] && [ -x "$D" ] && echo yes || echo no), symlink: $([ -L "$D" ] && echo yes || echo no)"
echo "== end $(date '+%F %T %z')"
