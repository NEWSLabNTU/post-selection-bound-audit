"""Review 2. Changed copies of good made-up records through check_records39.verdict. Prints what is accepted.
Usage: attack_records.py <seeds folder> <new folder>"""
import json
import shutil
import sys
from pathlib import Path
sys.path.insert(0, 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
import numpy as np
import check_records39 as K
from staged_r9 import wire

W, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir()


def rows(change):
    def inner(blob):
        line, _, rest = blob.partition(b'\n')
        o, i = [line + b'\n'], 0
        while rest:
            line, _, rest = rest.partition(b'\n')
            r = json.loads(line)
            size = 48 * r['rows'] + 16 * r['order_rows']
            change(r, i, np.frombuffer(rest[:size], '<f8'))
            o += [wire(r), rest[:size]]
            rest, i = rest[size:], i + 1
        return b''.join(o)
    return inner


def document(change):
    def inner(blob):
        x = json.loads(blob)
        change(x['document'])
        return wire(x)
    return inner


def show(name, base, arm=None, change=None, drop=(), more=()):
    f = out / name.replace(' ', '_').replace(':', '')
    shutil.copytree(W / base, f, ignore=shutil.ignore_patterns('later*', *drop))
    for a, c in ([(arm, change)] if arm else []) + list(more):
        (f / a).write_bytes(c((f / a).read_bytes()))
    code, bad, state, of_C, held, line = K.verdict(f)
    print('%-62s exit %d | F %s | C %s %s | held %d | %s' % (name, code, bad or 'ACCEPTED', state, of_C, len(held), line))
    return held


FDE = lambda i: 1234.5 + i                                     # a number per window that is no CV loss
show('0 unchanged', 's06')
print('--- C rows: what is not compared with F')
show('a C rows, cv_mm holds another number per window', 's06', 'C', rows(lambda r, i, x: r.update(cv_mm=FDE(i))))
show('b C rows, ix another numbering', 's06', 'C', rows(lambda r, i, x: r.update(ix=1000 - i)))
show('c C rows, neighbour names are numbers as text', 's06', 'C', rows(lambda r, i, x: r.update(slots=[r['slots'][0]] + ['%.6f' % (FDE(i) + j) for j in range(1, 32)])))
print('--- F rows')
show('d F rows, outs is one text of k signs', 's06', 'F', rows(lambda r, i, x: r.update(outs=('%.31f' % FDE(i))[:len(r['outs'])])))
show('e F rows, slots is one text of 32 signs', 's06', 'F', rows(lambda r, i, x: r.update(slots=('%.40f' % FDE(i))[:32])))
