"""PC integration candidate only. No readers, stores, grants, host creation or CLI.
The trusted caller must authenticate the entire source set and service boundaries.
Private inputs and the returned references must stay inside that process.
"""
from dataclasses import dataclass
from hashlib import sha256
from types import SimpleNamespace as NS


@dataclass(frozen=True)
class Scope:
    batch: str
    generation: int
    package_sha: str
    key_sha: str
    day_sha: str
    roster: tuple


@dataclass(frozen=True)
class Receipt:
    batch: str
    generation: int
    package_sha: str
    key_sha: str
    purpose: str
    reference: str
    digest: str


class Stop(RuntimeError):
    pass


def need(ok, reason):
    if not ok:
        raise Stop(reason)


def arrays(rows, metrics, seeds):
    for row in rows:
        yield row['target_xy']
        yield row['mask30']
        for s in seeds:
            yield from row['predictions_by_seed'][s]
    for item in metrics:
        yield item[3]


def run(lib, host, capture, scope, day_bytes, services):
    """Consume one authenticated, already populated Capture. No fallback or retry.
    services supplies lease/codec/writer/reader, original check and save interfaces,
    independent validation of prior saves and the original scale argument.
    """
    W = lib.wire
    failure = None
    primary = None
    receipts = {}
    closed = False

    def checkpoint(stage):
        if failure is not None:
            raise failure
        need(lease.live(scope, host, capture, stage) is True, 'lease')
        need(host.main is main and main.packages is packages, 'host identity')
        if not closed:
            need(len(rows) == len(capture.rows) and len(metrics) == len(capture.metrics)
                 and all(x is y for x, y in zip(rows, capture.rows))
                 and all(x is y for x, y in zip(metrics, capture.metrics)), 'replacement')
        need(tuple(r['key'] for r in rows) == ordered == tuple(main.keys), 'row order')
        current = tuple(arrays(rows, metrics, W.SEEDS))
        need(len(current) == len(held) and
             all(x is y and not x.flags.writeable for x, y in zip(current, held)), 'buffer')

    def store(kind, value):
        checkpoint('prepare.' + kind)
        need(kind not in receipts and (kind == 'primary' or primary is not None), 'write order')
        raw = services.encode(kind, value)
        need(type(raw) is bytes and raw, 'encoding')
        digest = sha256(raw).hexdigest()
        checkpoint('put.' + kind)
        ref = services.writer.put_once(scope, kind, raw)
        need(type(ref) is str and ref and ref not in {v.reference for v in receipts.values()},
             'receipt reference')
        checkpoint('read.' + kind)
        # Lookup by independent scope and purpose, never pass the put response to the reader.
        observed, body = services.reader.read(scope, kind)
        expected = Receipt(scope.batch, scope.generation, scope.package_sha,
                           scope.key_sha, kind, ref, digest)
        need(type(observed) is Receipt and observed == expected, 'returned identity')
        need(type(body) is bytes and body == raw and sha256(body).hexdigest() == digest,
             'returned payload')
        checkpoint('confirmed.' + kind)
        receipts[kind] = observed
        return observed

    def commit(value):
        nonlocal primary
        primary = store('primary', value)
        return primary

    def resolve(ref):
        need(primary is not None and ref is primary, 'primary identity')
        return primary.digest

    def protected(stage, fn):
        # Original optional wrappers can catch Exception. Re-raise outside them
        # before allowing the next operation, including after the last one.
        def call(*args, **kwargs):
            nonlocal failure
            try:
                checkpoint(stage)
                return fn(*args, **kwargs)
            except Exception as exc:
                failure = exc
                raise
        return call

    def saved(kind, provider):
        def save(opener, *args, **kw):
            need(kw['package_sha'] == scope.package_sha and
                 kw['primary_sha'] == resolve(primary), 'previous write binding')
            out = provider.save(opener, *args, **kw)
            checkpoint('verify.' + kind)
            need(services.check_saved(scope, kind, primary, out) is True, 'previous receipt')
            return out
        return protected(kind, save)

    def after(h, put, pred):
        out = lib.after.complete(h, put, pred)
        checkpoint('after.primary')
        return out

    def complete(h, *, operations, **kw):
        nonlocal closed

        def steps():
            for name, op in operations:
                checkpoint('before.' + name)
                yield name, op
                if wire.fatal is not None:
                    raise wire.fatal
                checkpoint('after.' + name)

        out = capture.complete(h, operations=steps(), **kw)
        closed = True
        need(capture.spent and not capture.rows and not capture.metrics, 'capture close')
        checkpoint('borrowed')
        return out

    lease = services.acquire(scope, host, capture)
    try:
        main = host.main
        need(type(scope) is Scope and type(scope.roster) is tuple and scope.roster
             and not capture.spent and not capture.errors, 'entry')
        packages = main.packages
        rows, metrics = tuple(capture.rows), tuple(capture.metrics)
        held = tuple(arrays(rows, metrics, W.SEEDS))
        ordered = tuple(r[0] for r in scope.roster)
        checkpoint('entry')
        need(type(day_bytes) is bytes and sha256(day_bytes).hexdigest() == scope.day_sha
             and lib.flow.keys(packages) == scope.key_sha, 'batch binding')
        for s in W.SEEDS:
            pack = packages[s]
            W.check_order(scope.roster, tuple(W.header(r, w)
                          for r, w in zip(pack['metadata']['rows'], pack['windows'])))
        need(tuple((e[0], e[1], e[2]) for e in metrics) ==
             tuple((s, i, k) for i, k in enumerate(ordered) for s in W.SEEDS), 'metric order')
        proxy = NS(rows=capture.rows, metrics=capture.metrics, complete=complete)
        wire = W.Batch(lib, scope.roster, lambda r: r is primary and primary is not None)
        means = NS(MENUS=services.means.MENUS, save=saved('means', services.means))
        prior, extra = wire.run(proxy, host, prior=lib.joint, post=lib.post, daily3=lib.daily3,
            means=means, day_bytes=day_bytes, day_sha=scope.day_sha, key_sha=scope.key_sha,
            open_means=services.open_means, link=lib.link, sections=lib.sections, six=lib.six,
            ret=NS(save=saved('retention', services.ret)), core=lib.core, join=lib.join,
            sec=lib.bands.v2, scale=services.scale, open_new=services.open_new,
            package_sha=scope.package_sha, primary_sha=protected('resolve', resolve),
            adapter=lib.bands.v2, choice=lib.choice, commit=commit,
            predictions=NS(check=protected('predictions', services.predictions.check)),
            after_host=NS(complete=after))
        checkpoint('return')
        need(closed and prior[0][0][0] is primary and
             set(extra) == {'label', 'forced', 'bilateral'}, 'return structure')
        # Preserve prior exactly in memory; its opaque primary receipt stays out of the codec.
        store('prior', (prior[0][0][1], prior[0][1], prior[1]))
        for kind in ('forced', 'bilateral'):
            store(kind, {'label': extra['label'], kind: extra[kind]})
        return prior, extra, receipts
    finally:
        lease.release()
