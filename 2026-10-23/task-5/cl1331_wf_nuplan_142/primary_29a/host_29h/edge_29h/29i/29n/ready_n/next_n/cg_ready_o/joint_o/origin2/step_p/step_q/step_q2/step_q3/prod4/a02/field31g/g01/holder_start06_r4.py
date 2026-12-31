"""241 P09 development. Original CL812 admitting process, installer and holder.
The parent executes the independently admitted source once in a private namespace.
Only the dedicated anonymous pipe delivers the coordinator's original to the holder.
"""
import base64
import hashlib
import json
import os
from pathlib import Path
import runpy
import select
import socket
import stat
import subprocess
import sys
import time
from types import ModuleType

BASE = Path('/home/thsxw/wf_cg_dev_29o_a02')
ENTRY = BASE / 'n01/j/a/k/l/schedule.py'
PLAN = Path('/home/thsxw/cl788/wf1302b/plan.md')
EXE = Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python')
PREFIX = EXE.parent.parent
LIB = PREFIX / 'lib/python3.10/site-packages'
# Public software-only receipt bytes, not program grants.
SW1 = base64.b64decode('eyJjYXRhbG9nIjoiZTk5NDQ2MzMwZjQ3YzUzNWFhOGFjMGQ1M2YyNzJjMzdkMTE3ZDlkNWU4YjEwMTUwYmFjNmNiMWIzNDM3MzJmNSIsImNvZGUiOlsyMDY1LDM2NDQ5NjUyXSwiY291bnQiOjIxLCJob3N0IjoibmV3c2xhYi1zZXJ2ZXItMjQxIiwibG9naWNhbF9ieXRlcyI6MTcwMzk2LCJtYW5pZmVzdCI6ImU4N2M0ZGJiNjdhYjkxZTI3MzE1MDVhYTIwNTcyZjczZTE0OWNkYzEzYzJmZjI4MzdhMjE2NGU5NjZkOWI5ZTEiLCJwYWNrYWdlcyI6MTY2LCJweXRob24iOiIxODFmMTAzNWE0MWZiNGRjZmU2YjU2ZmQwZmM3YmJlM2JkODBlYjM2MWI1NWExZDU0YWQ0NGJjYjM2YzUwOGM4Iiwicm9vdCI6WzIwNjUsMzY0NDk2NTFdLCJzdGF0dXMiOiJTT0ZUV0FSRV9PTkxZIiwidWlkIjoxMDAwMDkwLCJ2ZXJzaW9uIjoiZjNkNzUzNzZmM2ViNTVjZmFlZTgwZDU0OGQzYTk5MmIwYTNkZjJkYzUzNjE5MjFkZTEyYTJhZWNjZGExMjdhYiJ9Cg==')
SW2 = base64.b64decode('eyJhZGRpdGlvbiI6eyJNT0RVTEVTX1EyLnNoYTI1NiI6IjI1ZDczZGQzY2IzZTQzNWE1NmUyMTc5MTZhYmZkMDEyOTNjZDk0OTQ3OWJmYTYwOGQwY2RmOTAwY2U4ZWJkMDMiLCJib3VuZGVkX3EucHkiOiIxMmYxOGM1MGE5YThkY2E2MzJkZjgxODcxYzBmOGUyZmYyMWZiOGUwNTU3YjFmMjZkZDQxYjYwOTE3MTZkMmIzIiwibGludXhfcS5weSI6IjQ2MmU2OTBmYjRkM2U3ZmZjMGEyOTYxNDc4YWZmMGQ3MWVmNDJlZjFlYWU0MWM4ZDU1MGY5MWU1NjY5MjM3YWEiLCJsaXZlX3EyLnB5IjoiYjI2ZGFiMTVlMmNjNjU0YmRlYjc2YWQ0YTk0ZWZjN2EwMzA1OTg2ZjE4NTE3MDFlMTAzODhlZDBlOTgxMDYzMiIsImxvY2FsMjlwLnB5IjoiYzkzNmI0MjBkZDUwYTk3MGNhNmNiMzVkNjcxNWI4MWI1MjMwMjM2MjRlYTBlOWE2ZGZlODA4YThmZWU4NzFiNiJ9LCJhbGlhcyI6ImNsODEyX2xpdmVfcTIiLCJob3N0IjoiZTg3YzRkYmI2N2FiOTFlMjczMTUwNWFhMjA1NzJmNzNlMTQ5Y2RjMTNjMmZmMjgzN2EyMTY0ZTk2NmQ5YjllMSIsImhvc3RfcmVjZWlwdCI6Ijg2NDcwYjhiYzYwN2UxYmE3NGM3NTZhYjZmNTZjNTUwYTE3ZjQ1YmIxNjVjYWI1ODgxZGRiMGQ2NGQ3YmE4MmIiLCJpZGVudGl0eSI6WzIwNjUsMzY0NDk2NzQsMTAwMDA5MF0sImtpbmQiOiJDTDgxMl9TT0ZUV0FSRV9PTkxZIiwibWFuaWZlc3QiOiIyNWQ3M2RkM2NiM2U0MzVhNTZlMjE3OTE2YWJmZDAxMjkzY2Q5NDk0NzliZmE2MDhkMGNkZjkwMGNlOGViZDAzIiwicm9vdHMiOlsiL2hvbWUvdGhzeHcvd2ZfY2dfZGV2XzI5b19hMDIvc29mdHdhcmUiLCIvaG9tZS90aHN4dy93Zl9jZ19kZXZfMjlvX2EwMi9vdmVyc2lnaHQiXSwic2hhcmVkIjpbImNnX3N1cGVydmlzb3Jfby5weSIsImNoaWxkX28ucHkiLCJjdXN0b2R5Mi5weSIsImhvbGRlcl9vLnB5Iiwiam9pbnRfby5weSIsImp1bmN0aW9uX28ucHkiLCJsYXVuY2hfcmVhZHkucHkiLCJuYXRpdmVfZGV2X3AucHkiLCJuYXRpdmVfZGV2X3EucHkiLCJuYXRpdmVfczAucHkiLCJvcmRlcjIucHkiLCJvcmlnaW5fcmVhZHkucHkiLCJwcm9qZWN0aW9uX3JlYWR5LnB5IiwicmVhZGVyX3JlYWR5LnB5Iiwic291cmNlX2JhdGNoLnB5IiwidHJhbnNmZXJfby5weSJdfQo=')
SW1_PIN = '86470b8bc607e1ba74c756ab6f56c550a17f45bb165cab5881ddb0d64d7ba82b'
SW2_PIN = '780303bdf619cdd8c17d4d7a77f8e63acc613d1103a07357eba2c3638d1631da'
LIMIT_PIN = 'a37742ce7c49bc3b28331c319d74fe5b9a498039697c2681beddb341017e26ca'
ENTRY_PIN = '96108985ebc2e6be5d35a20d07292ad9e56a8f5978dd9218a5f1305f0f69963e'
CODEC_PIN = 'ae3f3b70f9c7c3e7dd23566eeddc1497a2aaa8bd1dbdcfd0b3dc95c37c4eeee8'
IMAGE_PIN = '8d33364cbc553ba9e7b408b49133f13c0b0061352dc6382feea8c12e1e782f02'
HOST_LIVE = '590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d'
THREADS = ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS')


