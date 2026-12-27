"""Tests of release41.py. Usage: test_release.py <scratch folder> [parts.json of makeup41]
Without the second argument the data files are a few made-up words: release41 reads digests, never the contents of a ledger."""
import copy
import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path

from kit import Q, check, end, folder, word
import issue41
import release41 as r
from store41 import digest, sha, wire

T = folder('release')
SEEDS = [str(s) for s in r.SEEDS]


def written(p, text):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode())
    return dict(path=str(p), sha256=sha(text.encode()))


def parts(at):
    """Files with words in them, in the shape makeup41.build() returns."""
    d = at / 'data'
    ledgers = {}
    for s in SEEDS:
        ledgers[s] = dict(checkpoint_sha256=sha(s.encode()))
        for arm, receipt in r.ARMS.items():
            names = [x for x in ('HEADER.json', 'RUN_IDENTITY.json', 'LEDGER.jsonl', 'READBACK.json') if (s, arm, x) != ('20261007', 'C', 'READBACK.json')]
            ledgers[s][arm] = {'root': str(d / s / arm), 'pins': {k: written(d / s / arm / k, s + arm + k)['sha256'] for k in names}, receipt: sha((s + arm).encode())}
    return dict(inputs=dict({k: written(d / 'inputs' / k, k) for k in ('input', 'selection', 'stage')}, npz_root=str(d / 'inputs')), ledgers=ledgers,
                tables={s: dict(fit=written(d / 'tables' / s, 'table' + s), kind='made-up') for s in SEEDS}, counts=[25, 1000, 700],
                labels=dict(kind='made-up', seeds={s: {k: dict(path=str(d / 'labels' / (s + k)), sha256=sha((s + k).encode())) for k in ('truth', 'annotations')} for s in SEEDS}))


def package(at):
    for k in ('projection39.py', 'endpoint40.py', 'parent.py', 'sub/one.py', 'sub/deep/two.txt'):
        written(at / 'code' / k, 'text of ' + k)
    return at / 'code'


HERE = {}                                                                 # what the running process is, whatever a document says


def arguments(d=None, **more):
    return dict(dict(HERE, now_ns=time.time_ns()), **more)


def ask(d, **more):
    """What check() says to this document."""
    data = wire(d)
    p = T / 'ASKED.json'
    p.write_bytes(data)
    return word(r.check, p, sha(data), **arguments(d, **more))


def new(name, **changes):
    at = T / name
    p, h = issue41.issue(at, package(at), parts(at), **changes)
    return p, h, json.loads(p.read_bytes())


def at(d, place):
    for k in place:
        d = d[k]
    return d


def but(d, place, value):
    """The document with one field changed."""
    d = copy.deepcopy(d)
    x = at(d, place[:-1])
    x[place[-1]] = value(x[place[-1]]) if callable(value) else value
    return d


def less(d, place):
    d = copy.deepcopy(d)
    del at(d, place[:-1])[place[-1]]
    return d


def walk(x, place=()):
    yield place, x
    for k, v in x.items() if type(x) is dict else enumerate(x) if type(x) is list else ():
        yield from walk(v, place + (k,))


# ------------------------------------------------------------------------------------------------ the whole document
path, h, base = new('base')
HERE.update(code_root=(T / 'base' / 'code').resolve(), host=socket.gethostname(), uid=os.getuid() if os.name == 'posix' else 0, interpreter=Path(sys.executable))
z = r.check(path, h, **arguments(base))
check('a complete made-up release is accepted', (z.mode, z.sha, z.doc == base), ('made-up', h, True))
check('and nothing was written', sorted(p.name for p in path.parent.iterdir()), ['OWNER_RULING.md', 'PAGE.md', 'RELEASE.json', 'SCIENCE_LOCK.md', 'SIGNATURE.md'])
other = sha(b'another')
check('digest from outside: another, none, upper case, one repeated character', [word(r.check, path, x, **arguments(base)) for x in (other, None, h.upper(), 'a' * 64)],
      ['digest', 'no_digest', 'no_digest', 'no_digest'])
