"""In-domain P09 service. The reader custodian injects the registry and principal.

current() returns an independently authenticated immutable Permit for this
issue and stage. locate() resolves the current object directory independently.
Both are zero-argument reads. The issuer must keep the private namespace
exclusive and immutable throughout the call. No writer endpoint is needed.
"""
from dataclasses import dataclass
from pathlib import Path

from file29 import KINDS, namespace, observe, require, token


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

    def lookup(self, auth, kind):
        permit = self._registry.current()
        require(type(permit) is Permit and permit.authorized is True, 'authorization')
        expected = permit.binding
        service = self._service
        require(type(expected) is service.Binding and type(auth) is service.Binding,
                'binding type')
        require(type(kind) is str and kind == permit.purpose and kind in KINDS,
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
        # Check all Binding fields, including ordered keys and the version lists.
        # Token comparison also distinguishes JSON true from the integer 1.
        require(auth == expected and token(auth) == token(expected), 'request binding')
        path = check_address(self._registry, permit)
        result = observe(path, expected, permit.purpose, self.identity)
        check_address(self._registry, permit)
        current = self._registry.current()
        require(current == permit and current.authorized is True, 'authorization changed')
        return result
