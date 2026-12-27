nvidia-smi -L >/dev/null
date '+NOW %F %T'; findmnt -no SOURCE,TARGET,FSTYPE /home/thsxw/labdrive_home
for d in /home/thsxw/labdrive_home/CL1331_WF_*; do echo "DIR $d $(find "$d" -type f -printf '%s\n' | awk '{s+=$1;n++} END{printf "%d files %d bytes",n,s}') $(stat -c '%y' "$d" | cut -c1-16) | $(ls -A "$d" | head -n 6 | tr '\n' ' ')"; done
for d in /tmp3/thsxw_wf/wf1206_walk_*; do echo "ROOT $d $(find "$d" -type f -printf '%s\n' | awk '{s+=$1;n++} END{printf "%d files %d bytes",n,s}') links=$(find "$d" -type l | wc -l) | $(ls -A "$d" | tr '\n' ' ' | cut -c1-900)"; done
