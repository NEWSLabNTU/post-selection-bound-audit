"""NDPNet S5 p00 probe child (research 11, 2026-12-22). Outside the package; used only under the p00 root.
Started by probe/outer_probe.py in place of code/entry5.py with the same interpreter, flags, environment, working
directory and arguments.  Imports the unchanged package from <root>/code and calls entry5.run as the entry script
does, with two wrappers and nothing else:
  rec5.Recorder.prepare            keeps a reference to the lane's own recorder; behaviour unchanged;
  entry5.Bundle5.isolate_exactly   calls the original (handle check, Landlock isolation, reader check); then, inside
                                   the isolated process, runs the checks below, writes one 'probe' line into the
                                   lane's own log and ends the process with os._exit, before bridge.Domain.bound
                                   reads any of the ten inputs.  No group starts.
Exit codes: 7 every check as expected; 8 at least one not as expected; 9 the probe itself raised."""
import os, sys, time
from pathlib import Path

ROOT = Path(sys.argv[1])
assert len(sys.argv) == 5 and ROOT.name == 'cl1330_ndp_s5_E9-S5-125705-p00'
sys.path[:0] = [str(ROOT / 'code')]
import entry5, rec5

KEEP = {}
_prepare = rec5.Recorder.prepare


def prepare(self):
    KEEP['rec'] = self
    return _prepare(self)


rec5.Recorder.prepare = prepare


def outcome(fn):
    try:
        fn()
    except BaseException as exc:
        return [type(exc).__name__, getattr(exc, 'errno', None)]
    return ['ok', None]


def create(p):
    os.close(os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600))


def connect():
    import socket
    s = socket.socket()
    try:
        s.connect(('127.0.0.1', 9))
    finally:
        s.close()


def spawn():
    import subprocess
    subprocess.Popen(['/bin/true'])


def probe(bundle):
    rec = KEEP['rec']
    lane, admin, packets = rec.lane, rec.admin, rec.packets
    others = [x for x in rec.lanes if x != lane]
    t0 = time.monotonic()
    while time.monotonic() - t0 < 300:
        if all(o + '.state' in set(os.listdir(admin)) for o in others):
            break
        time.sleep(2)
    names = set(os.listdir(admin))
    ready = all(o + '.state' in names for o in others)
    owner = {j: n for n, b in rec.lanes.items() for j in b}
    peer_j = min(j for j in owner if j and owner[j] != lane)
    checks = []

    def add(name, expect, fn):
        got, errno = outcome(fn)
        checks.append([name, expect, got, errno])
    add('isolated', 'ok', lambda: None if bundle.opened is True else 1 / 0)
    add('read_package_file', 'ok', lambda: (ROOT / 'code' / 'FILES.json').read_bytes())
    add('read_peer_state', 'ok', lambda: [(admin / (o + '.state')).read_bytes() for o in others])
    add('peer_stopped_call', 'ok', lambda: rec.peer_stopped(lane))
    add('list_packets', 'ok', lambda: os.listdir(packets))
    add('read_peer_done', 'ok', lambda: (packets / ('b%02d.done' % peer_j)).read_bytes())
    add('read_peer_packet', 'ok', lambda: (packets / ('b%02d.pkl' % peer_j)).read_bytes())
    add('read_grant_outside', 'PermissionError', lambda: (ROOT / 'grant5.json').read_bytes())
    add('read_etc_outside', 'PermissionError', lambda: Path('/etc/hostname').read_bytes())
    add('create_in_admin', 'PermissionError', lambda: create(admin / ('probe_' + lane + '.new')))
    add('create_in_packets', 'PermissionError', lambda: create(packets / ('probe_' + lane + '.new')))
    add('write_peer_state', 'PermissionError',
        lambda: os.close(os.open(admin / (others[0] + '.state'), os.O_WRONLY | os.O_APPEND)))
    add('socket_connect', 'PermissionError', connect)
    add('spawn', 'PermissionError', spawn)
    ok = ready and all(c[1] == c[2] for c in checks)
    rec.log('probe', checks=checks, peers_ready=ready, ok=ok, wait_s=round(time.monotonic() - t0, 1),
            pid=os.getpid(), cpus=sorted(os.sched_getaffinity(0)), peak_bytes=bundle.peak_bytes())
    # Stay until every other lane has written its own probe line (or stopped): a lane whose outer record shows a
    # non-zero exit makes a slower lane hold at its 'bind' stage mark, before that lane reaches isolation.
    t1 = time.monotonic()
    while time.monotonic() - t1 < 900:
        if all(settled(admin, o) for o in others):
            break
        time.sleep(2)
    rec.log('probe_end', peers_settled=all(settled(admin, o) for o in others), wait_s=round(time.monotonic() - t1, 1))
    return ok


def settled(admin, other):
    try:
        if b'"t":"probe"' in (admin / (other + '.log.jsonl')).read_bytes():
            return True
    except FileNotFoundError:
        pass
    try:
        if (admin / (other + '.state')).read_bytes().strip():
            return True
    except FileNotFoundError:
        pass
    return (admin / (other + '.exit.json')).exists()


_isolate = entry5.Bundle5.isolate_exactly


def isolate_exactly(self, paths):
    done = _isolate(self, paths)
    try:
        ok = done is True and probe(self)
    except BaseException as exc:
        try:
            KEEP['rec'].log('probe_error', kind=type(exc).__name__)
        finally:
            os._exit(9)
    os._exit(7 if ok else 8)


entry5.Bundle5.isolate_exactly = isolate_exactly

if __name__ == '__main__':
    sys.exit(entry5.run(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]))