loose = json.dumps(base, indent=1).encode()
(T / 'LOOSE.json').write_bytes(loose)
check('the same content not in canonical form, with its own digest', word(r.check, T / 'LOOSE.json', sha(loose), **arguments(base)), 'canonical')
check('no document, a list', (word(r.check, T / 'none', h, **arguments(base)), ask(base), word(lambda: r.check(*issue41.save(issue41.new(T / 'list'), [1]), **arguments(base)))), ('file', 'accepted', 'mode'))

# ------------------------------------------------------------------------------------------------ the real document: with the label source of the first read
exe = dict(base['interpreter'])
r.PLACES = {k: str(T / 'places' / k) for k in r.PLACES}                      # '/home/...' is no absolute path on the PC
first = dict(kind='womd-converted', converted_root=r.PLACES['converted_root'], **{k: dict(path=r.PLACES[k], sha256=v) for k, v in r.FIRST_READ.items()})
real = dict({k: v for k, v in base.items() if k != 'rehearsal'}, mode='real', host=r.HOST, uid=r.UID, counts=r.COUNTS, labels=first,
            tables={s: dict(origins=base['tables'][s]['fit'], **{k: dict(path=base['inputs'][x]['path']) for k, x in (('closed', 'input'), ('files', 'selection'), ('fit', 'stage'))}) for s in SEEDS})
posix, r.POSIX = r.POSIX, True                                             # the PC plays a system with users
actual = dict(HERE)
HERE.update(host=r.HOST, uid=r.UID)
check('real mode, everything as it will be', ask(real), 'accepted')
check('and only that kind is attached', list(r.ATTACHED), ['womd-converted'])
for name, change, expected in (
        ('another kind', dict(kind='womd'), 'label_source_not_attached'), ('no root', dict(converted_root=None), 'null'), ('another root', dict(converted_root=str(T / 'elsewhere')), 'labels'),
        *(('another place of ' + k, {k: dict(first[k], path=str(T / 'elsewhere' / k))}, 'labels') for k in r.FIRST_READ), *(('another digest of ' + k, {k: dict(first[k], sha256=other)}, 'labels') for k in r.FIRST_READ),
        *(('no digest of ' + k, {k: dict(path=first[k]['path'])}, 'pair_keys') for k in r.FIRST_READ), ('one more', dict(seeds=1), 'labels')):
    check('real, labels: ' + name, ask(dict(real, labels=dict(first, **change))), expected)
r.POSIX = False
check('real mode on Windows', ask(real), 'host')
r.POSIX = True
for name, d, more, expected in (
        ('another host, in the document and in fact', dict(real, host='pc'), dict(host='pc'), 'host'), ('another host in fact', real, dict(host='pc'), 'host'),
        ('another user, in the document and in fact', dict(real, uid=1000), dict(uid=1000), 'host'), ('another user in fact', real, dict(uid=1000), 'host'),
        ('counts of a made-up set', dict(real, counts=[25, 1000, 700]), {}, 'counts'), ('one order row less', dict(real, counts=[5858, 3150786, 148467]), {}, 'counts'),
        ('a rehearsal key', dict(real, rehearsal=base['rehearsal']), {}, 'keys'), ('a made-up table', but(real, ('tables', SEEDS[1]), base['tables'][SEEDS[1]]), {}, 'tables'),
        ('labels called made-up', dict(real, labels=dict(kind='made-up')), {}, 'label_source_not_attached'), ('labels without a kind', dict(real, labels=dict(path='x')), {}, 'labels'),
        ('a table file that is not there', but(real, ('tables', SEEDS[2], 'files', 'path'), str(T / 'none')), {}, 'file_absent'),
        ('a table with a digest more', but(real, ('tables', SEEDS[2], 'files'), base['inputs']['input']), {}, 'tables'),
        ('origins with another digest', but(real, ('tables', SEEDS[0], 'origins', 'sha256'), other), {}, 'file_digest'),
        ('an input with another digest', but(real, ('inputs', 'stage', 'sha256'), other), {}, 'file_digest')):
    check('real: ' + name, ask(d, **more), expected)
