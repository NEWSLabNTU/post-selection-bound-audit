nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1017-16 step 1, read-only probe on 133: route back to 118, the lab NAS mount, tmux, python. Writes nothing.
echo "NOW $(date -Is)"; echo "HOST $(hostname)"; echo "ID $(id -un) $(id -u)"
echo "TMUX $(command -v tmux) $(tmux -V 2>&1)"; echo "PY $(command -v python3) $(python3 -V 2>&1)"
echo "== network mounts"; timeout 20 findmnt -rn -t cifs,smb3,nfs,nfs4,fuse.sshfs -o TARGET,SOURCE,FSTYPE 2>&1 | cut -c1-200
echo "== labdrive_home"; timeout 20 ls -ld /home/thsxw/labdrive_home 2>&1; timeout 20 ls -1 /home/thsxw/labdrive_home 2>&1 | head -30
echo "== ssh dir names"; ls -1 ~/.ssh 2>&1
echo "== tcp 118:22"; if timeout 6 bash -c '</dev/tcp/10.2.15.118/22' 2>/dev/null; then echo TCP118_OPEN; else echo TCP118_FAIL; fi
echo "== ssh batch to 118"; timeout 20 ssh -F none -o BatchMode=yes -o StrictHostKeyChecking=yes -o UpdateHostKeys=no -o ConnectTimeout=8 thsxw@10.2.15.118 true 2>&1 | head -3; echo "SSH118_RC ${PIPESTATUS[0]}"
echo "== own tmux"; tmux ls 2>&1 | head -5
echo "== root dir"; ls -la /var/tmp/thsxw_dense08_root_20261211 2>&1 | head -20
