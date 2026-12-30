"""P09 wrapper around the unchanged 28 December application service.

The authenticated provider injects its authority, lease, original inputs,
emitter, codec, prior services, separate read RPC and one-use output directory.
No code here obtains authority or identifies any research directory.
"""
from hashlib import sha256
from types import SimpleNamespace as NS
from weakref import ref
from file29 import Writer, require, KINDS


def fingerprint(array):
    require(not array.flags.writeable, 'writable first buffer')
    data = memoryview(array).cast('B') if array.flags.c_contiguous else array.tobytes()
    return array.shape, array.dtype.str, sha256(data).digest()


class First:
    """Only weak handles and fixed-size digests, never a second saved window."""
    def __init__(self, arrays):
        self.values = tuple((ref(v), fingerprint(v)) for v in arrays)
        require(self.values, 'empty first row')

    def check(self):
        for weak, saved in self.values:
            v = weak()
            require(v is not None, 'first expired')
            require(fingerprint(v) == saved, 'first content')


def run(service, lib, scope, packs, day, versions, observed, site, emit, *,
        authority, directory, writer_id, reader):
    """Call once with authenticated independent authority and original site services.

    site.enter is still the real lease boundary. Caller controls root exclusivity
    across machines and identities. Failure leaves the attempt in place.
    """
    require(service.PURPOSES == KINDS and reader.identity == authority.reader_id
            and authority == observed and type(authority) is service.Binding,
            'endpoint scope')
    require((scope.batch, scope.generation, scope.key_sha, scope.package_sha, scope.day_sha)
            == (authority.batch, authority.generation, authority.keys,
                authority.package, authority.day), 'scope')
    writer = Writer(directory, writer_id)
    writer.begin(authority)
    physical = site.enter(scope)
    logical = False
    capture = None
    first = None
    def valid(signed, stage):
        require(not logical and signed == authority and physical.binding == authority,
                'generation')
        if physical.valid(signed, stage) is not True:
            return False
        if stage in ('handoff','put.primary','confirmed.primary','borrowed',
                     'return','confirmed.bilateral'):
            require(first is not None, 'first missing')
            first.check()
        if stage.startswith('confirmed.'):
            writer.confirmed(stage.split('.',1)[1])
        return True

    def release():
        nonlocal logical
        require(not logical, 'double return')
        logical = True

    def enter(sc):
        require(sc is scope and not logical, 'scope entry')
        return NS(binding=physical.binding, valid=valid, release=release)

    def install(*args, **kwargs):
        nonlocal capture
        require(capture is None, 'duplicate install')
        capture = kwargs['p7_module']
        return site.host.Host(*args, **kwargs)

    def stream(push):
        def accept(*args, **kwargs):
            nonlocal first
            push(*args, **kwargs)
            if first is None:
                require(len(capture.rows) == 1 and len(capture.metrics) == 3, 'first capture')
                first = First(lib.parent.arrays(capture.rows, capture.metrics, service.SYSTEMS))
        emit(accept)

    try:
        bound = NS(enter=enter, writer=writer, reader=reader, host=NS(Host=install),
                   **{k:getattr(site,k) for k in (
                       'inputs','p7','encode','ret','means','open_new','open_means',
                       'check_saved','predictions','scale')})
        outcome = service.consume(lib, scope, packs, day, versions, observed, bound, stream)
        require(logical and writer.index == len(KINDS) and writer.pending is None, 'not confirmed')
        return outcome
    finally:
        # Do not physically return borrowed buffers inside consume's own frame.
        capture = first = None
        physical.release()
