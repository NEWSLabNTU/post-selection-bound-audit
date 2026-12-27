"""First project transfer only. No launcher, signer, credentials, data source or CLI.
All ports below are capabilities held by the original authenticated supervisors.
The verifier consumes approvals. It cannot manufacture a permit, a vote or a process.
"""
import json
import os
import re
import time
from contextlib import contextmanager
from types import SimpleNamespace

HOSTS = (241, 142)
PHASE = {241: 'send_history', 142: 'receive_history'}
NAMES = ('build', 'compare', 'project')
PC = 'pc'


def need(ok):
    if not ok:
        raise ValueError('history HOLD')


def positive(n):
    return type(n) is int and n > 0


def zero(n):
    return type(n) is int and n == 0


def canonical(r, raw, lf=False):
    need(type(raw) is bytes)
    obj = json.loads(raw)
    need(type(obj) is dict and raw == r.wire(obj) + (b'\n' if lf else b''))
    return obj


class Order:
    """Only verified administrative bytes. The separate pin must come from the issuer."""
    def __init__(self, relay, raw, approved_sha):
        self.r = r = relay
        self.id = r.token(approved_sha)
        need(r.sha(raw) == self.id)
        a = self.a = canonical(r, raw)
        need(set(a) == {'issue', 'spec', 'permit_pins', 'prior', 'project_pin',
                        'manifest_sha256', 'argv_sha', 'accepted_sha256', 'not_before_ns'})
        need(re.fullmatch('[a-zA-Z0-9_-]{1,128}', a['issue']))
        s = self.spec = r.validate(a['spec'])
        need(s['stage'] == 'project' and positive(a['not_before_ns']))
        need(a['not_before_ns'] < s['expires_ns'])
        need(set(a['permit_pins']) == {'241', '142'} and set(a['prior']) == set(NAMES))
        need(type(a['argv_sha']) is list and len(a['argv_sha']) == 2)
        for pins in (a['permit_pins'].values(), a['argv_sha'], a['prior'].values()):
            need(len({r.token(x) for x in pins}) == len(pins))
        r.token(a['accepted_sha256'])
        p = a['project_pin']
        need(set(p) == {'cache_sha256', 'projection_sha256', 'common_sha256',
                        'preflight_sha256', 'comparison_sha256', 'windows', 'actions'})
        for k in p:
            if k.endswith('_sha256'):
                r.token(p[k])
        need(positive(p['windows']) and positive(p['actions']) and s['files'] == p['windows'] + 1)
        need(r.token(a['manifest_sha256']) != p['cache_sha256'])
        link = dict(item13=s['item13_sha256'], inventory=s['inventory_sha256'], stage='project',
                    origin=241, target=142, done=a['prior']['project'], project=p,
                    members=a['manifest_sha256'], prior=[])
        need(s['link'] == r.sha(r.wire(link)))

    def unchanged(self):
        need(self.r.sha(self.r.wire(self.a)) == self.id)
        need(self.r.wire(self.a['spec']) == self.r.wire(self.spec))

    def check_permit(self, host, raw):
        r, a, s = self.r, self.a, self.spec
        need(type(raw) is bytes and r.sha(raw) == a['permit_pins'][str(host)])
        p = canonical(r, raw, raw.endswith(b'\n'))
        need(p['phase'] == PHASE[host] and p['scope'] == 'Wayformer-nuPlan-7b')
        need(p['truth_join'] is False and type(p['attempt']) is int and p['attempt'] == 1)
        need(all(type(p[k]) is str and p[k] for k in ('signed_at', 'owner')))
        need(p['prior'] == a['prior'] and p['inventory_sha256'] == s['inventory_sha256'])
        need(p['item13_sha256'] == s['item13_sha256'])
        need(p['accepted_comparison'] == a['project_pin']['comparison_sha256'])
        need(p['transfer_links']['project'] == s['link'])
        n = p['transfer_limit_bytes']['project']
        need(positive(n) and n == s['limit_bytes'])
        need(positive(p.get('required_free_bytes')) and positive(p.get('required_inodes')))
        r.token(p.get('capacity_sha256'))
        return p


