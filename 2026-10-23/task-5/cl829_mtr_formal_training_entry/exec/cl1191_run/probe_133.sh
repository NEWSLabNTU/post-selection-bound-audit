# CL1191 section 3, reading only, on 133: python, clock, the mount, the way to 139, a program file not yet there
echo "PROBE133 $(date +%s) $(date -Iseconds) $(id -u) $(/usr/bin/python3 -V)"; N=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205; ls -ld $N; df -h $N | tail -1; ls $N; mount | grep labdrive | cut -c1-260; ls -d /var/tmp/thsxw_mtr08_move_133_20261214 2>&1; tmux ls 2>&1 | head -20
ssh -i /home/thsxw/.ssh/id_pull139 -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 -o StrictHostKeyChecking=yes -o UserKnownHostsFile=/var/tmp/thsxw_mtr_womd07_133_noisepull_20261212/known_hosts_139 thsxw@10.4.42.139 'bash -s' <<'R'
echo "VIA139 $(hostname) $(date +%s) $(/usr/bin/python3 -V)"; ls -ld /mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg
R
echo "PROBE_END $(date +%s)"
