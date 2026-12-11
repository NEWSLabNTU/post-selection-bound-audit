#!/bin/bash
# CL999E: print the exposure ciphertexts made on 243 for 241 (hex only, between markers) and encrypt.out.
# Read-only. The hex lines carry only 0-9a-f; everything passes the same name filter as st_e.sh.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
R=$P/cl999_heldout_build
X=$P/cl999_ho7b_exposure/exposure
J=$P/cl999_ho7b_exposure/run
fm() { awk -v r="$R" '{ gsub(r, "<ROOT>"); gsub(/split/, "SPL"); l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++;
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<DAY>")) m++;
  if (gsub(/\|[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]\|/, "|<TS>|")) m++; print; fflush() }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked ids or timestamps on " m+0 " lines]" }'; }
{ echo "== clock $(date '+%F %T %z')"
  echo "-- encrypt.out"; cat "$J/encrypt.out"
  echo "hex file sha256 $(sha256sum "$X/exposure.enc.hex" | cut -c1-64) and $(sha256sum "$X/exposurekey.enc.hex" | cut -c1-64)"
  echo "=====BEGIN EXPO_ENC====="; cat "$X/exposure.enc.hex"; echo "=====END EXPO_ENC====="
  echo "=====BEGIN EXPOKEY_ENC====="; cat "$X/exposurekey.enc.hex"; echo "=====END EXPOKEY_ENC====="; } 2>&1 | fm
