# Read-only: presence, sizes and receipts of seed 06's certificate parts and terminal checkpoint as seen from 133 and the
# NAS; no shard is opened, nothing is written. Also the key/pull state.
NAS=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
date -Iseconds; ls "$NAS"; echo "== 06 epoch 40"; ls -l "$NAS/20261006" | grep 'epoch=040' | awk '{print $5,$9}'
echo "== 06 dirs"; ls -d "$NAS"/*06* "$NAS"/*cert* 2>/dev/null
M=$NAS/s06_133_middle_stage_20261210; ls "$M"; ls "$M/computed" | head -n 20; for r in "$M"/computed/MIDDLE_VERIFIED.json; do [ -s "$r" ] && cut -c1-1500 "$r"; done; echo
for d in "$M"/computed/*/; do echo "$d files $(find "$d" -maxdepth 3 -type f | wc -l)"; ls "$d" | head -n 8; done
echo "== tail"; ls -d "$NAS"/*tail* "$NAS"/s06* 2>/dev/null; for t in "$NAS"/s06*tail*; do ls "$t" | head -n 12; done
echo "== 133 06 folders"; ls -d /mnt/p5plus/thsxw/*06* /var/tmp/thsxw*06* 2>/dev/null; ls /mnt/p5plus/thsxw/mtr_womd06_certificate_middle_20261210 | head -n 30
tail -n 5 /mnt/p5plus/thsxw/mtr_womd06_certificate_middle_20261210/run.log | cut -c1-200
echo "== pull"; ls ~/.ssh | tr '\n' ' '; tail -n 3 /var/tmp/thsxw_mtr_womd07_133_noisepull_20261212/pull.log
