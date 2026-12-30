"""In-process candidate. No paths, credentials, research reader or launch.
A trusted importer supplies modules and observed source identities. A separate
custodian authenticates the historical bindings and owns the irreversible lock.
"""
from dataclasses import dataclass
from hashlib import sha256
from types import SimpleNamespace as NS
import json


VERSIONS = '4bd34c2bff0507e7db8269e95d2fd37143c29796345fc0769465a900887969b8'
SYSTEMS = (20261006, 20261007, 20261008)
PURPOSES = ('primary', 'prior', 'forced', 'bilateral')
DOMAIN = 'Wayformer/nuPlan/7b'
EXTERNAL = ('host', 'p7', 'codec', 'predictions', 'retention', 'means',
            'writer', 'reader', 'lease', 'prior_receipts')


class Mismatch(RuntimeError):
    pass


def require(condition, msg):
    if not condition:
        raise Mismatch(msg)


def digest(raw):
    return sha256(raw).hexdigest()


def version_pairs(raw):
    require(type(raw) is bytes and digest(raw) == VERSIONS, 'manifest')
    return tuple(sorted((n, d['sha256']) for n, d in json.loads(raw).items()))


@dataclass(frozen=True)
class Binding:
    domain: str
    batch: str
    generation: int
    package: str
    keys: str
    day: str
    systems: tuple
    software: tuple
    external: tuple
    writer_id: str
    reader_id: str


def identify(lib, scope, packs, day, versions, observed, signed):
    """signed must come from the authenticated owner, never from this function."""
    require(observed.software == version_pairs(versions), 'installed software')
    require(type(signed) is Binding and type(observed) is Binding and observed == signed,
            'authority binding')
    require(tuple(k for k,v in signed.external) == EXTERNAL and
            all(type(v) is str and v for k,v in signed.external), 'external versions')
    require(signed.writer_id and signed.reader_id and signed.writer_id != signed.reader_id,
            'reader separation')
    require((signed.domain, signed.batch, signed.generation, signed.package, signed.keys, signed.day)
            == (DOMAIN,scope.batch,scope.generation,scope.package_sha,scope.key_sha,scope.day_sha),
            'domain or generation')
    require(tuple(packs) == SYSTEMS and tuple((packs[s]['system'],packs[s]['ledger_sha'])
            for s in SYSTEMS) == signed.systems and tuple(k for k,_ in signed.systems) == SYSTEMS,
            'member version')
    require(lib.flow.keys(packs) == signed.keys and type(day) is bytes and digest(day)==signed.day,
            'batch sources')
    for s in SYSTEMS:
        pack = packs[s]
        lib.wire.check_order(scope.roster, tuple(lib.wire.header(r,w)
                             for r,w in zip(pack['metadata']['rows'],pack['windows'])))


class Outputs:
    """No retry. Independent channel takes binding and purpose only.
    Real services must authenticate both endpoints, persist exclusivity and
    verify the stored object's immutable metadata on read.
    """
    def __init__(self, parent, scope, auth, writer, reader, guard):
        require(writer is not reader, 'same endpoint')
        self.parent,self.scope,self.auth = parent,scope,auth
        self.writer,self.reader,self.guard = writer,reader,guard
        self.puts,self.reads=set(),set()
        self.failed=False

    def put_once(self, scope, kind, raw):
        require(not self.failed and scope is self.scope and kind in PURPOSES
                and kind not in self.puts and self.puts == self.reads, 'spent or pending')
        self.failed=True
        self.guard('write.'+kind)
        require(self.writer.identity == self.auth.writer_id, 'write endpoint')
        self.puts.add(kind)
        ref=self.writer.create(self.auth,kind,raw)
        require(type(ref) is str and ref, 'unconfirmed')
        self.failed=False
        return ref

    def read(self, scope, kind):
        require(not self.failed and scope is self.scope and self.puts-self.reads=={kind},
                'read order')
        self.failed=True
        self.guard('lookup.'+kind)
        require(self.reader.identity == self.auth.reader_id, 'read endpoint')
        # Reference, version and digest all come from the independent lookup.
        seen, purpose, ref, measured, body = self.reader.lookup(self.auth,kind)
        require(seen==self.auth and purpose==kind and type(body) is bytes
                and measured==digest(body), 'object provenance')
        receipt=self.parent.Receipt(seen.batch,seen.generation,seen.package,seen.keys,
                                    purpose,ref,measured)
        self.reads.add(kind)
        self.failed=False
        return receipt,body


