V=/home/thsxw/cl131/cl1005_multiobj/v3
date -Iseconds; uptime; cd $V; for f in tests.rc check1.rc dry.rc stage1.done; do echo "$f: $(cat $f 2>/dev/null)"; done
echo "== check1"; grep -v -E "UserWarning|_attn_layers.append" check1.stderr | tail -6
echo "== dry"; grep -v -E "UserWarning|_attn_layers.append" dry.stderr | tail -12
ps -o pid,etime,pcpu,rss,args -u thsxw | grep cl1005_run | grep -v grep | cut -c1-150
