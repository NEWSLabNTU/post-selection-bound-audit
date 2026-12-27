nvidia-smi
echo "== host"; hostname; id -u; date -Is; uname -m
echo "== mem"; free -g | head -2; nproc
echo "== df"; df -B1 /tmp3 /home /home/thsxw/labdrive_home 2>&1; df -i /tmp3 2>&1
echo "== labdrive"; findmnt -rn -M /home/thsxw/labdrive_home -o FSTYPE,TARGET,OPTIONS; stat -c '%A %u %n' /home/thsxw/labdrive_home
echo "== wf1206"; ls -la /tmp3/thsxw_wf/wf1206 2>&1
echo "== walk roots"; ls -ld /tmp3/thsxw_wf/wf1206_walk_* 2>&1
echo "== cl788"; ls -la /tmp3/thsxw_wf/cl788 2>&1; ls -la /tmp3/thsxw_wf/cl788/full02_20261130_r6 2>&1
echo "== tmux"; command -v tmux; tmux ls 2>&1
