#!/bin/bash
# CL999E supplement 01 on 241 (read-only, nothing written): recount the vehicle and date flags of the exposure file
# by distinct vehicle number and distinct date, and check that the flags are constant within each vehicle / date.
# The file digest must equal 9d2ff9bd first. Prints counts only (no vehicle numbers, dates, ids or timestamps).
set -u
export LC_ALL=C
F=/home/thsxw/cl999_ho7b_decision/inputs/exposure_ho7b.json
EXP=9d2ff9bd7b8f09fb79576e3ed1960c003c0a9d2987a2c5c9ab927908cb1f3ec6
echo "== clock $(date '+%F %T %z')"
G=$(sha256sum "$F" | cut -c1-64)
echo "exposure file digest equals 9d2ff9bd: $([ "$G" = "$EXP" ] && echo yes || echo no)"
[ "$G" = "$EXP" ] || { echo "STOP: digest"; exit 4; }
/usr/bin/python3 -I -S -B - "$F" <<'PY'
import json, re, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
rows = d['daily_flags']
pat = re.compile(r'^(\d{4}\.\d{2}\.\d{2})_veh-(\d+)$')
bad = 0
veh, date = {}, {}
cities_of_veh = {}
for r in rows:
    city, vd = r['day']
    m = pat.match(vd)
    if not m:
        bad += 1; continue
    dt, v = m.group(1), m.group(2)
    veh.setdefault(v, []).append((r['vehicle_seen_dev'], r['vehicle_seen_training']))
    date.setdefault(dt, []).append(r['date_seen_dev'])
    cities_of_veh.setdefault(v, set()).add(city)
print('vehicle days %d; vehicle_day fields not of the form date_veh-N %d' % (len(rows), bad))
def tally(vals):
    return sum(1 for x in vals if x is True), sum(1 for x in vals if x is False), sum(1 for x in vals if x is None)
inc_v = sum(1 for v in veh.values() if len(set(v)) != 1)
inc_vd = sum(1 for v in veh.values() if len({a for a, _ in v}) != 1)
inc_vt = sum(1 for v in veh.values() if len({b for _, b in v}) != 1)
inc_d = sum(1 for v in date.values() if len(set(v)) != 1)
vd_first = [v[0][0] for v in veh.values()]
vt_first = [v[0][1] for v in veh.values()]
dd_first = [v[0] for v in date.values()]
print('distinct vehicle numbers %d' % len(veh))
print('vehicle_seen_dev by vehicle: true %d, false %d, null %d' % tally(vd_first))
print('vehicle_seen_training by vehicle: true %d, false %d, null %d' % tally(vt_first))
print('distinct dates %d' % len(date))
print('date_seen_dev by date: true %d, false %d, null %d' % tally(dd_first))
print('consistency: vehicles with differing vehicle_seen_dev %d; with differing vehicle_seen_training %d; dates with differing date_seen_dev %d' % (inc_vd, inc_vt, inc_d))
print('vehicles appearing under more than one city label %d' % sum(1 for s in cities_of_veh.values() if len(s) > 1))
PY
echo "== end $(date '+%F %T %z')"
