nvidia-smi -L >/dev/null
date '+NOW %F %T'; hostname
stat -c 'BEFORE %F %n %U %y' /tmp3/thsxw_wf/wf1206_walk_mount_try; echo "ENTRIES $(ls -A /tmp3/thsxw_wf/wf1206_walk_mount_try | wc -l)"
rmdir /tmp3/thsxw_wf/wf1206_walk_mount_try; echo "ROW 28 rmdir rc $?"
ls -ld /tmp3/thsxw_wf/wf1206_walk_mount_try 2>&1
ls -d /tmp3/thsxw_wf/wf1206 /tmp3/thsxw_wf/wf1206_walk_01 /tmp3/thsxw_wf/wf1206_walk_02 /tmp3/thsxw_wf/wf1206_walk_03
