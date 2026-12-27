nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
for b in cl1341_first_read_b07 cl1341_first_read_b13 cl1344_60_b14; do echo "== $b"; ls /mnt/evo/thsxw/$b/probe/dress 2>/dev/null; ls -d /mnt/evo/thsxw/$b/probe/dress/read_*/root/admin/HANDED_20261006.json /mnt/evo/thsxw/$b/probe/dress/read_*/root/admin/JOINT_step_01.json 2>/dev/null; done
for f in $(ls /mnt/evo/thsxw/cl1341_first_read_b07/probe/dress/set/index/*.json 2>/dev/null); do cmp $f /mnt/evo/thsxw/cl1344_60_b14/probe/dress/set/index/$(basename $f) && echo "same data $(basename $f)"; done
ls -d /mnt/evo/thsxw/cl1341_first_read_b*
echo "== b13"; cut -c1-300 /mnt/evo/thsxw/cl1341_first_read_b13/probe/with_without.txt; ls /mnt/evo/thsxw/cl1341_first_read_b13/probe/FINISHED
for b in cl1341_first_read_b07/probe/base cl1344_60_b14/probe/base; do ls /mnt/evo/thsxw/$b/by_itself_01/root/records_*/* | grep statistics; done
