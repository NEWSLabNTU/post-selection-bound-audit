"""P06 29J. Inputs from independently authenticated holders. No ticket or CLI.
All exceptions mean HOLD. Never use a receipt hash here as an authority check.
"""
from copy import deepcopy
import json
import math


class Hold(Exception):
    pass


def need(ok, reason):
    if not ok:
        raise Hold(reason)


def route(src, files, step):
    desk = src.module(files, 'desk29j.py')
    binding = json.loads(src.checked(files, 'BINDINGS_0607.in.json'))
    need(step in desk.STEPS, 'step')
    index = desk.STEPS.index(step)
    row = binding['sequence'][index]
    ext = src.checked(files, step + '.in')
    spec = json.loads(ext)['spec_template']
    need(desk.sha(ext) == row['extension']['sha256'] and
         row['step'] == spec['step'] == step and spec['split'] == 'dev' and
         row['seed'] == spec['seed'] and row['mode'] == spec['mode'] == step.split('_')[-1]
         and row['purpose'] == (desk.F if index % 2 == 0 else 'scoring')
         and spec['control'] == desk.CONTROL_ROOT + step, 'route')
    return desk, row, spec['control']


def collect(src, files, step, control, *, io, interval_s):
    """Caller supplies the separately reviewed interval and adapter. No default I/O.
    Only step 1 can call disks06.disks. Other steps reuse read-only per-device code.
    """
    desk, row, target = route(src, files, step)
    need(control == target, 'wrong_control')
    need(io is not None and type(interval_s) in (float, int) and
         math.isfinite(interval_s) and interval_s > 0, 'sampling')
    disk = src.module(files, 'disks06.py')
    need(desk.PARENTS == disk.PARENTS, 'roots')
    if step == desk.STEPS[0]:
        return disk.disks(desk.PARENTS, target, io=io, interval_s=interval_s)

    def current():
        t = desk.count(io.now(), 'clock', 1)
        parents, ids, keys = {}, {}, {}
        for role, path in desk.PARENTS.items():
            parents[role], ids[role], keys[role] = disk._one(io, path, role)
        need(len(ids['home']) == len(ids['evo']) == 4 and
             all(u != v for u,v in zip(ids['home'], ids['evo'])) and
             parents['home']['st_dev'] != parents['evo']['st_dev'], 'shared_device')
        dev = desk.count(io.directory(target, False), 'control_dev', 1)
        need(dev == parents['home']['st_dev'], 'control_device')
        return dict(at_ns=t, parents=parents), (keys, dev)

    a, before = current()
    io.pause(interval_s)
    b, after = current()
    need(before == after and a['at_ns'] < b['at_ns'], 'sample_change')
    need(all(a['parents'][k]['write_sectors'] <= b['parents'][k]['write_sectors']
             for k in desk.PARENTS), 'counter_wrap')
    return dict(control=target, control_dev=after[1], rounds=[a,b])


def _charges(admin, body, keeper):
    """Retain the old global obligation identity. Only outstanding bytes are billed."""
    last = body['rounds'][1]['parents']
    by_dev = {r['st_dev']:k for k,r in last.items()}
    log_dev = keeper['station_log']['dev']
    need(len(by_dev) == 2 and type(log_dev) is int and log_dev in by_dev, 'log_dev')
    need(keeper['charges_complete'] is True and type(keeper['charges']) is list, 'incomplete')
    groups = {'promise':'pending', 'shared':'extra', 'log':'logs'}
    result = {k:{v:{} for v in groups.values()} for k in last}
    seen = {}
    for c in keeper['charges']:
        need(set(c) == {'obligation','dev','kind','total','reflected'}, 'charge_fields')
        tag, dev, kind = c['obligation'], c['dev'], c['kind']
        need(admin.text(tag) and type(dev) is int and dev in by_dev and kind in groups
             and admin.amount(c['total']) and admin.amount(c['reflected']) and
             c['total'] >= c['reflected'], 'obligation')
        need(kind != 'log' or dev == log_dev, 'log_volume')
        need(tag not in seen or seen[tag] == c, 'conflict')
        seen[tag] = c
        result[by_dev[dev]][groups[kind]][tag] = c['total'] - c['reflected']
    need(result[by_dev[log_dev]]['logs'], 'log_estimate')
    return result