for title, d in (('real', real), ('made-up', base)):
    if title == 'made-up':
        r.POSIX = posix
        HERE.update(actual)
    print('\n==== every key and every value of the %s document, one at a time' % title)
    base_says = ask(d)
    got = {}
    outside_args = lambda p: p[:2] != ('rehearsal', 'args')
    for p, x in walk(d):
        if p and type(p[-1]) is str:
            got['without', p] = ask(less(d, p))
        if type(x) is dict:
            got['one key more', p] = ask(but(d, p + ('extra',), 'x') if p else dict(d, extra='x'))
        if type(x) in (dict, list) and p:
            got['emptied', p] = ask(but(d, p, type(x)()))
        if type(x) not in (dict, list):
            for what, v in (('marked', r.OPEN), ('null', None), ('blank', ' ')):
                got[what, p] = ask(but(d, p, v))
    for (what, p), v in got.items():
        print('     %-13s %-60s %s' % (what, '/'.join(map(str, p)) or '(top)', v))
    free = {('emptied', ('rehearsal', 'args')), ('one key more', ('rehearsal', 'args'))} if title == 'made-up' else set()
    passed = {k for k, v in got.items() if v == base_says}
    check('%d changes of %s: those not refused' % (len(got), title), sorted(passed), sorted(free))
    keys_ = {p for p, _ in walk(d) if p}
    check('fields and entries: %d, each with a refusing case' % len(keys_), sorted(p for p in keys_ if not any(q == p and v != base_says for (_, q), v in got.items())), [])
    check('ended otherwise than with a word of this package', sorted({v for v in got.values() if v[:1].isupper()}), [])

# ------------------------------------------------------------------------------------------------ values that are well formed and wrong
print('\n==== well formed, but not the value of this read')
S = SEEDS
gone = str(T / 'base' / 'none')
table = [
    ('kind', 'OTHER', 'kind'), ('version', 2, 'kind'), ('version', 1.0, 'kind'), ('version', True, 'kind'), ('mode', 'dry', 'mode'), ('mode', 'real', 'keys'), ('status', 'USED', 'status'),
    ('attempt', 2, 'status'), ('attempt', True, 'status'), ('run', 'a/b', 'run'), ('run', '..', 'run'), ('run', 5, 'run'), ('host', 'other', 'host'), ('uid', 5, 'host'),
    ('interpreter/path', gone, 'interpreter'), ('interpreter/sha256', other, 'interpreter'), ('interpreter/python', '3.10.22', 'interpreter'), ('interpreter/numpy', '2.2.6', 'interpreter'),
    ('valid_from_ns', base['expires_ns'], 'period'), ('valid_from_ns', 0, 'period'), ('valid_from_ns', 1.5, 'period'), ('expires_ns', '5', 'period'),
    ('root', 'relative/root', 'path_form'), ('root', str(T / 'base' / 'x' / '..' / 'y'), 'path_form'), ('root', gone + '/below', 'folder_absent'), ('root', str(T / 'elsewhere'), 'outside_rehearsal'),
    ('spare_root', 'nothing', 'path_form'), ('spare_root', gone, 'folder_absent'), ('spare_root', str(T), 'outside_rehearsal'),
    ('seeds', [20261007, 20261006, 20261008], 'seeds'), ('seeds', [20261006, 20261007], 'seeds'), ('seeds', SEEDS, 'seeds'), ('counts', [25, 1000], 'counts'), ('counts', [25, 1000, -1], 'counts'),
    ('counts', [25, 1000, 700.0], 'counts'), ('code_root', str(T), 'code_root'), ('code/parent.py', other, 'code_digest'), ('code/sub/one.py', other, 'code_digest'), ('code/new.py', other, 'code_files'),
    ('registration/page/path', gone, 'file_absent'), ('registration/page/sha256', other, 'file_digest'), ('registration/page', base['science_lock'], 'registration_page'),
    ('registration/signature/path', gone, 'file_absent'), ('registration/signature/sha256', other, 'file_digest'), ('registration/signature', base['science_lock'], 'registration_signature'),
    ('registration/signed_by', 5, 'registration'), ('science_lock/path', gone, 'file_absent'), ('science_lock/sha256', other, 'file_digest'), ('owner_ruling/path', gone, 'file_absent'),
    ('owner_ruling/sha256', other, 'file_digest'), ('access_log/path', 'relative.md', 'path_form'), ('access_log/instruction', 5, 'access_log'),
    ('order_control', lambda x: x[:-1], 'order_control'), ('order_control', lambda x: '> ' + x, 'order_control'), ('order_control', lambda x: x.replace('先正式、后证书', '先证书、后正式'), 'order_control'),
    ('conditions', lambda x: x[:4], 'conditions'), ('conditions', lambda x: x[::-1], 'conditions'), ('conditions/2', lambda x: x.replace('0 是全收', '1 是全收'), 'conditions'),
    ('disclosures/20261007/exception', '07A', 'disclosures'), ('disclosures/20261007/C_exit', 0, 'disclosures'), ('disclosures/20261007/C_exit', True, 'disclosures'),
    ('disclosures/20261007/C_original_readback', True, 'disclosures'), ('disclosures/20261008/exception', '07B', 'disclosures'), ('disclosures/20261008/original_exit', 0, 'disclosures'),
    ('science/tolerance', [1e-8], 'science'), ('science/tolerance', [1e-8, -1e-9], 'science'), ('science/tolerance', ['1e-8', 1e-9], 'science'), ('science/tolerance', [True, 1e-9], 'science'),
    ('science/tolerance', [0, 0], 'accepted'), ('science/cv_rule', 'other', 'science'), ('science/cv_rule', 'last_two_valid', 'science'), ('science/annotation_absent', 'none', 'science'),
    ('science/annotation_absent', 'empty_set', 'science'), ('inputs/input/path', gone, 'file_absent'), ('inputs/input/sha256', other, 'file_digest'), ('inputs/selection/sha256', other, 'file_digest'),
    ('inputs/stage/sha256', other, 'file_digest'), ('inputs/npz_root', gone, 'folder_absent'), ('inputs/npz_root', base['inputs']['input']['path'], 'folder_absent'),
    ('inputs/npz_root', str(T), 'outside_rehearsal'), ('inputs/input/path', str(path.parents[2] / 'LOOSE.json'), 'outside_rehearsal'), ('poll_seconds', 0, 'poll_seconds'), ('poll_seconds', '1', 'poll_seconds'), ('poll_seconds', 5, 'accepted')]