def _wire(d):
    return (json.dumps(d, sort_keys=True, separators=(',', ':'), allow_nan=False)+'\n').encode('ascii')


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _identity(path):
    st = path.lstat()
    if not stat.S_ISDIR(st.st_mode) or path.resolve(strict=True) != path:
        raise ValueError('directory identity')
    return str(path), st.st_dev, st.st_ino


def _codec():
    raw = (BASE/'n01/policy.py').read_bytes()
    if _sha(raw) != CODEC_PIN or _sha(ENTRY.read_bytes()) != ENTRY_PIN:
        raise ValueError('installation')
    unit = ModuleType('p09_holder_codec')
    exec(compile(raw, 'policy.py', 'exec', dont_inherit=True), vars(unit))
    return unit


def _entry(role, inputs):
    return runpy.run_path(str(ENTRY), run_name='__main__',
                          init_globals={'_p09_06': (role, inputs)})['result']


def _software(peer_origin, peer_identity):
    # Original software owner only. The peer directory is measured by CL812.
    code = BASE/'software'
    software = _entry('software_owner', dict(
        installation=SW1, peer_receipt=SW2,
        index=(code/'MANIFEST_Q2.json').read_bytes(),
        host_bytes=(code/'host_q2.py').read_bytes(),
        peer_origin=peer_origin, peer_identity=peer_identity))
    # read_image has measured the executable, version and approved package records.
    # Keep this separate from both the restricted holder and the clean CL812 main.
    sys.path.append(str(LIB))
    import numpy, h5py
    libraries = [[name, str(Path(m.__file__).resolve(strict=True))]
                 for name, m in sorted(list(sys.modules.items()))
                 if name.split('.')[0] in ('numpy', 'h5py') and getattr(m, '__file__', None)]
    install = json.loads(SW1)
    if not all(Path(path).is_relative_to(LIB) for _, path in libraries):
        raise ValueError('library origin')
    numerical = dict(python=install['python'], catalog=install['catalog'],
                     numpy=numpy.__version__, h5py=h5py.__version__,
                     hdf5=h5py.version.hdf5_version, libraries=libraries)
    return software, numerical, _runtime(numerical)


