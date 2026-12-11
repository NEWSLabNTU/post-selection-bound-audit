N=/home/thsxw/cl131/cl290_ownswap/real
for i in $(seq 1 170); do test -f $N/done && break; sleep 20; done
date -Iseconds; uptime; df -BG /mnt/evo | tail -1; cd $N; ls; for f in started done run.rc; do echo "$f: $(cat $f 2>/dev/null)"; done
tail -12 run.stderr; grep -E "Elapsed|Maximum resident|Percent of CPU" run.time 2>/dev/null; ls -la out 2>/dev/null; true
