"""Synchronous HP07 handler for the original dedicated 241 registrar.
The scheduler invokes this inside its existing authenticated parent. The
original exclusive lease is a live object held by that parent through close.
No command line, service, detached receipt, lease constructor or reconnect.
"""
import hashlib
import json
import os
import socket
import stat
import sys
import time
import types
from contextlib import ExitStack
from pathlib import Path

ROOT = Path('/home/thsxw/cl131/cl1005_multiobj/heldout')
LINK = 'HP07-a05.link.1fd03f4dae39b8b2'
RUN = 'HP07-a05'
COORD = '01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PLANNING_BYTES = 107045211160
K6_HOLD = 70 * 2**30
PINS = {
    'event241_r2.py':'1fd03f4dae39b8b20a0daa2c3e50ae4dd5f024aec9957e282fe74dbe6c755d4b',
    'origin_inputs24.py':'524190a53f3388b868a9c3a52899f8f25354d65777ebeb814afcf22da66eac07',
    'load24.py':'6bb6e62645b9f1e53dda37021ca8b7197c60d747ed883a9824f0276f425c8688',
    'OWNER_HP24.txt':'aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d',
    'PC_OFF_241.txt':'cb79ea61a8992450516029dbb4a0a6e56de596f2575812879d4b742a41e53d49',
}


def need(ok):
    if not ok:
        raise RuntimeError('HP07 HOLD before P, otherwise LOCK')


def digest(raw):
    need(type(raw) is bytes and raw)
    return hashlib.sha256(raw).hexdigest()


def private(fd):
    st = os.fstat(fd)
    need(stat.S_ISDIR(st.st_mode) and st.st_uid == os.getuid())
    need(stat.S_IMODE(st.st_mode) == 0o700)


def materials():
    files = {}
    with ExitStack() as stack:
        flags = os.O_CLOEXEC | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_RDONLY
        folder = os.open('/', flags)
        stack.callback(os.close, folder)
        for part in ROOT.parts[1:]:
            folder = os.open(part, flags, dir_fd=folder)
            stack.callback(os.close, folder)
        private(folder)
        folder = os.open(LINK, flags, dir_fd=folder)
        stack.callback(os.close, folder)
        private(folder)
        for name,pin in PINS.items():
            fd = os.open(name, os.O_RDONLY|os.O_CLOEXEC|os.O_NOFOLLOW|os.O_NONBLOCK,
                         dir_fd=folder)
            with os.fdopen(fd,'rb') as stream:
                st = os.fstat(fd)
                need(stat.S_ISREG(st.st_mode) and st.st_nlink == 1)
                need(st.st_uid == os.getuid() and stat.S_IMODE(st.st_mode) == 0o400)
                data = stream.read(st.st_size+1)
                end = os.fstat(fd)
                need(st.st_size == end.st_size == len(data) and st.st_ctime_ns == end.st_ctime_ns)
                need(digest(data) == pin)
                files[name] = data
    return files


def module(name, files):
    raw = files[name]
    need(digest(raw) == PINS[name])
    m = types.ModuleType(name[:-3])
    exec(compile(raw,name,'exec',dont_inherit=True), vars(m))
    return m


def whole(n):
    need(type(n) is int and n >= 0)
    return n


def planning(schedule):
    # The original scheduler supplies maximum overlapping K6 reservation
    # over this proposed HP lifetime, including already-resident commitments.
    # concurrent charges only additions not already reflected in net.
    need(whole(schedule['k6_overlap_bytes']) < K6_HOLD)
    for k,n in schedule['net'].items():
        need(whole(n) - whole(schedule['concurrent'][k]) >= PLANNING_BYTES)


def project(site, schedule, costs):
    """Before binding. No issuance. Supply verified original dictionaries.
    The scheduling authority retains the two returned byte strings unchanged
    when it binds their independent digests. Never derive a lease here.
    """
    planning(schedule)
    origin = module('origin_inputs24.py',materials())
    left,right = origin.project(site,schedule,costs)
    fields = json.loads(right,object_pairs_hook=origin.unique)
    fields['k6_overlap_bytes'] = whole(schedule['k6_overlap_bytes'])
    return left,origin.wire(fields)


def on_release(lease, site_raw, schedule_raw, site_pin, schedule_pin):
    """The original registrar holds the actual lease, not the event payload.
    Call once, synchronously, with the original bytes and independently bound
    pins. Errors propagate to that registrar. Never release on an unknown exit.
    Only the approved accept24_split calls lease.confirmed. The parent owns
    Registry and waits for the holder fork. No journal is opened by this code.
    """
    pid = os.getpid()
    need(sys.platform == 'linux' and sys.executable == PY and sys.flags.isolated)
    need(sys.dont_write_bytecode and not sys.flags.optimize and os.getenv('TMUX_PANE'))
    need(socket.gethostname() == 'newslab-server-241' and os.geteuid() == os.getuid() == 1000090)
    need(lease.parent == pid and lease.authority == COORD and callable(lease.confirmed))
    need(digest(site_raw) == site_pin and digest(schedule_raw) == schedule_pin)
    files = materials()
    origin = module('origin_inputs24.py',files)
    event = module('event241_r2.py',files)
    args = origin.arguments(files['event241_r2.py'],files['load24.py'],
                            files['OWNER_HP24.txt'],files['PC_OFF_241.txt'],
                            site_raw,schedule_raw,site_pin,schedule_pin,lease)
    site = json.loads(site_raw,object_pairs_hook=origin.unique)
    schedule = json.loads(schedule_raw,object_pairs_hook=origin.unique)
    # Bind all six cost groups to the original projection. Compare data,
    # never regenerate or substitute either signed byte string.
    costs = dict(origin.take(site,'planned cpu allowance gpu'),
                 **origin.take(schedule,'fd_peak extra'))
    origin.project(site,schedule,costs)
    planning(schedule)
    now = time.time_ns()
    end = whole(schedule['end_ns'])
    span = whole(schedule['full_run_ns'])
    need(0 < span and whole(schedule['start_ns']) <= now and now + span <= end)
    need(whole(site['valid_from_ns']) <= now and
         end <= min(whole(site['valid_until_ns']),whole(lease.until_ns)))
    need(site['boot'] == Path('/proc/sys/kernel/random/boot_id').read_text().strip())
    result, close_pin = event.hp07(*args)
    need(os.getpid() == pid and time.time_ns() <= end)
    need(result['run'] == RUN and result['state'] == 'ACCOUNTED_ONLY')
    need(result['retry'] is False and result['technical_independence'] is False)
    need(type(close_pin) is str and len(close_pin) == 64 and int(close_pin,16)>0)
    return result, close_pin
