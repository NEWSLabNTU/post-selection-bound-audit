set -u
# Read-only closing check (research 11). Administrative records only.
date -Is
echo "== a04, known failed and locked"
/usr/bin/python3 -IBS - /home/thsxw/KEYAN10_HP07_A04_ORDER29 /home/thsxw/cl131/cl1005_multiobj/heldout HP07-a04 pair1303_a04 <<'K11EOF'
"""Read-only closing check of HP07-a05 on 241 (research 11). Administrative records only: no index, no event
content, no restricted summary is opened. One answer out of four:
  RUNNING         the dispatch parent has not ended
  CLOSED_OK       all seven registry records chain, state ACCOUNTED_ONLY, settled written, guest exit 0
  LOCKED_FAILED   ended without a close; the lock and every record stay as they are
  INCONSISTENT    anything else; nothing may follow until it is explained
Usage (through ssh): python3 -IBS close05_body.py <order dir> <heldout base> <run name> <pair folder name>
"""
import hashlib, json, os, stat, sys, time
from pathlib import Path

ORDER = ('P', 'PA', 'CL253', 'origin', 'outer', 'durable', 'close')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def have(p):
    try:
        s = p.lstat()
    except FileNotFoundError:
        return False
    if s.st_uid != os.getuid() or p.resolve(strict=True) != p:
        raise ValueError('owner or link ' + p.name)
    return True


def get(p):
    s = p.lstat()
    if not (have(p) and stat.S_ISREG(s.st_mode) and s.st_size < 1 << 20):
        raise ValueError('file ' + p.name)
    return p.read_bytes()


def chain(folder, run):
    """Returns (names present, digests, problems)."""
    names = sorted(os.listdir(folder))
    here = [k for k in ORDER if have(folder / k)]
    bad = []
    if set(names) != set(here) or here != list(ORDER[:len(here)]):
        bad.append('record set %s' % names)
    prev, ident, pins, rec = None, None, {}, {}
    for k in here:
        raw = get(folder / k)
        if stat.S_IMODE((folder / k).lstat().st_mode) != 0o400:
            bad.append(k + ' mode')
        role, identity, before, fields = json.loads(raw)
        pins[k], rec[k] = sha(raw), fields
        if role != k:
            bad.append(k + ' role')
        if ident is None:
            ident, prev = identity, identity['release']
        if identity != ident or before != prev:
            bad.append(k + ' link')
        prev = pins[k]
    if 'durable' in rec:
        if rec['durable'].get('proofs') != {k: pins[k] for k in ORDER[:5]}:
            bad.append('durable proofs')
        pending = {rec['durable']['pending_sha'], rec['CL253']['pending_sha'], rec['origin']['pending_sha'], rec['outer']['proof']}
        if len(pending) != 1:
            bad.append('pending digest')
    if 'close' in rec:
        c = rec['close']
        if not (c['run'] == run and c['state'] == 'ACCOUNTED_ONLY' and c['retry'] is False and c['pending'] == rec['durable']['pending_sha']):
            bad.append('close fields')
    return here, pins, bad


