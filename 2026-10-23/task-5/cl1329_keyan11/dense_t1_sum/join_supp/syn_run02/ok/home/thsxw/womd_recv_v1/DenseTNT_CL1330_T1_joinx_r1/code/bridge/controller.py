"""CL1312 conditional endpoints. Call from the original trusted process only.
No CLI. Registry owns authoritative credentials, durable private receipts and atomic claims.
"""
import os
from pathlib import Path
from contextlib import contextmanager, ExitStack
from . import origin, reader, admission
from .channel import Channel
from .transfer import (Source, Receiver, INDEX, ACT, B1, B2, SEEDS, WEIGHTS,
                       SIZE, N, names, private_root, need, pinned, compact, sha)

ROOT = '/home/thsxw/womd_recv_v1/densetnt_b_cl1308'
KEYS = tuple(map(str, SEEDS))
ident = reader.ident

def check_seed(grants):
    need(set(grants) == set(KEYS))
    for s in SEEDS:
        need(grants[str(s)]['seed'] == s)

class Stage:
    def __init__(self, registry, role, plan, observed):
        self.reg, self.p, self.role = registry, plan, role
        self.pin = admission.admission(registry, role, plan, observed)
        self.observed = observed
        self.claimed = set()
        if role in ('B3-source', 'B3-intake', 'B4'):
            need(plan['root'] == ROOT)
        self.order = []

    def claim(self, action, seed):
        need(ident(self.p) == self.pin and seed in (*SEEDS, 0))
        k = (action, seed)
        need(k not in self.claimed)
        self.claimed.add(k)
        # External compare-and-set on the authorized tuple. No lookup-then-spend.
        need(self.reg.consume_once(self.pin, self.role, self.p['attempt'], action, seed) is True)

    def record(self, action, seed, body):
        h = ident(body)
        need(self.reg.append_private_once(self.pin, action, seed, h, body) is True)
        return h

    def verified_grant(self, role, s, manifest):
        need(role == self.role and self.current == s)
        need((role, manifest) in (('B3-source', B1), ('B2-private-link', B2)))
        g = self.p['origin'][str(s)]
        need(g['seed'] == s and g['build'] == self.p['builds'][str(s)])
        need(self.reg.verify_bound_evidence('origin', ident(g), self.p) is True)
        return g

    @contextmanager
    def one(self, s, endpoints):
        need(len(self.order) < 3 and SEEDS[len(self.order)] == s)
        self.current = s
        self.claim('open', s)
        self.order.append(s)
        try:
            with ExitStack() as stack:
                self.stack = stack
                pair = self.p['pair'][str(s)]
                pinned(pair)
                endpoint = stack.enter_context(endpoints.open_once(self.pin, self.role, s, pair))
                self.ch = Channel(endpoint, pair, s, self.role in ('B3-source','B2-private-link'))
                yield self.ch
                need(self.ch.state == 'complete')
        except BaseException:
            self.record('hold', s, dict(stage=self.role, seed=s, state='unreconciled'))
            raise

