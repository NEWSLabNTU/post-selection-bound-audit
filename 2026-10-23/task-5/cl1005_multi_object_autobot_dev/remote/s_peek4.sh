R=/home/thsxw/cl131/cl1005_multiobj/real
date -Iseconds; uptime; cd $R; for f in started done run.rc; do echo "$f: $(cat $f 2>/dev/null)"; done
grep -v -E "UserWarning|_attn_layers.append" run.stderr | grep -v "forwards .* windows" | tail -12
grep -E "forwards .* windows" run.stderr | tail -1
cat out/CHECK_FAILED.json 2>/dev/null
ps -o pid,etime,pcpu,rss,args -u thsxw | grep "cl1005_run.py run" | grep -v grep | cut -c1-110; true
