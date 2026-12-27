nvidia-smi -L >/dev/null
t=$(findmnt -no FSTYPE /home/thsxw/labdrive_home); n=$(timeout 25 ls /home/thsxw/labdrive_home 2>/dev/null | wc -l)
if [ "$t" = fuse.sshfs ] && [ "$n" -gt 0 ]; then echo MOUNT up $n; else echo MOUNT down "$t" $n; fi
