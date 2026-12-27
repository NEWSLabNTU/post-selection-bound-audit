nvidia-smi -L >/dev/null
t=$(findmnt -no FSTYPE /tmp3/thsxw_wf/wf1206_walk_mount_try); n=$(timeout 25 ls /tmp3/thsxw_wf/wf1206_walk_mount_try 2>/dev/null | wc -l)
if [ "$t" = fuse.sshfs ] && [ "$n" -gt 0 ]; then echo MOUNT up $n; else echo MOUNT down "$t" $n; fi
