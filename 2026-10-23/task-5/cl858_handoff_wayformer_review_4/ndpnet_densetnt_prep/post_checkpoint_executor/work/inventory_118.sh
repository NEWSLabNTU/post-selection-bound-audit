nvidia-smi
set -eu
date -Is
free -m
df -h /home/thsxw /mnt/renegade /home/thsxw/labdrive_home
ps -p 1528575,1528577,2493035,2493040 -o pid,ppid,etime,pcpu,pmem,stat,args
for p in 1528577 2493040; do
  if test -r /proc/$p/io; then cat /proc/$p/io; fi
done
for p in /home/thsxw/labdrive_home /home/thsxw/ndpnet_womd_prep_20261202 /home/thsxw/ndpnet_densetnt_dense_linux_20261202 /home/thsxw/cl820 /mnt/renegade; do
  printf '\nSCOPED_ROOT %s\n' "$p"
  ls -ld "$p"
  find "$p" -maxdepth 2 -type d -print
done
