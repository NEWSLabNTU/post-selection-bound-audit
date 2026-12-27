# Read-only, on 133: the lines of the queue log from the last own segment on (the turn from own to shared segments), the lines that must be
# reported at once, the newest driver logs of the queue (gate, start, progress, end), free space of this disk and of the NAS folder, the card,
# and the state files of the queue. No claim is made from here, nothing is written.
cd /var/tmp || exit 3; echo "READ_START $(date -Iseconds) $(hostname)"
P=thsxw_mtr_womd_share_pkg_20261212; Q=$P/queue.log; echo "QUEUE_LINES $(wc -l < $Q) SHA $(sha256sum < $Q | cut -d' ' -f1)"
echo "-- from 17:18 on"; grep -n . $Q | awk -F: '{t=substr($0,index($0,":")+1)} t>="2026-12-13T17:18:00"' | cut -c1-500
echo "-- report at once"; grep -nE 'SQ_(STOP|REPORT|GAVE_UP|NAS_SLOW|NAS_DOWN|SPACE_LOW|CLAIM_AGAIN|AGAIN|FILE_ERROR|HOLD)' $Q | cut -c1-400; echo "BAD_LINES $(grep -cE 'SQ_(STOP|REPORT|GAVE_UP|NAS_SLOW|NAS_DOWN|SPACE_LOW|CLAIM_AGAIN|AGAIN|FILE_ERROR)' $Q)"
echo "-- state"; ls -l --time-style=+%m-%dT%H:%M:%S $P/state | awk '{print $6,$7,$5}' | sort | tail -n 12; for f in $P/state/claim_*; do [ -e "$f" ] && echo "CLAIM_FILE $(basename $f) $(cat $f)"; done
echo "-- newest driver logs"; for f in $(ls -t thsxw_mtr_womd0[678]_133_curves_20261212/logs/sq_*.log | head -n 4); do echo "LOG $f $(stat -c '%y %s' "$f" | cut -c1-19)"
  grep -vE '^\{' "$f" | cut -c1-900 | head -n 14; echo "  .. last"; tail -n 4 "$f" | cut -c1-900; done
df -B1 --output=avail,size,target /var/tmp | tail -n 1; timeout 20 df -B1 --output=avail,size,target /home/thsxw/labdrive_home | tail -n 1
nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader; echo "DENSE_OWN $(pgrep -u "$(id -un)" -f '[r]un_ledger_133|[p]redict_ledger_133' | wc -l)"; echo "READ_END $(date -Iseconds)"