def judge(d, b, run, pair):
    r = b / pair / run
    out = dict(order=sha(get(d / 'order')) if have(d / 'order') else None)
    ended = have(d / 'outer.exit')
    if not ended:
        return 'RUNNING', out
    out['parent_exit'] = get(d / 'outer.exit').decode().strip()
    g = b / pair / (run + '.exit')
    out['guest_exit'] = json.loads(get(g))[3] if have(g) else None
    out['guest_proof'] = json.loads(get(g))[4] if have(g) else None
    out['slot_equals_order'] = have(b / (run + '.slot24')) and get(b / (run + '.slot24')) == get(d / 'order')
    here, pins, bad = chain(b / (run + '.coord'), run) if have(b / (run + '.coord')) else ([], {}, ['no registry'])
    out.update(records=here, pins=pins, problems=bad)
    out['marks'] = {k: have(r / k) for k in ('intent', 'first.fd', 'cpu.closed', 'stop', 'admin.closed', 'pending.pc')}
    out['leases'] = [[have(b / pair / ('%s.%s%d%s' % (run, k, s, t))) for k, t in (('lease', ''), ('claim', ''), ('gpu', '_0'), ('gpu', '_1'))]
                     for s in (20261006, 20261007, 20261008)]
    out['settled'] = json.loads(get(d / 'settled')) if have(d / 'settled') else None
    good = (out['parent_exit'].split()[0] == '0' and out['guest_exit'] == 0 and here == list(ORDER) and not bad and out['settled'] is not None
            and not out['marks']['stop'] and all(out['marks'][k] for k in ('cpu.closed', 'admin.closed', 'pending.pc'))
            and out['slot_equals_order'] and all(all(x) for x in out['leases']))
    if good and have(r / 'pending.pc'):
        # digest of the administrative pending record, the value the outer exit and the registry both carry
        good = sha(get(r / 'pending.pc')) == out['guest_proof'] == json.loads(get(b / (run + '.coord') / 'close'))[3]['pending']
        out['pending_matches'] = good
        # custody returns sha256 of the close record as the settling pin (accept24_split.py line 41)
        good = good and out['settled']['close'] == pins['close']
    if good:
        return 'CLOSED_OK', out
    if out['parent_exit'].split()[0] != '0' and out['settled'] is None and 'close' not in here and not bad:
        return 'LOCKED_FAILED', out
    return 'INCONSISTENT', out


def host(run):
    own = []
    for p in Path('/proc').iterdir():
        if p.name.isdigit():
            try:
                if p.stat().st_uid == os.getuid():
                    c = (p / 'cmdline').read_bytes().replace(b'\0', b' ').decode('utf-8', 'replace')
                    if ('HP07_A05' in c or 'HP07-a05' in c or 'pair1303_a05' in c or '/heldout/' in c) and 'close05' not in c and int(p.name) != os.getpid():
                        own.append(int(p.name))
            except OSError:
                pass
    m = {k: int(v.split()[0]) * 1024 for k, v in (l.split(':', 1) for l in Path('/proc/meminfo').read_text().splitlines())}
    print('processes of this run left:', sorted(own), '| MemAvailable GiB %.2f' % (m['MemAvailable'] / 2**30), '| load', Path('/proc/loadavg').read_text().split()[:3])


if __name__ == '__main__':
    d, b, run, pair = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4]
    state, out = judge(d, b, run, pair)
    for k, v in out.items():
        print(k, json.dumps(v))
    host(run)
    print(time.strftime('%Y-%m-%dT%H:%M:%S%z'), 'STATE', run, state)

K11EOF
echo "== a05, now"
/usr/bin/python3 -IBS - /home/thsxw/KEYAN11_HP07_A05_ORDER29 /home/thsxw/cl131/cl1005_multiobj/heldout HP07-a05 pair1303_a05 <<'K11EOF'
"""Read-only closing check of HP07-a05 on 241 (research 11). Administrative records only: no index, no event
content, no restricted summary is opened. One answer out of four:
  RUNNING         the dispatch parent has not ended
  CLOSED_OK       all seven registry records chain, state ACCOUNTED_ONLY, settled written, guest exit 0
  LOCKED_FAILED   ended without a close; the lock and every record stay as they are
  INCONSISTENT    anything else; nothing may follow until it is explained
Usage (through ssh): python3 -IBS close05_body.py <order dir> <heldout base> <run name> <pair folder name>
"""
import hashlib, json, os, stat, sys, time
from pathlib import Path

ORDER = ('P', 'PA', 'CL253', 'origin', 'outer', 'durable', 'close')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def have(p):
    try:
        s = p.lstat()
    except FileNotFoundError:
        return False
    if s.st_uid != os.getuid() or p.resolve(strict=True) != p:
        raise ValueError('owner or link ' + p.name)
    return True


