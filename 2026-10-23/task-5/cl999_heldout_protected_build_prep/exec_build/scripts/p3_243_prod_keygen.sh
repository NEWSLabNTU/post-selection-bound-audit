#!/bin/bash
# CL999C step 3 on 243: re-read before anything is written (production root absent, df /mnt/disk1), then create the
# production root with transfer/ only and the RSA-3072 key pair for the list transfer (private key mode 600, never
# printed or copied off this host); print the public key and its sha256. Writes only under the production root.
# Same key commands as a3_243_v4_keygen_probe.sh (supplement 03). The root path holds a protected word, so it is never
# printed; every status line goes through the name filter.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
R=$P/cl999_heldout_build
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
{ echo "== clock"; date '+%F %T %z'; echo "== df"; df -B1 /mnt/disk1 2>&1; echo "available $(df -B1 --output=avail /mnt/disk1 | tail -1 | tr -d ' ')"
  echo "== production root R exists before: $([ -e "$R" ] || [ -L "$R" ] && echo yes || echo no)"; } 2>&1 | fm
if [ -e "$R" ] || [ -L "$R" ]; then echo "STOP: production root exists"; exit 4; fi
mkdir -p "$R/transfer" && chmod 700 "$R" "$R/transfer" || { echo "STOP: mkdir"; exit 4; }
( umask 077; openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072 -out "$R/transfer/key.pem" 2>/dev/null ) || { echo "STOP: genpkey"; exit 4; }
openssl pkey -in "$R/transfer/key.pem" -pubout -out "$R/transfer/pub.pem" || { echo "STOP: pubout"; exit 4; }
{ echo "== key pair"
  echo "root entries: $(ls -A "$R" | tr '\n' ' ')"
  echo "private key mode $(stat -c %a "$R/transfer/key.pem"), bytes $(stat -c %s "$R/transfer/key.pem")"
  echo "public key sha256 $(sha256sum "$R/transfer/pub.pem" | cut -c1-64)"; } 2>&1 | fm
echo "-- public key begins"; cat "$R/transfer/pub.pem"; echo "-- public key ends"
echo "== end $(date '+%F %T %z')"
