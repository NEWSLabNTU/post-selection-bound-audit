"""One seed through common41.stage with the real private store and made-up labels; F_decision fails at each of its writes. faults.py <new folder> <seed>"""
import hashlib, json, os, sys, time
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
A = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(A / 'pkg/rehearsal'), str(A / 'pkg/code')]
import common41 as c, ledger41, store41, staged_r11 as staged, decision42, check_records42 as K
DATA = A.parents[1] / 'run41/v2/varied_ppp'
OUT, seed = Path(sys.argv[1]).resolve(), int(sys.argv[2]); OUT.mkdir(parents=True)
P = json.loads((DATA / 'parts.json').read_bytes())
doc = dict(P, science=dict(tolerance=[1e-7, 1e-10], cv_rule='latest_consecutive_pair'))
src = ledger41.Source(ledger41.Files(), P['inputs'], P['ledgers'], P['counts'], 'latest_consecutive_pair')
src.roster(); src.histories(); src.open(seed)
table, draws = ledger41.table(src.files, P['tables'][str(seed)], seed), c.registered(len(src.ids))
lab = P['labels']['seeds'][str(seed)]
z = np.load(lab['truth']['path']); y = [np.array(v, float) for v in z['y']]
marks = json.loads(Path(lab['annotations']['path']).read_bytes())
sel = [frozenset(marks[s]['selected']) if s in marks else None for s in src.ids]; ann = [s in marks for s in src.ids]
H = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
Handle, Right = store41.Handle, {}
mine = lambda arm: type(arm) is str and arm.startswith('F_decision')
def case(name, patch, n=99):
    left = [n]
    def hit(arm):
        if mine(arm) and left[0]:
            left[0] -= 1; return True
    save = dict(init=Handle.__init__, write=Handle.write, seal=Handle.seal_and_verify, move=Handle.move, taken=decision42.taken, sync=store41.sync, watch=decision42.watch, rec=decision42.record, opened=store41.opened)
    folder = OUT / name; folder.mkdir()
    lines = []
    def log(e):
        if name.startswith('log') and mine(e.get('arm')) and (e['event'] == 'sealed' or 'all' in name): raise OSError('log')
        lines.append(e)
    patch(hit, save)
    try:
        t = time.time()
        out = c.stage(src, doc, seed, table, draws, lambda: (y, sel, ann), store41.Sink(folder, log), (1e-7, 1e-10))
    finally:
        Handle.__init__, Handle.write, Handle.seal_and_verify, Handle.move, decision42.taken, store41.sync, decision42.watch, decision42.record, store41.opened = (save[k] for k in ('init', 'write', 'seal', 'move', 'taken', 'sync', 'watch', 'rec', 'opened'))
    files = {p.name: H(p) for p in sorted(folder.iterdir())}
    r = K.verdict(folder)
    base = Right.setdefault('files', {k: v for k, v in files.items() if not mine(k)})
    others = {k: v for k, v in files.items() if not mine(k)}
    h = staged.handed(out)
    state = staged.restore(h, lambda arm: (folder / arm).read_bytes(), src.index)
    print('%-16s others same %s | mine %s | unrecorded %s | open %s | C %s | verdict %d F refused %s C %s | HELD %s | restore gate %s | %.0f s' % (name, others == base, sorted(k for k in files if mine(k)), h['unrecorded'], staged.unfinished(out), 'C' in out.receipts and out.failure, r[0], r[1], r[2],
          [x[:40] for x in r[4] if 'F_decision' in x], state.product.gate['pass'], time.time() - t), flush=True)
    return out, files
def p_begin(hit, s):
    def f(self, folder, arm, log):
        if hit(arm): raise OSError(28, 'made-up')
        s['init'](self, folder, arm, log)
    Handle.__init__ = f
def p_write(k):
    def patch(hit, s):
        def f(self, b):
            self.calls = getattr(self, 'calls', 0) + 1
            if self.calls == k and hit(self.arm): 
                self.f.write(b[:len(b) // 2]); raise OSError(28, 'made-up')
            return s['write'](self, b)
        Handle.write = f
    return patch
def p_memory(hit, s):
    def f(self, b):
        if hit(self.arm): raise MemoryError()
        return s['write'](self, b)
    Handle.write = f
def p_short(hit, s):
    def f(self, b):
        x = s['write'](self, b)
        return x - 1 if hit(self.arm) else x
    Handle.write = f
def p_seal(hit, s):
    def f(self, token):
        if hit(self.arm): raise OSError(5, 'made-up, fsync')
        return s['seal'](self, token)
    Handle.seal_and_verify = f
def p_back(hit, s):
    def f(self, token):
        if hit(self.arm):
            self.f.flush(); self.f.seek(5); self.f.write(b'#')
        return s['seal'](self, token)
    Handle.seal_and_verify = f
def p_move(hit, s):
    def f(self, name):
        if hit(self.arm): raise OSError(5, 'made-up, rename')
        return s['move'](self, name)
    Handle.move = f
def p_after(hit, s):
    def f(self, name):
        s['move'](self, name)
        if name == self.arm and hit(self.arm): raise OSError(5, 'made-up, folder sync')
    Handle.move = f
def p_after_stuck(hit, s):
    def f(self, name):
        if hit(self.arm) and name != self.arm: raise OSError(5, 'made-up, cannot go back')
        s['move'](self, name)
        if name == self.arm and mine(self.arm): raise OSError(5, 'made-up, folder sync')
    Handle.move = f
def p_taken(hit, s):
    def f(*a): raise KeyError('x')
    decision42.taken = f
def p_record(hit, s):
    def f(*a): raise ZeroDivisionError
    decision42.record = f
none = lambda hit, s: None
CASES = [('plain', none, 0), ('begin', p_begin, 99), ('begin_once', p_begin, 1), ('header', p_write(1), 99), ('array_1', p_write(2), 99), ('array_4_once', p_write(5), 1), ('array_6', p_write(7), 99), ('memory', p_memory, 99), ('short', p_short, 99),
         ('fsync', p_seal, 99), ('read_back', p_back, 99), ('rename', p_move, 99), ('folder_sync', p_after, 99), ('stuck', p_after_stuck, 99), ('log', none, 0), ('log_all', none, 0), ('taken', p_taken, 0), ('record', p_record, 0)]
want = sys.argv[3:]
for x in CASES:
    if not want or x[0] in want or x[0] == 'plain': case(*x)
