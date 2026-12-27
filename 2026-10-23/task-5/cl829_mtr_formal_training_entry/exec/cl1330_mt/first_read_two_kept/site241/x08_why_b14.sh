nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /mnt/evo/thsxw/cl1344_60_b14 || exit 1
echo "== donor"; grep -A2 "^FAIL" probe/donor.txt | cut -c1-900; grep "S_donor acts\|another index" probe/donor.txt | cut -c1-300
echo "== with and without"; cut -c1-900 probe/with_without.txt
echo "== dress"; cut -c1-1200 probe/with_without_dress.txt; ls -d probe/dress/read_*/root/admin/HANDED_20261006.json
echo "== one passes"; cut -c1-400 probe/one_passes.txt
echo "== code"; diff -rq code /home/thsxw/mtr_womd_first_read_4/code
