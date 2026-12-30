"""New adapter only, no loader invocation or old code import. Independent toy cases."""
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys

D = Path(__file__).absolute().parent
R = D / 'records'
SOURCE = 'f14e30a18b0b802b7444525a081350b41d3133963be2790d50daafd01d9757d3'
data = (D / 'parent28i.py').read_bytes()
if sha256(data).hexdigest() != SOURCE:
    raise RuntimeError('adapter pin')
mod = {'__file__': str(D / 'parent28i.py'), '__name__': 'ordinary_boundary'}
exec(compile(data, '<local boundary>', 'exec'), mod)
join, finish = mod['_join'], mod['_finish']
if mod['_LOAD'] is not None:
    raise RuntimeError('no fixture injection')
P = (17, 0, 1)
K = tuple((17, 0, i) for i in range(2, 13))
USED, END = (17, 0, 13), (17, 0, 14)
VERDICT = 'RESTRICTED_WIRE_ONLY'


def pin(b):
    return sha256(b).hexdigest()


def wire(d):
    return json.dumps(d, sort_keys=True, separators=(',', ':')).encode('ascii')


def pair():
    # Toy columns exercise only the new envelope. No issuer, account, permit,
    # script, executable, host, physical handle, or valid original order.
    offer = b'synthetic-shape-37'
    tx, basis = pin(b'cobalt'), pin(b'canvas')
    code, loader, runtime = map(pin, (b'fig', b'lime', b'cocoa'))
    a = wire(dict(fixed=dict(once=tx), not_before_ns=10, until_ns=40))
    b = wire(dict(fixed_pin=pin(a), once=tx, custody_basis=basis,
                  root_leaf='paper', parent_id=list(P)))
    co = (pin(a), 'WF241_EXISTING_AM28_C', 1, tx, pin(offer), code, loader, runtime)
    local = (pin(b), pin(a), tx, basis, P, 'paper', 4, 49)
    return (co, local, (code, loader, runtime), a, b, offer, 10)


def changed(t, i, value):
    return t[:i] + (value,) + t[i+1:]


def file_key(p):
    st = p.stat()
    if not st.st_ino:
        raise RuntimeError('no object identity')
    return st.st_dev, st.st_ino


def note(path, b):
    with path.open('xb') as f:
        if f.write(b) != len(b):
            raise RuntimeError('toy write')
        f.flush()
        os.fsync(f.fileno())
        st = os.fstat(f.fileno())
        key = (st.st_dev, st.st_ino)
    if file_key(path) != key or path.read_bytes() != b:
        raise RuntimeError('toy readback')
    return key


def child(role):
    argv = [sys.executable, '-IB', '-X', 'utf8', str(D / 'check_boundary.py'), role]
    run = subprocess.run(argv, capture_output=True, stdin=subprocess.DEVNULL,
                         creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0),
                         check=False, timeout=25)
    check('local child ' + role, (19 if role == 'leave' else 17, b'', b''),
          (run.returncode, run.stdout, run.stderr))


class Toy:
    # The filesystem demonstration uses only the two unrelated paper boxes.
    # All identity-shape mutations are performed on symbolic tuples in memory.
    def __init__(self, defect='', box=None, live=False):
        self.defect, self.box, self.live = defect, box, live
        self.trace = ''
        self.in_scope = False

    def stop(self):
        self.in_scope = False
        self.trace += 'X'

    def create(self, active, leaf):
        if leaf != 'paper':
            raise RuntimeError('toy component')
        if self.box:
            self.box.mkdir()
            self.birth = file_key(self.box)
        self.in_scope = True
        self.trace += 'A'
        active.callback(self.stop)
        if self.live:
            child('busy')
        return K[0]

    def identity(self):
        if not self.in_scope or (self.box and file_key(self.box) != self.birth):
            raise RuntimeError('toy changed')
        return END if self.defect == 'during' and self.trace == 'AU' else K[0]

    def run(self):
        self.trace += 'U'
        if self.box:
            self.used = note(self.box / 'blue.txt', b'blue')
        event = ('begin', 'end', 9 if self.defect == 'outer' else 0,
                 7 if self.defect == 'inner' else 0)
        proof = changed(K, 10, K[1]) if self.defect == 'repeat' else K
        return ('other' if self.defect == 'verdict' else VERDICT, event,
                self.defect != 'empty', proof, USED, 'other' if self.defect == 'tx' else 'toy')

    def close_after_wait(self):
        self.trace += 'C'
        if self.box:
            self.closed = note(self.box / 'green.txt', b'green')
        return END

    def retain(self, leaf, ids, used, closed):
        if self.in_scope or (leaf, ids, used, closed) != ('paper', K, USED, END):
            raise RuntimeError('order')
        self.trace += 'R'
        if self.box:
            if (self.birth, self.used, self.closed) != tuple(map(
                    file_key, (self.box, self.box / 'blue.txt', self.box / 'green.txt'))):
                raise RuntimeError('retention')
        return (P if self.defect == 'root' else K[0],
                END if self.defect == 'spent' else USED,
                USED if self.defect == 'closed' else END)


