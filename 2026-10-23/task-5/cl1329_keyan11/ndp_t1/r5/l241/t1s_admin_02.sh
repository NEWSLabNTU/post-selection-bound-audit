# Read-only (research 11, 2026-12-23): the rehearsal judge's lines of r03 and r04 with every digit masked as '#', so
# that the kind of each outcome (projection complete or the stage and category of its failure) is visible and no count
# or value is.  Writes nothing.
for A in NDPNet-T1-REHEARSAL-r03 NDPNet-T1-REHEARSAL-r04; do
  echo "== $A"
  /usr/bin/python3 -I -B - "/home/thsxw/cl1330_ndp_t1_$A/admin/result.json" <<'PY'
import json, re, sys
j = json.load(open(sys.argv[1], encoding='utf-8')).get('judge') or {}
print('OK', j.get('ok'))
for line in j.get('lines') or []:
    print('LINE', re.sub(r'[0-9]', '#', str(line))[:300])
PY
done
