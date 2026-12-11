N=/home/thsxw/cl131/cl259_dirprior/real
for i in $(seq 1 165); do test -f $N/done && break; sleep 20; done
date -Iseconds; uptime; cd $N; ls; for f in started done run.rc; do echo "$f: $(cat $f 2>/dev/null)"; done
tail -32 run.stderr; grep -E "Elapsed|Maximum resident|Percent of CPU" run.time 2>/dev/null; ls -la out 2>/dev/null; true
