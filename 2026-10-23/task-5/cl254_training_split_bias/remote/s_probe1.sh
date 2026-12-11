date -Iseconds; uptime; nproc; free -g | head -2
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
test -e /home/thsxw/cl131/cl254_trainbias && echo TARGET_EXISTS || echo target_absent_ok
ps -u thsxw -o pid,nlwp,pcpu,pmem,etime,args --sort=-pcpu | grep -v grep | cut -c1-220 | head -15
echo "--- job_payload files"
nice -n 19 find /home/thsxw/unitraj_formal /home/thsxw/cl131 -maxdepth 6 -name 'job_payload*.json' 2>/dev/null | head -40
echo "--- ledger headers"
for s in 20261006 20261007 20261008; do echo "ledger $s"; sha256sum /home/thsxw/cl131/formal_s$s/ledger/HEADER.json; cat /home/thsxw/cl131/formal_s$s/ledger/HEADER.json; echo; done
echo "--- h5_trainorder"
ls /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder | head -50
ls -la /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full | head -20
df -h /home/thsxw /mnt/evo | cat
