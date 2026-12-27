"""Review 2. As attack_records.py, but the other records name the changed journal (source and formal follow), as they would if the
seed's own process had written it so. Usage: attack2.py <seeds folder> <new folder>"""
import copy
import hashlib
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
sha = lambda b: hashlib.sha256(b).hexdigest()


def rows(change, first=lambda h: None):
    def inner(blob):
        line, _, rest = blob.partition(b'\n')
        h = json.loads(line)
        first(h)
        o, i = [wire(h)], 0
        while rest:
            line, _, rest = rest.partition(b'\n')
            r = json.loads(line)
            size = 48 * r['rows'] + 16 * r['order_rows']
            change(r, i, np.frombuffer(rest[:size], '<f8'))
            o += [wire(r), rest[:size]]
            rest, i = rest[size:], i + 1
        return b''.join(o)
    return inner


def head(blob, change):
    line, _, rest = blob.partition(b'\n')
    x = json.loads(line)
    change(x)
    return wire(x) + rest


def show(name, base, F=None, C=None, records={}, drop=(), why=False):
    """F, C: change of the journal. records: arm -> change of its head."""
    f = out / name.split(' ')[0]
    shutil.copytree(W / base, f, ignore=shutil.ignore_patterns('later*', *drop))
    get = lambda a: (f / a).read_bytes()
    if F:
        (f / 'F').write_bytes(F(get('F')))
    pinF = sha(get('F'))
    if (f / 'C').exists():
        c = head(get('C'), lambda x: x.update(formal=pinF)) if F else get('C')
        (f / 'C').write_bytes(C(c) if C else c)
        pinC = sha(get('C'))
    for p in list(f.iterdir()):
        a = p.name
        if a[:2] in ('F_', 'C_'):
            def follow(x):
                x['source'] = pinF if a[0] == 'F' else pinC
                if 'formal' in x:
                    x['formal'] = pinF
                records.get(a, lambda x: None)(x)
            p.write_bytes(head(p.read_bytes(), follow))
    code, bad, state, of_C, held, line = K.verdict(f)
    print('%-70s exit %d | F %s | C %s %s | held %d' % (name, code, bad or 'ACCEPTED', state, of_C, len(held)))
    return held


FDE = lambda i: 1234.5 + i                                     # a number per window that is no CV loss
if __name__ == '__main__':
    show('0 unchanged', 's06', F=rows(lambda r, i, x: None), C=rows(lambda r, i, x: None))
    print('--- C rows: what is not compared with F')
    show('a C rows: cv_mm holds another number per window', 's06', C=rows(lambda r, i, x: r.update(cv_mm=FDE(i))))
    show('b C rows: ix another numbering', 's06', C=rows(lambda r, i, x: r.update(ix=1000 - i)))
    show('c C rows: neighbour names are 31 numbers per window as text', 's06', C=rows(lambda r, i, x: r.update(slots=[r['slots'][0]] + ['%.6f' % (FDE(i) + j) for j in range(1, 32)])))
    print('--- F rows')
    show('d F rows: outs is one text of k signs', 's06', F=rows(lambda r, i, x: r.update(outs=('%.31f' % FDE(i))[:len(r['outs'])])))
    show('e F rows: slots is one text of 32 signs, a number', 's06', F=rows(lambda r, i, x: r.update(slots=('%.40f' % FDE(i))[:32])))
    show('f F rows: names of outside objects are numbers as text', 's06', F=rows(lambda r, i, x: r.update(outs=['%.6f' % (FDE(i) + j) for j in range(len(r['outs']))])))
    print('--- F rows the author changes in run_records39.py, here with the pins following')
    for nm, ch in (('g1 cv list', lambda r, i, x: r.update(cv_mm=[r['cv_mm'], 5.5])), ('g2 cv text', lambda r, i, x: r.update(cv_mm='5.5')),
                   ('g3 ix 5.5', lambda r, i, x: r.update(ix=5.5)), ('g4 slots 33', lambda r, i, x: r['slots'].append(5.5)),
                   ('g5 outs future', lambda r, i, x: r.update(outs=[[1., 2.]] * 30)), ('g6 selected', lambda r, i, x: r.update(selected=5.5)),
                   ('g7 fixed', lambda r, i, x: r.update(fixed=[5.5] * 5)), ('g8 one sid', lambda r, i, x: r.update(sid='same')), ('g9 one ix', lambda r, i, x: r.update(ix=0))):
        show(nm, 's06', F=rows(ch))
    ROWS = [1.] * 25
    for j, (nm, ch) in enumerate((('menu', ROWS), ('source', ROWS), ('order', ROWS), ('index', 'x'), ('unit', 'm'), ('dtype', '<f4'), ('formal', 'f' * 64))):
        show('h%d F header %s' % (j, nm), 's06', F=rows(lambda r, i, x: None, lambda h: h.update({nm: ch})))
    for j, (nm, ch) in enumerate((('cv dict', lambda r, i, x: r.update(cv_mm=dict(FDE=5.5))), ('outs', lambda r, i, x: r['outs'].append(5.5)), ('selected', lambda r, i, x: r.update(selected=5.5)),
                                  ('fixed', lambda r, i, x: r.update(fixed=[None] * 5)))):
        show('i%d C rows %s' % (j, nm), 's06', C=rows(ch))
