date -Iseconds
C=/home/thsxw/cl131/b8
p=$(cat $C/b8.pid); ps -o pid,lstart,etime,stat,args -p $p || echo "pid $p not running"
wc -l < $C/progress.jsonl
tail -c 1500 $C/b8.log
ls -la $C/out 2>/dev/null && sha256sum $C/out/* $C/progress.jsonl
echo === end
