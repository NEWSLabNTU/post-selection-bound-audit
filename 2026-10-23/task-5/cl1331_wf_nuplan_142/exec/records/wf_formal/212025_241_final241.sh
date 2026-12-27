nvidia-smi -L >/dev/null
date '+NOW %F %T'
R=/home/thsxw/wf_nuplan_7b_241_a01
echo "TMUX $(tmux ls 2>&1 | grep -E 'wf_formal|wf_walk' | cut -c1-120)"
echo "OURS $(ps -u thsxw -o pid,args | grep -E 'svc.py' | grep -v grep | wc -l)"
for s in 06 07 08; do sha256sum $R/receive_s202610$s.done.json $R/receive_s202610$s.access.json $R/s202610$s/INDEX.json; cat $R/receive_s202610$s.done.json | cut -c1-900; echo; cat $R/service/ex/receive_s202610$s.exit.json $R/service/ex/receive_s202610$s.time.json; echo; done
ls $R | tr '\n' ' '; echo
ls -d /home/thsxw/wf_nuplan_7b_walk_*
for w in /home/thsxw/wf_nuplan_7b_walk_*; do for d in $w/failed_*; do [ -d $d ] && echo "IN $d: $(ls $d | tr '\n' ' ')"; done; done
echo "TRY $(ls -A /home/thsxw/wf_nuplan_7b_walk_mount_try | wc -l) entries"
df -B1 /home | tail -n 1
B=/home/thsxw/labdrive_home/CL1331_WF
n(){ for d in "$@"; do echo "LAB $(basename $d | cut -c1-40) $(ls -l $d | awk 'NR>1{n++;b+=$5}END{print n+0,b+0}')"; done; }
n ${B}_formal01_f0* & n ${B}_formal01_0* &
wait
