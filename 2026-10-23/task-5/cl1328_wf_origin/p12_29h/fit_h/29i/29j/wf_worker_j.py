"""Only the Wayformer child of the unmodified C4513 supervisor.
Unbound source is inert. At review only the public, original-provider code digest
is inserted by review_j.material. Not a ticket, an authorization or a secret.
"""
import hashlib
import re
import sys
from pathlib import Path
from types import ModuleType

HERE = Path(__file__).resolve().parent
ENTRY = 'wf_worker_j.py'
SITE = 'wf_authority_j.py'
PROVIDER_SHA256 = None
ADAPTER = HERE.parent / 'next' / 'owner_c4513.py'
ADAPTER_SHA256 = '5000dfed05edad06883e5eff1b743b1b02624d8e900136ad22900451886467c5'
BASE_SHA256 = 'c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8'


def require(ok):
    if not ok:
        raise ValueError('WF_J_BIND')


def source(path, digest):
    """Only the two fixed ordinary code files. Never load an unverified .pyc."""
    require(type(digest) is str and re.fullmatch('[a-f0-9]{64}', digest)
            and path.resolve(strict=True) == path and path.is_file())
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == digest)
    return data


def module(name, path, raw):
    # The installed tree and its original trust anchors must be protected by the owner.
    require(name not in sys.modules)
    mod = ModuleType(name)
    mod.__file__ = str(path)
    sys.modules[name] = mod
    exec(compile(raw, str(path), 'exec', dont_inherit=True), mod.__dict__)
    return mod


class External:
    """Imported once, inside the already redirected and audited worker.
    Only a qualified external custodian can supply the independently verified facts.
    """
    def __init__(self):
        self._fresh = True
        self._accept = None

    def take(self):
        fresh, self._fresh = self._fresh, False
        require(fresh)
        base = sys.modules['owner_next_r2']
        require(Path(base.__file__).resolve() == ADAPTER.parent / 'owner_next_r2.py')
        provider = HERE / SITE
        code = source(provider, PROVIDER_SHA256)
        site = module('_wf_authority_j', provider, code)
        require(callable(site.take_verified) and callable(site.retain_in_memory))
        evidence = site.take_verified()
        require(type(evidence) is tuple and len(evidence) == 2)
        current, cleared = evidence
        # Use precisely the original six process-bound fields and eight whole-object
        # records. Never extract them from the reader's route, code or observed files.
        grant = base.from_authority(current, cleared)
        self._accept = site.retain_in_memory
        return grant

    def retain(self, result):
        sink, self._accept = self._accept, None
        require(callable(sink))
        return sink(result) is True


def main():
    require(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    require(sys.argv[1:] == ['--p12-meter-worker', 'Wayformer'])
    require(Path(sys.argv[0]) == HERE / ENTRY and Path(__file__) == HERE / ENTRY)
    require(type(PROVIDER_SHA256) is str and re.fullmatch('[a-f0-9]{64}', PROVIDER_SHA256))
    mod = module('_wf_bound_c4513', ADAPTER, source(ADAPTER, ADAPTER_SHA256))
    require(mod.BASE == (ADAPTER.parent / 'owner_next_r2.py', BASE_SHA256))
    ext = External()
    return mod.worker(ext.take, ext.retain)


if __name__ == '__main__':
    try:
        status = main()
    except BaseException:
        status = 1
    raise SystemExit(status)
