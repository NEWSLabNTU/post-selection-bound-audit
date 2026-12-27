# Read-only look at NDPNet S5 p01 on 241 (research 11, 2026-12-22).  Starts, stops and writes nothing.
# Per lane: process (pid, cpu, cpu share, elapsed, resident memory), log line counts by kind, the last log line, every
# decision / fault / held / closed / reduced line, the outer exit record if written (non-empty), the state line.
# Then the share of the three pinned cores over 5 s and the busiest processes with their cores.  Administrative only.
R=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01
echo "LOOK $(date '+%F %T %z')"
ps -eo pid,ppid,psr,pcpu,etime,rss,args | grep -F "$R/code/entry5.py" | grep -v grep | awk '{print "CHILD", $1, "psr="$3, "pcpu="$4, "etime="$5, "rss_kib="$6, "lane="$NF}'
for L in A B C; do
  F="$R/admin/$L.log.jsonl"
  echo "== LANE $L lines=$(wc -l < "$F") stage=$(grep -c '"t":"stage"' "$F") group=$(grep -c '"t":"group"' "$F") claim=$(grep -c '"t":"claim"' "$F") packet=$(grep -c '"t":"packet"' "$F")"
  grep -E '"t":"(cache|decision|fault|held|closed|reduced|peers)"' "$F"
  echo "LAST $(tail -n 1 "$F")"
  if [ -s "$R/admin/$L.exit.json" ]; then echo "EXIT $(cat "$R/admin/$L.exit.json")"; else echo "EXIT none"; fi
  if [ -s "$R/admin/$L.state" ]; then echo "STATE $(cat "$R/admin/$L.state")"; else echo "STATE empty"; fi
done
echo "DONE_LINES $(cat "$R"/restricted/packets/*.done 2>/dev/null | wc -l) E9_BYTES $(stat -c %s "$R/restricted/E9.json")"
SA="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
sleep 5
SB="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
paste -d' ' <(echo "$SA") <(echo "$SB") | awk '{d=$6-$3; i=$5-$2; if (d>0 && ($1=="cpu0" || $1=="cpu1" || $1=="cpu3")) printf "BUSY %s %.3f\n", $1, 1-i/d}'
echo "LOAD $(cat /proc/loadavg)"
free -g | head -2 | tail -1
ps -eo pid,user,psr,ni,pcpu,etime,comm --sort=-pcpu | head -10
# Supplement SUPP_FIRST_READ_FIELDS_WOMD_20261222.md (fe12932d) section 甲三, approved once: test -e only, on two paths
# in the dev35 directory of the deployed DenseTNT-CL1330-T1-a01 tree; present or absent only; no listing, no reading,
# no writing, nothing under restricted.
T1C=/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/code/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35
for q in governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md womdr/projection_sign_joint.py; do
  if test -e "$T1C/$q"; then echo "TEST_E present $q"; else echo "TEST_E absent $q"; fi
done
