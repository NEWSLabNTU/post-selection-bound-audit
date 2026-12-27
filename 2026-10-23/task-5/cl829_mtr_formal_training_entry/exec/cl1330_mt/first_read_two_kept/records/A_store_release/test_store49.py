"""Tests of store41.py. Usage: test_store.py <scratch folder>"""
import json
import os
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

from kit import Q, check, end, folder, word
import check_records42 as records
import mtr_sink40
import staged_r11 as staged
import store41 as s

if len(sys.argv) > 2 and sys.argv[2] == 'killed':
    h = s.Sink(Path(sys.argv[3]), print).begin_exclusive(20261006, 'F_product')
    h.write(b'x' * 1000)
    os._exit(9)

T = folder('store')
SEED = 20261006
names = lambda f: sorted(p.name for p in Path(f).iterdir())
real = dict(put=s.put, write_all=s.write_all)

# words, digests, canonical text
good = s.sha(b'a')
check('digest', [s.digest(x) for x in (good, good.upper(), good[:-1], good + '\n', 'a' * 64, 'g' + good[1:], None, 5, good.encode())], [True] + [False] * 8)
check('wire', s.wire({'b': 1.5, 'a': 'é'}), b'{"a":"\\u00e9","b":1.5}\n')
check('wire refuses a value that is no number', word(s.wire, float('nan')), 'ValueError')
check('wire = that of staged_r11 and mtr_sink40', s.wire({'b': [1, 'é'], 'a': None}), staged.wire({'a': None, 'b': [1, 'é']}))
allowed = list(s.ARMS) + ['F_product_2', 'F_product_10', 'C_profile_3', 'F_acted_99']
check('names that are allowed', [x for x in allowed if not s.named(x)], [])
wrong = ['F_2', 'C_2', 'F_product_1', 'F_product_0', 'F_product_02', 'F_product_', 'F_products', 'f_product', 'F_product_2\n', 'F_product_\u0663', 'fit', '', 'F.unsealed', '../F', None, 2]
check('names that are not', [x for x in wrong if s.named(x)], [])
check('the thirteen names = those check_records42 asks for, F, C, F_decision and the two of 2026-12-25', set(s.ARMS), set(records.ALL) | {'F', 'C', 'F_decision', 'F_gain', 'F_pick'})
check('the eight members = those of mtr_sink40', s.MEMBERS, tuple(mtr_sink40.NAMES.values()))

# folders
check('private: a folder', word(s.private, T), 'accepted')
(T / 'file').write_bytes(b'x')
os.chdir(T.parent)
check('private: relative, with .., absent, a file', [word(s.private, x) for x in (T.name, T / 'x' / '..', T / 'none', T / 'file')], ['folder'] * 4)
a = s.fresh(T, 'a')
check('fresh: made, empty, twice refused', (names(a), word(s.fresh, T, 'a')), ([], 'FileExistsError'))
check('fresh: names that are no plain name', [word(s.fresh, T, x) for x in ('', '.', '..', 'x/y', 'x\\y', '.x', '-x', 'x ', None)], ['name'] * 9)
check('fresh: parent absent', word(s.fresh, T / 'none', 'x'), 'folder')
if os.name == 'nt':
    import _winapi
    _winapi.CreateJunction(str(a), str(T / 'junction'))
    check('private: reached through a link', word(s.private, T / 'junction'), 'folder')
os.geteuid = getattr(os, 'geteuid', None)
was, posix, s.POSIX = os.geteuid, s.POSIX, True
seen = []
for uid, st, mode in ((7, (7, 0o100600), 0o600), (7, (7, 0o100640), 0o600), (7, (8, 0o100600), 0o600), (0, (0, 0o100600), 0o600), (7, (7, 0o40700), 0o700), (7, (7, 0o40750), 0o700)):
    os.geteuid = lambda uid=uid: uid
    seen.append(s.owned(NS(st_uid=st[0], st_mode=st[1]), mode))
os.geteuid, s.POSIX = was, posix
check('the rule of owner and mode, on made-up stat values: own 0600, 0640, of another, root, own 0700, 0750', seen, [True, False, False, False, True, False])

# put and checked
check('put: digest of the bytes', (s.put(a / 'x', b'abc'), (a / 'x').read_bytes()), (s.sha(b'abc'), b'abc'))
check('put: a name that exists is refused and not changed', (word(s.put, a / 'x', b'new'), (a / 'x').read_bytes(), names(a)), ('FileExistsError', b'abc', ['x']))
check('put: empty, text, bytearray', [word(s.put, a / 'y', x) for x in (b'', 'abc', bytearray(b'abc'))], ['bytes'] * 3)


