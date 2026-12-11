#!/bin/bash
# CL999E on 243: df first; create the write directory W3 (must not exist) with transfer/ and a fresh RSA-3072 key pair
# (private key mode 600, never printed; the public key is printed between markers for the 241 relay); then read-only
# facts about the production scene manifest that the held-out copy pins: digest, scene count and fields, how many
# scenes have scenario_id equal to the Task D start_token of the same anchor, and whether the anchor sets agree.
# Integers, field names, digests and the public key only; every other line passes the name filter.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
R=$P/cl999_heldout_build
W3=$P/cl999_ho7b_exposure
PY=$P/env/miniforge3/envs/convert_nuplan/bin/python
fm() { awk -v r="$R" '{ gsub(r, "<ROOT>"); gsub(/split/, "SPL"); l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++;
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<DAY>")) m++;
  if (gsub(/\|[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]\|/, "|<TS>|")) m++; print; fflush() }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked ids or timestamps on " m+0 " lines]" }'; }
AV=$(df -B1 --output=avail /mnt/disk1 | tail -1 | tr -d ' ')
echo "available /mnt/disk1 before writing $AV"
[ "$AV" -gt 100000000000 ] || { echo "STOP: less than 100 GB available"; exit 4; }
[ -e "$W3" ] && { echo "STOP: write directory exists"; exit 4; }
umask 077
mkdir -p "$W3/transfer" || exit 4
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072 -out "$W3/transfer/key.pem" 2>/dev/null || { echo "STOP: keygen"; exit 4; }
openssl pkey -in "$W3/transfer/key.pem" -pubout -out "$W3/transfer/pub_243_ho7b.pem" || { echo "STOP: pubout"; exit 4; }
echo "private key mode $(stat -c %a "$W3/transfer/key.pem"); public key sha256 $(sha256sum "$W3/transfer/pub_243_ho7b.pem" | cut -c1-64)"
echo "=====BEGIN PUB243====="
cat "$W3/transfer/pub_243_ho7b.pem"
echo "=====END PUB243====="
{ echo "== production scene manifest"
  echo "sha256 $(sha256sum "$R/out/production_manifest.json" | cut -c1-64) bytes $(stat -c %s "$R/out/production_manifest.json")"
  "$PY" -I -B - "$R" <<'PYEOF'
import json, sys
R = sys.argv[1]
m = json.load(open(R + '/out/production_manifest.json'))
cb = json.load(open(R + '/rows/rows.cbound.json'))['rows']
k = lambda r: (r['recording_id'], int(r['actual_anchor_timestamp_us']))
mm = {k(s): s for s in m['scenes']}
cm = {k(r): r for r in cb}
print('manifest top keys %s; scenes %d; distinct anchors %d; scene fields %s' % (sorted(m), len(m['scenes']), len(mm), sorted(m['scenes'][0])))
print('anchor sets equal to Task D: %s; scenario_id equals start_token: %d of %d' % (
    'yes' if set(mm) == set(cm) else 'no', sum(str(mm[a]['scenario_id']) == cm[a]['start_token'] for a in mm if a in cm), len(mm)))
PYEOF
  echo "W3 entries: $(ls "$W3" | tr '\n' ' '); transfer entries: $(ls "$W3/transfer" | tr '\n' ' ')"
  echo "== end $(date '+%F %T %z')"; } 2>&1 | fm
