"""Small helper: a draft with [Cnn]/[Nnn] tags plus a table of claims whose line numbers are looked up, not typed.
Lists every missing or ambiguous source line in one pass and then refuses to write."""
import hashlib
import re
import sys
from pathlib import Path

T5 = Path(__file__).resolve().parents[3]
X = T5 / 'cl1332_mtr_nuplan_118/exec'
E = T5 / 'cl829_mtr_formal_training_entry/exec'
R = E / 'eval_4090_118_20261212/records'


def lines(p):
    return Path(p).read_bytes().decode('utf-8', 'replace').replace('\r\n', '\n').lstrip('\ufeff').split('\n')


def win(p):
    return 'T5\\' + str(Path(p).resolve().relative_to(T5.resolve())).replace('/', '\\')


class Claims:
    def __init__(self):
        self.rows, self.bad = {}, []

    def _put(self, cid, *f):
        if cid in self.rows:
            self.bad.append('id twice ' + cid)
        self.rows[cid] = ' | '.join((cid,) + f)

    def _fail(self, cid, text):
        self.bad.append('%s: %s' % (cid, text))
        self._put(cid, 'BAD')

    def sha(self, cid, p, want=None):
        if not Path(p).is_file():
            return self._fail(cid, 'no file %s' % p)
        d = hashlib.sha256(Path(p).read_bytes()).hexdigest()
        if want and not d.startswith(want):
            return self._fail(cid, 'digest %s %s' % (d, Path(p).name))
        self._put(cid, 'sha', win(p), d)

    def line(self, cid, p, want, at=None, kind='line'):
        if not Path(p).is_file():
            return self._fail(cid, 'no file %s' % p)
        hit = [i for i, x in enumerate(lines(p), 1) if want in x]
        if at is None and len(hit) != 1 or at is not None and at not in hit:
            return self._fail(cid, 'lines %s hold %r in %s' % (hit[:8], want, Path(p).name))
        self._put(cid, kind, win(p), str(at or hit[0]), 'contains "%s"' % want.replace('|', '\\|'))

    def out(self, cid, p, regex, n=1):
        if not Path(p).is_file():
            return self._fail(cid, 'no file %s' % p)
        got = sum(1 for x in lines(p) if re.search(regex, x))
        if got != n or '|' in regex:
            return self._fail(cid, 'regex %r hits %d, wanted %d' % (regex, got, n))
        self._put(cid, 'output', win(p), 'regex ' + regex, 'exactly %d' % n)

    def note(self, cid, text):
        self._put(cid, 'nocode', text)

    def write(self, out, text):
        tags = set(re.findall(r'\[([CN]\d+)\]', text))
        if tags != set(self.rows):
            self.bad.append('tags without claim %s; claims without tag %s' % (sorted(tags - set(self.rows)), sorted(set(self.rows) - tags)))
        if self.bad:
            sys.exit('\n'.join(self.bad))
        body = text.rstrip('\n') + '\n\n```claims\n' + '\n'.join(self.rows[k] for k in sorted(self.rows, key=lambda k: (k[0], int(k[1:])))) + '\n```\n'
        with open(out, 'x', encoding='utf-8', newline='\n') as f:
            f.write(body)
        print(out, len(body.split('\n')), 'lines')
