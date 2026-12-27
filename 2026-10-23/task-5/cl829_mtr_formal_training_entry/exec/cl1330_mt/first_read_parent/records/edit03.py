from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'rehearsal/run41.py'
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
sub("    check('one joint folder, its eight members, accepted', (len(j), len(list(Path(j[0]['folder']).iterdir())), j[0]['acceptance'] in joint), (1, 8, True))",
    "    # mtr_parent29.close() writes no main table and no supplement when no seed passed\n"
    "    check('one joint folder, its members, accepted', (len(j), len(list(Path(j[0]['folder']).iterdir())), j[0]['acceptance'] in joint), (1, 8 if 'p' in gates else 6, True))")
sub("""if __name__ == '__main__':
""", """def made(base, name, parts, **changes):
    here = base / name
    here.mkdir(exist_ok=True)
    changes.setdefault('root', str(here / 'root'))
    return here, issue41.issue(here / 'issue', Q / 'code', parts, run=name, **changes)


def attempts(base, name):
    k = 1
    while (base / ('%s_%02d' % (name, k))).exists():
        k += 1
    return '%s_%02d' % (name, k)


def refuse(base):
    \"\"\"Releases that must not start anything, given to the entry itself. Each differs from a good one in one place.\"\"\"
    print('== refuse', flush=True)
    parts = data(base, 'ppp')
    home = base / attempts(base, 'refuse')
    home.mkdir()

    def case(label, category, step='all', release=None, sha=None, left=False, **changes):
        name = '%s/%02d' % (home.name, sum(1 for _ in home.iterdir()))
        here = base / name
        here.mkdir()
        if release is None:
            release, good = issue41.issue(here / 'issue', Q / 'code', parts, run='refuse', root=str(here / 'root'), **changes)
            sha = sha or good
        rc, said, err = call(release, sha, step)
        check(label, (rc, said[-1].get('category') if said else err[-200:], (here / 'root').exists()), (10, category, left) if category else (0, None, left))
        return here / 'root'
    case('the good one passes the check and writes nothing', None, step='check')
    case('another digest on the command line', 'digest', sha='ab' * 32)
    case('valid only later', 'not_valid_now', valid_from_ns=time.time_ns() + 10 ** 13, expires_ns=time.time_ns() + 10 ** 14)
    case('no longer valid', 'not_valid_now', valid_from_ns=1, expires_ns=2)
    case('another host', 'host', host='elsewhere')
    case('a tolerance left open', 'open_field', science=dict(tolerance=['TO_BE_FILLED', 1e-9], cv_rule='last_two_valid', annotation_absent='empty_set'))
    case('one word of the conditions changed', 'conditions', conditions=lambda c: [c[0].replace('不能', '可以')] + c[1:])
    case('one word of the order paragraph changed', 'order_control', order_control=lambda x: x.replace('双算', '单算'))
    case('no disclosure of 08B', 'disclosures', disclosures=lambda x: {'20261007': x['20261007']})
    case('a code digest changed', 'code_digest', code=lambda x: dict(x, **{'staged_r10.py': 'cd' * 32}))
    case('a code file missing in the list', 'code_files', code=lambda x: {k: v for k, v in x.items() if k != 'store41.py'})
    case('the registration page without its digest', 'no_digest', registration=lambda x: dict(x, page=dict(x['page'], sha256='none yet')))
    case('no source is attached: real mode', None if False else 'keys', mode='real')
    case('real mode, all fields of a real release', 'host', mode='real', rehearsal=issue41.DROP)
    here = home / 'template'
    here.mkdir()
    path, sha = issue41.save(here, issue41.release41.TEMPLATE())
    rc, said, _ = call(path, sha, 'all')
    check('the empty template', (rc, said[-1]['category'], [x.name for x in here.iterdir()]), (10, 'open_field', ['RELEASE.json']))
    import shutil
    for label, seed, arm, what, category in (('one byte of one shard of the last seed', '20261008', 'C', 'shard', 'file_digest'),
                                             ('one byte of the ledger list of the last seed', '20261008', 'O', 'LEDGER.jsonl', 'file_digest')):
        old = Path(parts['ledgers'][seed][arm]['root'])
        new = home / ('copy_%s_%s' % (seed, arm))
        shutil.copytree(old, new)
        p = sorted((new / 'w').iterdir())[-1] if what == 'shard' else new / what
        b = bytearray(p.read_bytes())
        b[len(b) // 2] ^= 1
        p.write_bytes(bytes(b))
        changed = json.loads(json.dumps(parts['ledgers']))
        changed[seed][arm]['root'] = str(new)
        here = home / ('damaged_' + arm)
        here.mkdir()
        release, sha = issue41.issue(here / 'issue', Q / 'code', parts, run='refuse', root=str(here / 'root'), ledgers=changed)
        rc, said, _ = call(release, sha, 'all')
        admin = here / 'root/admin'
        words = [json.loads(x)['category'] for p in admin.glob('prelabel*.out') for x in p.read_text().splitlines() if 'category' in x] if admin.exists() else [said[-1]['category']]
        check(label + ': no seed is started, no access record', (rc, words, len(list(admin.glob('ACCESS*'))) + len(list(admin.glob('START_2026*')))), (10, [category], 0))


def parents(base):
    \"\"\"Two parents, and a parent that dies while a seed is computing.\"\"\"
    print('== parents', flush=True)
    parts = data(base, 'ppp')
    here = base / attempts(base, 'parents')
    here.mkdir()
    release, sha = issue41.issue(here / 'issue', Q / 'code', parts, run='parents', root=str(here / 'root'))
    admin = here / 'root/admin'

    def until(name, seconds=60):
        t = time.time()
        while not (admin / name).exists():
            need = time.time() - t < seconds
            assert need, name
            time.sleep(.05)
    p = entry(release, sha, 'all')
    until('ACCESS_20261006.jsonl')
    rc, said, _ = call(release, sha, 'all')
    check('the same line while the first is running', (rc, said[-1]['category'], p.poll()), (10, 'another_parent_is_running', None))
    p.kill()                                             # this driver's own parent; the seed goes on alone
    p.communicate()
    rc, said, _ = call(release, sha, 'all')
    check('parent dead, seed computing: not started again', (rc, said[-1]['category'], len(list(admin.glob('START_20261006*')))), (10, 'attempt_consumed', 1))
    until('HANDED_20261006.json')
    rc, said, _ = call(release, sha, 'all')
    check('once the seed has handed over, the same line goes on with the next', (rc, [(x['step'], x['state']) for x in said][:2], [len(list(admin.glob('START_%s*' % s))) for s in SEEDS]),
          (0, [('prelabel', 'already done'), ('20261006', 'already done')], [1, 1, 1]))


if __name__ == '__main__':
""")
sub("    for name in sys.argv[2:]:\n        scenario(base, name)\n", "    for name in sys.argv[2:]:\n        dict(refuse=refuse, parents=parents).get(name, lambda b: scenario(b, name))(base)\n")
t = t.replace("None if False else 'keys'", "'keys'")
# the unused helper
a, b = t.index('def made(base'), t.index('def attempts(base')
t = t[:a] + t[b:]
p.write_text(t, 'utf-8', newline='\n')
print('ok')