for s in S:
    for arm, receipt in r.ARMS.items():
        table += [('ledgers/%s/%s/root' % (s, arm), gone, 'file_absent'), ('ledgers/%s/%s/root' % (s, arm), str(T), 'outside_rehearsal'),
                  ('ledgers/%s/%s/pins/LEDGER.jsonl' % (s, arm), other, 'file_digest'), ('ledgers/%s/%s/pins/HEADER.json' % (s, arm), other, 'file_digest'),
                  ('ledgers/%s/%s/pins/RUN_IDENTITY.json' % (s, arm), other, 'file_digest'), ('ledgers/%s/%s/pins/NEW.json' % (s, arm), other, 'file_absent'),
                  ('ledgers/%s/%s/pins/..' % (s, arm), other, 'pins'), ('ledgers/%s/%s/%s' % (s, arm, receipt), 'accepted', 'no_digest')]
    table += [('ledgers/%s/C/pins/READBACK.json' % s, other, 'readback' if s == '20261007' else 'file_digest')]
    table += [('ledgers/%s/checkpoint_sha256' % s, other[:-1], 'no_digest'), ('tables/%s/fit/sha256' % s, other, 'file_digest'), ('tables/%s/fit/path' % s, gone, 'file_absent'), ('tables/%s/kind' % s, 'real', 'tables'),
              ('labels/seeds/%s/truth/sha256' % s, 'x', 'no_digest'), ('labels/seeds/%s/truth/path' % s, 'x.npz', 'path_form'), ('labels/seeds/%s/annotations/sha256' % s, 'a' * 64, 'no_digest'),
              ('labels/seeds/%s/annotations/path' % s, str(T / 'labels.json'), 'outside_rehearsal')]
