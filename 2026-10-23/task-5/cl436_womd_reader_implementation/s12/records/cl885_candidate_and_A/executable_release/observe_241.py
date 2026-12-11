"""Read-only, explicitly bound 241 capacity and competing-job evidence."""
import argparse
import base64
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import socket
import sys

EVO = Path('/mnt/evo')
PARENT = EVO / 'thsxw'
TASK = PARENT / 'cl436_a_dev35'
RESERVE = 70 * 10**9


def require(ok, label):
    if not ok:
        raise ValueError(label)


def process(pid, start):
    p = Path('/proc') / str(pid)
    def identity():
        # stat field 22 is starttime. The comm field may itself contain spaces.
        tail = (p / 'stat').read_text().rsplit(')', 1)[1].split()
        return int(tail[19]), tail[0]
    try:
        before, state = identity()
        if before != start:
            return {'pid': pid, 'status': 'identity_changed'}
        rows = (p / 'status').read_text().splitlines()
        resident = next((int(r.split()[1]) * 1024 for r in rows if r.startswith('VmRSS:')), None)
        if identity()[0] != start:
            return {'pid': pid, 'status': 'identity_changed'}
        return {'pid': pid, 'status': 'observed', 'process_state': state, 'rss_bytes': resident}
    except FileNotFoundError:
        return {'pid': pid, 'status': 'ended_or_missing'}


def observe(binding):
    require(binding['host'] == socket.gethostname(), 'host_identity')
    require(set(binding['occupancy']) == {'cl417_second_pair', 'mtr_womd'}, 'occupancy_scope')
    measured, unresolved = {}, []
    future_ram = future_disk = 0
    for name, row in binding['occupancy'].items():
        state = row['state']
        if state == 'active':
            targets = row['pids']
            require(bool(targets) and all(type(r['pid']) is int and r['pid'] > 1 and
                    type(r['start_ticks']) is int and r['start_ticks'] > 0 for r in targets),
                    'occupancy_instances')
            measured[name] = [process(r['pid'], r['start_ticks']) for r in targets]
            if any(o['status'] != 'observed' or o['rss_bytes'] is None for o in measured[name]):
                unresolved.append(name)
        else:
            require(state in ('inactive_confirmed', 'unknown') and row['pids'] == [], 'occupancy_state')
            measured[name] = state
            if state == 'unknown':
                unresolved.append(name)
        for field in ('future_ram_bytes', 'future_disk_bytes'):
            n = row[field]
            if n is None:
                unresolved.append(name + '/' + field)
            else:
                require(type(n) is int and n >= 0, 'occupancy_reservation')
                if field == 'future_ram_bytes':
                    future_ram += n
                else:
                    future_disk += n
    mem = next(int(s.split()[1]) * 1024 for s in Path('/proc/meminfo').read_text().splitlines()
               if s.startswith('MemAvailable:'))
    swap = len(Path('/proc/swaps').read_text().splitlines()) > 1
    def free(p):
        stat = os.statvfs(p)
        return stat.f_bavail * stat.f_frsize
    same = PARENT.stat().st_dev == EVO.stat().st_dev
    require((not TASK.exists() or TASK.stat().st_dev == PARENT.stat().st_dev), 'task_mount')
    disk = free(PARENT)
    evo = free(EVO)
    budget = binding['budget']
    require(all(type(budget[k]) is int and budget[k] > 0 for k in ('ram_bytes', 'disk_bytes')), 'budget')
    extra = binding['pending_stage_bytes']
    require(type(extra) is int and extra >= 0, 'stage_budget')
    ram_room = mem - future_ram - budget['ram_bytes']
    disk_room = disk - future_disk - budget['disk_bytes'] - extra - (RESERVE if same else 10**9)
    evo_room = evo - RESERVE - future_disk
    enough = not unresolved and not swap and min(ram_room, disk_room, evo_room) >= 0
    return {'status': 'pass' if enough else 'hold', 'host': binding['host'],
            'observed_utc': datetime.now(timezone.utc).isoformat(), 'occupancy': measured,
            'unknown': unresolved, 'swap_active': swap, 'mem_available_bytes': mem,
            'load_average_1_5_15': list(os.getloadavg()),
            'parent_free_bytes': disk, 'evo_free_bytes': evo, 'task_on_evo': same,
            'future_competing_ram_bytes': future_ram, 'future_competing_disk_bytes': future_disk,
            'pending_stage_bytes': extra, 'budget': budget, 'headroom_bytes':
            {'ram': ram_room, 'task_disk': disk_room, 'evo_disk': evo_room}}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--encoded', action='store_true')
    p.add_argument('binding')
    p.add_argument('sha256')
    args = p.parse_args()
    require(sys.platform.startswith('linux') and sys.dont_write_bytecode, 'host_and_no_bytecode')
    if args.encoded:
        raw = base64.b64decode(args.binding, validate=True)
    else:
        pth = Path(args.binding)
        require(pth == TASK / 'bindings/site.json' and pth.resolve() == pth, 'site_binding_path')
        raw = pth.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == args.sha256, 'site_binding_digest')
    binding = json.loads(raw)
    require(binding['purpose'] == 'CL436-A-site-r5', 'site_binding_purpose')
    output = observe(binding)
    print(json.dumps(output, sort_keys=True))
    raise SystemExit(0 if output['status'] == 'pass' else 1)
