"""CL888 rehearsal-only process guards. Deploy alongside the unchanged dev34/dev35 packages."""
import hashlib
import json
import os
from pathlib import Path
import runpy
import stat
import sys


TASK = Path('/mnt/evo/thsxw/cl436_a_dev35_02')
PRIOR = Path('/mnt/evo/thsxw/cl436_a_dev35')
EVO = TASK.parents[1]
ARCHIVED_RESERVE = 70 * 10**9
REHEARSAL_RESERVE = 20 * 10**9
START_FLOOR = 40 * 10**9
PHASE_FLOOR = 30 * 10**9
WRITE_LIMIT = 10 * 10**9
AUDIT_HEADROOM = 64 * 2**20
RAM_FLOOR = 24 * 2**30
ENVIRONMENT_SHA = 'de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1'


def measure():
    total = allocated = 0
    for attempt in (PRIOR, TASK):
        if not attempt.exists():
            continue
        if attempt.resolve() != attempt or attempt.stat().st_dev != EVO.stat().st_dev:
            raise ValueError('task_root')
        for root, dirs, files in os.walk(attempt):
            for name in dirs + files:
                info = (Path(root) / name).lstat()
                if not (stat.S_ISREG(info.st_mode) or stat.S_ISDIR(info.st_mode)):
                    raise ValueError('task_nonregular_entry')
                if stat.S_ISREG(info.st_mode):
                    total += info.st_size
                allocated += info.st_blocks * 512
    fs = os.statvfs(EVO)
    return {'written_bytes': total, 'allocated_bytes': allocated,
            'free_evo_bytes': fs.f_bavail * fs.f_frsize}


def site_observation(site, initial=False):
    from socket import gethostname
    report = measure()
    with open('/proc/meminfo', encoding='ascii') as stream:
        available = next(int(row.split()[1]) * 1024 for row in stream if row.startswith('MemAvailable:'))
    with open('/proc/swaps', encoding='ascii') as stream:
        swap_devices = len(stream.read().splitlines()) - 1
    floor = START_FLOOR if initial else PHASE_FLOOR
    passed = (gethostname() == site['host'] and os.stat(TASK.parent).st_dev == EVO.stat().st_dev
              and available >= max(RAM_FLOOR, site['budget']['ram_bytes']) and swap_devices == 0
              and report['free_evo_bytes'] >= floor
              and max(report['written_bytes'], report['allocated_bytes']) < WRITE_LIMIT - AUDIT_HEADROOM)
    return dict(report, status='pass' if passed else 'hold', host=gethostname(),
                budget=site['budget'], pending_stage_bytes=site['pending_stage_bytes'],
                cl417_second_pair='unknown', mtr_womd='unknown', mem_available_bytes=available,
                swap_devices=swap_devices, required_evo_bytes=floor, output_limit_bytes=WRITE_LIMIT,
                reader_reserve_bytes=REHEARSAL_RESERVE)


def check_write(extra):
    report = measure()
    if max(report['written_bytes'], report['allocated_bytes']) + extra >= WRITE_LIMIT - AUDIT_HEADROOM:
        raise ValueError('cl888_write_limit')


def install_override(package):
    import womdr.environment as env
    from womdr.writers import Writer

    source = Path(env.__file__).resolve()
    if (source != package / 'womdr/environment.py'
            or hashlib.sha256(source.read_bytes()).hexdigest() != ENVIRONMENT_SHA
            or env.EVO_RESERVE != ARCHIVED_RESERVE):
        raise ValueError('cl888_candidate_environment')
    env.EVO_RESERVE = REHEARSAL_RESERVE
    original_capacity = Writer._capacity

    def capacity(writer, nbytes):
        check_write(nbytes)
        return original_capacity(writer, nbytes)

    Writer._capacity = capacity


def invoke_reader(argv):
    package = Path.cwd().resolve()
    if package not in (TASK / 'deploy/dev34', TASK / 'deploy/dev35') or not sys.dont_write_bytecode:
        raise ValueError('cl888_reader_scope')
    stats = site_observation({'host': 'newslab-server-241', 'budget': {'ram_bytes': RAM_FLOOR},
                              'pending_stage_bytes': 0})
    if stats['status'] != 'pass':
        raise ValueError('cl888_phase_capacity')
    sys.path[0] = str(package)
    install_override(package)
    print(json.dumps({'cl888_reader_reserve_bytes': REHEARSAL_RESERVE,
                      'cl888_phase_capacity': stats}, sort_keys=True), flush=True)
    if argv[0] == 'entry':
        args = argv[1:]
        if args.count('--mode') != 1 or args[args.index('--mode') + 1] != 'standin':
            raise ValueError('cl888_standin_required')
        root = Path(args[args.index('--root') + 1])
        if TASK not in root.parents or root.resolve() != root:
            raise ValueError('cl888_run_root')
        sys.argv = ['womdr.entry', *args]
        runpy.run_module('womdr.entry', run_name='__main__', alter_sys=True)
    elif argv[0] == 'witness' and package.name == 'dev35':
        witness = TASK / 'tools/exec/compare_arm_choice.py'
        sys.path[0] = str(witness.parent)
        sys.argv = [str(witness), *argv[1:]]
        runpy.run_path(str(witness), run_name='__main__')
    else:
        raise ValueError('cl888_unknown_reader_entry')


if __name__ == '__main__':
    invoke_reader(sys.argv[1:])
