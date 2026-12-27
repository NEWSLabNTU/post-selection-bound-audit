nvidia-smi -L >/dev/null
date '+NOW %F %T'
R=/tmp3/thsxw_wf/wf1206; W=/tmp3/thsxw_wf/wf1206_walk_02
echo "TMUX $(tmux ls 2>&1 | cut -c1-120)"
echo "OURS $(ps -u thsxw -o pid,args | grep -E 'phase142|svc.py' | grep -v grep | wc -l)"
for s in 06 07 08; do for k in done access controls; do sha256sum $R/s202610$s.$k.json; done; sha256sum $R/send_s202610$s.done.json $R/s202610$s/INDEX.json; cat $R/service/ex/send_s202610$s.exit.json $R/service/ex/send_s202610$s.time.json; echo; done
ls -d $R/failed_* $W/failed_* /tmp3/thsxw_wf/wf1206_walk_* 2>&1
for d in $W/failed_*; do echo "IN $d: $(ls $d | tr '\n' ' ')"; done
echo "TRY $(ls -A /tmp3/thsxw_wf/wf1206_walk_mount_try | wc -l) entries"
ls $R | tr '\n' ' '; echo
df -B1 /tmp3 | tail -n 1
B=/home/thsxw/labdrive_home/CL1331_WF
n(){ for d in "$@"; do echo "LAB $(basename $d | cut -c1-40) $(ls -l $d | awk 'NR>1{n++;b+=$5}END{print n+0,b+0}')"; done; }
n ${B}_formal01_2* & n ${B}_formal01_f7* & n ${B}_neg* ${B}_bench01 & n ${B}_walk01* ${B}_walk02* &
wait
ls -d ${B}_* | wc -l