table += [('labels/kind', 'womd', 'labels'), ('rehearsal/root', gone, 'outside_rehearsal'), ('rehearsal/root', 'x', 'path_form'), ('rehearsal/files', 'memory', 'rehearsal'), ('rehearsal/module', 'some', 'pair_keys'),
          ('rehearsal/module', dict(path=gone, sha256=other), 'file_absent'), ('rehearsal/module', dict(base['science_lock'], sha256=other), 'file_digest'),
          ('rehearsal/module', base['science_lock'], 'accepted'), ('rehearsal/args', dict(faults={}, generated='none'), 'accepted'), ('rehearsal/args', dict(faults=None), 'null'), ('rehearsal/args', [1], 'rehearsal')]
steps = lambda t: tuple(int(k) if t.startswith('conditions') and k.isdigit() else k for k in (t.split('/', 1) if t.startswith('code/') else t.split('/')))
for place, value, expected in table:
    check('%s = %s' % (place, 'changed text' if callable(value) else repr(value)[:80]), ask(but(base, steps(place), value)), expected)
form = [(('ledgers', S[0], 'checkpoint_sha256'), other), (('ledgers', S[0], 'F', 'receipt'), other), (('ledgers', S[0], 'O', 'closed'), other), (('labels', 'seeds', S[0], 'truth', 'sha256'), other),
        (('access_log', 'path'), gone), (('registration', 'signed_by'), 'somebody else'), (('run',), 'other')]
check('checked for form only: another well-formed value of these passes', [ask(but(base, *x)) for x in form], ['accepted'] * len(form))
for mark in ('TBD', '待填', '待签', '<name>', 'x TO_BE_FILLED y'):
    check('the mark %s inside a text' % mark, ask(but(base, ('registration', 'signed_by'), mark)), 'open_field')

# ------------------------------------------------------------------------------------------------ the running process
print('\n==== time, code folder, interpreter')
a, b = base['valid_from_ns'], base['expires_ns']
check('one ns before, first ns, last ns, one after, none given, text', [ask(base, now_ns=x) for x in (a - 1, a, b - 1, b, None, str(a))], ['not_valid_now', 'accepted', 'accepted', 'not_valid_now', 'not_valid_now', 'not_valid_now'])
check('host, user, interpreter, code folder of the process', [ask(base, **x) for x in (dict(host='x'), dict(uid=7), dict(interpreter=Path(gone)), dict(code_root=T))], ['host', 'host', 'interpreter', 'code_root'])

# ------------------------------------------------------------------------------------------------ files
print('\n==== files on disk')
named = [('page', ('registration', 'page')), ('signature', ('registration', 'signature')), ('lock', ('science_lock',)), ('ruling', ('owner_ruling',)), ('input', ('inputs', 'input')), ('selection', ('inputs', 'selection')),
         ('stage', ('inputs', 'stage')), ('table', ('tables', S[1], 'fit'))]
some = [(k, Path(at(base, p)['path'])) for k, p in named] + [('header', Path(base['ledgers'][S[1]]['C']['root']) / 'HEADER.json'), ('readback', Path(base['ledgers'][S[2]]['O_CERT']['root']) / 'READBACK.json'),
                                                             ('code', Path(base['code_root']) / 'sub/deep/two.txt')]
for k, p in some:
    was = p.read_bytes()
    p.write_bytes(was + b' ')
    changed = ask(base)
    p.write_bytes(was)
    p.rename(p.with_suffix('.moved') if k != 'code' else T / 'moved')
    count, hashed = [], r.hashed
    r.hashed = lambda x: count.append(x) or hashed(x)
    absent = ask(base)
    r.hashed = hashed
    (p.with_suffix('.moved') if k != 'code' else T / 'moved').rename(p)
    check('%s: one byte more; not there, and no file hashed before that was seen; put back' % k, (changed, absent, len(count), ask(base)),
          ('code_digest', 'code_files', 0, 'accepted') if k == 'code' else ('file_digest', 'file_absent', 0, 'accepted'))
if os.name == 'nt':
    import _winapi
    _winapi.CreateJunction(str(T / 'base' / 'data' / 'inputs'), str(T / 'base' / 'linked'))
    check('an input reached through a link', ask(but(base, ('inputs', 'input', 'path'), str(T / 'base' / 'linked' / 'input'))), 'file_absent')
