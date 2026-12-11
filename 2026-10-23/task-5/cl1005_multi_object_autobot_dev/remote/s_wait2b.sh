V=/home/thsxw/cl131/cl1005_multiobj/v2
for i in $(seq 1 85); do test -f $V/dry.rc && break; grep -q "20261006 forwards" $V/dry.stderr && break; sleep 20; done
date -Iseconds; uptime; cd $V; echo "dry.rc: $(cat dry.rc 2>/dev/null)"
grep -v -E "UserWarning|_attn_layers.append" dry.stderr | tail -12; cat dry_out/CHECK_FAILED.json 2>/dev/null; true
ps -o pid,etime,pcpu,rss,args -u thsxw | grep "cl1005_run" | grep -v grep | cut -c1-120
