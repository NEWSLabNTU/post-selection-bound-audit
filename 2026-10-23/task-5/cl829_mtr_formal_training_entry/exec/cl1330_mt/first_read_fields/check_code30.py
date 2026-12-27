"""The statistics code, streams, denominators and resampling are unchanged: every module of fit29 has the digest
its delivery recorded, and the two new programs differ from their originals only by the listed lines."""
import difflib
import sys

import made30 as d

pins = dict(reversed(l.split('\t')) for l in (d.B / 'cand/mtr/OVERLAY.tsv').read_text('utf-8').splitlines())
pkg = d.B / 'collect_01/fit29'
d.check('fit29: digests equal to the delivered list (%d files)' % len(pins),
        {k: d.H((pkg / k).read_bytes()) for k in pins}, pins)
three = [l.split()[1] for l in (d.T5 / 'cl1330_keyan10/records/primary30_staged.txt').read_text('utf-8').splitlines()
         if l.startswith('fit29.three_r3 ')]
d.check('three_r3.py: digest recorded by its reviewer', [d.H((pkg / 'three_r3.py').read_bytes())], three)
for old, new, gone in (('staged.py', 'staged_r2.py', 2), ('mtr_sink29_r2.py', 'mtr_sink30.py', 5)):
    a, b = [(p).read_text('utf-8').splitlines() for p in (d.HERE / 'orig' / old, d.HERE / new)]
    lost = [l[2:] for l in difflib.ndiff(a, b) if l.startswith('- ')]
    d.check(new + ': original lines no longer present as they were', len(lost), gone)
    print('\n'.join('       ' + l for l in lost))
sys.exit(d.done())
