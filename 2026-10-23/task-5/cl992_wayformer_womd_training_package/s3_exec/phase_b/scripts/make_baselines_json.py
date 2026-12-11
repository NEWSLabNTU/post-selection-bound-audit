"""Write the step-3 MTR baseline file for deploy 2 (code/baselines.json; the controller reads mtr.median_interval_s) from
the stdout of step3_baseline_read_142.sh, by plan r3 section 3 G3 (own tooling).
usage: python -I -B make_baselines_json.py STDOUT WRAPPER_CALL OUT_JSON --b0 SECONDS --b0-hour ISO
Rule (plan r3 G3 outcomes): mtr-clean-hour OK with use_b0 false -> that hour's median_interval_s; OK with use_b0 true ->
B0 as given (the CL807 07 launch receipt's value); any other status -> no file, exit 3.  The file is created exclusively."""
import argparse, json, sys

ap = argparse.ArgumentParser()
ap.add_argument('stdout'); ap.add_argument('call'); ap.add_argument('out')
ap.add_argument('--b0', type=float, required=True); ap.add_argument('--b0-hour', required=True)
a = ap.parse_args()
sec, mch = None, None
for s in open(a.stdout, encoding='utf-8', errors='replace'):
    if s.startswith('== '):
        sec = s[3:].strip()
    elif s.startswith('S3_THROTTLE ') and sec == 'mtr-clean-hour':
        mch = json.loads(s.split(' ', 1)[1])
if not mch or mch.get('status') != 'OK':
    print('NO_BASELINE status=%s' % (mch or {}).get('status'))
    sys.exit(3)
if mch['use_b0']:
    doc = dict(median_interval_s=a.b0, source='B0 of the CL807 seed-07 launch receipt', hour=a.b0_hour)
else:
    doc = dict(median_interval_s=mch['window']['median_interval_s'], source='mtr-clean-hour, use_b0 false',
               hour_start=mch['hour_start_wall'], hour_end=mch['hour_end_wall'], intervals=mch['window']['intervals'])
doc.update(read=a.call, s07_gate_end=mch.get('s07_gate_end'), wall_minus_mono=mch.get('wall_minus_mono'),
           timing_ino=mch.get('ino'), rule='plan r3 section 3 G3; supplement 02 section 2')
with open(a.out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(json.dumps(dict(mtr=doc), indent=1, sort_keys=True) + '\n')
print('BASELINES', a.out, json.dumps(dict(mtr=doc), sort_keys=True))