def half(f, data):
    f.write(data[:2])
    raise OSError('made-up')


s.write_all = half
check('put: a write that breaks off', word(s.put, a / 'z', b'abcd'), 'OSError')
check('put: and again', word(s.put, a / 'z', b'abcd'), 'OSError')
s.write_all = real['write_all']
check('put: the name is free, the parts stand beside it', names(a), ['x', 'z.unfinished_1', 'z.unfinished_2'])
check('put: the same name afterwards', (s.put(a / 'z', b'abcd'), (a / 'z').read_bytes(), (a / 'z.unfinished_1').read_bytes()), (s.sha(b'abcd'), b'abcd', b'ab'))


class Few:
    got = b''

    def write(self, b):
        self.got += bytes(b[:3])
        return len(b[:3])


few = Few()
check('all bytes also where the system takes three at a time', (s.write_all(few, b'0123456789'), few.got), (10, b'0123456789'))
few.write = lambda b: 0
check('a write that takes nothing is refused', word(s.write_all, few, b'01'), 'written')
check('checked: returns the bytes', s.checked(a / 'x', s.sha(b'abc')), b'abc')
check('checked: other digest, no digest, absent, a folder', [word(s.checked, *x) for x in ((a / 'x', good), (a / 'x', None), (a / 'none', good), (a, good))], ['digest', 'digest', 'file', 'file'])
(a / 'x').write_bytes(b'abd')
check('checked: one byte changed', word(s.checked, a / 'x', s.sha(b'abc')), 'digest')
os.link(a / 'z', a / 'z2')
check('checked: a second hard link', word(s.checked, a / 'z', s.sha(b'abcd')), 'file')
try:
    os.symlink(a / 'x', a / 'link')
    check('checked: a symlink', word(s.checked, a / 'link', s.sha(b'abd')), 'file')
except OSError:
    print('not tested here: symlink to a file, the system does not let this user make one')

# canonical JSON
text = s.wire(dict(a=1, b=[1.5, 'x']))
s.put(a / 'j', text)
check('read_json: canonical, with and without its digest', (s.read_json(a / 'j'), s.read_json(a / 'j', s.sha(text))), (dict(a=1, b=[1.5, 'x']),) * 2)
check('read_json: other digest', word(s.read_json, a / 'j', good), 'digest')
bad = [b'{"a": 1}\n', b'{"a":1}', b'{"b":1,"a":2}\n', b'{"a":1,"a":2}\n', b'{"a":NaN}\n', b'{"a":1}\n\n', b'\xff\n', b'nothing', '{"a":"é"}\n'.encode(), b'{"a":1e0}\n']
for i, x in enumerate(bad):
    s.put(a / ('bad%d' % i), x)
check('read_json: spaces, no newline, order, key twice, NaN, line more, no text, no JSON, not escaped, another spelling of a number',
      [word(s.read_json, a / ('bad%d' % i)) for i in range(len(bad))], ['canonical'] * len(bad))

# a sink as staged_r11 uses it
log = []
b = s.fresh(T, 'b')
sink = s.Sink(b, log.append)
out = NS(seed=SEED, receipts={}, unrecorded={})
build = lambda: (dict(source=good), dict(v=np.arange(4.), nothing=np.zeros((0, 2))))
check('record() of staged_r11 is sealed under its own name', (staged.keep(out, sink, 'F_product', build), names(b)), (True, ['F_product']))
h, v = staged.unpack((b / 'F_product').read_bytes(), out.receipts['F_product'], SEED, 'F_product')
check('and unpack() gives it back, an empty array included', (v['v'].tolist(), v['nothing'].shape), ([0., 1., 2., 3.], (0, 2)))
check('its line in the administrative record', log, [dict(event='sealed', arm='F_product', sha256=out.receipts['F_product'], bytes=(b / 'F_product').stat().st_size)])
right = s.Handle.write


def failing(n):
    left = [n]

    def write(self, x):
        if self.n and left[0]:
            left[0] -= 1
            raise OSError('made-up')
        return right(self, x)
    return write


s.Handle.write = failing(1)
staged.keep(out, sink, 'F_acted', build)
s.Handle.write = right
check('first try fails, the second is sealed', (sorted(out.receipts), out.unrecorded, names(b)),
      (['F_acted_2', 'F_product'], dict(F_acted='OSError'), ['F_acted.unsealed', 'F_acted_2', 'F_product']))
