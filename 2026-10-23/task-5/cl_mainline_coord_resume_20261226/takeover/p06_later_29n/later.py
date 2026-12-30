"""P06 29N, local arithmetic and a caller-owned sampling callback. No authority or default IO."""
from hashlib import sha256
from types import ModuleType

STEPS = ('02_s06_score', '03_s07_f3', '04_s07_score')
PINS = {
    'sources29j.py': 'c0b20e2bad7d902b2dbef48e3b698e5060e66c1e5d38f6bcc03c29f30ff56043',
    'volume29j.py': 'aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f',
}


class Missing(Exception):
    pass


def require(ok, reason):
    if not ok:
        raise Missing(reason)


def _code(buffers, name):
    raw = buffers[name]
    require(type(raw) is bytes and sha256(raw).hexdigest() == PINS[name], 'program')
    module = ModuleType(name[:-3])
    exec(compile(raw, name, 'exec', dont_inherit=True), module.__dict__)
    return module


def plans(software):
    """No route material required for cost examples."""
    desk = _code(software, 'sources29j.py').module(software, 'desk29j.py')
    require(desk.STEPS[1:] == STEPS, 'order')
    for step in STEPS:
        cost = desk.budget(step.split('_')[-1])
        yield dict(step=step, control=desk.CONTROL_ROOT+step, planning_cost=cost,
                   floor_seconds=desk.MIN_SECONDS,
                   required_at_floor={k: desk.threshold(cost[k], desk.MIN_SECONDS)
                                      for k in ('primary', 'backup')},
                   measured=None, scope=None, candidate=None)


def bind(software, step, *, issue, lease, group):
    """Original holder supplies pinned bytes and separate current administrative identifiers."""
    require(step in STEPS, 'later_only')
    return _Stage(_code(software, 'sources29j.py'), _code(software, 'volume29j.py'),
                  dict(software), step, issue, lease, group)


class _Stage:
    def __init__(self, source, volume, buffers, step, issue, lease, group):
        require(step in STEPS, 'later_only')
        self._source, self._volume, self._files = source, volume, buffers
        self._service = service = volume.Volumes(source, buffers, step)
        require(service.desk.STEPS[1:] == STEPS and service.entry is None, 'wrong_branch')
        self.step, self.control = step, service.control
        require(all(service.admin.text(tag) for tag in (issue, lease, group)), 'incomplete')
        self._group = group
        self._scope = dict(step=step, seed=service.row['seed'], purpose=service.row['purpose'],
                           issue=issue, lease=lease)
        self._sampled = False

    def sample(self, *, io, interval_s):
        """Holder's single-use instance, never a substitute for the external exclusive slot."""
        require(not self._sampled and self.step in STEPS and self.step == self._scope['step']
                and self.control == self._service.control, 'sampling_instance')
        self._sampled = True
        return self._volume.collect(self._source, self._files, self.step,
                                    self.control, io=io, interval_s=interval_s)

    def _check(self, proof):
        require(self.step in STEPS and proof['group'] == self._group and
                proof['scope'] == self._scope, 'administrative_identity')

    def account(self, raw, keeper, estimate, proof, now_ns):
        """Require a complete 29J authenticated input set. Exceptions retain HOLD."""
        self._check(proof)
        desk = self._service.desk
        state, _ = self._service._bind(raw, keeper, estimate, proof, now_ns)
        terms, volumes = state['disk_input'], state['volumes']
        cost, secs = terms['cost'], terms['expected_seconds']
        require(set(cost) == {'primary', 'backup', 'control'}, 'cost')
        need = {role: desk.threshold(cost[role], secs) for role in ('primary','backup')}
        control = desk.count(cost['control'], 'control_budget', 1)
        a, b = raw['body']['rounds']
        elapsed = b['at_ns'] - a['at_ns']
        rows = {}
        for role, vol in volumes.items():
            row = rows[role] = {k: vol[k] for k in ('free','pending','extra','logs')}
            row['control'] = control if role == 'home' else 0
            row['net'] = row['free'] - sum(row[k] for k in ('pending','extra','logs','control'))
            row['written_bytes'] = vol['writes'] * 512
            row['rate_ok'] = row['written_bytes'] * desk.HOUR_NS <= 10 * desk.GB * elapsed
            row['margin'] = {k: row['net'] - n for k,n in need.items()}
            row['short'] = {k: max(0, -n) for k,n in row['margin'].items()}
        pairs = {p: rows[p]['margin']['primary'] >= 0 and rows[q]['margin']['backup'] >= 0
                 and rows[p]['rate_ok'] and rows[q]['rate_ok']
                 for p,q in (('home','evo'), ('evo','home'))}
        feasible = [k for k in rows if pairs[k]]
        choice = min(feasible, key=lambda k:(rows[k]['written_bytes'], -rows[k]['net'], k),
                     default=None)
        try:
            checked = desk.decide(state, self.step)
        except desk.Hold as error:
            require(choice is None and str(error) in ('capacity', 'rate.home', 'rate.evo'),
                    'desk_disagrees')
            disposition = 'HOLD:' + str(error)
        else:
            require(choice is not None and checked == dict(primary=choice, required=need,
                    net={k:r['net'] for k,r in rows.items()}), 'desk_disagrees')
            disposition = 'ARITHMETIC_ONLY'
        return dict(step=self.step, elapsed_ns=elapsed, billed_seconds=max(desk.MIN_SECONDS,secs),
                    cost=dict(cost), required=need, volumes=rows, primary_options=pairs,
                    candidate=choice, disposition=disposition)

    def review(self, raw, keeper, estimate, proof, now_ns, state, archive, refs):
        """Original prior-stage and holder checks remain mandatory. No start action."""
        self._check(proof)
        return self._service.review_later(raw, keeper, estimate, proof, now_ns, state, archive, refs)