def _runtime(numerical):
    return _sha(_wire(dict(executable=str(EXE), version=_sha(sys.version.encode('utf8')),
                           numerical=numerical,
                           threads={k:os.environ.get(k) for k in THREADS})))


def _holder_roots(image, protected, dev_store_parent):
    # Only the approved directory identities. No registration, H5 or map opens.
    names = (BASE/'admin', BASE/'private', Path(protected[2][0]), Path(protected[3][0]))
    protected_now = tuple(_identity(path) for path in names)
    if protected_now != protected:
        raise ValueError('protected identity')
    raw = image['CATALOG_Q7.json']
    if _sha(raw) != IMAGE_PIN:
        raise ValueError('catalog')
    locations = json.loads(raw)['per_release']
    name, pin = locations['dev_store']
    logical = Path(name).parent
    if (type(dev_store_parent) is not tuple or len(dev_store_parent) != 3 or
            type(dev_store_parent[0]) is not str or
            not all(type(n) is int and n > 0 for n in dev_store_parent[1:])):
        raise ValueError('dev_store parent identity')

    def store_location():
        # The signed parent has nine components. Only component five is a link.
        link = Path(*logical.parts[:6])
        for level in range(1, 5):
            if not stat.S_ISDIR(Path(*logical.parts[:level+1]).lstat().st_mode):
                raise ValueError('dev_store ancestor')
        if not stat.S_ISLNK(link.lstat().st_mode):
            raise ValueError('dev_store link')
        target = Path(os.path.normpath(link.parent / link.readlink()))
        physical = target.joinpath(*logical.parts[6:])
        if str(physical) != dev_store_parent[0] or _identity(physical) != dev_store_parent:
            raise ValueError('dev_store physical parent')
        for level in range(6, len(logical.parts)-1):
            if not stat.S_ISDIR(Path(*logical.parts[:level+1]).lstat().st_mode):
                raise ValueError('dev_store ancestor')
        st = logical.lstat()
        if (not stat.S_ISDIR(st.st_mode) or logical.resolve(strict=True) != physical
                or (st.st_dev, st.st_ino) != dev_store_parent[1:]):
            raise ValueError('dev_store parent changed')
        return [str(physical / Path(name).name), pin]

    physical_store = store_location()
    paths = {PREFIX, PLAN.parent, Path(locations['group_map'][0]).parent}
    reads = tuple(_identity(path) for path in sorted(paths)
                  if not any(base in path.parents for base in paths))
    # The original policy checks overlap and opens this physical root itself.
    return protected_now, reads + (dev_store_parent,), (), physical_store, store_location