def _state(desk, admin, receiver, row, raw, keeper, estimate, proof, now_ns):
    """The holder independently certifies group, disjointness and validity interval.
    A window covers both captures and the actual decision time. No default lifetime.
    """
    step = row['step']
    base = {k:row[k] for k in ('step','seed','purpose')}
    scope = proof['scope']
    need(type(scope) is dict and type(scope['seed']) is int
         and all(scope[k] == v for k,v in base.items()), 'scope')
    if scope != base:
        need(set(scope) == set(base) | {'issue','lease'} and
             all(admin.text(scope[k]) for k in ('issue','lease')), 'lease')
    need(keeper['scope'] == estimate['scope'] == raw['scope'] == scope, 'scope')
    need(raw['kind'] == 'disks' and raw['recipient'] == receiver.RECEIVER and
         admin.text(raw['origin']) and admin.text(estimate['origin']), 'disk_origin')
    need(admin.text(proof['group']), 'group')
    for name, obj in (('disks', raw), ('keeper', keeper), ('estimate', estimate)):
        ref = proof['refs'][name]
        need(ref['group'] == proof['group'] and admin.digest(ref['receipt']) and
             ref['projection'] == admin.pin(obj), 'binding.' + name)
    need(proof['disjoint'] is True and proof['fresh_at_handoff'] is True, 'fresh_review')
    body = raw['body']
    route = dict(parents=desk.PARENTS, control=desk.CONTROL_ROOT + step)
    compact = receiver._disks(admin, route, body)
    a,b = compact['rounds']
    start, end = proof['window_ns']
    need(all(type(v) is int and v>0 for v in (start, now_ns, end)) and
         start <= a['at_ns'] < b['at_ns'] <= now_ns < end, 'fresh_window')
    ns = desk.count(estimate['duration_ns'], 'duration', 1)
    terms = dict(body=body, step=step, cost=estimate['cost'], charges=_charges(admin,body,keeper),
                 expected_seconds=(ns + 999999999)//1000000000)
    volumes, elapsed = desk.adapt(body, step, terms['charges'])
    need(elapsed == b['at_ns'] - a['at_ns'], 'elapsed')
    return dict(disk_input=terms, fresh=True, volumes=volumes), compact


def _old_view(volumes):
    # Equality check only. This decimal byte projection is never used to price the disks.
    view = deepcopy(volumes)
    for r in view.values():
        r['writes'] *= 512
        r['extra'] += r.pop('logs')
    return view


class _FirstDesk:
    """Short lived, internal to one preview or one review call."""
    def __init__(self, desk, mapped):
        self.desk, self.mapped = desk, mapped
        self.PARENTS = desk.PARENTS

    def _merge(self, s):
        need(s['fresh'] is True and s['volumes'] == _old_view(self.mapped['volumes'])
             and 'disk_input' not in s, 'different_projection')
        return dict(s, **self.mapped)

    def volumes(self, s, mode):
        return self.desk.volumes(self._merge(s),mode,step=self.desk.STEPS[0])

    def review(self, i, s, archive, refs):
        need(i == 0 and not archive, 'first_only')
        return self.desk.review(i,self._merge(s),archive,refs)


class Volumes:
    def __init__(self, src, files, step):
        self.desk, self.row, self.control = route(src, files, step)
        self.admin = src.module(files, 'admin_link.py')
        self.receiver = src.module(files, 'receive06.py')
        self.entry = src.module(files, 'entry29.py') if step == self.desk.STEPS[0] else None

    def _bind(self, raw, keeper, estimate, proof, now_ns):
        return _state(self.desk,self.admin,self.receiver,self.row,
                      raw,keeper,estimate,proof,now_ns)

    def layout(self, raw, keeper, estimate, proof, now_ns):
        # Standalone layout only. Prior-step receipts not needed to test the arithmetic.
        state, _ = self._bind(raw,keeper,estimate,proof,now_ns)
        return self.desk.decide(state,self.row['step'])

    def receive_first(self, packets, independent, authority, estimate, proof, now_ns):
        """Run the original 29D ingress. The four original sources remain independent."""
        need(self.entry is not None, 'first_only')
        route = dict(parents=self.desk.PARENTS,control=self.control)
        names = {'initial','log_meta','costs','disks'}
        need(set(packets) == set(independent) == names and
             all(independent[k]['group'] == proof['group'] for k in names), 'layout_group')
        need(all(independent['disks'][k] == proof['refs']['disks'][k]
                 for k in ('receipt','projection','group')), 'disk_source')
        owner = self
        class Preview:
            @staticmethod
            def preview_06(admin, desk, sample, costs):
                raw = packets['disks']
                state, compact = owner._bind(raw,costs,estimate,proof,now_ns)
                need(sample['origin'] == raw['origin'] and
                     all(sample[k] == v for k,v in compact.items()), 'sample')
                return owner.entry.preview_06(admin,_FirstDesk(desk,state),sample,costs)
        result = self.receiver.receive(self.admin,self.desk,Preview,route,packets,independent,authority)
        need(result['review']['layout'] is not None, 'layout_missing')
        return result

    def review_first(self, raw, estimate, proof, now_ns, *, reviewed, environment, keeper,
                     sample, initial, approved, received, checks, historical, current):
        """Full original 06 review. A preliminary layout cannot be promoted to this input."""
        need(self.entry is not None, 'first_only')
        state, compact = self._bind(raw,keeper,estimate,proof,now_ns)
        need(sample['origin'] == raw['origin'] and sample['scope'] == proof['scope'] and
             all(sample[k] == v for k,v in compact.items()), 'sample')
        return self.entry.review_06(self.admin,_FirstDesk(self.desk,state),self.row,
                    reviewed,environment,keeper,sample,initial,approved,received,checks,historical,current)

    def review_later(self, raw, keeper, estimate, proof, now_ns, state, archive, refs):
        """Keep original archive checks. No step can substitute the first collector."""
        i = self.desk.STEPS.index(self.row['step'])
        need(i > 0 and not {'disk_input','volumes'}.intersection(state), 'later_only')
        need(state['fresh'] is True and {'issue','lease'} <= proof['scope'].keys()
             and refs[i]['seed'] == self.row['seed'], 'later_scope')
        mapped, _ = self._bind(raw,keeper,estimate,proof,now_ns)
        return self.desk.review(i,dict(state,**mapped),archive,refs)
