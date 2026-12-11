R=/home/thsxw/cl436_womd_reader; O=$R/harness_29; P=$R/preaccess_29
for i in $(seq 1 170); do [ -f $O.rc ] && [ -f $P.rc ] && break; sleep 10; done
date -Ins; uptime
echo "HRC29=$(cat $O.rc 2>/dev/null) PRC29=$(cat $P.rc 2>/dev/null)"
echo "== preaccess out"; tail -c 1500 $P.out 2>/dev/null; echo; tail -c 1500 $P.err 2>/dev/null; echo
test -f $P/REAL_PREACCESS_EVIDENCE.json && python3 -c "
import json; e=json.load(open('$P/REAL_PREACCESS_EVIDENCE.json'))
print(json.dumps({s: {k: r.get(k) for k in ('steps_passed','result','stop','seal')} for s, r in e['per_seed'].items()}, indent=1))
print('cache', e.get('cache'))"
echo "== harness"; ls $O 2>/dev/null | tr '\n' ' '; echo; tail -c 600 $O.err 2>/dev/null
