V=/home/thsxw/cl131/cl1005_multiobj/v1
for i in $(seq 1 165); do test -f $V/stage1.done && break; test -f $V/check1.rc && test -f $V/dry.rc && break; sleep 20; done
date -Iseconds; uptime; cd $V; for f in stage1.started stage1.done tests.rc check1.rc dry.rc; do echo "$f: $(cat $f 2>/dev/null)"; done
echo "== check1"; grep -v -E "UserWarning|_attn_layers.append" check1.stderr | tail -8
echo "== dry"; grep -v -E "UserWarning|_attn_layers.append" dry.stderr | tail -24
grep -E "Elapsed|Maximum resident|Percent of CPU" check1.time dry.time 2>/dev/null; ls -la check1_out dry_out 2>/dev/null; true
