# Read-only, on 133 or 139 (CL1118 section C, item M-0): the noise segments of this host and, on 133, their copies on the NAS,
# the segment receipts with their digests, the queue events, the claims, the zero checks, the three certificates. Writes nothing, no labels.
export LC_ALL=C; echo "READ_START $(date -Iseconds) $(hostname)"
if [ -d /mnt/wd/thsxw ]; then H=139; P=/mnt/wd/thsxw; else H=133; P=/var/tmp; fi
NAS=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205; Q=$P/thsxw_mtr_womd_share_pkg_20261212
seg() { # $1 tag, $2 folder of one segment
  local v=$2/SEG_VERIFIED.json c=no; [ -e "$2/NAS_COPY_VERIFIED.json" ] && c=yes
  if [ -s "$v" ]; then echo "$1 $2 VERIFIED sha $(sha256sum < "$v" | cut -c1-64) nascopy_receipt $c $(tr -d '\n' < "$v")"; else echo "$1 $2 NOT_VERIFIED $(ls "$2" | tr '\n' ' ' | cut -c1-200)"; fi; }
for s in 06 07 08; do D=$P/thsxw_mtr_womd${s}_${H}_curves_20261212
  for a in reg_0p1m reg_n2_0p01m amp1_0p3m amp2_1p0m amp3_3p0m; do for g in "$D/$a"/seg_????_????; do [ -d "$g" ] && seg LOCAL_SEG "$g"; done; done
  for a in reg_0p1m reg_n2_0p01m; do [ -f "$D/tools/ALLOT_$a.txt" ] && echo "ALLOT $s $a $(tr '\n' ' ' < "$D/tools/ALLOT_$a.txt")"; done
  for z in zero_reg_01 zero_curve_01; do [ -s "$D/$z.log" ] && { echo "ZERO_LOG $s $z sha $(sha256sum < "$D/$z.log" | cut -c1-64) $D/$z.log"; grep -h '^ZERO_N2_COMPLETE' "$D/$z.log" | cut -c1-700; }; done; done
if [ "$H" = 133 ]; then for s in 06 07 08; do for d in s${s}_noise_reg_20261212 s${s}_noise_curves_20261212; do for a in "$NAS/$d"/*; do [ -d "$a" ] || continue
  for g in "$a"/seg_????_????; do [ -d "$g" ] && seg NAS_SEG "$g"; done; [ -d "$a/writing_133" ] && echo "NAS_WRITING $a/writing_133 $(ls "$a/writing_133" | tr '\n' ' ')"; done; done; done; fi
echo "-- queue"; echo "QUEUE_LINES $(wc -l < $Q/queue.log) SHA $(sha256sum < $Q/queue.log | cut -c1-64)"; grep -E ' SQ_(TURN|COMPUTED|CLAIMED|SEGMENT_START|ITEM_COMPUTED|OWN_COMPUTED|ZERO_EXIT|WAIT|STOP|REPORT|NAS_SLOW|SPACE_LOW|CLAIM_AGAIN|NAS_DOWN|AGAIN|FILE_ERROR|HOLD|GAVE_UP|DONE|NONE_LEFT)' $Q/queue.log | cut -c1-320 | sed 's/^/Q /'
[ -d $Q/claims ] && for f in $(ls $Q/claims | sort); do echo "CLAIM $f $(tr '\n' ' ' < $Q/claims/$f)"; done
[ -f $Q/SHARE_TABLE.txt ] && echo "TABLE $(wc -l < $Q/SHARE_TABLE.txt) rows sha $(sha256sum < $Q/SHARE_TABLE.txt | cut -c1-64)"
echo "-- certificates"; R=/var/tmp/thsxw_mtr_womd08_${H}_20261212/production
if [ "$H" = 139 ]; then S=/var/tmp/thsxw_mtr_womd07_139_20261210/production/certificate; else S=; fi
for d in $S $R/certificate $R/certificate_A $R/certificate_B; do [ -d "$d" ] || { echo "CERT_DIR $d absent"; continue; }; echo "CERT_DIR $d shards $(ls "$d/w" 2>/dev/null | wc -l)"; ls -l --time-style=+%Y-%m-%dT%H:%M:%S "$d" | awk 'NR>1{print "  ",$5,$6,$7}'
  for f in LEDGER.jsonl HEADER.json READBACK.json RUN_IDENTITY.json; do [ -s "$d/$f" ] && echo "  SHA $f $(sha256sum < "$d/$f" | cut -c1-64) lines $(wc -l < "$d/$f")"; done
  for f in "$d"/*MERGE*.json "$d"/PART_*.json "$d"/READBACK.json; do [ -s "$f" ] && echo "  TEXT $(basename "$f") $(tr -d '\n' < "$f" | cut -c1-900)"; done; [ -s "$d/PART_PROGRESS.jsonl" ] && tail -n 1 "$d/PART_PROGRESS.jsonl" | cut -c1-300; done
for f in /var/tmp/thsxw_mtr_womd08_${H}_20261212/trig/s08.log /var/tmp/thsxw_mtr_womd08_${H}_20261212/gate_a/continue.log; do [ -s "$f" ] && { echo "LOG $f"; grep -E 'PART_END|RUN_RETURNED|READBACK|MERGE|COPIED|NAS_|PART_B_' "$f" | tail -n 14 | cut -c1-400; }; done
[ "$H" = 133 ] && { echo "NAS_TOP"; ls "$NAS" | tr '\n' ' '; echo; for d in "$NAS"/*s08*cert* "$NAS"/20261008; do [ -d "$d" ] && { echo "NAS_DIR $d"; ls -l --time-style=+%Y-%m-%dT%H:%M:%S "$d" | awk 'NR>1{print "  ",$5,$6,$7}' | head -n 24; }; done; }
df -B1 --output=avail,target $P | tail -n 1; nvidia-smi --query-gpu=name,memory.used,memory.free,utilization.gpu --format=csv,noheader; echo "READ_END $(date -Iseconds)"
