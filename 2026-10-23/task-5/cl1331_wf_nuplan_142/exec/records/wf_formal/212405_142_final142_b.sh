nvidia-smi -L >/dev/null
date '+NOW %F %T'
B=/home/thsxw/labdrive_home/CL1331_WF
n(){ for d in "$@"; do for s in $(ls $d); do [ -d $d/$s ] && echo "LAB $(basename $d | cut -c1-40)/$s $(timeout 100 ls -l $d/$s | awk 'NR>1{n++;b+=$5}END{print n+0,b+0}')"; done; done; }
n ${B}_formal01_2* & n ${B}_formal01_f7* & n ${B}_formal01_f0* & n ${B}_formal01_0* & n ${B}_neg* & n ${B}_walk01* & n ${B}_walk02* &
wait
ls -l ${B}_bench01
date '+NOW %F %T'