class Transport(Stage):
    def header(self):
        return dict(root=ROOT, route=self.p['route'], seed=self.current,
                    bytes=SIZE, anchor=self.p['anchors'][str(self.current)])

    def pinned_readonly_directories(self, roots, identities):
        need(self.role == 'B3-source' and tuple(roots) == origin.MAIN)
        fds = []
        for p, key in zip(roots, identities, strict=True):
            fd = os.open(p, os.O_RDONLY | os.O_NOFOLLOW | os.O_DIRECTORY)
            self.stack.callback(os.close, fd)
            a = os.fstat(fd)
            need([a.st_dev,a.st_ino] == key)
            fds.append(fd)
        return fds

    def verified_origin(self, anchor):
        s = self.current
        need(anchor['seed'] == s and anchor['build'] == self.p['builds'][str(s)])
        need(ident(anchor) == self.p['anchors'][str(s)])
        need(self.reg.verify_bound_evidence('anchor', ident(anchor), self.p) is True)
        self.anchor = anchor
        return True

    def claim_once(self, anchor, pipe):
        need(self.role == 'B3-source' and self.ch is pipe and anchor == self.anchor)
        self.claim('export', self.current)
        return True

    def finish_and_check_ack(self, pipe, footer):
        need(pipe is self.ch and footer['source'] == self.anchor)
        s = self.current
        fh = sha(compact(footer))
        self.record('sent-footer', s, dict(footer=fh, payload=footer['stream_sha256']))
        ack = pipe.finish(footer)
        need(set(ack) == {'seed','payload','footer','manifest','index','intake'})
        for k in ('payload','footer','manifest','index','intake'):
            pinned(ack[k])
        need(ack['seed'] == s and ack['payload'] == footer['stream_sha256'] and ack['footer'] == fh)
        obj = dict(model='densetnt', seed=s, file=names(s)[0], source=self.anchor,
                   stream_sha256=ack['payload'], index_sha256=ack['index'], bytes=SIZE,
                   rows=N, row_bytes=2933, windows=5858, footer_sha256=fh)
        need(sha(compact(obj)) == ack['manifest'])
        self.record('acknowledged', s, ack)
        pipe.state = 'complete'
        return True

    def claim_intake_once(self, s, root, channel, n):
        need(self.role == 'B3-intake' and s == self.current and self.ch is channel)
        need(str(root) == ROOT and n == SIZE and self.root == root)
        need(self.root_key == root_identity(root))
        expected = {f for prev in self.order[:-1] for f in names(prev)}
        need({p.name for p in root.iterdir()} == expected)
        v = os.statvfs(root)
        need(v.f_frsize == self.observed['block'])
        left = 4-len(self.order)
        need(v.f_favail >= self.p['reserved_inodes'] + 3*left)
        quota = self.reg.remaining_quota(self.pin, ROOT)
        need(type(quota) is int and quota > 0)
        minimum = left*((SIZE+v.f_frsize-1)//v.f_frsize)*v.f_frsize
        need(min(quota,v.f_bavail*v.f_frsize) >= minimum+self.p['leave']+self.p['remaining_extra'][str(s)])
        self.claim('intake', s)
        channel.ready(self.header())
        return True

    def independent_native(self, h):
        need(self.role == 'B3-intake' and h == INDEX)
        if not hasattr(self, 'native'):
            self.native = origin.data(reader.NATIVE, h)
        return self.native

    def original_actions(self, pin):
        import shared_actions
        need(pin == ACT and sha(Path(shared_actions.__file__).read_bytes()) == pin)
        return shared_actions.actions

    def authenticate_footer_and_eof(self, channel, s, wire):
        need(channel is self.ch and s == self.current)
        footer = channel.footer(wire)
        need(set(footer) == {'source','parts','stream_sha256','bytes'})
        need(self.verified_origin(footer['source']))
        self.footer = footer
        return footer

    def verified_intake(self, s, root, footer):
        need(self.role == 'B3-intake' and s == self.current and self.ch.state == 'verified')
        need(self.root_key == root_identity(root) and footer is self.footer)
        self.claim('independent-readback', s)
        return True

    def commit_intake_once(self, s, root, mh, ix, h, fh):
        need(('independent-readback',s) in self.claimed and s == self.current)
        need(self.root_key == root_identity(root) and fh == sha(compact(self.footer)))
        f, _, m = names(s)
        st = list(reader.existing(root/f))
        need(st[2] == SIZE and h == self.footer['stream_sha256'])
        g = dict(root=str(root), seed=s, file=str(root/f), manifest=m, manifest_sha=mh,
                 checkpoint=WEIGHTS[s], index_sha=ix, payload=h, footer_sha=fh, stat=st,
                 parts=self.footer['parts'], source_anchor=self.footer['source'])
        # Retain the verified intake even if returning its signed acknowledgment fails.
        receipt = self.record('intake-verified', s, g)
        ack = dict(seed=s, payload=h, footer=fh, manifest=mh, index=ix, intake=receipt)
        self.ch.send('ack', ack, end=True)
        self.record('ack-sent', s, ack)
        self.ch.state = 'complete'
        return True

def root_identity(root):
    a = private_root(root).stat()
    return [a.st_dev, a.st_ino]

def b3(registry, role, plan, observed, endpoints):
    need(role in ('B3-source','B3-intake'))
    cap = Transport(registry, role, plan, observed)
    for key in ('anchors','pair','builds'):
        need(set(plan[key]) == set(KEYS))
        for h in plan[key].values():
            pinned(h)
    need(len(set(plan['pair'].values())) == 3)
    if role == 'B3-source':
        check_seed(plan['origin'])
    else:
        cap.root = private_root(ROOT)
        cap.root_key = root_identity(cap.root)
        need(cap.root_key == observed['root_identity'] and not any(cap.root.iterdir()))
        extra = [plan['remaining_extra'][k] for k in KEYS]
        need(all(type(n) is int and n > 0 for n in extra) and extra[0] == plan['index_and_peak'])
    for s in SEEDS:
        with cap.one(s, endpoints) as pipe:
            if role == 'B3-source':
                pipe.ready(cap.header())
                cap.claim('producer-evidence-and-source-lease', s)
                from .open22 import open_local
                need(open_local(cap,s,pipe).transfer() is True)
            else:
                need(Receiver(cap,s,cap.root).accept(pipe) is True)
    return cap.record('role-closed', 0, dict(role=role,seeds=cap.order,plan=cap.pin))
