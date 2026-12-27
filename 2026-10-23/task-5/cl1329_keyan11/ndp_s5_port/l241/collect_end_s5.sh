# End collection for NDPNet S5 p01 on 241 (research 11, 2026-12-22).  Read-only: starts, stops and writes nothing.
# Prints, for the receipt program receive5.py: per lane the outer exit record, the state line, the number of stage
# lines and every other log line; the 20 bucket use records; for buckets 1-19 the packet record plus the packet's size
# and SHA-256; the size and SHA-256 of restricted/E9.json; the number of processes still running from the root.
# Never prints the content of a packet or of E9.json.  The first argument replaces the root (PC stand-in test only).
R="${1:-/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01}"
echo "COLLECT $(date '+%F %T %z')"
echo "ROOT $R"
for L in A B C; do
  F="$R/admin/$L.log.jsonl"
  echo "== LANE $L"
  if [ -s "$R/admin/$L.exit.json" ]; then echo "EXIT $(cat "$R/admin/$L.exit.json")"; else echo "EXIT none"; fi
  if [ -s "$R/admin/$L.state" ]; then echo "STATE $(cat "$R/admin/$L.state")"; else echo "STATE empty"; fi
  echo "STAGES $(grep -c '"t":"stage"' "$F")"
  grep -v '"t":"stage"' "$F" | sed 's/^/LOG /'
done
for j in $(seq -w 0 19); do
  U="$R/admin/b$j.used"
  if [ -s "$U" ]; then echo "USED b$j $(cat "$U")"; else echo "USED b$j none"; fi
done
for j in $(seq -w 1 19); do
  D="$R/restricted/packets/b$j.done"
  P="$R/restricted/packets/b$j.pkl"
  if [ -s "$D" ]; then echo "DONE b$j $(cat "$D")"; else echo "DONE b$j none"; fi
  if [ -s "$P" ]; then echo "PKL b$j $(stat -c %s "$P") $(sha256sum "$P" | cut -d' ' -f1)"; else echo "PKL b$j none"; fi
done
E="$R/restricted/E9.json"
if [ -s "$E" ]; then echo "E9 $(stat -c %s "$E") $(sha256sum "$E" | cut -d' ' -f1)"; else echo "E9 none"; fi
echo "PROC $(ps -eo pid,args 2>/dev/null | grep -F "$R/code/" | grep -v grep | wc -l)"
echo "END"