check('latest() takes the sealed one', s.sha(records.latest([b], 'F_acted')), out.receipts['F_acted_2'])
s.Handle.write = failing(2)
staged.keep(out, sink, 'F_statistics', build)
s.Handle.write = right
check('both tries fail: parts only, latest() finds no record', (names(b)[-3:], records.latest([b], 'F_statistics')), (['F_product', 'F_statistics.unsealed', 'F_statistics_2.unsealed'], None))
part = (b / 'F_statistics_2.unsealed').read_bytes()
check('the partial bytes are kept', part, staged.wire(dict(version=1, seed=SEED, arm='F_statistics_2', source=good, arrays=[['v', [4]], ['nothing', [0, 2]]])))
other = s.fresh(T, 'contrast')
s.put(other / 'F_acted_2', (b / 'F_acted_2').read_bytes())
s.put(other / 'F_acted_3', part)
check('the danger this avoids: a part under its own name with the highest number would be taken', records.latest([other], 'F_acted') == part, True)
c = s.fresh(T, 'c')
second = s.Sink(c, log.append)
staged.keep(out, second, 'F_statistics', build)
check('finish() on a new folder writes the next free name', (names(c), s.sha(records.latest([b, c], 'F_statistics'))), (['F_statistics_3'], out.receipts['F_statistics_3']))
check('lines of the failures', [x for x in log if x['event'] == 'failed'], [dict(event='failed', arm=k, kind='OSError') for k in ('F_acted', 'F_statistics', 'F_statistics_2')])

# refusals of the sink
check('a name twice, also after a failure', [word(sink.begin_exclusive, SEED, x) for x in ('F_product', 'F_acted', 'F_statistics_2')], ['begun'] * 3)
check('a name that is not allowed', [word(sink.begin_exclusive, SEED, x) for x in ('F_2', 'fit', 'F_product_1', '../x')], ['arm'] * 4)
check('another seed, or none', [word(sink.begin_exclusive, x, 'C') for x in (20261007, None, '20261006')], ['seed'] * 3)
check('a folder that is not empty, no folder, no log', [word(s.Sink, *x) for x in ((b, print), (T / 'none', print), (s.fresh(T, 'e'), None))], ['not_empty', 'folder', 'log'])
d = s.fresh(T, 'd')
log = []
sink = s.Sink(d, log.append)
h = sink.begin_exclusive(SEED, 'F')
check('while it is written the record has no name of its own', names(d), ['F.unsealed'])
check('write: the number of bytes, 0 for an empty block', [h.write(b'abc'), h.write(b'')], [3, 0])
check('write: text, bytearray, None', [word(h.write, x) for x in ('abc', bytearray(b'a'), None)], ['bytes'] * 3)
token = s.sha(b'abc')
check('seal returns the token', (h.seal_and_verify(token), names(d), (d / 'F').read_bytes()), (token, ['F'], b'abc'))
check('after that neither a write nor a second seal', (word(h.write, b'x'), word(h.seal_and_verify, token)), ('closed', 'closed'))
sink.failed(SEED, 'F', 'ValueError')
check('failed() after the seal leaves the record', (names(d), log[-1]), (['F'], dict(event='failed', arm='F', kind='ValueError')))


def sealed(arm, spoil, token=token):
    h = sink.begin_exclusive(SEED, arm)
    h.write(b'abc')
    spoil(h)
    got = word(h.seal_and_verify, token)
    state = (d / arm).exists()
    sink.failed(SEED, arm, 'Refused')
    return got, state, (d / arm).exists(), (d / (arm + '.unsealed')).exists()


def tamper(data):
    return lambda h: h.path.write_bytes(data)


check('one byte changed on disk', sealed('F_product', tamper(b'abd')), ('sealed_bytes', False, False, True))
check('one byte lost', sealed('F_product_2', tamper(b'ab')), ('sealed_bytes', False, False, True))
check('one byte more', sealed('F_product_3', tamper(b'abcd')), ('sealed_bytes', False, False, True))
check('digest of other bytes', sealed('F_product_4', lambda h: None, good), ('sealed_bytes', False, False, True))
check('no digest', sealed('F_product_5', lambda h: None, 'abc'), ('digest', False, False, True))
check('a file of that name appeared meanwhile: it is not written over', sealed('F_product_6', lambda h: s.put(d / 'F_product_6', b'other')) + ((d / 'F_product_6').read_bytes(),),
      ('name_taken', True, True, True, b'other'))
check('nothing spoilt', sealed('F_product_7', lambda h: None), ('accepted', True, True, False))


def broken(x):
    raise OSError('made-up')


