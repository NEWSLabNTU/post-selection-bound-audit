# Batch 2 item 4 part B preparation (research 11, 2026-12-26), fourth read-only look: which history input each
# first read's fit took its speed field from.  Prints: lines naming k31 / cl1137_reader_real_inputs / speed / history
# in the DenseTNT first-read code tree and its KIT24.json (code and configuration text, capped); the NDPNet first-read
# t1/*.py and launch/session.json lines naming the same; the Wayformer first-read command.json and intent.json of seed
# 20261006 and pool (run configuration, small JSON files; path strings).  No record, truth, label, stream, ledger or
# journal file.  Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
N=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
D=/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1
W=/home/thsxw/WF-MAIN-CL1313-a01
echo "== DT code"
grep -rn -E "k31_a|cl1137_reader_real_inputs|\[.speed.\]|\"speed\"" $D/code --include=*.py 2>/dev/null | head -20 | cut -c1-230
echo "== DT KIT24.json"
grep -o -E '"[^"]*(k31|cl1137|inputs|history|features)[^"]*"' $D/KIT24.json 2>/dev/null | sort -u | head -20
echo "== NDP t1 and launch"
grep -n -E "k31_a|cl1137_reader_real_inputs" $N/t1/*.py 2>/dev/null | head -10 | cut -c1-230
grep -o -E '"[^"]*(k31|cl1137|inputs)[^"]*"' $N/launch/session.json 2>/dev/null | sort -u | head -10
echo "== WF run configuration"
for F in $W/WF-MAIN-CL1313-06-a01/command.json $W/WF-MAIN-CL1313-06-a01/intent.json $W/pool/command.json $W/internal.json; do
  echo "-- $F $(stat -c %s "$F")"
  cut -c1-1300 "$F"; echo
done
echo "DATE $(date '+%F %T %z')"
