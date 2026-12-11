nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
date -Iseconds; hostname; nproc; free -g | head -2; uptime
# CL286 stage A s00: read-only inventory. No truth, no scored CSV bodies, no H5 open.
P=/home/thsxw/cl131; F6=$P/formal_s20261006; F7=$P/formal_s20261007; F8=$P/formal_s20261008
echo "== mounts / space / target names"
df -B1 /home/thsxw/cl131 /mnt/evo/thsxw | cat
stat -c '%U %a %n' /home/thsxw/cl131 /mnt/evo/thsxw
ls -ld $P/cl286_noise_controls_execution /mnt/evo/thsxw/cl286_noise_controls_execution 2>&1
echo "== cache"
ls -la $F7/cache_v2 | head; sha256sum $F7/cache_v2/HEADER.json $F7/cache_v2/WINDOWS.jsonl; wc -l $F7/cache_v2/WINDOWS.jsonl
cat $F7/cache_v2/HEADER.json; echo
echo "== ledgers"
for S in $F6 $F7 $F8; do sha256sum $S/ledger/HEADER.json $S/ledger/LEDGER.jsonl; wc -l $S/ledger/LEDGER.jsonl; cat $S/ledger/HEADER.json; echo; ls $S/ledger | head -5; ls $S; done
echo "== code"
sha256sum $F7/code/cl131/*.py; ls -la $F7/code $F7/code/cl131
