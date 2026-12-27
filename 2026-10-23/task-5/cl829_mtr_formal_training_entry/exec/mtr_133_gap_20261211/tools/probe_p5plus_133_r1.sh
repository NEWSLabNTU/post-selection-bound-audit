set -u
# CL1017-08 section 4, read-only: is the seed-06 certificate output on /mnt/p5plus, and how big are the seed-06
# certificate directories there, next to df. Reads sizes and names only; opens no file content. No writes.
date -Iseconds
df -B1 --output=target,avail,used /mnt/p5plus | tail -n 1 | sed 's/^/DF /'
for d in mtr_womd06_certificate_middle_20261210 mtr_womd06_certificate_tail_5109_5858_20261210 mtr_womd06_certificate_133_replay_20261210; do
  echo "DU_TOTAL $(du -sb "/mnt/p5plus/thsxw/$d" 2>/dev/null | cut -f1) $d"
done
echo "== middle top level"
ls -la --time-style=+%m-%d_%H:%M /mnt/p5plus/thsxw/mtr_womd06_certificate_middle_20261210 2>&1 | head -20
for e in /mnt/p5plus/thsxw/mtr_womd06_certificate_middle_20261210/*/; do echo "DU_SUB $(du -sb "$e" | cut -f1) $(basename "$e") files $(find "$e" -type f | wc -l)"; done
echo "== newest files under middle (names, sizes, times)"
find /mnt/p5plus/thsxw/mtr_womd06_certificate_middle_20261210 -type f -newermt '-30 minutes' -printf '%TY-%Tm-%Td_%TH:%TM %s %P\n' 2>/dev/null | sort | tail -n 5
echo "NEWER_30MIN_COUNT $(find /mnt/p5plus/thsxw/mtr_womd06_certificate_middle_20261210 -type f -newermt '-30 minutes' 2>/dev/null | wc -l)"
echo CL1017_08_P5PLUS_END
