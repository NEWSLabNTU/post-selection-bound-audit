V=/home/thsxw/cl131/cl290_ownswap/v1
for i in $(seq 1 170); do test -f $V/stage1.done && break; sleep 20; done
date -Iseconds; uptime; df -BG /mnt/evo | tail -1; cd $V; ls
for f in stage1.started stage1.done tests.rc timing.rc; do echo "$f: $(cat $f 2>/dev/null)"; done
tail -20 timing.stderr; grep -E "Elapsed|Maximum resident|Percent of CPU" timing.time 2>/dev/null
cat timing_out/TIMING.json 2>/dev/null | head -150; true