class Window:
    """Pass both absolute cutoffs to each trusted blocking operation."""
    def __init__(self, order, clock):
        self.o, self.clock = order, clock
        end = order.spec['expires_ns']
        start = clock.monotonic_ns()
        self.until = (end, start + end - clock.time_ns())
        self.check()

    def check(self):
        self.o.unchanged()
        now = self.clock.time_ns()
        need(self.o.a['not_before_ns'] <= now < self.until[0])
        need(self.clock.monotonic_ns() < self.until[1])


class Lease:
    def __init__(self, order, role, port, window):
        self.o, self.role, self.port, self.w = order, role, port, window
        self.pid = os.getpid()
        self.active = True

    def check(self):
        need(self.active and os.getpid() == self.pid)
        self.w.check()
        need(self.port.clear(self.o.id, self.role, self.w.until) is True)
        self.w.check()

    def invoke(self, fn, *args):
        self.check()
        value = fn(*args, self.w.until)
        self.check()
        return value

    def save(self, name, raw):
        need(type(raw) is bytes)
        need(self.invoke(self.port.put_exclusive, name, raw) is True)
        need(self.read(name) == raw)

    def read(self, name):
        raw = self.invoke(self.port.read_bound, name)
        need(type(raw) is bytes)
        return raw


@contextmanager
def claimed(order, role, authority, clock=time):
    """Authority owns durable reservation, process supervision and HOLD even on abrupt exit."""
    w = Window(order, clock)
    complete = False
    try:
        with authority.claim_once(role, order.id, order.a['issue'], w.until) as port:
            lease = Lease(order, role, port, w)
            try:
                lease.check()
                yield lease
                lease.check()
                complete = True
            finally:
                lease.active = False
        need(complete)
        w.check()
    except BaseException:
        authority.hold(order.id, role)  # idempotent for the owning claim, never release or retry
        raise


def public(o, raw, host):
    r = o.r
    v = canonical(r, raw)
    need(set(v) == {'host', 'spec_sha256', 'keys'} and type(v['host']) is int and v['host'] == host)
    need(v['spec_sha256'] == r.sha(r.wire(o.spec)))
    k = v['keys']
    need(type(k) is str and len(k) == 128 and r.token(k[:64]) != r.token(k[64:]))
    return v


def capacity(lease, step, spent=None):
    """Local host only. The original authority authenticates an independently approved
    incremental plan, a live same-volume commitment statement and a fresh root sample.
    These stay local. Guard and budget retention are external trusted capabilities.
    """
    l, o, h, op = lease, lease.o, lease.role, lease.port
    need(h in HOSTS and step in ('admit','spend','access'))
    need((spent is not None) == (step == 'spend'))
    need(step != 'access' or h == 142)
    p = o.check_permit(h,l.read('permit'))
    r = o.r
    floor = (p['required_free_bytes'],p['required_inodes'])
    ok = False
    l.check()
    with op.capacity_lock(o.id,h,step,l.w.until) as source:
        # No claim of independent verification based on a number supplied by permit alone.
        raw = l.invoke(source.authenticated_increment, o.id, h)
        plan = canonical(r,raw)
        need(r.sha(raw) == p['capacity_sha256'])
        need(set(plan)=={'issue','host','spec_sha256','dev','ino','basis_sha256',
                         'added_bytes','added_inodes','unreflected_bytes',
                         'unreflected_inodes','commitments_sha256'})
        need(type(plan['host']) is int and plan['host']==h and plan['issue']==o.a['issue'])
        need(plan['spec_sha256']==r.sha(r.wire(o.spec)))
        need(r.token(plan['basis_sha256']) != r.token(plan['commitments_sha256']))
        need(positive(plan['dev']) and positive(plan['ino']))
        added = plan['added_bytes'], plan['added_inodes']
        pending = plan['unreflected_bytes'], plan['unreflected_inodes']
        need(all(positive(n) for n in added))
        need(all(type(n) is int and n>=0 for n in pending))
        # Only the receiver creates the cache. Include charged directory, control,
        # intent, ACK, access, transport and done entries. Other overhead is costed externally.
        if h == 142:
            need(added[0] > o.spec['limit_bytes'] and added[1] >= o.spec['files']+11)
        else:
            need(added[1] >= 4)  # access, ACK, transport and done, no second cache
        need(floor == tuple(x+y for x,y in zip(added,pending)))
        # Exclude this stage's own hold, all prior on-disk allocations and released work.
        observed = l.invoke(source.authenticated_outstanding, o.id, h, plan['dev'])
        need(observed == r.wire(dict(order=o.id,host=h,dev=plan['dev'],
            unreflected_bytes=pending[0],unreflected_inodes=pending[1],
            commitments_sha256=plan['commitments_sha256'])))
        began = l.w.clock.monotonic_ns()
        sample = l.invoke(source.stat_bound_root, o.id, h, step)
        need(type(sample) is dict and set(sample)=={'dev','ino','f_bavail','f_frsize',
                                                     'f_favail','monotonic_ns'})
        need(all(type(x) is int for x in sample.values()))
        need(sample['dev']==plan['dev'] and sample['ino']==plan['ino'])
        need(began <= sample['monotonic_ns'] <= l.w.clock.monotonic_ns())
        need(sample['f_frsize']>0 and sample['f_bavail']>=0 and sample['f_favail']>=0)
        need(sample['f_bavail']*sample['f_frsize']>=floor[0] and sample['f_favail']>=floor[1])
        if step=='spend':
            # The service must keep the charged allocation until accounted/closed,
            # even after leaving capacity_lock. No retry or self-release on failure.
            need(l.invoke(source.retain_once,o.id,h,p['capacity_sha256']) is True)
            l.save('spent',spent)
        elif step=='access':
            need(l.invoke(source.retained,o.id,h,p['capacity_sha256']) is True)
            l.save('receive_history.access.json',r.wire(access(o,h))+b'\n')
        ok = True
    need(ok)
    l.check()