def get(p):
    s = p.lstat()
    if not (have(p) and stat.S_ISREG(s.st_mode) and s.st_size < 1 << 20):
        raise ValueError('file ' + p.name)
    return p.read_bytes()


def chain(folder, run):
    """Returns (names present, digests, problems)."""
    names = sorted(os.listdir(folder))
    here = [k for k in ORDER if have(folder / k)]
    bad = []
    if set(names) != set(here) or here != list(ORDER[:len(here)]):
        bad.append('record set %s' % names)
    prev, ident, pins, rec = None, None, {}, {}
    for k in here:
        raw = get(folder / k)
        if stat.S_IMODE((folder / k).lstat().st_mode) != 0o400:
            bad.append(k + ' mode')
        role, identity, before, fields = json.loads(raw)
        pins[k], rec[k] = sha(raw), fields
        if role != k:
            bad.append(k + ' role')
        if ident is None:
            ident, prev = identity, identity['release']
        if identity != ident or before != prev:
            bad.append(k + ' link')
        prev = pins[k]
    if 'durable' in rec:
        if rec['durable'].get('proofs') != {k: pins[k] for k in ORDER[:5]}:
            bad.append('durable proofs')
        pending = {rec['durable']['pending_sha'], rec['CL253']['pending_sha'], rec['origin']['pending_sha'], rec['outer']['proof']}
        if len(pending) != 1:
            bad.append('pending digest')
    if 'close' in rec:
        c = rec['close']
        if not (c['run'] == run and c['state'] == 'ACCOUNTED_ONLY' and c['retry'] is False and c['pending'] == rec['durable']['pending_sha']):
            bad.append('close fields')
    return here, pins, bad


def judge(d, b, run, pair):
    r = b / pair / run
    out = dict(order=sha(get(d / 'order')) if have(d / 'order') else None)
    ended = have(d / 'outer.exit')
    if not ended:
        return 'RUNNING', out
    out['parent_exit'] = get(d / 'outer.exit').decode().strip()
    g = b / pair / (run + '.exit')
    out['guest_exit'] = json.loads(get(g))[3] if have(g) else None
    out['guest_proof'] = json.loads(get(g))[4] if have(g) else None
    out['slot_equals_order'] = have(b / (run + '.slot24')) and get(b / (run + '.slot24')) == get(d / 'order')
    here, pins, bad = chain(b / (run + '.coord'), run) if have(b / (run + '.coord')) else ([], {}, ['no registry'])
    out.update(records=here, pins=pins, problems=bad)
    out['marks'] = {k: have(r / k) for k in ('intent', 'first.fd', 'cpu.closed', 'stop', 'admin.closed', 'pending.pc')}
    out['leases'] = [[have(b / pair / ('%s.%s%d%s' % (run, k, s, t))) for k, t in (('lease', ''), ('claim', ''), ('gpu', '_0'), ('gpu', '_1'))]
                     for s in (20261006, 20261007, 20261008)]
    out['settled'] = json.loads(get(d / 'settled')) if have(d / 'settled') else None
    good = (out['parent_exit'].split()[0] == '0' and out['guest_exit'] == 0 and here == list(ORDER) and not bad and out['settled'] is not None
            and not out['marks']['stop'] and all(out['marks'][k] for k in ('cpu.closed', 'admin.closed', 'pending.pc'))
            and out['slot_equals_order'] and all(all(x) for x in out['leases']))
    if good and have(r / 'pending.pc'):
        # digest of the administrative pending record, the value the outer exit and the registry both carry
        good = sha(get(r / 'pending.pc')) == out['guest_proof'] == json.loads(get(b / (run + '.coord') / 'close'))[3]['pending']
        out['pending_matches'] = good
        # custody returns sha256 of the close record as the settling pin (accept24_split.py line 41)
        good = good and out['settled']['close'] == pins['close']
    if good:
        return 'CLOSED_OK', out
    if out['parent_exit'].split()[0] != '0' and out['settled'] is None and 'close' not in here and not bad:
        return 'LOCKED_FAILED', out
    return 'INCONSISTENT', out


