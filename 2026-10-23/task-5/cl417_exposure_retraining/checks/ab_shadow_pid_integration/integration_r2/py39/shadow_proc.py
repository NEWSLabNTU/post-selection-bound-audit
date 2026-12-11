"""Bind genuine NVML rows to a second, site-approved host procfs view."""

from __future__ import annotations

from contextlib import contextmanager
from dataclasses import asdict, dataclass
import fcntl
import os
from pathlib import Path
import re
import runpy
import stat


@dataclass(frozen=True)
class Process:
    pid: int
    ticks: int
    boot: str
    directory_uid: int
    uids: tuple
    namespace: str | None
    nspid: tuple
    sid: int
    nssid: tuple
    cgroup: str | None
    attempt: str | None


@dataclass(frozen=True)
class Claim:
    kind: str
    reason: str
    identity: dict


def optional(read):
    try:
        return read()
    except OSError:
        return None


def stat_fields(path, pid):
    raw = (path / 'stat').read_text(encoding='ascii')
    head, rest = raw.rsplit(') ', 1)
    fields = rest.split()
    if int(head.split()[0]) != pid or int(fields[19]) <= 0:
        raise ValueError('unbound process stat')
    return int(fields[19]), int(fields[3])


def proc_read(proc, pid, boot, *, uid=None, private_namespace=None):
    path = proc / str(pid)
    try:
        before = path.stat()
        ticks, sid = stat_fields(path, pid)
        status = dict(line.split(':', 1) for line in (path / 'status').read_text().splitlines() if ':' in line)
        uids = tuple(map(int, status['Uid'].split()))
        nspid = tuple(map(int, status['NSpid'].split()))
        nssid = tuple(map(int, status.get('NSsid', '').split()))
        own = uid is not None and uid in uids
        namespace = optional(lambda: os.readlink(path / 'ns/pid')) if own else None
        in_scope = namespace is not None and namespace == private_namespace
        cgroup = optional(lambda: (path / 'cgroup').read_text()) if in_scope else None
        process_env = optional(lambda: (path / 'environ').read_bytes()) if in_scope else None
        tags = [os.fsdecode(item.partition(b'=')[2]) for item in (process_env or b'').split(b'\0')
                if item.partition(b'=')[0] == b'CL417_SHADOW_ATTEMPT']
        after = path.stat()
        if ((before.st_dev, before.st_ino, before.st_uid) != (after.st_dev, after.st_ino, after.st_uid)
                or stat_fields(path, pid) != (ticks, sid) or len(uids) != 4 or not nspid or nspid[0] != pid):
            return None
        return Process(pid, ticks, boot, before.st_uid, uids, namespace, nspid, sid, nssid, cgroup,
                       tags[0] if len(tags) == 1 else None)
    except (OSError, ValueError, IndexError, KeyError):
        return None


def stable(pair):
    before, after = pair
    return before if before is not None and before == after else None


def gpu_pid(value):
    return int(value) if value.isascii() and value.isdecimal() and len(value) < 11 and int(value) > 1 else None


def app_rows(lines):
    return [tuple(x.strip() for x in line.split(',', 3)) for line in lines if line.strip()]


def table_pids(table, indices):
    lines = table.split('Processes:', 1)[1] if 'Processes:' in table else ''
    for match in re.finditer(r'^\|\s+(\d+)\s+\S+\s+\S+\s+(\d+)\s+\S+\s+\S+', lines, re.MULTILINE):
        if int(match[1]) in indices:
            yield match[2]


