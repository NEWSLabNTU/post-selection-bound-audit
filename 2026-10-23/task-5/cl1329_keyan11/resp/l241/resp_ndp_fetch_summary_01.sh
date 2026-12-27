# NDPNet response table: print the run's summary.json once, for the PC copy (research 11, 2026-12-25).
# Read-only; checks the digest the run printed (ssh_log #11517 FILE line) and prints the file between markers.
# The per-window tables stay on 241 (统筹 order); only the summary leaves.
set -u
F=/home/thsxw/cl1329_resp_r01/ndpnet/summary.json
W=2acf3cb63d4069daaeaa926fff36b0ffd270d23e6f3c4d2ba5b903383dfed8fa
G=$(sha256sum "$F" | awk '{print $1}')
echo "SUMMARY_SHA $G bytes $(wc -c < "$F")"
if [ "$G" != "$W" ]; then echo "STOP digest"; exit 5; fi
echo "BEGIN_SUMMARY_B64"
base64 -w 0 "$F"
echo
echo "END_SUMMARY_B64"
date '+DATE %F %T %z'
