nvidia-smi -L >/dev/null
size() { find "$1" -type f -printf '%s\n' 2>/dev/null | awk '{s+=$1;n++} END{printf "%d files %.0f bytes",n,s}'; }
export -f size
date '+NOW %F %T'
ls -d /home/thsxw/labdrive_home/CL1331_WF_* | grep -v -e bench01 -e 01c3f5d5 -e 2b4d513a -e f03c8062 | xargs -P 5 -I{} bash -c 'echo "DIR {} $(size {}) $(stat -c %y {} | cut -c1-16) | $(ls -A {} | head -n 6 | tr "\n" " ")"'
echo DIRS DONE; date '+NOW %F %T'
