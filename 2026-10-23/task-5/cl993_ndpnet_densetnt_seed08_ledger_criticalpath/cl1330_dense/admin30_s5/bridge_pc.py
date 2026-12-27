"""PC custodian adapter for the original 241 resource handoff. No network or dispatch.
Use an existing authenticated same-event observation first. Only the original custodian
may include the fragment once in the coordinated resource check if evidence is absent.
An inconclusive check is final. No notice, approval, release or credit is created here.
"""
import hashlib, importlib.util, json, re
from pathlib import Path
from uuid import UUID

BASE = Path(__file__).resolve().parent.parent
ORDER = '54e4a7e07e7f6ae0cbed8ac7bdaf6582660c8d630855260dbb1f16c6c65c8c0e'
OWNER = 'd5f47d3f3a8ef842fcabbf8168880eba4224caa28b9988e4f7fdb936488e7979'
REQUEST = '8c9b02032ac90c6bda062a7ed012996f49eec9acced6e15ceb388037fba31946'

def need(ok):
    if not ok:
        raise ValueError('hold T1 reservation')

def pin(s):
    need(type(s) is str and re.fullmatch('[0-9a-f]{64}', s) and int(s, 16))
    return s

def chain(permit_sha, boot):
    """boot is the authenticated original 241 boot in the S5 resource assignment."""
    need(str(UUID(boot)) == boot)
    path = BASE/'prep30_r4/order30.py'
    need(path.resolve(strict=True) == path and hashlib.sha256(path.read_bytes()).hexdigest() == ORDER)
    spec = importlib.util.spec_from_file_location('order30', path)
    o = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(o)
    o.compare('detach', pin(permit_sha))
    u, f, g, d = map(o.event, ('permit', 'start241', 'issue', 'detach241'))
    need((u['owner'], u['request']) == (OWNER, REQUEST))
    need(u['attempt'] == f['attempt'] and f['pid'] == d['pid'] and type(d['pid']) is int and d['pid'] > 1)
    need(type(d['at']) is int and d['at'] > 0)
    # event() enforces canonical byte identity. The session is the stage hash.
    return dict(role='T1', boot=boot, permit_sha=permit_sha, source_attempt=u['attempt'],
                source_pin=pin(g['grant']), session=pin(f['session']), go=o.ident(g),
                pid=d['pid'], ack=pin(d['accept']), detach_sha=o.ident(d)), d['at']

def fragment(permit_sha, boot, *, no_prior_evidence_or_request):
    """Return source only for inclusion in the existing original resource check.
    No invocation here. Never use after an earlier request, ambiguity or failure.
    """
    need(no_prior_evidence_or_request is True)
    e, at = chain(permit_sha, boot)
    return _ONCE + '\n_dense_observe(' + repr((boot, e['session'], e['pid'], e['detach_sha'], at)) + ')\n'

_ONCE = r'''
def _dense_observe(expected):
    import hashlib, json, os, pwd, socket, stat, sys, time
    from pathlib import Path
    def check(ok):
        if not ok:
            raise ValueError('T1 administrative identity unconfirmed')
    boot, session, pid, detach_sha, at = expected
    check(sys.flags.isolated and sys.dont_write_bytecode and __debug__)
    check(socket.gethostname() == 'newslab-server-241' and os.getuid() == os.geteuid() == 1000090)
    check(pwd.getpwuid(os.getuid()).pw_name == 'thsxw')
    check(Path('/proc/sys/kernel/random/boot_id').read_text().strip() == boot)
    root = Path('/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1')
    check(root.resolve(strict=True) == root and root.stat().st_uid == os.getuid())
    check(stat.S_IMODE(root.stat().st_mode) == 0o700)
    def marker(name):
        done = (root/(name+'.done')).lstat()
        check(stat.S_ISDIR(done.st_mode) and done.st_uid == os.getuid())
        path = root/name
        st = path.lstat()
        check(stat.S_ISREG(st.st_mode) and st.st_uid == os.getuid() and st.st_nlink == 1)
        check(stat.S_IMODE(st.st_mode) == 0o600)
        with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW), 'rb') as f:
            check(os.path.samestat(st, os.fstat(f.fileno())))
            return f.read()
    spawn = json.loads(marker('spawn'))
    check(spawn['event'] == session and spawn['pid'] == pid and spawn['outer'] > 1)
    check(hashlib.sha256(marker('cpu-independent')).hexdigest() == detach_sha)
    proc = Path('/proc')/str(pid)
    def identity():
        v = (proc/'stat').read_bytes().rsplit(b')', 1)[1].split()
        check(v[0] in (b'R', b'S', b'D') and int(v[1]) == spawn['outer'] and int(v[19]) > 0)
        return int(v[19])
    before = identity()
    with (proc/'status').open() as f:
        anon, = [line.split()[1:] for line in f if line.startswith('RssAnon:')]
    check(anon[1:] == ['kB'] and int(anon[0]) >= 0)
    after = identity()
    now = time.time_ns()
    check(before == after and now >= at)
    print('T1_LIVE', json.dumps(dict(boot=boot, pid=pid, ppid=spawn['outer'], before_tick=before,
          after_tick=after, active=True, spawn_verified=True, at_ns=now, anon_bytes=int(anon[0])*1024,
          session=session, detach_sha=detach_sha), sort_keys=True, allow_nan=False))
'''