def host(run):
    own = []
    for p in Path('/proc').iterdir():
        if p.name.isdigit():
            try:
                if p.stat().st_uid == os.getuid():
                    c = (p / 'cmdline').read_bytes().replace(b'\0', b' ').decode('utf-8', 'replace')
                    if ('HP07_A05' in c or 'HP07-a05' in c or 'pair1303_a05' in c or '/heldout/' in c) and 'close05' not in c and int(p.name) != os.getpid():
                        own.append(int(p.name))
            except OSError:
                pass
    m = {k: int(v.split()[0]) * 1024 for k, v in (l.split(':', 1) for l in Path('/proc/meminfo').read_text().splitlines())}
    print('processes of this run left:', sorted(own), '| MemAvailable GiB %.2f' % (m['MemAvailable'] / 2**30), '| load', Path('/proc/loadavg').read_text().split()[:3])


if __name__ == '__main__':
    d, b, run, pair = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4]
    state, out = judge(d, b, run, pair)
    for k, v in out.items():
        print(k, json.dumps(v))
    host(run)
    print(time.strftime('%Y-%m-%dT%H:%M:%S%z'), 'STATE', run, state)

K11EOF
echo "== synthetic states in a new folder of my own"
umask 077
D=/home/thsxw/k11_k6_a03/close_test_01
mkdir "$D"
cat > "$D/body.py" <<'K11EOF'
"""Read-only closing check of HP07-a05 on 241 (research 11). Administrative records only: no index, no event
content, no restricted summary is opened. One answer out of four:
  RUNNING         the dispatch parent has not ended
  CLOSED_OK       all seven registry records chain, state ACCOUNTED_ONLY, settled written, guest exit 0
  LOCKED_FAILED   ended without a close; the lock and every record stay as they are
  INCONSISTENT    anything else; nothing may follow until it is explained
Usage (through ssh): python3 -IBS close05_body.py <order dir> <heldout base> <run name> <pair folder name>
"""
import hashlib, json, os, stat, sys, time
from pathlib import Path

ORDER = ('P', 'PA', 'CL253', 'origin', 'outer', 'durable', 'close')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def have(p):
    try:
        s = p.lstat()
    except FileNotFoundError:
        return False
    if s.st_uid != os.getuid() or p.resolve(strict=True) != p:
        raise ValueError('owner or link ' + p.name)
    return True


def get(p):
    s = p.lstat()
    if not (have(p) and stat.S_ISREG(s.st_mode) and s.st_size < 1 << 20):
        raise ValueError('file ' + p.name)
    return p.read_bytes()


def chain(folder, run):
    """Returns (names present, digests, problems)."""
    names = sorted(os.listdir(folder))
    here = [k for k in ORDER if have(folder / k)]
    bad = []
    if set(names) != set(here) or here != list(ORDER[:len(here)]):
        bad.append('record set %s' % names)
    prev, ident, pins, rec = None, None, {}, {}
    for k in here:
        raw = get(folder / k)
        if stat.S_IMODE((folder / k).lstat().st_mode) != 0o400:
            bad.append(k + ' mode')
        role, identity, before, fields = json.loads(raw)
        pins[k], rec[k] = sha(raw), fields
        if role != k:
            bad.append(k + ' role')
        if ident is None:
            ident, prev = identity, identity['release']
        if identity != ident or before != prev:
            bad.append(k + ' link')
        prev = pins[k]
    if 'durable' in rec:
        if rec['durable'].get('proofs') != {k: pins[k] for k in ORDER[:5]}:
            bad.append('durable proofs')
        pending = {rec['durable']['pending_sha'], rec['CL253']['pending_sha'], rec['origin']['pending_sha'], rec['outer']['proof']}
        if len(pending) != 1:
            bad.append('pending digest')
    if 'close' in rec:
        c = rec['close']
        if not (c['run'] == run and c['state'] == 'ACCOUNTED_ONLY' and c['retry'] is False and c['pending'] == rec['durable']['pending_sha']):
            bad.append('close fields')
    return here, pins, bad


