N=/home/thsxw/cl131/cl254_trainbias; V=$N/v2
for i in $(seq 1 52); do test -f $V/dry/dry.rc && break; sleep 10; done
date -Iseconds; echo "dry.rc: $(cat $V/dry/dry.rc 2>/dev/null)"; tail -n 30 $V/dry/dry.stderr | cut -c1-900; ls -la $V/dry/out 2>/dev/null
grep -E "Elapsed|Maximum resident" $V/dry/dry.time 2>/dev/null
