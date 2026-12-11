"""Host-only process identity RPC for the CL417 shadow PID scope."""

import json
import os
from pathlib import Path
import re
import socket
import struct
import subprocess
import threading


PROC = Path('/proc')
GPU = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
REQUEST_LIMIT = 4096
REPLY_LIMIT = 65536
MAX_PIDS = 128


def frame(channel, limit):
    data = bytearray()
    while len(data) <= limit:
        part = channel.recv(min(4096, limit + 1 - len(data)))
        if not part:
            break
        data.extend(part)
    if not data or len(data) > limit:
        raise ValueError('empty or oversized identity frame')
    return json.loads(data)


def reply(channel, value, limit):
    raw = json.dumps(value, sort_keys=True, separators=(',', ':')).encode()
    if len(raw) > limit:
        raise ValueError('oversized identity reply')
    channel.sendall(raw)
    channel.shutdown(socket.SHUT_WR)


def stat_fields(path, pid):
    prefix, tail = (path / 'stat').read_text(encoding='ascii').rsplit(') ', 1)
    fields = tail.split()
    if int(prefix.split()[0]) != pid or int(fields[19]) <= 0:
        raise ValueError('invalid host birth')
    return int(fields[19]), int(fields[1]), int(fields[3])


def snapshot(pid, boot, known_uid, *, owned=False):
    """Only stat/status, namespace link, and the owned process's cgroup are read."""
    path = PROC / str(pid)
    try:
        first = path.stat()
        ticks, parent, sid = stat_fields(path, pid)
        lines = (path / 'status').read_text().splitlines()
        status = {key: value for line in lines if ':' in line for key, value in [line.split(':', 1)]}
        uids = tuple(map(int, status['Uid'].split()))
        if len(uids) != 4:
            return None
        view = None
        if known_uid in uids:
            try:
                view = os.readlink(path / 'ns/pid')
            except PermissionError:
                pass
        nspid = tuple(map(int, status.get('NSpid', '').split()))
        nssid = tuple(map(int, status.get('NSsid', '').split()))
        cgroup = (path / 'cgroup').read_text() if owned and view is not None else None
        last = path.stat()
        if ((first.st_dev, first.st_ino, first.st_uid) != (last.st_dev, last.st_ino, last.st_uid)
                or (ticks, parent, sid) != stat_fields(path, pid) or not nspid or nspid[0] != pid):
            return None
        return dict(pid=pid, ticks=ticks, boot=boot, directory_uid=first.st_uid, uids=uids, namespace=view,
                    nspid=nspid, sid=sid, nssid=nssid, cgroup=cgroup, parent=parent)
    except (OSError, ValueError, IndexError, KeyError):
        return None


def target_gpu_pids():
    def smi(*args):
        return subprocess.run(['/usr/bin/nvidia-smi', *args], stdin=subprocess.DEVNULL,
                              capture_output=True, text=True, timeout=2, check=True, env={'LC_ALL': 'C'}).stdout

    card = smi('--query-gpu=index,pci.bus_id,uuid', '--format=csv,noheader', '-i', '1')
    if card.strip() != '1, 00000000:04:00.0, ' + GPU:
        raise ValueError('host GPU index does not name the same UUID/BDF')
    apps = smi('--query-compute-apps=pid,gpu_uuid', '--format=csv,noheader,nounits')
    exact = {int(pid) for line in apps.splitlines() if ',' in line
             for pid, uuid in [[part.strip() for part in line.split(',', 1)]]
             if uuid == GPU and pid.isascii() and pid.isdecimal()}
    table = smi()
    if 'Processes:' not in table:
        raise ValueError('missing host GPU process table')
    cards = [line for line in table.split('Processes:', 1)[1].splitlines() if line.startswith('|')]
    for line in cards:
        row = re.match(r'^\|\s+1\s+\S+\s+\S+\s+(\d+)\s+\S+\s+\S+', line)
        if row:
            exact.add(int(row[1]))
    return exact


def eligible_member(row, scope, uid):
    return (row is not None and row['uids'][1] == uid and row['namespace'] == scope['namespace']
            and len(row['nspid']) == 2 and row['boot'] == scope['boot'])


def fields(row, scope, uid, attempt):
    within = eligible_member(row, scope, uid)
    result = {key: row[key] for key in ('pid', 'ticks', 'boot', 'directory_uid', 'uids', 'sid')}
    result.update(namespace=row['namespace'] if within else ('OUTSIDE_SCOPE' if row['namespace'] else None),
                  nspid=row['nspid'] if within else (row['pid'],), nssid=row['nssid'] if within else (),
                  cgroup=row['cgroup'] if within else None, attempt=attempt if within else None)
    return result


class Broker:
    def __init__(self, root, witness, scope, uid):
        self.path = root / 'control/identity.sock'
        self.attempt, self.witness, self.scope, self.uid = root.name, witness, scope, uid
        self.enabled = threading.Event()
        self.finished = threading.Event()
        self.listener = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.listener.bind(str(self.path))
        self.path.chmod(0o600)
        self.listener.listen(8)
        self.listener.settimeout(0.2)
        self.thread = threading.Thread(target=self.serve, daemon=True)
        self.thread.start()

    def respond(self, request, peer_pid, peer_uid):
        boot = self.witness['boot']
        parent = snapshot(self.scope['pid'], boot, self.uid, owned=True)
        peer = snapshot(peer_pid, boot, self.uid, owned=True)
        if (peer_uid != self.uid or parent is None or parent['ticks'] != self.scope['ticks']
                or parent['namespace'] != self.scope['namespace'] or parent['nspid'] != (parent['pid'], 1)
                or not eligible_member(peer, self.scope, self.uid)):
            raise ValueError('peer or private PID 1 is outside the bound scope')
        head = {key: self.witness[key] for key in ('pid', 'ticks', 'boot', 'namespace')}
        if request == {'op': 'hello'}:
            return {'witness': head, 'peer': fields(peer, self.scope, self.uid, self.attempt)}
        if not self.enabled.is_set() or set(request) != {'op', 'pids'} or request['op'] != 'rows':
            raise ValueError('host row reads outside the released shadow scope')
        pids = request['pids']
        if not isinstance(pids, list) or not 0 < len(pids) <= MAX_PIDS or any(type(p) is not int or not 1 < p <= 4194304 for p in pids):
            raise ValueError('invalid host PID selection')
        allowed = target_gpu_pids()
        output = {}
        for pid in set(pids).intersection(allowed):
            row = snapshot(pid, boot, self.uid)
            if eligible_member(row, self.scope, self.uid):
                scoped = snapshot(pid, boot, self.uid, owned=True)
                if not eligible_member(scoped, self.scope, self.uid) or row['ticks'] != scoped['ticks']:
                    continue
                row = scoped
            if row is not None:
                output[pid] = fields(row, self.scope, self.uid, self.attempt)
        return {'witness': head, 'rows': output}

    def serve(self):
        while not self.finished.is_set():
            try:
                channel, _ = self.listener.accept()
            except TimeoutError:
                continue
            except OSError:
                return
            with channel:
                try:
                    channel.settimeout(8)
                    creds = channel.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, struct.calcsize('3i'))
                    pid, uid, _ = struct.unpack('3i', creds)
                    output = self.respond(frame(channel, REQUEST_LIMIT), pid, uid)
                    reply(channel, output, REPLY_LIMIT)
                except (OSError, TypeError, ValueError, KeyError, subprocess.SubprocessError):
                    # Closing with no reply maps to UNKNOWN inside the shadow.
                    pass

    def close(self):
        self.enabled.clear()
        self.finished.set()
        self.listener.close()
