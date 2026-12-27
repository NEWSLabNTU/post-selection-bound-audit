nvidia-smi
echo "== host"; hostname; id -u; date -Is; uname -m
echo "== mem"; free -g | head -2; nproc; uptime
echo "== df"; df -B1 /home /home/thsxw/labdrive_home 2>&1; df -i /home 2>&1
echo "== labdrive"; findmnt -rn -M /home/thsxw/labdrive_home -o FSTYPE,TARGET,OPTIONS; stat -c '%A %u %n' /home/thsxw/labdrive_home
echo "== root"; ls -la /home/thsxw/wf_nuplan_7b_241_a01 2>&1
echo "== authority"; ls -la /home/thsxw/wf_nuplan_7b_241_a01/authority 2>&1
echo "== walk roots"; ls -ld /home/thsxw/wf_nuplan_7b_walk_* 2>&1
echo "== tmux"; command -v tmux; tmux ls 2>&1
