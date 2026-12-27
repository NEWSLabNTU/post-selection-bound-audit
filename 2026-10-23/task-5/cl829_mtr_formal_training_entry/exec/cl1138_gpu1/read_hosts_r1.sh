# read-only, 133 and 139: last queue lines since 08:00, who runs what on the card, written bytes of the segment in work, the zero queue, the extra check (139), the order claims (139)
echo "READ_START $(date -Iseconds) $(hostname)"
P=/mnt/wd/thsxw; [ -s $P/thsxw_mtr_womd_share_pkg_20261212/queue.log ] || P=/var/tmp; Q=$P/thsxw_mtr_womd_share_pkg_20261212
tail -n 4 $Q/queue.log | cut -c1-330 | sed 's/^/Q /'; echo "FLAGGED $(grep -cE ' SQ_(STOP|REPORT|GAVE_UP|NAS_SLOW|NAS_DOWN|SPACE_LOW|CLAIM_AGAIN|AGAIN|FILE_ERROR|HOLD) ?' $Q/queue.log)"
grep -E ' SQ_(NAS_SLOW|SPACE_LOW|CLAIM_AGAIN|STOP|REPORT) ?' $Q/queue.log | cut -c1-420 | sed 's/^/FLAG /'
[ -d $Q/claims ] && echo "CLAIM_TABLE $(ls $Q/claims | wc -l) of 80"
nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu,power.draw --format=csv,noheader
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do echo "CARD $p $m $(ps -o user=,etime=,comm= -p $p | cut -c1-60)"; done
tmux ls 2>/dev/null | grep -E 'cl11|mtr|share|829' | cut -c1-110
for z in /mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214 /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_zero_20261214; do [ -d $z ] || continue; echo "ZERO_DIR $z"; ls $z | tr '\n' ' '; echo; [ -d $z/pkg/claims ] && ls $z/pkg/claims | sed 's/^/ZCLAIM /'; done
ls /mnt/wd/thsxw 2>/dev/null | grep -iE 'womd|cl11' | tr '\n' ' '; echo
df -B1 --output=avail,target / | tail -n 1; uptime; echo "READ_END $(date -Iseconds)"
