"""Read-only PC integration for P09. See PORTS.txt for independent trust inputs.
No discovery, issuance, credentials, service, writes or activation.
"""
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import stat

from bind29n2 import Registration
from claim29i import Store
from file29 import KINDS, namespace, pack, require, stable
from origin_n import bind, _unique
from registry29i import Activation, Snapshot, _pin
from relay29n import Issue, Process, LockFile


@dataclass(frozen=True)
class Approved:
    sha256: str
    activation: Activation
    purposes: tuple


@dataclass(frozen=True)
class Location:
    root: Store
    path: Path


def _location(loc):
    require(type(loc) is Location and type(loc.root) is Store
            and type(loc.path) is type(Path()) and loc.path.is_absolute()
            and loc.path.parent == loc.root.directory, 'source path')
    root = namespace(loc.root.directory)
    meta = root.stat()
    require(type(loc.root.device) is int and type(loc.root.inode) is int
            and loc.root.inode and (meta.st_dev, meta.st_ino) ==
            (loc.root.device, loc.root.inode), 'source root')
    entry = loc.path.lstat()
    require(stat.S_ISREG(entry.st_mode) and entry.st_nlink == 1
            and loc.path.resolve(strict=True) == loc.path and entry.st_ino,
            'source file')
    return entry.st_dev, entry.st_ino


def _read(loc):
    initial = _location(loc)
    data = stable(loc.path)
    require(_location(loc) == initial, 'source replaced')
    return json.loads(data, object_pairs_hook=_unique)


def _fields(obj, *keys):
    require(type(obj) is dict and set(obj) == set(keys), 'projection fields')
    return (obj[k] for k in keys)


def _store(obj):
    directory, device, inode = _fields(obj, 'directory','device','inode')
    require(type(directory) is str and Path(directory).is_absolute()
            and type(device) is int and type(inode) is int and inode, 'store fields')
    return Store(Path(directory), device, inode)


def _issue(obj, scope, expected):
    # The *whole* serialized activation must match the independent approved pin.
    activation, lock, reservation, writer, reader = _fields(
        obj,'activation','lock','reservation','writer','reader')
    require(pack(activation) == expected, 'unapproved activation')
    host, directory, path, device, inode = _fields(lock,'host','directory','path','device','inode')
    require(type(path) is str and Path(path).is_absolute(), 'lock path')
    lockfile = LockFile(host, _store(directory), Path(path), device, inode)
    return Issue(scope, lockfile, reservation, Process(*_fields(writer,'pid','incarnation')),
                 Process(*_fields(reader,'pid','incarnation')))


def sources(*, approved, coordinator, principal, control, ledger, status, clock):
    """Prepare direct_n keyword arguments in the verified loader.

    No issue is consumed. All reads in the returned verify take place
    inside the caller's original mutex. Role provenance is external.
    """
    require(type(approved) is Approved and type(approved.purposes) is tuple
            and approved.purposes and all(type(p) is str and p in KINDS
                                         for p in approved.purposes), 'approved uses')
    a = approved.activation
    _pin(a, principal)
    encoded = asdict(a)
    encoded['directory'] = str(a.directory)
    expected = pack(encoded)
    require(len({_location(loc) for loc in (control, ledger, status)}) == 3,
            'shared control file')
    require((ledger.root.device, ledger.root.inode) != (status.root.device, status.root.inode),
            'shared authority directory')

    def registrations():
        entries = _read(ledger)
        require(type(entries) is list and len(entries) == 1, 'registration count')
        digest, obj = _fields(entries[0], 'approval_sha256','registration')
        issue, store, epoch, purpose, authorized, revoked = _fields(
            obj,'issue','store','epoch','purpose','authorized','revoked')
        require(type(purpose) is str and purpose in approved.purposes, 'unapproved use')
        row = Registration(_issue(issue,a,expected), _store(store), epoch,
                           purpose, authorized, revoked)
        return coordinator, ((digest,row),)

    def clearance():
        digest, obj = _fields(_read(status),'approval_sha256','snapshot')
        activation, purpose, authorized, revoked = _fields(
            obj,'activation','purpose','authorized','revoked')
        require(pack(activation) == expected, 'clearance activation')
        return digest, Snapshot(a,purpose,authorized,revoked)

    original = bind(reference=a.reference, coordinator=coordinator, principal=principal,
                    approval_sha256=approved.sha256, registrations=registrations,
                    clearance=clearance, clock=clock)

    def verify(raw, reference):
        # direct_n has already read the stable original. Never reopen its body.
        _location(control)
        return original(raw, reference)

    return dict(reference=a.reference, principal=principal, coordinator=coordinator,
                control=control.path, verify=verify, clock=clock)
