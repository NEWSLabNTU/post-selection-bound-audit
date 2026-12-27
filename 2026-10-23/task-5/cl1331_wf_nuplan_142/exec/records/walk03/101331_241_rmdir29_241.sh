nvidia-smi -L >/dev/null
date '+NOW %F %T'; hostname
stat -c 'BEFORE %F %n %U %y' /home/thsxw/wf_nuplan_7b_walk_mount_try; echo "ENTRIES $(ls -A /home/thsxw/wf_nuplan_7b_walk_mount_try | wc -l)"
rmdir /home/thsxw/wf_nuplan_7b_walk_mount_try; echo "ROW 29 rmdir rc $?"
ls -ld /home/thsxw/wf_nuplan_7b_walk_mount_try 2>&1
ls -d /home/thsxw/wf_nuplan_7b_241_a01 /home/thsxw/wf_nuplan_7b_walk_01 /home/thsxw/wf_nuplan_7b_walk_02 /home/thsxw/wf_nuplan_7b_walk_03
