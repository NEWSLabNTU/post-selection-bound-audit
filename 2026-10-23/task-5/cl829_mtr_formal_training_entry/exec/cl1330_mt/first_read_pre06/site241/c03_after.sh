nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /mnt/evo/thsxw/cl1346_pre06_b01
date "+%F %T"; ls -l FINISHED READ.txt NUMBERS.json
for t in planted blank; do echo "== $t"; cut -c1-200 run/$t/root/admin/STORE_20261006.jsonl; ls run/$t/root/records_20261006; done
echo "== left running"; pgrep -af cl1346 | grep -v pgrep | cut -c1-160
tmux -L cl1346b01 ls 2>&1 | head -3
du -sm . | cut -f1
df -h /mnt/evo /home | cat