def _private_original(fd, until):
    chunks = []
    with os.fdopen(fd, 'rb', buffering=0) as stream:
        while True:
            if not select.select([stream], [], [], max(0., until-time.monotonic()))[0]:
                raise TimeoutError('private handoff')
            part = stream.read(65536)
            if not part:
                return b''.join(chunks)
            chunks.append(part)


# Later members only. These are local renderings of the four pinned n01
# programs. Keep the original source channel and the fixed three-ticket order.
LATER = {
    20261007: ('504a2c9b2b26ec2c5a30eb231a90145dd6cb4c7fdaf4416ac8fafa8958fd6a97',
               'e8edadb98b1616b270547a99d7870ad7171769153b7c952059786867b085475f',
               '425033e6c580a5c825d3e0859f191194bad25baa32b5bf873395d8d07d9cf2b1',
               'f04f44a33e0a5d6e241b7fee86aeed5ed5457d6e3c5ed2fa8ef8035abe94770d'),
    20261008: ('fe2115e10c6ecf4b33f99e4d05162fb957d7170fd26d433835238e9dffcc6d5b',
               '44bfe9d4e4ea6c3836c0dec326815af73138adb71f78ed3e1e7c886ba977d29d',
               'c6bd229af9662d19f1e9e184ef0120aa38a9cfdeca4da7d83644bc2cf3296efb',
               '11a6e2525e8b4782acd0a4dd232d14dc7d5f9fabca473e7f070651cb06a8fbc0'),
}


def _continuation(seed):
    # In the admitting parent only. The existing CL812 desk still owns all
    # decisions. Only the retained transfer, holder events and mark are selected.
    raw = ENTRY.read_bytes()
    protocol = (BASE/'n01/policy.py').read_bytes()
    if _sha(raw) != ENTRY_PIN or _sha(protocol) != CODEC_PIN:
        raise ValueError('installation')
    member = str(seed).encode('ascii')
    index = str((20261006, 20261007, 20261008).index(seed)).encode('ascii')
    head = b'SEED = ' + member
    raw = raw.replace(b'SEED = 20261006', head)
    raw = raw.replace(b'seed, issue, binding = prepared[0]',
                      b'seed, issue, binding = prepared[' + index + b']')
    raw = raw.replace(b"    if stage == 'groups':\n        run.holder_sock.close()",
                      b"    if stage == 'groups':\n"
                      b"        run.desk.observer.group_identity(codec, line, identity, deadline)\n"
                      b"        run.holder_sock.close()")
    protocol = protocol.replace(b'SEED = 20261006', head)
    _, _, policy_pin, schedule_pin = LATER[seed]
    if _sha(raw) != schedule_pin or _sha(protocol) != policy_pin:
        raise ValueError('member scheduling')
    schedule = ModuleType('schedule')
    exec(compile(raw, 'schedule.py', 'exec', dont_inherit=True), vars(schedule))
    return schedule.Schedule, schedule.module('p09_codec', protocol, policy_pin)


def _later_holder(ingress, manager, software, limit, roots, reads, spools, runtime,
                  attest_loaded, attest_origins, control, lease, seed):
    # Keep the same one-time confinement and pinned route. Only Q7's holder
    # member selection differs from p09_load06.holder06 (which fixes FIRST).
    ingress._need(ingress._ENTERED.acquire(False) and __name__ == '__main__' and seed in LATER)
    ingress._need(ingress._sha(manager.ROUTE) == ingress.ROUTE)
    image, base = software
    live = ingress._live('holder', base, runtime, attest_loaded, attest_origins, None)
    image = ingress._nine(image)
    limits = ingress._load('cl812_limits30h', limit, ingress.LIMITS, register=True)
    limits.pin(manager.ROUTE, limits.ROUTE)
    limits._enter('holder', roots, reads, spools)
    route = limits._load('cl812_route30h', manager.ROUTE, limits.ROUTE)
    release, parts = route._host(image)
    mount, entry, fields = release._bind('holder', parts, **live)
    role = mount.mount(entry)._current('holder', **fields)
    desk = role.holder(seed, control=control, lease=lease)
    return ingress._holder('holder', desk)


