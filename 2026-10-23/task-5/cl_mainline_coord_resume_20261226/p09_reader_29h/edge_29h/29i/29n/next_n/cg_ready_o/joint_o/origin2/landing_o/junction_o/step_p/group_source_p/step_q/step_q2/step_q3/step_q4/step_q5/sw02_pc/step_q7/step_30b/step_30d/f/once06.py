"""Independent-only one-shot activation. No CLI, authority, paths or account setup."""
from dataclasses import asdict
import hashlib
import json
import os
import stat
import sys
import types

SEED = 20261006
WATCH = '45c0401c1e82ed7509584002aae91091009ca841f7fb83028c4d9a971b0deeef'
SERVICE = 'aa858a4fe41ef40a1b55c7a5626a749a547b819b8a76085661993b224e4b6995'
HOST = '7353cb447668d348270b340a0d7150d0fb1ecbf5c0265cef6d8da2c056453e32'
DELTA = '1f4d09bb613dd71af6647f69a0a7c2d802ef7f98d272661ad8fecf1e843886fa'
DESKS = ('control', 'observer', 'vault')


def require(value):
    if not value:
        raise ValueError('independent launch held')


def wire(obj):
    return (json.dumps(obj, ensure_ascii=False, allow_nan=False, sort_keys=True,
                       separators=(',', ':')) + '\n').encode('utf8')


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pinned(data, expected):
    require(type(data) is bytes and sha(data) == expected)


def _watch(source):
    pinned(source, WATCH)
    module = types.ModuleType('watch30d')
    exec(compile(source, 'watch30d.py', 'exec', dont_inherit=True), vars(module))
    require(module.SOURCE == SERVICE and module.ROLES == DESKS)
    return module


def _scope(plan):
    require(plan.profile == 'BOUND_DEV' and type(plan.tickets) is tuple and
            tuple(t.seed for t in plan.tickets) == (SEED, 20261007, 20261008))
    return dict(plan=sha(wire(asdict(plan))), ticket=asdict(plan.tickets[0]))


def _name(role, seed):
    # Scope does NOT depend on batch, release number, pid, software or time.
    require(role in ('dispatch',) + DESKS and type(seed) is int and seed == SEED)
    return 'p09-cg-f0-dev-%d-%s.spent' % (seed, role)


def _create(name, raw, **location):
    mode = (os.O_CREAT | os.O_EXCL | os.O_RDWR | getattr(os, 'O_BINARY', 0)
            | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_CLOEXEC', 0))
    fd = os.open(name, mode, 0o600, **location)
    try:
        require(os.write(fd, raw) == len(raw))
        os.fsync(fd)
        os.lseek(fd, 0, os.SEEK_SET)
        require(os.read(fd, len(raw)+1) == raw)
        return os.fstat(fd)
    finally:
        os.close(fd)


def _consume(root, role, scope):
    """Only on preauthorized original protected storage. No retry or cleanup."""
    descriptor, expected = root
    require(sys.platform == 'linux' and sys.flags.isolated and sys.flags.dont_write_bytecode
            and not sys.flags.optimize and type(descriptor) is int
            and not os.get_inheritable(descriptor))
    parent = os.dup(descriptor)
    try:
        def verify_parent():
            st = os.fstat(parent)
            require(stat.S_ISDIR(st.st_mode) and (st.st_dev, st.st_ino) == expected
                    and st.st_uid == os.geteuid() == os.getuid() > 0 and not st.st_mode & 0o022)
        verify_parent()
        name = _name(role, scope['ticket']['seed'])
        raw = wire(dict(scope=scope, role=role, host=HOST, delta=DELTA,
                        monitor=WATCH, services=SERVICE))
        created = _create(name, raw, dir_fd=parent)
        os.fsync(parent)
        verify_parent()
        present = os.stat(name, dir_fd=parent, follow_symlinks=False)
        require(os.path.samestat(created, present) and stat.S_ISREG(present.st_mode)
                and present.st_nlink == 1 and present.st_size == len(raw)
                and present.st_uid == os.geteuid() and stat.S_IMODE(present.st_mode) == 0o600)
    finally:
        os.close(parent)


class _Local:
    def __init__(self, original, root, role, scope):
        self.original, self.root = original, root
        self.role, self.bound = role, wire(scope)
        self.used = False

    def __getattr__(self, name):
        return getattr(self.original, name)

    def spend(self, scope):
        require(not self.used and wire(scope) == self.bound)
        self.used = True
        _consume(self.root, self.role, scope)
        return True


class _Group(_Local):
    def begin(self):
        # Original begin authenticates the existing issue and arms loss protection.
        # It must not release delivery or start any consumer.
        require(self.original.begin() is True)
        return self.spend(json.loads(self.bound))


class _Service(_Local):
    def arm(self, scope, me):
        require(self.original.role == self.role and wire(scope) == self.bound)
        require(self.original.arm(scope, me) is True)
        return self.spend(scope)


def dispatch06(manager, *, plan, root, monitor, seconds, grace):
    """Called only inside the approved dispatch owner for this exact Plan."""
    watch = _watch(monitor)
    once = _Group(manager, root, 'dispatch', _scope(plan))
    return watch.supervise(once, seconds=seconds, grace=grace)


def service06(site, *, root, monitor, services, manager_socket, manager_pin):
    """Separate process per real origin. Original guards and service code remain intact."""
    try:
        require(site.role in DESKS and type(site.seed) is int and site.seed == SEED)
        pinned(services, SERVICE)
        watch = _watch(monitor)
        once = _Service(site, root, site.role, _scope(site.plan))
    except BaseException:
        manager_socket.close()
        raise
    return watch.service(once, manager_socket, manager_pin, services)
