nvidia-smi -L >/dev/null
findmnt -t fuse.sshfs -no TARGET,SOURCE | cat; ls -lad /tmp3/thsxw_wf/wf1206_walk_mount_try /home/thsxw/wf_nuplan_7b_walk_mount_try 2>/dev/null; ls -A /tmp3/thsxw_wf/wf1206_walk_mount_try /home/thsxw/wf_nuplan_7b_walk_mount_try 2>/dev/null | wc -l
for p in $(pgrep -u thsxw); do if ls -l /proc/$p/fd /proc/$p/cwd 2>/dev/null | grep -q labdrive_home; then ps -o pid,etimes,args -p $p | tail -n 1 | cut -c1-170; fi; done; echo END
