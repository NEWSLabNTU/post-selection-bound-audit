"""Exercise the generated job's actual gate, sampling and step-result consumers."""

import ast
from dataclasses import replace
import json
import os
from pathlib import Path
import runpy
import sys
from types import SimpleNamespace

if os.name == 'nt':
    # Neither the file-lock nor the Linux /proc adapter runs in this offline check.
    sys.modules['fcntl'] = SimpleNamespace()

import shadow_proc


HERE = Path(__file__).resolve().parent
CONSTANTS = {'KIB', 'TEXT_CAP', 'GPU_CARDS', 'GPU_APPS', 'GPU_TABLE', 'TABLE_ROW', 'START_STATES', 'TERMINAL_BY_RC',
             'CPU_NUMERICS_KEYS', 'OTHERS_KEPT'}
UID = 1000090
UUID = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
BOOT = '11111111-2222-3333-4444-555555555555'
ATTEMPT = 'cl417-ab-rehearsal-r2-offline'
NS = 'pid:[192]'
CGROUP = '0::/r2-fixture\n'
ENTRY = shadow_proc.Process(6301, 101, BOOT, UID, (UID,) * 4, NS, (6301, 5), 6301, (6301, 5), CGROUP, ATTEMPT)
TREE = replace(ENTRY, pid=6302, ticks=102, nspid=(6302, 6))
OTHER = replace(TREE, namespace='pid:[193]')
EXTERNAL = replace(TREE, directory_uid=UID + 1, uids=(UID + 1,) * 4, namespace=None, nssid=())


def check(item, observed, expected):
    print(json.dumps({'item': item, 'observed': observed, 'expected': expected}, sort_keys=True), flush=True)
    if observed != expected:
        raise SystemExit(1)


def consumers():
    path = HERE / 'job_formal_local.py'
    tree = ast.parse(path.read_text(encoding='utf-8'), filename=str(path))
    body = [node for node in tree.body if isinstance(node, (ast.Import, ast.ImportFrom, ast.FunctionDef, ast.ClassDef))
            or (isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)
                and node.targets[0].id in CONSTANTS)]
    ns = {}
    exec(compile(ast.Module(body=body, type_ignores=[]), str(path), 'exec'), ns)
    return ns


class FixtureBridge(shadow_proc.Bridge):
    def __init__(self, snapshots):
        self.snapshots = {process.pid: process for process in snapshots}
        self.uid, self.boot, self.namespace, self.host_view = UID, BOOT, NS, 'pid:[1]'
        self.cgroup, self.attempt = CGROUP, ATTEMPT
        self.links = runpy.run_path(str(HERE.parent.parent / 'shadow_links.py'))

    def snapshot(self, pid):
        return self.snapshots.get(pid)

    def host_is_current(self):
        return True

    def inner(self, pid):
        return (ENTRY.ticks, BOOT, NS) if pid == ENTRY.nspid[-1] else None


