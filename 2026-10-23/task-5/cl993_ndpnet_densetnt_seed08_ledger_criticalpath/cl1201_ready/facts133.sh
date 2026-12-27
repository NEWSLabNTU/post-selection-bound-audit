date -Is; hostname; nvidia-smi --query-gpu=index,uuid,name,memory.total,memory.free --format=csv; nvidia-smi --query-compute-apps=pid,used_memory --format=csv
df -B1 / /mnt/p5plus /var/tmp; free -b; mountpoint /home/thsxw/labdrive_home
tmux list-sessions -F '#S' | grep -Ei 'ndp|1201'
A=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
B=/var/tmp/thsxw_dense08_root_20261211
ls -d "$A"/{n0_ndp08_133,venv,entry,sources,weights,native_v1} "$B"/* | head -35
for p in "$A" "$B"; do find "$p" -maxdepth 5 \( -name pyvenv.cfg -o -name 'epoch32.ckpt' -o -name 'torch_cluster*' -o -name 'torch_geometric*' -o -name 'torch-*.dist-info' -o -name 'womd_data.py' \) -printf '%p %s\n'; done
ls -a "$A/native_v1" | head -8; ls "$A/sources"; ls "$A/entry" | head -20;date -Is
