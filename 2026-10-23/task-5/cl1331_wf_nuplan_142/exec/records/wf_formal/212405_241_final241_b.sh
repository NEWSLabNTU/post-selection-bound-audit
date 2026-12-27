nvidia-smi -L >/dev/null
date '+NOW %F %T'
B=/home/thsxw/labdrive_home/CL1331_WF
timeout 20 findmnt -no FSTYPE,SOURCE /home/thsxw/labdrive_home
for d in ${B}_formal01_f0* ${B}_walk02_8*; do for s in $(timeout 20 ls $d); do echo "SUB $(basename $d | cut -c1-28) $s"; timeout 20 ls $d/$s | wc -l; done; done
date '+NOW %F %T'
