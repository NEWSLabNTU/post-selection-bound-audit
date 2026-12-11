"""CL471 supplement 05: why build_daemon_v3.py's first replacement matched 0 times.  Read-only; counts bytes."""
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
for rel in ('remote/formal_daemon.py', 'remote/make_frozen.py', 'remote/make_config.py', 'remote/launch_preconditions_v1.py',
            'remote/watch_launch.sh', 'checks/build_daemon_v3.py'):
    p = H / rel
    if not p.is_file():
        print('absent', rel)
        continue
    b = p.read_bytes()
    print(rel, hashlib.sha256(b).hexdigest(), 'CRLF', b.count(b'\r\n'), 'CR', b.count(b'\r'), 'LF', b.count(b'\n'))
