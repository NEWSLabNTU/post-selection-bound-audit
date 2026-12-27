nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1017-16 step 1, read-only probe on 118: which route reaches 133 (direct SSH, or the lab NAS), tmux, python.
# Writes nothing (ssh uses StrictHostKeyChecking=yes, so known_hosts is not changed); sends no signal.
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0
echo "NOW $(date -Is)"; echo "HOST $(hostname)"; echo "ID $(id -un) $(id -u)"
echo "TMUX $(command -v tmux) $(tmux -V 2>&1)"; echo "PY $(command -v python3) $(python3 -V 2>&1)"
echo "== network mounts"; timeout 20 findmnt -rn -t cifs,smb3,nfs,nfs4,fuse.sshfs -o TARGET,SOURCE,FSTYPE 2>&1 | cut -c1-200
echo "== labdrive_home"; timeout 20 ls -ld /home/thsxw/labdrive_home 2>&1; timeout 20 df -B1 --output=target,source,avail /home/thsxw/labdrive_home 2>&1 | cut -c1-200
echo "== ssh dir names"; ls -1 ~/.ssh 2>&1
echo "== tcp 133:22"; if timeout 6 bash -c '</dev/tcp/10.4.42.133/22' 2>/dev/null; then echo TCP133_OPEN; else echo TCP133_FAIL; fi
echo "== ssh batch to 133"; timeout 20 ssh -F none -o BatchMode=yes -o StrictHostKeyChecking=yes -o UpdateHostKeys=no -o ConnectTimeout=8 thsxw@10.4.42.133 true 2>&1 | head -3; echo "SSH133_RC ${PIPESTATUS[0]}"
echo "== receipt and weight"; ls -l --time-style=full-iso "$D/formal_20261008.complete.json" "$D/formal_20261008/last.pt" 2>&1
echo "PIDS $(ps -o pid= -p 704273,704281 | tr -s ' \n' ' ')"
echo "LAST_EPOCH $(grep '"epoch"' "$D/formal_20261008.log" | tail -1 | cut -c1-160)"
echo "== own tmux"; tmux ls 2>&1 | head -5
echo "== df home"; df -B1 --output=target,avail /home 2>&1 | tail -1
