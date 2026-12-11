date -Is
id
findmnt -T /home/thsxw/labdrive_home -o SOURCE,TARGET,FSTYPE,OPTIONS
command -v sshfs
ps -u thsxw -o pid,args | grep '[s]shfs'
df -B1 /home/thsxw/labdrive_home
stat -c '%n %s %U %G %a' /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203 /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/native_history_complete_v1.tar
findmnt -T /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
ls -ld /home/thsxw/.ssh /home/thsxw/.config/systemd/user
