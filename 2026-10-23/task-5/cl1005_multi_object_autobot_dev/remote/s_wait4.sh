R=/home/thsxw/cl131/cl1005_multiobj/real
for i in $(seq 1 165); do test -f $R/done && break; sleep 20; done
date -Iseconds; uptime; cd $R; for f in started done run.rc; do echo "$f: $(cat $f 2>/dev/null)"; done
grep -v -E "UserWarning|_attn_layers.append" run.stderr | grep -v "forwards .* windows" | tail -30
grep -E "forwards .* windows" run.stderr | tail -2
cat out/CHECK_FAILED.json 2>/dev/null; grep -E "Elapsed|Maximum resident" run.time 2>/dev/null; ls -la out 2>/dev/null; true