def live_fields(permit_sha, boot, row, admin_sha):
    """Use only independently authenticated, same-event administrative fields.
    admin_sha binds the original administrative evidence. Anonymous bytes are a
    timestamped observation, never a persistent deduction from the 70 GiB claim.
    """
    e, at = chain(permit_sha, boot)
    need(all(row[k] == e[k] for k in ('boot','pid','session','detach_sha')))
    need(row['active'] is True and row['spawn_verified'] is True)
    need(type(row['ppid']) is int and row['ppid'] > 1)
    need(type(row['before_tick']) is type(row['after_tick']) is int)
    need(row['before_tick'] == row['after_tick'] > 0 and type(row['at_ns']) is int and row['at_ns'] >= at)
    need(type(row['anon_bytes']) is int and row['anon_bytes'] >= 0)
    z = {k:row[k] for k in ('boot','pid','ppid','before_tick','after_tick','active','spawn_verified','at_ns','anon_bytes')}
    return dict(e, outer=z['ppid'], tick=z['before_tick'], process=dict(z, admin_sha=pin(admin_sha)))

def closed_fields(permit_sha, boot, receipt, custodian_receipt_sha, *, prior_live, outstanding_without_live):
    """Administrative subset only, after original independent exit and close checks.
    Never load exit241.json here. The coordinator owns verification, conflict and
    handback flags, handoff_sha, S5 credentials, notices and final admission.
    """
    e, at = chain(permit_sha, boot)
    need(receipt['status'] == 'closed' and receipt['complete'] is True and receipt['release'] is False)
    need(receipt['go'] == e['go'] and receipt['detach_sha'] == e['detach_sha'])
    x = receipt['outer_exit']
    need(set(x) == set('pid outer argv event rc returned when maxrss_kib elapsed_ns user_s system_s'.split()))
    need(x['event'] == e['session'] and x['pid'] == e['pid'] and type(x['outer']) is int and x['outer'] > 1)
    need(type(x['rc']) is int and x['rc'] == 0 and x['returned'] == pin(receipt['returned']))
    need(x['when'] > at and x['maxrss_kib'] > 0 and x['elapsed_ns'] > 0 and min(x['user_s'], x['system_s']) >= 0)
    pin(x['argv'])
    raw = json.dumps(x, sort_keys=True, ensure_ascii=False, allow_nan=False).encode()
    need(hashlib.sha256(raw).hexdigest() == pin(receipt['exit_sha']))
    if prior_live is None:
        need(outstanding_without_live is True)
        tick = None
    else:
        need(outstanding_without_live is False and all(prior_live[k] == v for k,v in e.items()))
        need(prior_live['outer'] == x['outer'] and type(prior_live['tick']) is int and prior_live['tick'] > 0)
        tick = prior_live['tick']
    return dict(e, outer=x['outer'], tick=tick, status='closed', complete=True, release=False,
                outer_exit=x, returned=x['returned'], exit_sha=receipt['exit_sha'],
                custodian_receipt_sha=pin(custodian_receipt_sha))
