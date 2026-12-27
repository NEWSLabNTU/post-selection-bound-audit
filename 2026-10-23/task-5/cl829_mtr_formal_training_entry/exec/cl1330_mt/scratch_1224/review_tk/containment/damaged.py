"""Damaged or unreadable F_gain and F_pick: what the acceptance, the comparison of two stages and 'close' make of them. Made-up run; writes only below this folder."""
import json
import os
import shutil
import sys
from pathlib import Path

os.environ['OPENBLAS_NUM_THREADS'] = '1'
HERE = Path(__file__).resolve().parent
W = HERE.parents[2] / 'first_read_two_kept'
sys.path[:0] = [str(W / 'code')]
import numpy as np
import check_records42 as K
import seed41
import staged_r11 as staged

SRC = HERE / sys.argv[1] / 'plain/stage_01'
OUT = HERE / sys.argv[2]
OUT.mkdir()
wire = lambda h: (json.dumps(h, sort_keys=True, separators=(',', ':')) + '\n').encode()


def folder(name, arm, data):
    f = OUT / name
    f.mkdir()
    for p in SRC.iterdir():
        if p.name != arm:
            shutil.copyfile(p, f / p.name)
    if data is not None:
        (f / arm).write_bytes(data)
    return f


def judged(name, f):
    code, bad, state, c, held, _ = K.verdict(f)
    print('%-46s exit %d, F %s, C %s | %s' % (name, code, 'REFUSED ' + str(bad) if bad else 'ACCEPTED', state, [x[:110] for x in held if 'F_gain' in x or 'F_pick' in x][:3]))


print('--- damaged bytes')
for arm in ('F_gain', 'F_pick'):
    blob = (SRC / arm).read_bytes()
    h, rest = json.loads(blob.partition(b'\n')[0]), blob.partition(b'\n')[2]
    cases = dict(
        empty=b'', no_line=b'xx', header_is_a_list=b'[]\n' + rest, header_null=b'null\n', no_gate=wire({k: v for k, v in h.items() if k != 'gate'}) + rest,
        gate_text=wire(dict(h, gate='x')) + rest, cut=blob[:-9], more=blob + b'12345678', no_counts=wire(dict(h, counts=None)) + rest,
        shape_negative=wire(dict(h, arrays=[[k, [-1]] for k, _ in h['arrays']])) + rest, shape_text=wire(dict(h, arrays=[['gain', ['a']]])) + rest,
        words=wire(dict(h, meaning='two\nlines 12\nF REFUSED, C refused')) + rest, document=wire(dict(h, document=dict(status='failed'))) + rest,
        nan=blob[:-8] + np.array([np.nan], '<f8').tobytes(), order=wire(dict(h, order_sha256='0' * 64)) + rest)
    for k, data in cases.items():
        judged(arm + ' ' + k, folder(arm + '_' + k, arm, data))

print('--- the file is there and the disk does not give it back (OSError 5 when it is opened)')
read, opened = Path.read_bytes, seed41.opened
for arm in ('F_gain', 'F_pick'):
    f = folder(arm + '_unreadable', arm, (SRC / arm).read_bytes())

    def sick(self, arm=arm, f=f):
        if self == f / arm:
            raise OSError(5, 'made-up')
        return read(self)
    Path.read_bytes = sick
    judged(arm + ' unreadable', f)
    Path.read_bytes = read

print('--- a stage given again for C against the first one: every registered record the same')
again = folder('again', 'none', None)
for arm in ('F_gain', 'F_pick'):
    first = folder('first_' + arm, arm, (SRC / arm).read_bytes())
    for word in ('sound', 'cannot be read back', 'one bit other', 'absent in the stage given again'):
        a, b = seed41.sealed([first]), seed41.sealed([again])
        if word == 'cannot be read back':
            def sick_open(p, f=first, arm=arm):
                if Path(p) == f / arm:
                    raise seed41.Refused('file')
                return opened(p)
            seed41.opened = sick_open
            a = seed41.sealed([first])
            seed41.opened = opened
        elif word == 'one bit other':
            a[arm] = a[arm][0], 'x', 'y'
        elif word.startswith('absent'):
            b.pop(arm)
        print('%s %-34s unlike %s, gives_back %s' % (arm, word, seed41.unlike(a, b), seed41.gives_back(a, b)))
