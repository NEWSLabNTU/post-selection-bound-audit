"""In-domain P09 service. The reader custodian injects the registry and principal.

current() returns an independently authenticated immutable Permit for this
issue and stage. locate() resolves the current object directory independently.
Both are zero-argument reads. The issuer must keep the private namespace
exclusive and immutable throughout the call. No writer endpoint is needed.
"""
from dataclasses import asdict, dataclass
from pathlib import Path

from file29 import KINDS, namespace, observe, pack, require


@dataclass(frozen=True)
class Permit:
    binding: object
    purpose: str
    directory: Path
    device: int
    inode: int
    authorized: bool


def check_address(registry, permit):
    path = namespace(registry.locate())
    require(path == permit.directory, 'unregistered address')
    info = path.stat()
    require(info.st_ino != 0 and (info.st_dev, info.st_ino) ==
            (permit.device, permit.inode), 'directory identity')
    return path


class Reader:
    def __init__(self, service, registry, principal):
        self._service = service
        self._registry = registry
        self._principal = principal

    @property
    def identity(self):
        return self._principal

    def _validate(self, permit, kind):
        require(type(permit) is Permit and permit.authorized is True, 'authorization')
        expected = permit.binding
        service = self._service
        require(type(expected) is service.Binding,
                'binding type')
        require(type(permit.purpose) is str and kind == permit.purpose and kind in KINDS,
                'purpose')
        require(expected.domain == service.DOMAIN and expected.batch
                and type(expected.generation) is int and expected.package
                and expected.day and expected.keys, 'registered scope')
        require(self.identity and expected.writer_id and self.identity == expected.reader_id
                and self.identity != expected.writer_id, 'reader identity')
        require(tuple(k for k, _ in expected.systems) == service.SYSTEMS
                and tuple(k for k, _ in expected.external) == service.EXTERNAL
                and expected.software and all(type(v) is str and v for _, v in
                    expected.systems + expected.software + expected.external), 'versions')
        require(isinstance(permit.directory, Path) and type(permit.device) is int
                and type(permit.inode) is int, 'directory type')
        return pack(asdict(expected))

    def lookup(self, auth, kind):
        require(type(auth) is self._service.Binding and type(kind) is str, 'request type')
        permit = self._registry.current()
        encoded = self._validate(permit, kind)
        require(auth == permit.binding and pack(asdict(auth)) == encoded, 'request binding')
        path = check_address(self._registry, permit)
        result = observe(path, permit.binding, permit.purpose, self.identity)

        current = self._registry.current()
        current_bytes = self._validate(current, kind)
        require(current_bytes == encoded and current.binding == permit.binding,
                'binding changed')
        require((current.directory, current.device, current.inode) ==
                (permit.directory, permit.device, permit.inode), 'directory changed')
        check_address(self._registry, current)
        return result
