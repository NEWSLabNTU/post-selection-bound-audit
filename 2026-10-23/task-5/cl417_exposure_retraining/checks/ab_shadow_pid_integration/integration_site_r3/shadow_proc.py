"""Private-side transport for the previously reviewed shadow attribution logic."""

import json
from contextlib import contextmanager
import os
from pathlib import Path
import runpy
import socket
import stat


BASE = runpy.run_path(str(Path(__file__).with_name('shadow_proc_base.py')))
Process = BASE['Process']
app_rows, table_pids = (BASE[key] for key in ('app_rows', 'table_pids'))


@contextmanager
def launch_gate(root):
    with BASE['launch_gate'](root):
        if os.path.lexists(Path(root) / 'records/transport_lost.json'):
            raise ValueError('bound transport loss already recorded')
        yield


class Bridge(BASE['Bridge']):
    def __init__(self, root):
        self.root, self.proc = Path(root), Path('/proc')
        self.uid, self.attempt = os.getuid(), self.root.name
        self.path = self.root / 'control/identity.sock'
        self.boot = (self.proc / 'sys/kernel/random/boot_id').read_text().strip()
        self.namespace = os.readlink(self.proc / 'self/ns/pid')
        self.cgroup = (self.proc / 'self/cgroup').read_text()
        self.host_view = os.environ['CL417_HOST_PID_VIEW']
        self.witness = dict(pid=int(os.environ['CL417_HOST_WITNESS_PID']), ticks=int(os.environ['CL417_HOST_WITNESS_TICKS']),
                            boot=self.boot, namespace=self.host_view)
        self.socket_stamp = self.check_socket()
        self.valid = False
        self.links = runpy.run_path(str(self.root / 'control/shadow_links.py'))
        hello = self.ask({'op': 'hello'})['peer']
        inside = self.inner(os.getpid(), session_leader=False)
        if (self.namespace == self.host_view or inside is None or len(hello['nspid']) != 2
                or (hello['nspid'][0], hello['nspid'][1]) != (hello['pid'], os.getpid())
                or inside != (hello['ticks'], hello['boot'], hello['namespace'])
                or hello['attempt'] != self.attempt or hello['cgroup'] != self.cgroup or hello['uids'][1] != self.uid):
            raise ValueError('host response does not bind the current private birth')

    def check_socket(self):
        entry = self.path.lstat()
        if not stat.S_ISSOCK(entry.st_mode) or entry.st_uid != self.uid or stat.S_IMODE(entry.st_mode) != 0o600:
            raise ValueError('unbound private identity socket')
        return entry.st_dev, entry.st_ino

    def ask(self, doc):
        self.valid = False
        if self.check_socket() != self.socket_stamp:
            raise ValueError('host identity socket changed')
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as channel:
            channel.settimeout(8)
            channel.connect(str(self.path))
            channel.sendall(json.dumps(doc, separators=(',', ':')).encode())
            channel.shutdown(socket.SHUT_WR)
            data = bytearray()
            while len(data) <= 65536:
                part = channel.recv(min(4096, 65537 - len(data)))
                if not part:
                    break
                data.extend(part)
        if not data or len(data) > 65536:
            raise ValueError('missing or oversized host identity reply')
        reply = json.loads(data)
        if reply.get('witness') != self.witness or self.check_socket() != self.socket_stamp:
            raise ValueError('host witness changed')
        self.valid = True
        return reply

    def host_is_current(self):
        return self.valid

    def batch(self, pids):
        if not pids:
            return {}
        try:
            result = self.ask({'op': 'rows', 'pids': sorted(pids)})['rows']
            rows = {}
            for key, row in result.items():
                pid = int(key)
                if pid not in pids or row['pid'] != pid or row['boot'] != self.boot:
                    raise ValueError('unrequested host identity')
                for field in ('nspid', 'nssid', 'uids'):
                    row[field] = tuple(row[field])
                rows[pid] = Process(**row)
            return rows
        except (OSError, TypeError, ValueError, KeyError):
            self.valid = False
            return {}

    def bracket(self, query, extract_pids):
        def pids(raw):
            return {pid for token in extract_pids(raw) if (pid := BASE['gpu_pid'](token)) is not None}

        before = self.batch(pids(query()))
        raw = query()
        wanted = pids(raw)
        after = self.batch(wanted)
        return raw, {pid: (before.get(pid), after.get(pid)) for pid in wanted}
