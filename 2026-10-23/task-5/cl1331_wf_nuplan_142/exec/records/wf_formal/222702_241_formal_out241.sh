nvidia-smi -L >/dev/null
R=/home/thsxw/wf_nuplan_7b_241_a01
q=$(pgrep -u thsxw -f "$R/service/svc.py project" | tail -n 1); ps -o pid,stat,etimes,time,rss,wchan:25 -p $q; a=$(awk '/^rchar/{print $2}' /proc/$q/io)
B=$(ls -d /home/thsxw/labdrive_home/CL1331_WF_formal01_* | head -1); m=$(find $B/from241 -name '*.ok' 2>/dev/null | wc -l); sleep 15
b=$(awk '/^rchar/{print $2}' /proc/$q/io); n=$(find $B/from241 -name '*.ok' 2>/dev/null | wc -l); echo "read total $((b/1000000)) MB, $(( (b-a)/15000000 )) MB/s; frames $m -> $n"; tail -n 3 $R/service/ex/send_history.*.log