def child_main(role):
    if role not in ('busy', 'done', 'leave', 'again'):
        raise RuntimeError('role')
    box = R / ('toy_red' if role in ('leave', 'again') else 'toy_violet')
    obj = Toy('outer' if role == 'leave' else '', box)
    try:
        finish(obj, P, 'paper', 'toy')
    except FileExistsError:
        if role != 'leave' and obj.trace == '':
            return 17
        raise
    except PermissionError:
        if role == 'leave' and obj.trace == 'AUX' and (box/'blue.txt').read_bytes() == b'blue':
            return 19
        raise
    raise RuntimeError('unexpected child completion')


def check(label, expected, observed):
    eq = type(expected) is type(observed) and observed == expected
    print(label, 'expected', repr(expected), 'observed', repr(observed),
          'MATCH' if eq else 'HOLD', file=log, flush=True)
    if not eq:
        raise SystemExit(2)


def main():
    good = pair()
    check('uninstalled', None, mod['_LOAD'])
    joined = join(*good)
    check('boundary', (good[0][0], good[1][0], good[2][2], P, 'paper', good[0][3]),
          joined[0][1:] + joined[1:])
    for reason, i, j, value in (
            ('instance', 0, 1, 'other'), ('serial', 0, 2, True),
            ('once', 0, 3, pin(b'other')), ('receipt_link', 1, 1, pin(b'new')),
            ('custody_basis', 1, 3, pin(b'paper')), ('anchor', 1, 4, (17, 0, 4)),
            ('leaf', 1, 5, 'pink'), ('shorter', 1, 7, 39),
            ('program', 2, 0, pin(b'paper')), ('loader', 2, 1, pin(b'paper')),
            ('runtime', 2, 2, pin(b'paper')), ('decision', 3, None, b'changed'),
            ('custody', 4, None, b'changed'), ('offer', 5, None, b'changed'),
            ('early', 6, None, 9), ('expired', 6, None, 40)):
        row = changed(good, i, value if j is None else changed(good[i], j, value))
        try:
            join(*row)
            got = 'accepted'
        except PermissionError:
            got = 'refused'
        check(reason, 'refused', got)
    for defect in ('', 'empty', 'outer', 'inner', 'verdict', 'tx', 'repeat', 'during',
                   'root', 'spent', 'closed'):
        toy = Toy(defect)
        try:
            status, times, present = finish(toy, P, 'paper', 'toy')
            got = status, times, present
        except PermissionError:
            got = None
        expected = (VERDICT, ('begin', 'end', 0, 0), not defect) if defect in ('', 'empty') else None
        trace = 'AUCXR' if defect in ('', 'empty', 'root', 'spent', 'closed') else 'AUX'
        check('order ' + (defect or 'normal'), (trace, expected), (toy.trace, got))
    vio = Toy('', R / 'toy_violet', True)
    check('violet', (VERDICT, ('begin', 'end', 0, 0), True), finish(vio, P, 'paper', 'toy'))
    child('done')
    child('leave')
    child('again')
    red = R / 'toy_red'
    check('retained first failure', (b'blue', False),
          ((red / 'blue.txt').read_bytes(), (red / 'green.txt').exists()))
    print('RESULT: PASS', file=log, flush=True)


if __name__ == '__main__':
    if len(sys.argv) == 2:
        raise SystemExit(child_main(sys.argv[1]))
    if len(sys.argv) != 1:
        raise SystemExit(2)
    with (R / 'checked.txt').open('x', encoding='utf8', newline='\n') as log:
        main()
