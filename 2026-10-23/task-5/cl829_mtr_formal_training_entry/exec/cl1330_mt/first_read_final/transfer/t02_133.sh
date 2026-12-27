nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is; hostname; id -un; uptime; free -m | sed -n 2p
df -B1G --output=source,fstype,size,avail,target / /var/tmp /home/thsxw
mount | grep labdrive_home
L=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
mountpoint /home/thsxw/labdrive_home; timeout 9 ls $L | head -40; test -w $L && echo NAS_WRITABLE; df -B1G --output=avail $L | tail -1
ls -la /home/thsxw/.ssh | cut -c1-90 | grep -v config; K=/var/tmp/thsxw_mtr_womd07_133_noisepull_20261212/known_hosts_139; sha256sum $K
timeout 15 ssh -n -i /home/thsxw/.ssh/id_pull139 -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=8 -o StrictHostKeyChecking=yes -o UserKnownHostsFile=$K -c aes128-gcm@openssh.com thsxw@10.4.42.139 hostname 2>&1; echo "to 139 rc $?"
ps -u thsxw -o pid=,etimes=,args= | cut -c1-130 | grep -v -E 'ps -u|sshd|bash --noprofile|cut -c|grep|systemd|sd-pam|pipewire|xdg|gvfs|dbus' | head -12
python3 -V; date -Is
