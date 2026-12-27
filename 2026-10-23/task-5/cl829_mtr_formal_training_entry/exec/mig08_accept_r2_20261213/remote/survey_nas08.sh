nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
date -Is
echo "== mounts"; findmnt -t fuse.sshfs,nfs,nfs4,cifs,fuse.rclone -o TARGET,SOURCE,FSTYPE,OPTIONS
pgrep -af sshfs | cut -c1-300
timeout 20 df -h /home/thsxw/labdrive_home | tail -1
echo "== network"; ip -br addr | grep -v '^lo'; for i in $(ls /sys/class/net | grep -v lo); do echo "$i speed $(cat /sys/class/net/$i/speed 2>/dev/null)"; done; ping -c 5 -i 0.3 140.112.28.100 | tail -2
echo "== lab drive top level (names only)"; timeout 30 ls -la /home/thsxw/labdrive_home | head -80
echo "== nuplan folders of this line"; for d in mtr_formal mtr_formal/nuplan mtr_womd_lzf_v1; do echo "-- $d"; timeout 30 ls -la /home/thsxw/labdrive_home/$d | head -30; done
echo "== the 20 input folders on /tmp3"; ls -la /tmp3/thsxw_mtr_formal/nuplan_142_inputs | head -8; ls -la /tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0020
date -Is