def _holder(c, link, parent, until, packet, fd):
    # This process receives no operator secrets before the original limit entry.
    software, limit, protected, numerical, maximum, seed, binding, dev_store_parent = packet
    runtime = _runtime(numerical)
    roots, reads, spools, physical_store, store_location = _holder_roots(
        software[0], protected, dev_store_parent)

    def report(name, observed):
        raw = c.wire(c.pack((name, observed)))
        c.send_frame(link, parent, raw, until)
        return c.response(c.recv_frame(link, parent, until), raw)

    def attest_loaded(raw):
        return report('attest_loaded', raw)

    def attest_origins(raw):
        return report('attest_origins', raw)

    # Use the installed holder primitives directly so the same group buffer
    # is visible at the handoff between receive06 and attach30j.holder_once.
    schedule = runpy.run_path(str(ENTRY))
    release = BASE / 'n01'
    load = schedule['module']
    manager = load('cl812_manager30i', (release/'manager30i.py').read_bytes(), schedule['MANAGER'])
    binder = (release/'bind30m.py').read_bytes()
    attachment = (release/'attach30j.py').read_bytes()
    binder_pin = '60b7c8dba7eb55ef99bdfa00b5aac649ade52fc6eb4cb504e3a05ac5bc462b3e'
    attach_pin = schedule['ATTACH']
    if seed != 20261006:
        # Preserve the exact grant, lease and peer comparisons for this member.
        # Do not alter the independent part of either module, or the installed files.
        schedule['pinned'](binder, binder_pin)
        schedule['pinned'](attachment, attach_pin)
        binder_pin, attach_pin, _, _ = LATER[seed]
        member = str(seed).encode('ascii')
        section = binder[binder.index(b'class HolderControl06('):binder.index(b'class _Desk(')]
        binder = binder.replace(section, section.replace(b'20261006', member))
        attachment = attachment.replace(b"doc['address']['seed'] == SEED and",
                                        b"doc['address']['seed'] == " + member + b" and")
    bind = load('bind30m', binder, binder_pin)
    ingress = load('receive06_30n01', (release/'receive06.py').read_bytes(),
                   '736151f368132598a863f4305ff4a4cd5b30738904ae3c299985a7abbb712d78')
    attach = load('attach30j', attachment, attach_pin)

    class Reservation(schedule['_Reservation06']):
        @property
        def location(self):
            return store_location()

    reservation = Reservation(c, until, reads)
    control = bind.HolderControl06(software_owner=software, protected=roots,
                                   reads=reads, reservation=reservation)
    # Only the holder's local directory lookup uses the physical spelling.
    # Q7 keeps the signed catalog, absolute name, pin and original file open.
    signed_store = control.locations['dev_store']
    control.locations = dict(control.locations, dev_store=physical_store)

    def lease(seed, event, key, path, pin):
        if key == 'dev_store':
            if [path, pin] != signed_store:
                raise ValueError('dev_store signed location')
            path, _ = reservation.location
        return control.lease(seed, event, key, path, pin)

    # Holder only. Keep the system C++ runtime local across the original confinement.
    import ctypes
    _libstdcpp = ctypes.CDLL('libstdc++.so.6', mode=os.RTLD_NOW | os.RTLD_LOCAL)
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_SEQPACKET) as listener:
            listener.bind(b'')
            if seed == 20261006:
                methods = ingress.receive(
                    __name__, role='holder', software=software, limit_bytes=limit,
                    route_bytes=manager.ROUTE, protected=roots, reads=reads, spools=spools,
                    runtime=runtime, attest_loaded=attest_loaded, attest_origins=attest_origins,
                    control=control, lease=lease)
            else:
                methods = _later_holder(ingress, manager, software, limit, roots, reads, spools,
                                        runtime, attest_loaded, attest_origins, control, lease, seed)
            listener.setsockopt(socket.SOL_SOCKET, socket.SO_PASSCRED, 1)
            listener.listen(2)
            endpoint = (listener.getsockname(), (os.getpid(), os.geteuid(), os.getegid()),
                        until, maximum)
            pin = report('holder', endpoint)
            original = _private_original(fd, until)
            c.need(_sha(original) == pin)
            c.send_frame(link, parent, c.wire(c.pack(('bound', endpoint))), until)
            link.close()
            c.budget(listener, until)
            sock, _ = listener.accept()
            with sock:
                sock.setsockopt(socket.SOL_SOCKET, socket.SO_PASSCRED, 1)
                c.budget(listener, until)
                line, _ = listener.accept()
                with line:
                    listener.close()
                    line.setsockopt(socket.SOL_SOCKET, socket.SO_PASSCRED, 1)
                    worker, request = c.decode(c.recv_frame(line, parent, until))
                    reservation.link, reservation.peer = line, parent
                    if seed != 20261006:
                        c.need(json.loads(request)['address']['binding_sha256'] == binding)
                    control.receive(request=request, batch='P09_CG_31G01',
                                    issue=f'P09_CG_31G01_{seed}', original=original,
                                    unlock_pin=pin, registration_path=str(PLAN))

                    def groups(event):
                        raw = methods['groups'](event)
                        native = sys.modules['native_dev_q']
                        table = native._decode(raw)
                        keys = tuple(sorted(table))
                        pairs = native._ordered(table, keys, json.loads(request)['keys'])
                        refs = tuple(c.digest(name.encode('utf-8')) for _, name in pairs)
                        projection = (event, reservation.generation, c.digest(raw),
                                      c.digest(c.wire(keys)), c.digest(c.wire(pairs)), refs)
                        c.send_frame(line, parent, c.wire(c.pack(projection)), until)
                        return raw

                    return attach.holder_once(dict(methods, groups=groups), sock, worker,
                                              until, maximum)
    finally:
        control.close()


