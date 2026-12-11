#!/bin/bash
# CL999B supplement 03, call A' on 243 (writes only under cl999_build_rehearsal/v4/transfer; everything else read-only):
#  1 fm self-test; clock; df /mnt/disk1
#  2 the RSA-3072 key pair for the list transfer in v4/transfer (private key mode 600, never printed or copied off this
#    host); print the public key and its sha256
#  3 X5 (acceptance plan supplement 03): the 12-05 command printed at most 120 lines per root (head -n 120). With the same
#    find options and the same name filter, count only: lines under data/cache that pass the filter and lines it hides;
#    directories on levels 1-2 under the 12-05 directory that pass the filter. No name is printed; no file is opened.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
R=$P/cl999_build_rehearsal/v4
D=$P/data/cache/gate_s_pilot_v0_1/published
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
cnt() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) h++; else s++ }
  END { printf "pass the filter %d, hidden by the filter %d\n", s+0, h+0 }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
{ echo "== clock"; date '+%F %T %z'; echo "== df"; df -B1 /mnt/disk1 2>&1; } | fm
echo "== 2 transfer key pair in $R/transfer"
if [ -e "$R" ] || [ -L "$R" ]; then echo "STOP: $R exists"; exit 4; fi
mkdir -p "$R/transfer" && chmod 700 "$R" "$R/transfer" || { echo "STOP: mkdir"; exit 4; }
( umask 077; openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072 -out "$R/transfer/key.pem" 2>/dev/null ) || { echo "STOP: genpkey"; exit 4; }
openssl pkey -in "$R/transfer/key.pem" -pubout -out "$R/transfer/pub.pem" || { echo "STOP: pubout"; exit 4; }
echo "private key mode $(stat -c %a "$R/transfer/key.pem"), bytes $(stat -c %s "$R/transfer/key.pem")"
echo "public key sha256 $(sha256sum "$R/transfer/pub.pem" | cut -c1-64)"
echo "-- public key begins"; cat "$R/transfer/pub.pem"; echo "-- public key ends"
echo "== 3 X5 counts (integers only)"
echo "data/cache, find -maxdepth 4 -type d with the 12-05 line format and stderr (as 12-05): $(timeout 180 nice -n 19 find "$P/data/cache" -maxdepth 4 -type d -printf '%TY-%Tm-%Td %p\n' 2>&1 | cnt; echo "   find rc ${PIPESTATUS[0]}")"
echo "12-05 directory, levels 1-2, directories: $(timeout 60 nice -n 19 find "$D" -mindepth 1 -maxdepth 2 -type d -printf '%TY-%Tm-%Td %p\n' 2>/dev/null | cnt; echo "   find rc ${PIPESTATUS[0]}")"
echo "== end $(date '+%F %T %z')"
