nvidia-smi -L >/dev/null
date '+NOW %F %T'
R=/home/thsxw/wf_nuplan_7b_241_a01
ps -p 2459773 -o pid,stat,etimes,args --no-headers | cut -c1-120; echo "ORPHAN LINES ABOVE"
for s in 07 08; do timeout 15 sha256sum $R/receive_s202610$s.done.json $R/receive_s202610$s.access.json; done
for s in 06 07 08; do timeout 15 cat $R/service/ex/receive_s202610$s.exit.json $R/service/ex/receive_s202610$s.time.json; echo; done
for w in /home/thsxw/wf_nuplan_7b_walk_*; do echo "ROOT $w $(timeout 10 ls -A $w | wc -l)"; for d in $w/failed_*; do [ -d $d ] && echo "IN $d: $(timeout 10 ls $d | tr '\n' ' ')"; done; done
for d in $R/failed_*; do [ -d $d ] && echo "FORMAL FAILED $d"; done
echo "TMUX_OURS $(tmux ls 2>/dev/null | grep -cE 'wf_formal|wf_walk')"
timeout 10 df -B1 /home | tail -n 1
date '+END %F %T'
