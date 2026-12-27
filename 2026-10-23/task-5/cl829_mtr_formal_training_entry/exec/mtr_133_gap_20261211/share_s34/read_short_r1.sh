# Read-only, on 133 or 139: the queue log since a fixed moment, the lines to report at once, free space, the card, the claim table (139 only).
P=/mnt/wd/thsxw; [ -s $P/thsxw_mtr_womd_share_pkg_20261212/queue.log ] || P=/var/tmp; cd $P/thsxw_mtr_womd_share_pkg_20261212 || exit 3
echo "READ_START $(date -Iseconds) $(hostname)"; echo "QUEUE_LINES $(wc -l < queue.log)"; awk '$1>="2026-12-13T17:18:00"' queue.log | cut -c1-500 | sed 's/^/Q /'
echo "FLAGGED $(grep -cE ' SQ_(STOP|REPORT|GAVE_UP|NAS_SLOW|NAS_DOWN|SPACE_LOW|CLAIM_AGAIN|AGAIN|FILE_ERROR|HOLD) ?' queue.log)"; grep -E ' SQ_(STOP|REPORT|GAVE_UP|NAS_SLOW|NAS_DOWN|SPACE_LOW|CLAIM_AGAIN|AGAIN|FILE_ERROR|HOLD) ?' queue.log | cut -c1-400 | sed 's/^/FLAG /'
[ -d claims ] && echo "CLAIM_TABLE $(ls claims | wc -l) of 80, by 139 $(cat claims/* 2>/dev/null | grep -c '^139-'), by 133 $(cat claims/* 2>/dev/null | grep -c '^133-')"; df -B1 --output=avail,target . | tail -n 1; timeout 20 df -B1 --output=avail,target /home/thsxw/labdrive_home 2>/dev/null | tail -n 1
nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
R=/var/tmp/thsxw_mtr_womd08_139_20261212/production; [ -d /mnt/wd/thsxw ] && { tail -n 1 $R/certificate_A/PART_PROGRESS.jsonl | cut -c1-300; ls -l --time-style=+%m-%dT%H:%M $R/certificate/READBACK.json 2>&1 | tail -n 1; }
echo "READ_END $(date -Iseconds)"