def judge(d, b, run, pair):
    r = b / pair / run
    out = dict(order=sha(get(d / 'order')) if have(d / 'order') else None)
    ended = have(d / 'outer.exit')
    if not ended:
        return 'RUNNING', out
    out['parent_exit'] = get(d / 'outer.exit').decode().strip()
    g = b / pair / (run + '.exit')
    out['guest_exit'] = json.loads(get(g))[3] if have(g) else None
    out['guest_proof'] = json.loads(get(g))[4] if have(g) else None
    out['slot_equals_order'] = have(b / (run + '.slot24')) and get(b / (run + '.slot24')) == get(d / 'order')
    here, pins, bad = chain(b / (run + '.coord'), run) if have(b / (run + '.coord')) else ([], {}, ['no registry'])
    out.update(records=here, pins=pins, problems=bad)
    out['marks'] = {k: have(r / k) for k in ('intent', 'first.fd', 'cpu.closed', 'stop', 'admin.closed', 'pending.pc')}
    out['leases'] = [[have(b / pair / ('%s.%s%d%s' % (run, k, s, t))) for k, t in (('lease', ''), ('claim', ''), ('gpu', '_0'), ('gpu', '_1'))]
                     for s in (20261006, 20261007, 20261008)]
    out['settled'] = json.loads(get(d / 'settled')) if have(d / 'settled') else None
    good = (out['parent_exit'].split()[0] == '0' and out['guest_exit'] == 0 and here == list(ORDER) and not bad and out['settled'] is not None
            and not out['marks']['stop'] and all(out['marks'][k] for k in ('cpu.closed', 'admin.closed', 'pending.pc'))
            and out['slot_equals_order'] and all(all(x) for x in out['leases']))
    if good and have(r / 'pending.pc'):
        # digest of the administrative pending record, the value the outer exit and the registry both carry
        good = sha(get(r / 'pending.pc')) == out['guest_proof'] == json.loads(get(b / (run + '.coord') / 'close'))[3]['pending']
        out['pending_matches'] = good
        # custody returns sha256 of the close record as the settling pin (accept24_split.py line 41)
        good = good and out['settled']['close'] == pins['close']
    if good:
        return 'CLOSED_OK', out
    if out['parent_exit'].split()[0] != '0' and out['settled'] is None and 'close' not in here and not bad:
        return 'LOCKED_FAILED', out
    return 'INCONSISTENT', out


def host(run):
    own = []
    for p in Path('/proc').iterdir():
        if p.name.isdigit():
            try:
                if p.stat().st_uid == os.getuid():
                    c = (p / 'cmdline').read_bytes().replace(b'\0', b' ').decode('utf-8', 'replace')
                    if ('HP07_A05' in c or 'HP07-a05' in c or 'pair1303_a05' in c or '/heldout/' in c) and 'close05' not in c and int(p.name) != os.getpid():
                        own.append(int(p.name))
            except OSError:
                pass
    m = {k: int(v.split()[0]) * 1024 for k, v in (l.split(':', 1) for l in Path('/proc/meminfo').read_text().splitlines())}
    print('processes of this run left:', sorted(own), '| MemAvailable GiB %.2f' % (m['MemAvailable'] / 2**30), '| load', Path('/proc/loadavg').read_text().split()[:3])


if __name__ == '__main__':
    d, b, run, pair = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4]
    state, out = judge(d, b, run, pair)
    for k, v in out.items():
        print(k, json.dumps(v))
    host(run)
    print(time.strftime('%Y-%m-%dT%H:%M:%S%z'), 'STATE', run, state)