code = Path(base['code_root'])
for name, make in (('a file more', lambda: (code / 'sub' / 'x.py').write_bytes(b'')), ('__pycache__', lambda: (code / '__pycache__').mkdir()), ('an empty folder', lambda: (code / 'more').mkdir())):
    make()
    extra = {'a file more': code / 'sub' / 'x.py', '__pycache__': code / '__pycache__', 'an empty folder': code / 'more'}[name]
    got = ask(base)
    extra.rename(T / ('taken_' + extra.name))
    check('code folder with %s, and again without' % name, (got, ask(base)), ('code_files', 'accepted'))
(code / '__pycache__').mkdir()
check('manifest() of a folder with __pycache__', word(r.manifest, code), 'code_files')
(code / '__pycache__').rename(T / 'taken_again')
check('manifest() = the digests of the files', r.manifest(code), {p.relative_to(code).as_posix(): sha(p.read_bytes()) for p in code.rglob('*') if p.is_file()})


def page(text, sign=None):
    """The registration page with this text and its own right digest, and a signature that names it unless sign says otherwise."""
    x = issue41.new(T / 'pages')
    p = written(x / 'PAGE.md', text)
    return dict(page=p, signature=written(x / 'SIGNATURE.md', sign or 'signed: ' + p['sha256']), signed_by='made up')


one, two = (base['code'][k] for k in r.BOUND)
for name, reg, expected in (('both programs', page(one + ' ' + two), 'accepted'), ('no projection39', page(two), 'registration_page'), ('no endpoint40', page(one), 'registration_page'),
                            ('an older endpoint', page(one + ' ' + other), 'registration_page'), ('signature of another page', page(one + two, 'signed: ' + other), 'registration_signature')):
    check('registration page with ' + name, ask(dict(base, registration=reg)), expected)
for name, make, expected in (('of this release', lambda x, h: (x / 'admin' / 'RELEASE.json').write_bytes(wire(d)), 'accepted'), ('of another release', lambda x, h: (x / 'admin' / 'RELEASE.json').write_bytes(b'{}\n'), 'root_in_use'),
                             ('without a release', lambda x, h: None, 'root_in_use')):
    d = dict(base, root=str(T / 'base' / ('root ' + name)))
    before = ask(d)
    (Path(d['root']) / 'admin').mkdir(parents=True)
    make(Path(d['root']), None)
    check('root that is there, %s' % name, (before, ask(d)), ('accepted', expected))

# ------------------------------------------------------------------------------------------------ labels, generated files, template, texts
print('\n==== labels, generated files, template, texts')
check('the label files of these documents do not exist, nobody noticed', [Path(v['path']).exists() for a in base['labels']['seeds'].values() for v in a.values()], [False] * 6)
label = {str(Path(v['path'])) for a in base['labels']['seeds'].values() for v in a.values()}
for p in label:
    written(Path(p), 'made-up labels')
touched, watching = [], [False]
sys.addaudithook(lambda event, a: touched.append((event, a[0])) if watching[0] and a and str(a[0]) in label else None)
saved = {k: getattr(os, k) for k in ('stat', 'lstat')}
for k, f in saved.items():
    setattr(os, k, lambda p, *a, k=k, f=f, **m: (touched.append((k, p)) if str(p) in label else None, f(p, *a, **m))[1])
watching[0] = True
said = ask(base)
watching[0] = False
quiet = list(touched)
watching[0] = True
Path(sorted(label)[0]).stat()
Path(sorted(label)[0]).read_bytes()
watching[0] = False
for k, f in saved.items():
    setattr(os, k, f)
check('now they exist: check() neither opens nor asks for them, while the same watch sees one stat and one open', (said, quiet, sorted({x for x, _ in touched})), ('accepted', [], ['open', 'stat']))
g = copy.deepcopy(base)
for k in ('input', 'selection', 'stage'):
    g['inputs'][k]['path'] = str(T / 'base' / 'generated' / k)