def _process():
    c = _codec()
    parent = (os.getppid(), os.geteuid(), os.getegid())
    with c.dial(c.address(parent[0]), parent, None) as link:
        until, packet = c.decode(c.recv_frame(link, parent, None))
        if sys.argv[1:] == ['software_owner']:
            result = _software(*packet)
            c.send_frame(link, parent, c.wire(c.pack(result)), until)
        elif len(sys.argv) == 3 and sys.argv[1] == 'holder':
            fd = int(sys.argv[2])
            os.set_inheritable(fd, False)
            _holder(c, link, parent, until, packet, fd)
        else:
            raise ValueError('role')


def _spawn(c, server, body, until, role, packet, fds=()):
    try:
        proc = subprocess.Popen([str(EXE), '-IBS', '-X', 'utf8', '-', role, *map(str, fds)],
                                stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL, close_fds=True, pass_fds=fds, env={})
    finally:
        for fd in fds:
            os.close(fd)
    # End the program at EOF. The grant never travels over this software stream.
    with proc.stdin:
        proc.stdin.write(body)
    c.budget(server, until)
    link, _ = server.accept()
    link.setsockopt(socket.SOL_SOCKET, socket.SO_PASSCRED, 1)
    peer = (proc.pid, os.geteuid(), os.getegid())
    c.check_peer(link, peer)
    c.send_frame(link, peer, c.wire(c.pack((until,packet))), until)
    return proc, link, peer


