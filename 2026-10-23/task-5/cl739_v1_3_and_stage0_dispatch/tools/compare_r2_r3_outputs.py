"""CL739 supplement 07 check: r2 vs r3 identity-run output trees.  Every file of r2 except MANIFEST.json must be
byte-identical in r3; r3 may add exactly supp07_readings.json; r3 MANIFEST minus that key must equal r2 MANIFEST.
usage: python -I -B compare_r2_r3_outputs.py R2_OUT R3_OUT"""
import json, os, sys
a, b = sys.argv[1], sys.argv[2]
def files(r):
    out = []
    for base, _, fs in os.walk(r):
        for f in fs:
            out.append(os.path.relpath(os.path.join(base, f), r).replace(os.sep, '/'))
    return sorted(out)
fa, fb = files(a), files(b)
extra = sorted(set(fb) - set(fa)); missing = sorted(set(fa) - set(fb))
diff = [f for f in fa if f in fb and f != 'MANIFEST.json' and open(os.path.join(a, f), 'rb').read() != open(os.path.join(b, f), 'rb').read()]
ma = json.load(open(os.path.join(a, 'MANIFEST.json'))); mb = json.load(open(os.path.join(b, 'MANIFEST.json')))
mb2 = {k: v for k, v in mb.items() if k != 'supp07_readings.json'}
print('r2_files=%d r3_files=%d compared=%d differing=%s missing_in_r3=%s extra_in_r3=%s manifest_minus_new_equal=%s'
      % (len(fa), len(fb), len([f for f in fa if f in fb and f != 'MANIFEST.json']), diff, missing, extra, mb2 == ma))
print('RESULT=%s' % ('SAME' if not diff and not missing and extra == ['supp07_readings.json'] and mb2 == ma else 'DIFF'))
