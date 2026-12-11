date -Iseconds; uptime
N=/home/thsxw/cl131/cl254_trainbias; V=$N/v2
for f in $V/dry/tests.rc $N/pack/pack.rc $V/dry/dry.rc $V/dry/done $N/real/started $N/real/run.rc $N/real/done; do echo "$f: $(cat $f 2>/dev/null)"; done
cat $N/pack/pack.stdout; tail -n 5 $N/pack/pack.stderr | cut -c1-400
tail -n 25 $V/dry/dry.stderr | cut -c1-700
ls -la $N/pack $V/dry/out $N/real $N/real/out 2>/dev/null
grep -E "Elapsed|Maximum resident" $V/dry/dry.time $N/real/run.time 2>/dev/null
test -f $N/real/run.stderr && tail -n 25 $N/real/run.stderr | cut -c1-700