def consume(lib, scope, packs, day, versions, observed, site, emit):
    """A single original producer calls emit(push). No alternate stream.
    site.enter must consume the external one-use authorization before the first
    row. The outer finally owns the physical release, including constructor errors.
    """
    lease=site.enter(scope)
    cap=host=None
    held=[]
    ended=False
    try:
        signed=lease.binding
        identify(lib,scope,packs,day,versions,observed,signed)
        def guard(stage):
            require(not ended and lease.binding == signed and
                    lease.valid(signed,stage) is True, 'lease expired')
        guard('install')
        cap=lib.post.Capture(site.p7)
        args=site.inputs
        host=site.host.Host(day,scope.day_sha,packs,comparison=args.comparison,
                actual=args.actual,roster=args.roster,exposure_bytes=args.exposure_bytes,
                exposure_sha=args.exposure_sha,exposure=args.exposure,p7_module=cap,
                same_pass=args.same_pass,isolation=args.isolation,core=args.core,report=args.report)
        require(host.main.packages is packs and host.main.next==0 and not cap.rows
                and not cap.metrics and not cap.spent,'late install')
        def push(key, predictions_by_seed, target_xy, mask_accepted, *, mask30, reason=None):
            guard('push')
            i=len(held)
            require(i<len(scope.roster) and key==scope.roster[i][0] and host.main.next==i
                    and tuple(predictions_by_seed)==SYSTEMS,'stream identity')
            cap.push(host,key,predictions_by_seed,target_xy,mask_accepted,mask30=mask30,reason=reason)
            require(not cap.errors and len(cap.rows)==i+1 and len(cap.metrics)==3*(i+1),
                    'capture incomplete')
            batch=tuple(lib.parent.arrays([cap.rows[i]],cap.metrics[3*i:],SYSTEMS))
            require(all(not x.flags.writeable for x in batch),'mutable capture')
            held.append(batch)
        emit(push)
        guard('handoff')
        require(len(held)==len(scope.roster)>0 and len(cap.rows)==len(held)
                and len(cap.metrics)==len(held)*3, 'short stream')
        before=tuple(v for part in held for v in part)
        now=tuple(v for i,row in enumerate(cap.rows)
                  for v in lib.parent.arrays([row],cap.metrics[3*i:3*i+3],SYSTEMS))
        require(len(now)==len(before) and all(a is b and not a.flags.writeable
                for a,b in zip(before,now)), 'borrow changed')
        out=Outputs(lib.parent,scope,signed,site.writer,site.reader,guard)
        acquired=False
        def acquire(sc,h,c):
            nonlocal acquired
            require(not acquired and sc is scope and h is host and c is cap,'second acquire')
            acquired=True
            def live(a,b,d,stage):
                guard(stage)
                return a is scope and b is host and d is cap
            def end():
                nonlocal ended
                require(not ended,'second close')
                ended=True
            return NS(live=live, release=end)
        serv=NS(acquire=acquire,encode=site.encode,writer=NS(put_once=out.put_once),
                reader=NS(read=out.read),ret=site.ret,means=site.means,
                check_saved=site.check_saved,open_new=site.open_new,open_means=site.open_means,
                predictions=site.predictions,scale=site.scale)
        results=lib.parent.run(lib,host,cap,scope,day,serv)
        require(ended and out.puts==out.reads==set(PURPOSES),'incomplete handoff')
        return results
    finally:
        ended=True
        held.clear()
        if cap is not None:
            cap.rows.clear()
            cap.metrics.clear()
        lease.release()
