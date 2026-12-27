import hashlib, json, os, subprocess, sys, time
from pathlib import Path
W = Path(__file__).resolve().parent
H, J = lambda b: hashlib.sha256(b).hexdigest(), lambda p: json.loads(Path(p).read_bytes())
S = '20261006'


class Case:
    def __init__(self, which, parts=None, name=None, f=None, spare=False, at=None):
        self.Q = W / which
        sys.path[:0] = [str(self.Q / 'rehearsal'), str(self.Q / 'code')]
        import issue41
        from store41 import wire
        self.wire = wire
        if at:
            self.here = Path(at)
            self.release, self.sha = self.here / 'issue/issue_01/RELEASE.json', H((self.here / 'issue/issue_01/RELEASE.json').read_bytes())
        else:
            k = 1
            while (W / 'runs' / ('%s_%02d' % (name, k))).exists():
                k += 1
            self.here = W / 'runs' / ('%s_%02d' % (name, k))
            self.here.mkdir(mode=0o700)
            more = {}
            if spare:
                (self.here / 'spare').mkdir(mode=0o700)
                more = dict(spare_root=str(self.here / 'spare'))
            hook, k = W / 'hooks41e.py', 'seed_' + S
            self.release, self.sha = issue41.issue(self.here / 'issue', self.Q / 'code', J(parts), root=str(self.here / 'root'), run=name, rehearsal=dict(
                root=os.path.commonpath([str(W), str(Path(parts).resolve())]), files='disk', module=dict(path=str(hook), sha256=H(hook.read_bytes())),
                args=dict(faults={k: f.get('faults', [])}, generated='none', note=str(self.here / 'opened.txt'), mine={k: f.get('mine', [])}, extra={k: f.get('extra', [])},
                          hooks41=str(self.Q / 'rehearsal/hooks41.py'), hooks24=str(W / 'hooks24.py'))), **more)
        self.root, self.admin = self.here / 'root', self.here / 'root/admin'
        self.handed = self.admin / ('HANDED_%s.json' % S)

    def states(self):
        return sorted(self.admin.glob('STATE_%s_*.json' % S))

    def entry(self, step, answer=None):
        p = subprocess.Popen([sys.executable, '-B', '-s', str(self.Q / 'code/parent41.py'), str(self.release), self.sha, step], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        asked = []
        while p.poll() is None:
            for h in sorted(self.admin.glob('HOLD_*.json')) if self.admin.exists() else ():
                o = self.root / 'orders' / h.name.replace('HOLD', 'ORDER')
                if answer and not o.exists():
                    try:
                        x = J(h)
                    except ValueError:
                        continue
                    say = answer.split(',')[min(len(asked), len(answer.split(',')) - 1)]
                    asked.append((x['state'], x['allowed'], say))
                    part = self.root / 'orders/part'
                    part.write_bytes(self.wire(dict(seed=int(S), hold=H(h.read_bytes()), action=say, by='rehearsal')))
                    os.replace(part, o)
            time.sleep(.2)
        return p.returncode, asked, [json.loads(x) for x in p.stdout.read().splitlines()]

    def last(self):
        return json.loads(sorted(self.admin.glob(S + '_*.out'))[-1].read_bytes().splitlines()[-1])

    def order(self):
        (self.root / ('orders/ORDER_%s_close.json' % S)).write_bytes(self.wire(dict(seed=int(S), hold=H(self.states()[-1].read_bytes()), action='accept', by='rehearsal')))

    def aside(self, *paths):
        k = 1
        while (self.here / ('aside_%02d' % k)).exists():
            k += 1
        to = self.here / ('aside_%02d' % k)
        to.mkdir()
        for p in paths:
            os.rename(p, to / p.name)
        return to


def differ(a, b, at=''):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                yield at + '/' + k, a.get(k, '(none)'), b.get(k, '(none)')
            else:
                yield from differ(a[k], b[k], at + '/' + k)
    elif a != b:
        yield at, a, b