K11EOF
cat > "$D/synth.py" <<'K11EOF'
"""Synthetic records for close05_body.py: one complete closing, and copies with one fault each. Writes into a new
folder given on the command line; made-up values only. Usage: python3 -IBS close05_synth.py <new folder> <body>"""
import hashlib, json, os, sys, types
from pathlib import Path

T, body = Path(sys.argv[1]), Path(sys.argv[2])
m = types.ModuleType('body')
exec(compile(body.read_text('utf-8'), str(body), 'exec'), vars(m))
sha = m.sha
enc = lambda o: json.dumps(o, sort_keys=True, separators=(',', ':')).encode()
RUN = 'HP07-a05'
os.umask(0o077)
T.mkdir()


def put(p, b, mode=0o400):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b)
    p.chmod(mode)


def make(name, fault=None):
    root = T / name
    d, b = root / 'order', root / 'base'
    pair, coord = b / 'pair', b / (RUN + '.coord')
    pend = enc([RUN, 'g', 'h', 'p', 'PENDING_PC', 1])
    proof = sha(pend)
    ident = dict(parent=1, coord='c', release='ab' * 32, schedule='cd' * 32, expires_ns=9)
    fields = dict(P=dict(run=RUN), PA=dict(run=RUN), CL253=dict(pending_sha=proof), origin=dict(pending_sha=proof), outer=dict(proof=proof))
    prev, pins = ident['release'], {}
    stop = 5 if fault == 'cut' else 7
    for k in m.ORDER[:stop]:
        if k == 'durable':
            fields[k] = dict(pending_sha=proof, proofs=dict(pins))
        if k == 'close':
            fields[k] = dict(run=RUN, retry=False, state='ACCOUNTED_ONLY', technical_independence=False, pending=proof)
        raw = enc([k, ident, 'ef' * 32 if fault == 'link' and k == 'outer' else prev, fields[k]])
        put(coord / k, raw)
        pins[k] = prev = sha(raw)
    put(d / 'order', b'order')
    put(b / (RUN + '.slot24'), b'order')
    if fault != 'running':
        put(d / 'outer.exit', b'0 2026-12-20T00:00:00+08:00\n' if fault != 'parent1' else b'1 2026-12-20T00:00:00+08:00\n')
    put(pair / (RUN + '.exit'), enc([RUN, 2, 3, 0, proof, 4]))
    if fault != 'cut':
        put(d / 'settled', enc(dict(close='12' * 32 if fault == 'settled' else pins['close'], pid=1, when=2)))
    for k in ('intent', 'first.fd', 'cpu.closed', 'admin.closed'):
        put(pair / RUN / k, b'x')
    put(pair / RUN / 'pending.pc', pend)
    for s in (20261006, 20261007, 20261008):
        for k, t in (('lease', ''), ('claim', ''), ('gpu', '_0'), ('gpu', '_1')):
            if not (fault == 'lease' and s == 20261008 and t == '_1'):
                put(pair / ('%s.%s%d%s' % (RUN, k, s, t)), b'x')
    return m.judge(d, b, RUN, 'pair')


bad = 0
for fault, want in ((None, 'CLOSED_OK'), ('running', 'RUNNING'), ('link', 'INCONSISTENT'), ('settled', 'INCONSISTENT'),
                    ('lease', 'INCONSISTENT'), ('cut', 'INCONSISTENT'), ('parent1', 'INCONSISTENT')):
    got, out = make(fault or 'good', fault)
    ok = got == want
    bad += not ok
    print('ok ' if ok else 'BAD', fault or 'good', got, out.get('problems'))
print('SYNTH', 'PASS' if not bad else 'FAIL')

K11EOF
/usr/bin/python3 -IBS "$D/synth.py" "$D/cases" "$D/body.py"