sink.log = broken
h = sink.begin_exclusive(SEED, 'C')
h.write(b'abc')
check('the log cannot be written: the record is not sealed', (word(h.seal_and_verify, token), h.state), ('OSError', 'closed'))
check('and failed() takes the name back, then tells of the log', (word(sink.failed, SEED, 'C', 'OSError'), (d / 'C').exists(), (d / 'C.unsealed').exists()), ('OSError', False, True))
check('failed() for a name never begun does not raise, even then', [word(sink.failed, SEED, x, 'KeyError') for x in ('fit', 'C_product', None, 5, ['F'])], ['accepted'] * 5)
sink.log = log.append
h = sink.begin_exclusive(SEED, 'C_product')
before = len(log)
for arm, kind in (('fit', 'KeyError'), ('C_product_2', 'KeyError'), ('1a2b-scene', 'text with 3.5')):
    sink.failed(SEED, arm, kind)
check('its lines, without a text that is no name', log[before:], [dict(event='failed', arm='fit', kind='KeyError'), dict(event='failed', arm='C_product_2', kind='KeyError'),
                                                                 dict(event='failed', arm='unnamed', kind='unnamed')])
check('the arm that is open goes on', h.write(b'x'), 1)
check('failed() with another seed', (word(sink.failed, 20261007, 'C_product', 'KeyError'), word(h.write, b'x')), ('seed', 'closed'))
check('failed() twice', (word(sink.failed, SEED, 'C_product', 'KeyError'), [x for x in names(d) if x.startswith('C_product')]), ('accepted', ['C_product.unsealed']))
check('another arm after a failed one', word(sink.begin_exclusive, SEED, 'C_profile'), 'accepted')
k = s.fresh(T, 'k')
p = subprocess.run([sys.executable, '-B', '-X', 'utf8', __file__, sys.argv[1], 'killed', str(k)], capture_output=True, timeout=100)
check('a process killed while writing leaves no record', (p.returncode, names(k), (k / 'F_product.unsealed').stat().st_size, records.latest([k], 'F_product')), (9, ['F_product.unsealed'], 1000, None))

# the aggregate, through mtr_sink40.finish()
g = s.fresh(T, 'g')
out = s.Aggregate(g)


class Parent:
    @staticmethod
    def close(result, columns, paper, sink):
        return 0, ' '.join(str(x) for x in (sink.receive_primary_once('a\tb\n'), sink.receive_supplement_once('c\n')))


result = NS(internal=dict(passers=(SEED,)), frozen_C={SEED: np.zeros((2, 2))}, certificate_failed={}, projection=dict(a=1), profile=dict(b=1), endpoint=dict(c=1))
status, note, pins = mtr_sink40.finish(result, (), None, Parent, out, out, lambda: 5, offered=(SEED,))
x = json.loads((g / 'MTR_F_EXIT.json').read_bytes())
kept = [n for n in s.MEMBERS if n != 'MTR_F_STATISTICS_PRIVATE.json']
check('finish() of mtr_sink40 writes and binds through it (statistics fails here: the made-up result has no tables)',
      (status, note, names(g), sorted(n for n, _ in out.bound), x['projection_note'], x['statistics_note'].split(' ')[0]), (0, 'True True', sorted(kept), sorted(kept), 'recorded', 'record'))
check('bound digests = files on disk = pins of finish()', (sorted(p for _, p in out.bound), sorted(pins.values())), (sorted(s.sha((g / n).read_bytes()) for n in kept),) * 2)
check('member twice, unknown, wrong digest, absent file', [word(out.bind_aggregate_member, *x) for x in (
    ('MTR_F_EXIT.json', pins['exit']), ('OTHER.json', good), ('MTR_F_STATISTICS_PRIVATE.json', good))], ['member', 'member', 'file'])
s.put(g / 'MTR_F_STATISTICS_PRIVATE.json', b'x')
check('a file whose digest is another one, then the right one', (word(out.bind_aggregate_member, 'MTR_F_STATISTICS_PRIVATE.json', good),
                                                                out.bind_aggregate_member('MTR_F_STATISTICS_PRIVATE.json', s.sha(b'x')), len(out.bound)), ('digest', True, 8))
check('put: a name that is no member, another folder, a member twice', [word(out.put, x, b'x') for x in (g / 'OTHER.json', T / 'MTR_F_EXIT.json', g / 'MTR_F_EXIT.json')],
      ['member', 'member', 'FileExistsError'])
check('sync and checked elsewhere', (word(out.sync, T), word(out.sync, g), word(out.checked, T / 'MTR_F_EXIT.json', good)), ('folder', 'accepted', 'member'))
check('root', out.verified_private_aggregate_root(), g)
end()
