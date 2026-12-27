"""What did not change: every module of fit29, the registered files copied into projection_sign/, and the lines of the
two original programs. No statistic is redefined."""
import difflib
import sys

import made31 as d

pins = dict(reversed(l.split('\t')) for l in (d.B / 'cand/mtr/OVERLAY.tsv').read_text('utf-8').splitlines())
pkg = d.B / 'collect_01/fit29'
pins['three_r3.py'] = '2c4fe68a642d48f90eb33d36923db20a8570bb67cb66a217a8c5d50102da8d38'      # COLLECT_CHECKS.txt line 2
d.check('fit29: digests equal to the delivered list (%d files)' % len(pins), {k: d.H((pkg / k).read_bytes()) for k in pins}, pins)
source = d.T5 / 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
mine = sorted(p.relative_to(d.HERE / 'projection_sign') for p in (d.HERE / 'projection_sign').rglob('*')
              if p.is_file() and '__pycache__' not in p.parts)
d.check('projection_sign: %d files, each byte-equal to its registered source' % len(mine),
        [str(p) for p in mine if (d.HERE / 'projection_sign' / p).read_bytes() != (source / p).read_bytes()], [])
for old, new, gone in (('orig/staged.py', 'staged_r10.py', 7), ('orig/mtr_sink29_r2.py', 'mtr_sink40.py', 5)):
    a, b = [(d.HERE / x).read_text('utf-8').splitlines() for x in (old, new)]
    lost = [l[2:] for l in difflib.ndiff(a, b) if l.startswith('- ')]
    d.check(new + ': original lines no longer present as they were', len(lost), gone)
    print('\n'.join('       ' + l for l in lost))
sys.exit(d.done())
