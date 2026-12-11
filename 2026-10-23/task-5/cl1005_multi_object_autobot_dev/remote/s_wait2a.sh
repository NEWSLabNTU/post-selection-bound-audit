V=/home/thsxw/cl131/cl1005_multiobj/v2
for i in $(seq 1 45); do test -f $V/dry.rc && break; grep -q "pass 2" $V/dry.stderr && break; sleep 20; done
date -Iseconds; cd $V; echo "dry.rc: $(cat dry.rc 2>/dev/null)"
grep -v -E "UserWarning|_attn_layers.append" dry.stderr | tail -6; cat dry_out/CHECK_FAILED.json 2>/dev/null; true
