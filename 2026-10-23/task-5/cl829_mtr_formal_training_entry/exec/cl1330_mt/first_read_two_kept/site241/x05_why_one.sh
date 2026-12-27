nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /mnt/evo/thsxw/cl1341_first_read_b13/probe/one/run_01 || exit 1
for f in root/admin/prelabel_*.out root/admin/prelabel_*.err root/admin/PRELABEL_*.json; do echo "== $f"; cut -c1-1500 "$f"; done
echo "== measured"; cut -c1-900 measured.txt