def exercise(process, *, entry_listed=True, target_free=16384):
    job = consumers()
    env = {'CUDA_VISIBLE_DEVICES': '1', 'CUDA_DEVICE_ORDER': 'PCI_BUS_ID'}
    run = {'id': ATTEMPT, 'mode': 'train', 'control_path': '/offline/nonexistent', 'env': env, 'devices': [0]}
    target = {'index': 1, 'visible': '1', 'order': 'PCI_BUS_ID', 'logical': 0,
              'bus_id': '00000000:04:00.0', 'name': 'card1'}
    raw_process = f'{UUID}, {process.pid}, 29, exact fixture row'
    apps = ([f'{UUID}, {ENTRY.pid}, 456, entry-fixture'] if entry_listed else []) + [raw_process]
    snapshots = [ENTRY, process] if entry_listed else [process]
    clock = SimpleNamespace(monotonic=lambda: 120, perf_counter=lambda: 778, sleep=lambda _: None)
    rows = []

    def fake_run(argv):
        if argv == job['GPU_CARDS']:
            output = ('0, GPU-irrelevant, 00000000:01:00.0, card0, 0, 32768, Default\n'
                      f'1, {UUID}, 00000000:04:00.0, card1, {32768 - target_free}, 32768, Default\n')
        elif argv == job['GPU_APPS']:
            output = '\n'.join(apps) + '\n'
        elif argv == job['GPU_TABLE']:
            output = '| Processes: |\n|=====|\n+---+\n'
        else:
            raise AssertionError(argv)
        return {'argv': argv, 'stdout': output, 'stderr': '', 'returncode': 0, 'complete': True}

    def fake_entry(_id, _argv, _env, _limit, sampler):
        sampler.bind_entry(5)
        sampler.sample(5)
        return 5, 0, b'{"status": "finished"}\n', {}

    job.update(SHADOW=vars(shadow_proc), BRIDGE=FixtureBridge(snapshots), START=0, time=clock, run_cmd=fake_run,
               os=SimpleNamespace(getuid=lambda: UID, environ={}, path=SimpleNamespace(isdir=lambda _: False)),
               emit=lambda section, row=None, **kw: rows.append({'section': section, **(row or {}), **kw}),
               RUNS_BY_ID={ATTEMPT: run}, DDIR='/offline/code', WD='/offline/runtime',
               PAYLOAD={'gpu_target': target, 'mps_name': 'nvidia-cuda-mps-server', 'corun': {'min_free_mib': 16384},
                        'wait': {'sample': 1}, 'batch': 128, 'interpreter': '/offline/python',
                        'decisions': {'run_wait_s': 5, 'others_on_card_policy': 'continue_disclose'}},
               decision_problems=lambda: [], present=lambda _: False, local_budget_problems=lambda _: [],
               wait_for_card=lambda *_: {'state': 'free_enough', 'path': 'A', 'card': {'uuid': UUID}},
               run_config=lambda *_: {}, write_read_back=lambda *_: 'a' * 64, start_wait=fake_entry,
               acceptance=lambda *_: ([], {}, None, None), local_after=lambda _: None)
    job['Sampler'].read_vm_hwm = lambda _: 1024
    ctx = {'started': []}
    status = job['do_run']({'id': ATTEMPT}, ctx)
    result = next(row for row in rows if row['section'] == 'step_result')
    gate = next(row for row in rows if row['section'] == 'gpu_gate_after')
    unknown = [row for row in rows if row['section'] == 'gpu_unattributed']
    sighted = [row for row in rows if row['section'] == 'gpu_other']
    own = [pid for row in rows if row['section'] == 'gpu_own_tree' for pid in row['pids']]
    return status, gate, result, ctx, unknown, sighted, own, raw_process


def summarize(case):
    status, gate, result, ctx, unknown, sighted, own, raw = case
    memory = result['memory']
    return [status, gate['state'], gate['processes'][-1]['class'], result['unattributed_sightings'],
            ctx['result']['unattributed_sightings'], memory['others_seen_count'], memory['observed_peak_mib'],
            result['disturbed'], [row['pid'] for row in sighted], own, len(unknown), memory['exclusive_use_inferred']]


def main():
    check('confirmed own child reaches actual post gate and sampling', summarize(exercise(TREE)),
          [False, 'own_process', 'run_leftover', 0, 0, 0, 456, False, [], ['6302'], 0, False])
    check('single changed namespace proves a different job even with the same session number',
          summarize(exercise(OTHER, entry_listed=False)),
          [True, 'free_enough', 'same_account_other', 0, 0, 1, None, True, ['6302'], [], 0, False])
    absent = exercise(replace(TREE, nssid=()))
    check('single missing session blocks gate and stays out of own/co-run/memory', summarize(absent),
          [False, 'own_process', 'UNKNOWN', 1, 1, 0, 456, False, [], [], 1, False])
    check('missing session is itself a blocker with no other known own GPU process',
          summarize(exercise(replace(TREE, nssid=()), entry_listed=False)),
          [False, 'ownership_unknown', 'UNKNOWN', 1, 1, 0, None, False, [], [], 1, False])
    sighting = absent[4][0]
    check('unattributed raw line, time and known birth survive step disclosure',
          [sighting['raw_gpu_row'], sighting['elapsed_s'], sighting['perf_s'], sighting['identity']['after']['ticks'], bool(sighting['reason'])],
          [absent[-1], 120, 778, TREE.ticks, True])
    check('proved external account passes unchanged with session unreadable', summarize(exercise(EXTERNAL, entry_listed=False)),
          [True, 'free_enough', 'other_account', 0, 0, 1, None, True, ['6302'], [], 0, False])
    check('known external at a single MiB below original threshold still waits',
          summarize(exercise(EXTERNAL, entry_listed=False, target_free=16383))[:3],
          [True, 'free_short_wait', 'other_account'])


if __name__ == '__main__':
    main()