g['rehearsal'] = dict(g['rehearsal'], files='generated', module=base['science_lock'], args=dict(n=5858))
check('generated: input files need not be there', ask(g), 'accepted')
check('the same with files on disk; without a module; outside the rehearsal root', [ask(but(g, ('rehearsal', 'files'), 'disk')), ask(but(g, ('rehearsal', 'module'), 'none')), ask(but(g, ('inputs', 'input', 'path'), str(T / 'x')))],
      ['file_absent', 'rehearsal', 'outside_rehearsal'])
t = r.TEMPLATE()
check('the template has the keys of a real release', set(t), r.KEYS)
check('and is refused', ask(t, code_root=T), 'open_field')
opened = [p for p, x in walk(t) if x == r.OPEN]
HERE.update(host=r.HOST, uid=r.UID)
r.POSIX = True
print('     open fields of the template: %d' % len(opened))
filled = [p for p in opened if p[0] not in ('code', 'labels') and ask(but(real, p, r.OPEN)) != 'open_field']
check('one of them left open in a document that is otherwise complete', filled, [])
r.POSIX = posix
HERE.update(actual)
q = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(Q / 'code/release41.py'), 'template'], capture_output=True, timeout=100)
check('release41.py template', (q.returncode, q.stdout == wire(t), q.stderr), (0, True, b''))
q = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(Q / 'code/release41.py'), 'check'], capture_output=True, timeout=100)
check('any other word', (q.returncode, q.stdout), (1, b''))
T5 = Q.parents[3]
line = (T5 / 'cl1177_nine_excluded_windows_closed_and_mtr_read_release_text/RULING_CL1177_NINE_WINDOWS_CLOSED_AND_MTR_DUAL_SCORING_TEXT.md').read_bytes().decode().split('\n')[30]
check('order_control = line 31 of the ruling, %d characters' % len(line), '> ' + r.ORDER_CONTROL == line, True)
source = (Q.parent / 'first_read_fields/DELIVERY_FIRST_READ_SUPP02_REPLY03_SUPP04_SUPP05_SUPP06_MTR_20261223.md').read_bytes()
lines = [x.replace('check_records40.py', 'check_records42.py').replace('check_extra40.py', 'check_extra42.py') for x in source.decode().split('\n')[55:60]]
check('conditions = lines 56 to 60 of the delivery c29eb015, the names of two programs changed', (sha(source)[:8], r.CONDITIONS == lines, [i for i, x in enumerate(lines) if x != source.decode().split('\n')[55 + i]]), ('c29eb015', True, [2, 3]))

# ------------------------------------------------------------------------------------------------ issue()
print('\n==== issue41')
p, h, d = new('again', run='other', counts=lambda x: [x[0], 5, 5], poll_seconds=issue41.DROP)
check('issue(): a value, a function, DROP', (d['run'], d['counts'], 'poll_seconds' in d, word(r.check, p, h, **arguments(d, code_root=(T / 'again' / 'code').resolve()))), ('other', [25, 5, 5], False, 'keys'))
p2, h2 = issue41.issue(T / 'again', T / 'again' / 'code', parts(T / 'again'))
check('issue(): a second one in the same folder stands beside the first', (p2.parent.name, p.parent.name, word(r.check, p2, h2, **arguments(d, code_root=(T / 'again' / 'code').resolve()))), ('issue_02', 'issue_01', 'accepted'))
if len(sys.argv) > 2:
    x = json.loads(Path(sys.argv[2]).read_bytes())['parts']
    p, h = issue41.issue(T / 'with_makeup', Q / 'code', x)
    d = json.loads(p.read_bytes())
    check('with the entries of makeup41 and the real code folder (%d files)' % len(d['code']), word(r.check, p, h, **arguments(d, code_root=(Q / 'code').resolve())), 'accepted')
    q = [subprocess.run([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(p), x, 'check'], capture_output=True, timeout=110) for x in (h, other)]
    said = [json.loads(x.stdout.splitlines()[-1]) for x in q]
    check('the same through parent41.py check, with its digest and with another', [(x.returncode, y['state'], y.get('category')) for x, y in zip(q, said)], [(0, 'accepted', None), (10, 'refused', 'digest')])
end()
