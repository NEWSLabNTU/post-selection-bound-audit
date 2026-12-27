"""Proposed local call sites. Only original, independently authenticated modules and ports.
No imports of either station stack. No I/O at module load. No runnable or dispatch entry.
"""
import json


def require(ok):
    if not ok:
        raise ValueError('first-stage binding HOLD')


class Context142:
    # Other original writes (B10_ORDERS, cache, intent and ack) belong to the original receiver.
    names = ('common_windows','SPEED_WINDOWS','inputs','project142')

    def __init__(self, service, root, profile, permit):
        require(service.h == 142 and service.state == 'fresh')
        self.service, self.l = service, service.l
        self.root, self.permit = root, permit
        require(root.is_absolute() and str(root) == '/tmp3/thsxw_wf/wf1206')
        require(profile['host'] == 'arm-a100')
        require(profile['mig_uuid'] == 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8')
        self.config = {k:profile[k] for k in ('host','mig_uuid')}
        self.refs = {}

    def _check(self, name):
        require(self.service.state == 'spent')
        self.l.check()
        require(self.l.port.local_path(name) == str(self.root/name))

    def save(self, stem, value):
        require(len(self.refs)<len(self.names) and stem==self.names[len(self.refs)])
        name = stem+'.json'
        self._check(name)
        r = self.l.o.r
        raw = r.wire(value)+b'\n'
        digest = r.sha(raw)
        field = {'common_windows':'common_sha256','inputs':'preflight_sha256'}.get(stem)
        if field:
            require(digest == self.l.o.a['project_pin'][field])
        self.l.save(name,raw)
        ref = dict(path=str(self.root/name),sha256=digest)
        self.refs[stem] = ref
        return dict(ref)

    def read(self, ref):
        # lock_controls reads the common key list. Never allow caller-selected files.
        require('common_windows' in self.refs and ref == self.refs['common_windows'])
        name = 'common_windows.json'
        self._check(name)
        raw = self.l.read(name)
        r = self.l.o.r
        require(r.sha(raw) == ref['sha256'])
        keys = json.loads(raw)
        require(type(keys) is list and r.wire(keys)+b'\n' == raw)
        return keys


def bind241(ends13, bootstrap241, phase):
    def entry(service, spec):
        require(service.h == 241 and service.state == 'fresh')
        ends13.enter241(bootstrap241, phase, service, spec)
        raise RuntimeError('expected phase exit')
    return entry


def bind142(dependencies142, root, profile):
    def entry(service, spec, permit, prior):
        ctx = Context142(service,root,profile,permit)
        # This single original entry owns bind() and enter142(). No second call to either.
        ack = dependencies142.enter142(service,ctx,prior,spec)
        require(tuple(ctx.refs) == ctx.names and service.state == 'committed')
        require(ctx.service.l.o.r.wire(ack)+b'\n' == ctx.service.l.read('project.ack'))
        # The supervisor reads the independently persisted records after the child exits.
    return entry


def relay_pc(history, join142_pc, order, authority):
    """Foreground only. Call only with a verified loaded join142_pc and original registrar port."""
    return join142_pc.relay_one(history.Registrar(order,authority),dict(order.spec))
