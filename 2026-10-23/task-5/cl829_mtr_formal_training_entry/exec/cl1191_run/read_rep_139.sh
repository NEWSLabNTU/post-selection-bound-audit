# CL1154 section 2, reading only, on 139: what the formula needs. The 80-row queue, the zero queue, both tables with their claims.
S=/mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212; Z=/mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg
grep -E ' SQ_(START|COMPUTED|NONE_LEFT|DONE|STOP) ?' $S/queue.log | sed 's/^/SQ /'; sed 's/^/ZQ /' $Z/queue.log
sed 's/^/SHARE_ROW /' $S/SHARE_TABLE.txt; ls $S/claims 2>/dev/null | sed 's/^/SHARE_CLAIM /'
echo "TABLE_SHA $(sha256sum < $Z/TABLE.txt | cut -d' ' -f1)"; sed 's/^/ZERO_ROW /' $Z/TABLE.txt
[ -d $Z/claims ] && for f in $Z/claims/*; do [ -f "$f" ] && echo "ZERO_CLAIM $(basename "$f") $(head -n 1 "$f")"; done
if [ -e $Z/STOP_ALL ]; then echo "STOP_ALL $(head -n 1 $Z/STOP_ALL)"; else echo "STOP_ALL none"; fi; echo "READ_END $(date -Iseconds)"
for f in /mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212/claims/*; do echo "SC $(basename $f) $(head -n 1 $f)"; done; ls /mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212; grep -E "SQ_(START|PLAN|OWN|NEXT)" /mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212/queue.log | tail -5 | cut -c1-300