class Bridge:
    """Use a site-bound read-only alias and an unchanged private /proc."""

    def __init__(self, root):
        self.root = Path(root)
        self.proc = Path('/proc')
        self.host = self.root / 'control/host_proc'
        self.uid = os.getuid()
        self.attempt = self.root.name
        if self.host.resolve(strict=True) != self.host or not os.statvfs(self.host).f_flag & os.ST_RDONLY:
            raise ValueError('host PID view must be a canonical read-only mount')
        self.boot = (self.proc / 'sys/kernel/random/boot_id').read_text().strip()
        self.namespace = os.readlink(self.proc / 'self/ns/pid')
        self.host_view = os.environ['CL417_HOST_PID_VIEW']
        self.host_witness = int(os.environ['CL417_HOST_WITNESS_PID'])
        self.host_witness_ticks = int(os.environ['CL417_HOST_WITNESS_TICKS'])
        self.cgroup = (self.proc / 'self/cgroup').read_text()
        host_pid = int(os.readlink(self.host / 'self'))
        host_self = proc_read(self.host, host_pid, self.boot, uid=self.uid, private_namespace=self.namespace)
        local = self.inner(os.getpid(), session_leader=False)
        if (local is None or host_self is None or host_self.nspid != (host_pid, os.getpid())
                or local != (host_self.ticks, self.boot, host_self.namespace)
                or host_self.uids[1] != self.uid or not self.host_is_current()):
            raise ValueError('host/private PID views are not independently joined')
        self.links = runpy.run_path(str(self.root / 'control/shadow_links.py'))

    def host_is_current(self):
        witness = proc_read(self.host, self.host_witness, self.boot, uid=self.uid)
        boot = optional(lambda: (self.host / 'sys/kernel/random/boot_id').read_text().strip())
        return bool(witness and witness.namespace == self.host_view and self.host_view != self.namespace
                    and witness.nspid == (self.host_witness,) and witness.uids[1] == self.uid
                    and witness.ticks == self.host_witness_ticks and boot == self.boot)

    def inner(self, pid, *, session_leader=True):
        try:
            path = self.proc / str(pid)
            if os.readlink(path / 'ns/pid') != self.namespace or path.stat().st_uid != self.uid:
                return None
            ticks, sid = stat_fields(path, pid)
            return (ticks, self.boot, self.namespace) if not session_leader or sid == pid else None
        except (OSError, ValueError, IndexError):
            return None

    def snapshot(self, pid):
        if not self.host_is_current():
            return None
        return proc_read(self.host, pid, self.boot, uid=self.uid, private_namespace=self.namespace)

    def bracket(self, query, extract_pids):
        # The first query only nominates PIDs. All gate/sample decisions use the second, original-style query.
        hinted = {pid for token in extract_pids(query()) if (pid := gpu_pid(token)) is not None}
        before = {pid: self.snapshot(pid) for pid in hinted}
        raw = query()
        observed = {pid for token in extract_pids(raw) if (pid := gpu_pid(token)) is not None}
        return raw, {pid: (before.get(pid), self.snapshot(pid)) for pid in observed}

    def app_bracket(self, query, uuid):
        return self.bracket(query, lambda lines: (row[1] for row in app_rows(lines)
                                                  if len(row) == 4 and row[0] == uuid))

    def owner(self, pair, pid, *, watcher=False):
        def host(entry):
            if entry is None:
                return None
            return self.links['HostProcess'](entry.pid, entry.ticks, entry.boot, entry.directory_uid,
                                             entry.uids, entry.sid)

        before, after = pair
        if stable(pair) is None:
            before = after = None
        view = self.links['View'](self.boot, self.host_view, self.host_is_current())
        key = 'watcher_owner' if watcher else 'job_owner'
        return self.links[key](view, pid, host(before), host(after))

    def same_attempt(self, process):
        return (process.namespace == self.namespace and process.boot == self.boot and process.uids[1] == self.uid
                and process.attempt == self.attempt and process.cgroup == self.cgroup
                and len(process.nspid) == 2 and process.nspid[0] == process.pid)

    def claims(self, anchor, pairs, rows, uuid, *, entry_cache, confirmed_tree):
        def entry_known(process):
            return (anchor is not None and self.same_attempt(process) and process.nspid[-1] == anchor[0]
                    and (process.ticks, process.boot, process.namespace) == anchor[1]
                    and process.nssid == process.nspid and process.sid == process.pid)

        counts = {}
        for row in rows:
            if row[0] == uuid:
                counts[row[1]] = counts.get(row[1], 0) + 1
        if not entry_cache:
            leaders = [p for pair in pairs.values() if (p := stable(pair)) is not None and entry_known(p)]
            if len(leaders) == 1:
                entry_cache.append(leaders[0])
        leader = entry_cache[0] if entry_cache else None
        lead_pair = pairs.get(leader.pid, (None, None)) if leader else (None, None)
        active_leader = bool(leader and stable(lead_pair) == leader)

        result = []
        for row in rows:
            if row[0] != uuid:
                continue
            pid = gpu_pid(row[1])
            pair = pairs.get(pid, (None, None))
            process = stable(pair)
            known = [asdict(p) if p else None for p in pair]
            identity = {'host_pid': pid, 'before': known[0], 'after': known[1]}
            if process is None or counts[row[1]] != 1:
                claim = Claim('UNKNOWN', 'host birth missing, changed, or ambiguous', identity)
            elif self.uid not in process.uids:
                claim = Claim('OTHER', 'proved different account', identity)
            elif process == leader and entry_known(process):
                claim = Claim('ENTRY', 'proved entry birth and session leader', identity)
            elif process.namespace is not None and process.namespace != self.namespace:
                claim = Claim('OTHER', 'proved different PID namespace', identity)
            elif anchor is None or not process.nssid:
                claim = Claim('UNKNOWN', 'entry birth or process session unreadable', identity)
            elif process.nssid[0] != process.sid:
                claim = Claim('UNKNOWN', 'host session cross-check differs', identity)
            elif len(process.nssid) == 2 and process.nssid[-1] == anchor[0]:
                if (self.same_attempt(process) and leader is not None and process.sid == leader.pid
                        and (active_leader or confirmed_tree.get(pid) == process)):
                    confirmed_tree[pid] = process
                    claim = Claim('TREE', 'proved member with matching session birth', identity)
                else:
                    claim = Claim('UNKNOWN', 'same session number without a proved session birth', identity)
            elif self.same_attempt(process) and len(process.nssid) == 2 and process.nssid[-1] != anchor[0]:
                claim = Claim('OTHER', 'proved different private session', identity)
            elif leader and process.sid != leader.pid:
                claim = Claim('OTHER', 'proved different host session', identity)
            else:
                claim = Claim('UNKNOWN', 'same account with no attributable session', identity)
            result.append((row, claim))
        return result


@contextmanager
def launch_gate(root):
    control = Path(root) / 'control'
    fd = os.open(control / 'launch_gate.lock', os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
    try:
        attrs = os.fstat(fd)
        if not stat.S_ISREG(attrs.st_mode) or attrs.st_uid != os.getuid() or attrs.st_nlink != 1:
            raise ValueError('unbound shadow launch gate')
        fcntl.flock(fd, fcntl.LOCK_EX)
        if os.path.lexists(control / 'launch_hold.json'):
            raise ValueError('shadow launch hold latched')
        yield
    finally:
        os.close(fd)