def barrier(lease, own=None):
    """The original service authenticates each origin independently before returning bytes."""
    o, op, call = lease.o, lease.port, lease.invoke
    r = o.r
    pubs = {}
    for h in HOSTS:
        raw = call(op.authenticated_public, o.id, h)
        if lease.role == h:
            need(type(own) is bytes and raw == own)
        pubs[h] = public(o, raw, h)
    tag = r.pair_sha(o.spec, pubs[241], pubs[142])
    votes = {}
    for h in HOSTS:
        raw = call(op.authenticated_go, o.id, h, tag)
        need(type(raw) is bytes and raw == r.wire(dict(host=h, order=o.id, session=tag,
                 permit=o.a['permit_pins'][str(h)], go=True)))
        votes[str(h)] = r.sha(raw)
    spent = r.wire(dict(order=o.id, role=lease.role, session=tag, votes=votes))
    # Atomic nonce consumption and its independent readback precede release of any pipes.
    if lease.role == PC:
        lease.save('spent', spent)
    else:
        capacity(lease,'spend',spent)
    need(votes == vote_pins(o, tag))
    return pubs, tag


def closure(o, tag, raw):
    r, s = o.r, o.spec
    c = canonical(r, raw)
    need(set(c) == {'stage','session','link','files','bytes','ack_sha256',
                    'wire_sha256','wire_bytes','frames'})
    need(c['stage'] == 'project' and c['session'] == tag and c['link'] == s['link'])
    need(positive(c['files']) and c['files'] == s['files'])
    need(positive(c['bytes']) and c['files'] <= c['bytes'] <= s['limit_bytes'])
    for k in ('wire_sha256', 'wire_bytes', 'frames'):
        need(type(c[k]) is list and len(c[k]) == 2)
    for pin in c['wire_sha256'] + [c['ack_sha256']]:
        r.token(pin)
    need(all(positive(n) for n in c['wire_bytes'] + c['frames']))
    need(sum(c['wire_bytes']) <= r.bound(s))
    # Each nonempty block has a GOT. Source adds END/SEAL, destination READY/ACK/FINAL.
    n, m = c['frames']
    need(n >= 4 and m == n + 1)
    need(c['wire_bytes'][1] == 3 * 93 + (n - 2) * 61)
    data = c['bytes'] + 8 * c['files']
    offer = c['wire_bytes'][0] - 29*n - 128 - data
    need(64 < offer <= r.OFFER_MAX)
    need(n == 2 + sum((x+r.BLOCK-1)//r.BLOCK for x in (data, offer)))
    return c


def access(o, h):
    return dict(inventory=o.spec['inventory_sha256'], permit=o.a['permit_pins'][str(h)], phase=PHASE[h])


def private_done(o, h, ack):
    return dict(**access(o, h), status='PASS', item13=o.spec['item13_sha256'], private=ack)


def local_ack(o, h, lease, c):
    raw = lease.read('send_history.ack.json' if h == 241 else 'project.ack')
    a = canonical(o.r, raw, True)
    need(o.r.sha(raw) == c['ack_sha256'])
    need(set(a) == {'stage','link','files','bytes','manifest'})
    need(a['manifest'] == o.a['manifest_sha256'])
    for k in ('stage','link','files','bytes'):
        need(o.r.wire(a[k]) == o.r.wire(c[k]))
    return a


def projected(lease):
    """Check only local administrative refs. The original 142 receive path owns data checks."""
    p = lease.o.a['project_pin']
    r = lease.o.r
    obj = canonical(r, lease.read('project142.json'), True)
    need(set(obj) == {'cache_sha256','windows','actions','comparison','common','preflight'})
    for k in ('cache_sha256','windows','actions'):
        need(r.wire(obj[k]) == r.wire(p[k]))
    need(obj['comparison'] == dict(sha256=p['comparison_sha256']))
    for k, name in (('common','common_windows.json'),('preflight','inputs.json')):
        need(set(obj[k]) == {'path','sha256'} and obj[k]['sha256'] == p[k+'_sha256'])
        need(obj[k]['path'] == lease.port.local_path(name))
    return True


class Service:
    """Offer lifetime is exactly one child process under the independent supervisor."""
    def __init__(self, lease):
        self.l = lease
        self.h = lease.role
        self.state = 'fresh'

    def step(self, expected):
        need(self.state == expected)
        self.state = 'pending'
        self.l.check()

    def publish_public_once(self, obj):
        self.step('fresh')
        o = self.l.o
        self.own = o.r.wire(obj)
        public(o, self.own, self.h)
        need(self.l.invoke(self.l.port.publish_once, o.id, self.h, self.own) is True)
        self.state = 'published'
        return True

    def verified_transfer_for_this_process(self):
        self.step('published')
        l, o, h = self.l, self.l.o, self.h
        pubs, self.session = barrier(l, self.own)
        if h == 142:
            capacity(l,'access')
        rx, tx = l.invoke(l.port.take_pair_once, o.id, self.session)
        need(rx is not tx and not rx.closed and not tx.closed)
        self.handles = rx, tx
        self.state = 'spent'
        rows = [(name,241,o.spec['inventory_sha256'],o.a['prior'][name]) for name in NAMES[:2]]
        return SimpleNamespace(**access(o,h), permit_pins=dict(o.a['permit_pins']),
                    peer_public=pubs[142 if h == 241 else 241], pair_sha256=self.session,
                    prior_pins=None, rx=rx, tx=tx, authenticated_rows=rows,
                    project_pin=dict(o.a['project_pin']))

    def persist_closure_and_readback(self, stage, raw):
        self.step('spent')
        need(self.h == 142 and stage == 'project')
        c = closure(self.l.o, self.session, raw)
        local_ack(self.l.o, 142, self.l, c)
        self.l.save('receive_history.transport.json', raw+b'\n')
        self.persisted = raw
        self.state = 'closed'
        return raw

    def commit_private(self, stage, ack, receipt):
        self.step('closed')
        l, o = self.l, self.l.o
        need(stage == 'project' and self.h == 142 and o.r.wire(receipt) == self.persisted)
        need(all(f.closed for f in self.handles))
        need(o.r.wire(ack) == o.r.wire(local_ack(o,142,l,receipt)))
        projected(l)
        l.save('receive_history.done.json', o.r.wire(private_done(o,142,ack))+b'\n')
        self.state = 'committed'
        return True


def child(order, host, child_port, until, entry, clock=time):
    """Run only inside the authenticated, isolated one-stage child. Never invoked by the PC.
    entry on 241 is (service,spec) -> ends13.enter241(bootstrap,phase,service,spec).
    entry on 142 is (service,spec,permit,prior) -> dependencies142.enter142(service,ctx,prior,spec).
    The 142 adapter supplies the actual ctx using the exact authenticated permit and host config.
    """
    window = Window(order, clock)
    need(until[0] == window.until[0])
    window.until = (until[0], min(until[1],window.until[1]))
    l = Lease(order,host,child_port,window)
    service = Service(l)
    try:
        permit = order.check_permit(host,l.read('permit'))
        spec = dict(order.spec)
        if host == 241:
            # The original phase exits with SystemExit. Let the supervisor wait, never convert errors.
            entry(service,spec)
            raise RuntimeError('missing phase exit')
        need(host == 142)
        prior = {k:dict(done_sha256=v) for k,v in order.a['prior'].items()}
        prior['compare']['comparison'] = dict(sha256=permit['accepted_comparison'])
        entry(service,spec,permit,prior)
        need(service.state == 'committed')
        l.check()
    finally:
        l.active = False


def terminal(lease, host, tag):
    """Independent host-side verification after the supervised child actually exited."""
    o, r = lease.o, lease.o.r
    phase = PHASE[host]
    need(lease.read(phase+'.access.json') == r.wire(access(o,host))+b'\n')
    raw = lease.read(phase+'.transport.json')
    c = closure(o,tag,r.wire(canonical(r,raw,True)))
    ack = local_ack(o,host,lease,c)
    if host == 142:
        need(lease.read('project.intent') == r.wire(dict(stage='project',link=c['link']))+b'\n')
        projected(lease)
    done = lease.read(phase+'.done.json')
    need(done == r.wire(private_done(o,host,ack))+b'\n')
    # No raw ACK, private done, member names, identities of windows or file paths in this report.
    return r.wire(dict(order=o.id, host=host, session=tag, child_exit=0, clear=True,
                       permit=o.a['permit_pins'][str(host)], transport_sha256=r.sha(raw),
                       done_sha256=r.sha(done), closure=c))


def supervise(order, host, authority, clock=time):
    """Original host supervisor only. claim_once includes authorization and exclusive locks.
    The port starts the child once and waits with a watchdog, closing its own pipe duplicates.
    The supervisor does not call child in its own process or wait for PC reconciliation.
    """
    need(type(host) is int and host in HOSTS)
    with claimed(order,host,authority,clock) as l:
        capacity(l,'admit')
        pid = l.invoke(l.port.start_child_once,order.id,host)
        need(positive(pid) and pid != os.getpid())
        actual, rc = l.invoke(l.port.wait_child,pid)
        need(type(actual) is int and actual == pid and zero(rc))
        # Read the local authenticated store. This does not solicit another vote.
        spent = canonical(order.r,l.read('spent'))
        tag = order.r.token(spent['session'])
        need(set(spent) == {'order','role','session','votes'} and spent['order'] == order.id)
        need(type(spent['role']) is int and spent['role'] == host)
        need(spent['votes'] == vote_pins(order,tag))
        t = terminal(l,host,tag)
        # Never publish from the supervisor. Its independent waiter owns release.
        l.save('terminal.pending',t)
    return order.r.sha(t)


def vote_pins(o, tag):
    return {str(h):o.r.sha(o.r.wire(dict(host=h,order=o.id,session=tag,
             permit=o.a['permit_pins'][str(h)],go=True))) for h in HOSTS}



def runs(l, tag):
    """Original registry binds these opaque process identities before use. Not PIDs alone.
    A null bridge is allowed only when the approved job runs the supervisor directly.
    """
    r, o = l.o.r, l.o
    a = canonical(r,l.invoke(l.port.authenticated_runs,o.id,tag))
    need(set(a)=={'order','session','pc','241','142'} and a['order']==o.id and a['session']==tag)
    seen = [r.token(a['pc'])]
    for i,h in enumerate(HOSTS):
        x = a[str(h)]
        need(set(x)=={'supervisor','job','bridge','argv_sha256'})
        need(x['argv_sha256']==o.a['argv_sha'][i])
        seen.extend([r.token(x['supervisor']),r.token(x['job'])])
        if x['bridge'] is not None:
            seen.append(r.token(x['bridge']))
    need(len(set(seen))==len(seen))
    return a


def witness(l, roster, h, kind):
    """Read an immutable exit witnessed by the original parent outside the exiting process.
    The port blocks only until independent OS status or HOLD. Never ask a child to attest itself.
    """
    r, o, tag = l.o.r, l.o, roster['session']
    ref = roster['pc'] if kind == 'pc' else roster[str(h)][kind]
    r.token(ref)
    raw = l.invoke(l.port.authenticated_exit,o.id,h,tag,kind,ref)
    x = canonical(r,raw)
    fields = {'order','host','session','kind','run','exited','rc','clear'}
    if kind in ('supervisor','pc'):
        fields.update(('claim_closed','pending_sha256'))
        need(x['claim_closed'] is True)
        r.token(x['pending_sha256'])
    need(set(x)==fields and x['order']==o.id and r.wire(x['host'])==r.wire(h))
    need(x['session']==tag and x['kind']==kind and x['run']==ref)
    need(x['exited'] is True and zero(x['rc']) and x['clear'] is True)
    return x


def closed_role(l, roster, h):
    # The binary job has already been waited by relay30. A distinct bridge owes its own wait.
    x = roster[str(h)]
    receipts = {'job':witness(l,roster,h,'job')}
    if x['bridge'] is not None:
        receipts['bridge'] = witness(l,roster,h,'bridge')
    receipts['supervisor'] = witness(l,roster,h,'supervisor')
    return receipts['supervisor']['pending_sha256'],l.o.r.sha(l.o.r.wire(receipts))


def authenticated_terminal(l, roster, h):
    """Release staged administrative bytes only after exit evidence, never from supervise()."""
    digest, proof = closed_role(l,roster,h)
    raw = l.invoke(l.port.read_released_terminal,l.o.id,h,roster['session'],digest,proof)
    need(type(raw) is bytes and l.o.r.sha(raw)==digest)
    return raw,proof


class Live:
    truth_join = False
    reconciled = ()
    prior_pins = None

    def __init__(self, lease):
        self.l = lease
        pubs, self.pair_sha256 = barrier(lease)
        self.public241, self.public142 = pubs[241], pubs[142]
        self.spec = dict(lease.o.spec)
        self.item13_sha256 = self.spec['item13_sha256']
        self.inventory_sha256 = self.spec['inventory_sha256']
        self.permit_pins = dict(lease.o.a['permit_pins'])
        self.state, self.terminals, self.exits = 'approved', {}, {}

    def approved_binary_handles(self):
        need(self.state == 'approved')
        self.state = 'pending'
        l, o = self.l, self.l.o
        self.roster = runs(l,self.pair_sha256)
        need(l.invoke(l.port.current_run,o.id)==self.roster['pc'])
        jobs = tuple(l.invoke(l.port.binary_jobs_once,o.id,self.pair_sha256))
        need(len(jobs) == 2 and jobs[0] is not jobs[1])
        streams = [s for j in jobs for s in (j.stdin,j.stdout,j.stderr)]
        need(len(set(map(id,streams))) == 6 and all(f is not None and not f.closed for f in streams))
        pins = tuple(o.a['argv_sha'])
        need(tuple(o.r.sha(o.r.wire(j.args)) for j in jobs) == pins)
        for h,job in zip(HOSTS,jobs):
            need(l.invoke(l.port.bound_job,o.id,h,job)==self.roster[str(h)]['job'])
        self.jobs, self.state = jobs, 'relaying'
        return jobs,pins

    def authenticated_closure(self,h):
        need(self.state == 'relaying' and h == HOSTS[len(self.terminals)])
        self.state = 'pending'
        l, o = self.l, self.l.o
        need(all(j.stdin.closed and zero(j.poll()) and zero(j.returncode) for j in self.jobs))
        raw,self.exits[str(h)] = authenticated_terminal(l,self.roster,h)
        t = canonical(o.r,raw)
        need(set(t) == {'order','host','session','child_exit','clear','permit',
                        'transport_sha256','done_sha256','closure'})
        need(type(t['host']) is int and t['host'] == h and t['session'] == self.pair_sha256)
        need(t['order'] == o.id and t['permit'] == o.a['permit_pins'][str(h)])
        need(zero(t['child_exit']) and t['clear'] is True)
        o.r.token(t['done_sha256'])
        cr = o.r.wire(t['closure'])
        need(t['transport_sha256'] == o.r.sha(cr+b'\n'))
        c = closure(o,self.pair_sha256,cr)
        self.terminals[h] = raw
        self.state = 'relaying' if h == 241 else 'both'
        return c

    def commit_and_readback(self,pc,src,dst):
        # Only called after relay30.once and relay30.reconcile have succeeded.
        need(self.state == 'both')
        self.state = 'pending'
        l, o = self.l, self.l.o
        r = o.r
        need(set(pc) == {'frames','wire_bytes','wire_sha256','session','exit_codes','eof'})
        need(r.wire(pc['exit_codes']) == b'[0,0]' and pc['eof'] is True)
        need(r.wire(src) == r.wire(dst))
        for h in HOSTS:
            need(r.wire(src) == r.wire(canonical(r,self.terminals[h])['closure']))
        need(all(r.wire(pc[k]) == r.wire(src[k]) for k in ('frames','wire_bytes','wire_sha256','session')))
        doc = dict(order=o.id, stage='project', link=self.spec['link'], relay=pc,
                   terminals={str(h):r.sha(self.terminals[h]) for h in HOSTS},
                   exits=self.exits,runs_sha256=r.sha(r.wire(self.roster)))
        l.save('reconciled.pending', r.wire(doc))
        self.state = 'staged'
        return True


class Registrar:
    """Pass to the original join142_pc.relay_one in its dedicated foreground role."""
    def __init__(self, order, authority, clock=time):
        self.order, self.authority, self.clock = order, authority, clock
        self.used = False

    @contextmanager
    def consume_once(self, requested):
        need(not self.used and requested == 'project')
        self.used = True
        with claimed(self.order, PC, self.authority, self.clock) as lease:
            live = Live(lease)
            yield live
            need(live.state == 'staged')


def accept_pc(order, authority, clock=time):
    """Independent original custodian only, after the entire PC foreground process exits.
    No station launches, payloads or second terminal requests. Verify stored administrative
    evidence. The last write belongs to an independent atomic decision register.
    """
    role = 'accept_pc'
    window = Window(order,clock)
    with claimed(order,role,authority,clock) as l:
        r = order.r
        tag = r.token(l.invoke(l.port.authenticated_session,order.id))
        roster = runs(l,tag)
        # The port authenticates the independent owner and actual PC wait, not a script return.
        who = r.token(l.invoke(l.port.current_run,order.id))
        need(who != roster['pc'])
        pc = witness(l,roster,PC,'pc')
        raw = l.read('reconciled.pending')
        need(r.sha(raw)==pc['pending_sha256'])
        doc = canonical(r,raw)
        need(set(doc)=={'order','stage','link','relay','terminals','exits','runs_sha256'})
        need(doc['order']==order.id and doc['stage']=='project' and doc['link']==order.spec['link'])
        need(doc['runs_sha256']==r.sha(r.wire(roster)))
        relay = doc['relay']
        need(set(relay)=={'session','eof','exit_codes','frames','wire_bytes','wire_sha256'})
        need(relay['session']==tag and relay['eof'] is True and r.wire(relay['exit_codes'])==b'[0,0]')
        need(set(doc['terminals'])==set(doc['exits'])=={'241','142'})
        for host in HOSTS:
            digest,proof = closed_role(l,roster,host)
            need(doc['terminals'][str(host)]==digest and doc['exits'][str(host)]==proof)
        decision = r.wire(dict(order=order.id,session=tag,stage='project',
                               pending_sha256=r.sha(raw),pc_exit_sha256=r.sha(r.wire(pc)),
                               runs_sha256=doc['runs_sha256']))
        # An independent role may close late too. Nothing is accepted inside this context.
    try:
        window.check()
        # Under the original issuer's lock: verify reservation, fresh global STOP, same
        # immutable exit evidence, deadline and no previous adoption, commit+read back once.
        need(authority.adopt_if_clear_once(order.id,role,decision,window.until) is True)
    except BaseException:
        authority.hold(order.id,role)
        raise
    return order.r.sha(decision)
