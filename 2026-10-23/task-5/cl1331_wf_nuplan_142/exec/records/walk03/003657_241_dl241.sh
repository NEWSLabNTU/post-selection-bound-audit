nvidia-smi -L >/dev/null
date '+NOW %F %T'; findmnt -no SOURCE,TARGET,FSTYPE /home/thsxw/labdrive_home
ls -d /home/thsxw/labdrive_home/CL1331_WF_* | sed 's/^/SEEN /'
for d in /home/thsxw/wf_nuplan_7b_walk_*; do echo "ROOT $d $(find "$d" -type f -printf '%s\n' | awk '{s+=$1;n++} END{printf "%d files %d bytes",n,s}') links=$(find "$d" -type l | wc -l) | $(ls -A "$d" | tr '\n' ' ' | cut -c1-900)"; done