def start06(body, *, private_fd, unlock_pin, protected, limits, until, maximum,
            dev_store_parent, seed=20261006, pending=None):
    """Only in CL812's authenticated admitting parent, before dispatch.
    body is this exact independently approved ordinary source, already in memory.
    dev_store_parent is the independently supplied physical (path, st_dev, st_ino).
    private_fd is the read end of the coordinator's anonymous pipe, transferred
    once. The writer sends original bytes then EOF. Keep the returned Popen.
    For 07/08, use the pending retained in this parent, after the original
    pending.accounted(result, holder_proc). No prepare, accept or transfer here.
    """
    c = _codec()
    c.need(os.getuid()==os.geteuid()==1000090 and os.getgid()==os.getegid()>0
           and Path(sys.executable)==EXE and sys.flags.isolated and sys.flags.no_site
           and sys.flags.dont_write_bytecode and not sys.flags.optimize and sys.flags.utf8_mode)
    c.need(_sha(SW1)==SW1_PIN and _sha(SW2)==SW2_PIN and
           _sha(limits['cl812_limits30h.py']) == LIMIT_PIN)
    c.need(type(seed) is int)
    binding = None
    if seed == 20261006:
        c.need(pending is None)
    else:
        c.need(seed in LATER and pending is not None)
        # CL812 binds the retained PID, connection, settled predecessors and
        # live deadline here, before even handing the pipe to a fresh holder.
        inputs = pending.member_inputs(seed)
        plan = inputs['plan']
        ticket = plan.tickets[(20261006, 20261007, 20261008).index(seed)]
        binding = ticket.expected_sha256
        c.need(plan.batch == 'P09_CG_31G01' and ticket.seed == seed
               and ticket.issue == f'P09_CG_31G01_{seed}'
               and binding == _sha(inputs['binding_bytes'])
               and sys.modules['cl812_limits30h']._STATE == (os.getpid(), 'parent', protected))
        until = min(until, pending.until)
        scheduler, protocol = _continuation(seed)
    c.need(stat.S_ISFIFO(os.fstat(private_fd).st_mode) and private_fd > 2)
    # CL812 measures the peer origin without sending its members to the holder.
    peer_path = BASE/'oversight'
    origin, dev, ino = _identity(peer_path)
    peer_id = (dev, ino, peer_path.lstat().st_uid)
    c.need(peer_id == tuple(json.loads(SW2)['identity']))
    with socket.socket(socket.AF_UNIX, socket.SOCK_SEQPACKET) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_PASSCRED, 1)
        server.bind(c.address(os.getpid()))
        server.listen(1)
        owner, link, peer = _spawn(c, server, body, until, 'software_owner', (origin,peer_id))
        with link:
            software, numerical, runtime = c.decode(c.recv_frame(link, peer, until))
        c.need(owner.wait(timeout=max(0.,until-time.monotonic())) == 0)
        info = json.loads(SW1)
        c.need(numerical['python']==info['python'] and numerical['catalog']==info['catalog']
               and numerical['numpy']=='2.2.6' and _sha(sys.version.encode())==info['version'])
        c.need(runtime == _runtime(numerical))
        if seed != 20261006:
            c.need(runtime == plan.runtime)
        packet = (software, limits['cl812_limits30h.py'], protected, numerical, maximum,
                  seed, binding, dev_store_parent)
        proc, link, peer = _spawn(c, server, body, until, 'holder', packet, (private_fd,))
        # The independent parent compares both live observations against the
        # separate installer return, original release, and kernel peer identity.
        with link:
            expected = dict(role='holder', pid=proc.pid, runtime=runtime)
            loaded = _wire(dict(expected,uid=peer[1],install=SW1_PIN,manifest=info['manifest'],
                                **numerical))
            origins = _wire(dict(expected,host=info['manifest'],
                                 holder_file=str(BASE/'software/live_q2.py'),holder_sha256=HOST_LIVE))
            for stage, value in (('attest_loaded',loaded), ('attest_origins',origins)):
                raw = c.recv_frame(link, peer, until)
                c.need(c.decode(raw)==(stage,value) and proc.poll() is None)
                c.send_frame(link, peer, c.reply(raw, True), until)
            raw = c.recv_frame(link, peer, until)
            name, endpoint = c.decode(raw)
            address, actual, end, cap = endpoint
            c.need(name=='holder' and actual==peer and end==until and cap==maximum
                   and type(address) is bytes and address.startswith(b'\0'))
            c.send_frame(link, peer, c.reply(raw,unlock_pin), until)
            c.need(c.decode(c.recv_frame(link,peer,until)) == ('bound',endpoint)
                   and proc.poll() is None)
    # Release the original abstract bootstrap address before prepare_source_parent.
    host = dict(holder=endpoint, software_owner=software, runtime=runtime)
    if seed != 20261006:
        # The parent supplies the independent desk and keeps the original
        # pending handle. Schedule.relay calls that handle's transfer once.
        return host, proc, inputs, scheduler, protocol
    return host, proc


if __name__ == '__main__':
    try:
        _process()
    except BaseException:
        raise SystemExit(1) from None
