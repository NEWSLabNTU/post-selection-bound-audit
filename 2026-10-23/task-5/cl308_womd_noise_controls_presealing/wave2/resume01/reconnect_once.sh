#!/bin/bash
# CL539 ruling 4 with the original dispatch: after 3 consecutive connection failures, one `rasdial NEWSLAB442`,
# at most once an hour, recorded.  Disconnects nothing, changes no setting, supplies no credential.
cd "$(dirname "$0")/.." || exit 2
now=$(date +%s)
for f in records/CONNECTION_RECONNECT_*_OUTPUT.txt; do
  [ -f "$f" ] || continue
  grep -aq '^RECONNECT_ATTEMPT ' "$f" || continue
  at=$(grep -a '^RECONNECT_ATTEMPT ' "$f" | head -n 1 | cut -d' ' -f2)
  if [ $(( now - at )) -gt 5 ] && [ $(( now - at )) -lt 3600 ]; then echo "NOT TRIED: an attempt under an hour ago"; exit 3; fi
done
echo "--- rasdial state before"
rasdial.exe < /dev/null | iconv -f GBK -t UTF-8 | tr -d '\r'
echo "RECONNECT_ATTEMPT $now $(date '+%F %T %z')"
rasdial.exe NEWSLAB442 < /dev/null | iconv -f GBK -t UTF-8 | tr -d '\r'
echo "rasdial exit ${PIPESTATUS[0]}"
echo "--- rasdial state after"
rasdial.exe < /dev/null | iconv -f GBK -t UTF-8 | tr -d '\r'
echo "now $(date '+%F %T %z')"
