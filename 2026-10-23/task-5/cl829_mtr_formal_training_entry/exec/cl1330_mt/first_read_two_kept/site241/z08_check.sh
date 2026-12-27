nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date '+%F %T'
cd /mnt/evo/thsxw/cl1344_60_b16/probe/base || exit 1
cat beside_gone_01/root/admin/CHECK_20261007_01.json; echo
for s in F_again; do echo "== $s"; for f in $s*/root/admin/CHECK_2026100[67]_01.json; do cut -c1-1500 "$f"; echo; done; done
