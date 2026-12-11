"""Local acceptance cases for the actual generated Supplement 11 candidates."""

import ast
import base64
import copy
import hashlib
import io
import json
import math
import os
import re
import shutil
import stat
import statistics
import subprocess
import tempfile
import time
from contextlib import contextmanager
from pathlib import Path


HERE = Path(__file__).resolve().parent
RESULTS = []


def definitions(name, extra):
    source = (HERE / name).read_text(encoding='utf-8')
    tree = ast.parse(source)
    wanted = [node for node in tree.body if isinstance(node, (ast.FunctionDef, ast.ClassDef))]
    space = {**globals(), 'sha': lambda raw: hashlib.sha256(raw).hexdigest(), **extra}
    exec(compile(ast.Module(body=wanted, type_ignores=[]), name, 'exec'), space)
    return space


def passed(name):
    RESULTS.append(name)


def must_raise(action, message):
    try:
        action()
    except (ValueError, BlockingIOError) as exc:
        assert message in str(exc), (message, str(exc))
    else:
        raise AssertionError('The failure case was accepted: ' + message)


def check_chain():
    raw = (HERE / '241_process_chain_stdout.txt').read_text()
    [snapshot] = [json.loads(line.partition(' ')[2]) for line in raw.splitlines() if line.startswith('SUPP11_PROCESS_SNAPSHOT ')]
    binding = json.loads((HERE / 'controller_binding_r3.json').read_bytes())
    extra = {'CL739_RUN': '/home/thsxw/cl131/planted_signal_cl739/real_v13',
             'CL739_PYTHON': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python',
             'CL739': re.compile(r'/cl131/planted_signal_cl739/|\bcl162\.(?:driver|run)_planted\b'),
             'TRAINING': re.compile(r'(?:^|[/ ])train_entry\.py\b|\btorchrun\b|(?:^| )--mode(?:=| )train\b'),
             'GROUP': re.compile(r'(?<![A-Za-z0-9_])(F[0-9]+_d([0-9]{2,3})_[A-Za-z0-9_]+?_k[0-9]{2})(?![A-Za-z0-9_])')}
    scope = definitions('womd_owner_mount_241_r3.py', extra)
    Gate = scope['ControllerGate']
    blocked = lambda rows: [row['pid'] for row in rows if row['category'] in ('cl739_wait', 'unclassified_wait')]
    assert not blocked(Gate(binding).classify(snapshot))
    passed('actual saved parent chain and draws 18/19 permit controllers')
    late = copy.deepcopy(snapshot)
    for row in late['processes']:
        if row['gpu_compute']:
            row['argv'] = [re.sub(r'_d(?:18|19)_', '_d02_', arg) for arg in row['argv']]
    assert not blocked(Gate(binding).classify(late))
    early = copy.deepcopy(late)
    next(row for row in early['processes'] if row['gpu_compute'])['argv'] = [arg.replace('_d02_', '_d01_') for arg in next(row for row in early['processes'] if row['gpu_compute'])['argv']]
    assert blocked(Gate(binding).classify(early))
    passed('single command-field draw 02 to 01 blocks')
    for field, change in [('start_ticks', lambda x: x + 1), ('ppid', lambda x: x + 1), ('boot_id', lambda x: x + '-changed'),
                          ('gpu_compute', lambda x: True)]:
        changed = copy.deepcopy(snapshot)
        driver = next(row for row in changed['processes'] if row['pid'] == binding['controllers']['driver']['pid'])
        driver[field] = change(driver[field])
        assert blocked(Gate(binding).classify(changed))
        passed('same PID with changed ' + field + ' blocks')
    changed = copy.deepcopy(snapshot)
    worker = next(row for row in changed['processes'] if row['gpu_compute'])
    worker['argv'][3] = 'unknown_compute'
    assert blocked(Gate(binding).classify(changed))
    passed('unknown compute descendant blocks')
    changed = copy.deepcopy(snapshot)
    next(row for row in changed['processes'] if row['gpu_compute'])['ppid'] = 99999999
    assert blocked(Gate(binding).classify(changed))
    passed('worker disconnected from controller blocks')
    gate = Gate(binding)
    assert not blocked(gate.classify(snapshot))
    gap = copy.deepcopy(snapshot)
    gap['processes'] = [row for row in gap['processes'] if not row['gpu_compute']]
    assert not blocked(gate.classify(gap))
    assert any(row.get('reason') == 'same_identity_handoff_gap' for row in gate.classify(gap))
    assert blocked(Gate(binding).classify(gap))
    changed_gap = copy.deepcopy(gap)
    next(row for row in changed_gap['processes'] if row['pid'] == binding['controllers']['driver']['pid'])['start_ticks'] += 1
    assert blocked(gate.classify(changed_gap))
    passed('handoff gap inherits only within previously proven startup identity')
    unknown = copy.deepcopy(snapshot)
    extra_gpu = copy.deepcopy(next(row for row in unknown['processes'] if row['gpu_compute']))
    extra_gpu.update(pid=9999999, ppid=1, argv=['python', 'unknown.py'])
    unknown['processes'].append(extra_gpu)
    assert 9999999 in blocked(Gate(binding).classify(unknown))
    passed('unrelated unknown owned GPU process blocks')
    with tempfile.TemporaryDirectory(prefix='cl722-s11-womd-') as folder:
        runtime = Path(folder)
        (runtime / 'controller_binding_r3.json').write_bytes((HERE / 'controller_binding_r3.json').read_bytes())
        scope.update(RUNTIME=runtime, CAP=48 * 2**20, UID=1000090,
                     collect_snapshot=lambda: snapshot,
                     put=lambda stream, raw: (stream.write(raw), stream.flush()),
                     encode=lambda value: (json.dumps(value) + '\n').encode())
        gate = scope['JobGate']('trial')
        assert not gate.observe()['blocked_pids'] and gate.cap == 48 * 2**20
        assert len((runtime / 'job_classifications_r3.jsonl').read_text().splitlines()) == 1
    passed('actual JobGate writes classification audit at 48 MiB/s')


def check_windows():
    with tempfile.TemporaryDirectory(prefix='cl722-s11-guard-') as folder:
        path = Path(folder) / 'train-s02-batch-0012-a1'
        path.mkdir()
        baseline = {'median_s': 1.0, 'steps': 96, 'offset': 0, 'mode': 'active'}
        initial = {'mode': 'active', 'offset': 0, 'steps': 96, 'median_s': 1.0}
        scope = definitions('relay_receipt_142_r3.py', {'TIMING': Path('timing.jsonl'), 'TIMING_ID': (1, 2), 'FLOOR': 2**20,
                            'recovery': lambda: {'original_baseline_source': {'ledger_sha256': 'saved'}},
                            'mark': lambda: initial})
        # Replace external observations, retaining the candidate's actual guard,
        # persistence, decisions and exception ordering.
        scope['recovery'] = lambda: {'original_baseline_source': {'ledger_sha256': 'saved'}}
        scope['mark'] = lambda: dict(initial)
        def observation(steps, median, mode='active'):
            return {'guard_mode': mode, 'change': median - 1 if steps else None,
                    'baseline': baseline, 'during': {'start_offset': 0, 'offset': steps, 'steps': steps, 'median_s': median if steps else None}}
        scope['compare'] = lambda before, basis: observation(10, 1.11)
        window = scope['GuardWindow'](path, baseline, 2**20, 'assembly')
        must_raise(lambda: window.assess('0.h5', 0, 128), 'stop_floor_exceeded')
        [saved] = [json.loads(line) for line in (path / 'guard_windows_r3.jsonl').read_text().splitlines()]
        assert saved['decision'] == 'stop_floor_exceeded' and saved['observation']['change'] > .1
        assert saved['before']['offset'] == 0 and saved['observation']['during']['steps'] == 10
        passed('floor exceed persists its measured window before raising')
        scope['compare'] = lambda before, basis: observation(0, 0)
        window = scope['GuardWindow'](path, baseline, 12 * 2**20, 'readback')
        must_raise(lambda: window.assess('0.h5', 0, 128), 'stop_no_new_steps')
        assert json.loads((path/'guard_windows_r3.jsonl').read_text().splitlines()[-1])['decision'] == 'stop_no_new_steps'
        passed('no new timing rows persist a stop')
        scope['compare'] = lambda before, basis: observation(10, 1.0)
        assert scope['GuardWindow'](path, baseline, 12 * 2**20, 'readback').assess('0.h5', 0, 128) == 12 * 2**20
        scope['compare'] = lambda before, basis: observation(10, 1.11)
        assert scope['GuardWindow'](path, baseline, 12 * 2**20, 'assembly').assess('0.h5', 0, 128) == 9 * 2**20
        scope['compare'] = lambda before, basis: observation(0, 0, 'normal_completion')
        assert scope['GuardWindow'](path, baseline, 12 * 2**20, 'readback').assess('0.h5', 0, 128) == 12 * 2**20
        passed('unchanged 10 percent rule, reduction and normal completion exemption')
        scope['guard'] = lambda: 'active'
        must_raise(scope['require_normal_completion'], 'keeps relay paused')
        scope['guard'] = lambda: 'normal_completion'
        scope['require_normal_completion']()
        mode = scope['guard_mode']
        scope.update(CONFIG_SHA='bound', PID=123)
        normal = {'config_sha256':'bound','card':'gpu1','pid':123,'state':'finished',
                  'result':{'status':'finished','exit_code':0},'ended':'recorded'}
        assert mode(normal, False) == 'normal_completion'
        for field, value in [('exit_code', 1), ('status', 'failed')]:
            altered = copy.deepcopy(normal)
            altered['result'][field] = value
            must_raise(lambda: mode(altered, False), 'lacks an active or normally completed')
        passed('active state blocks data operations and abnormal completion fails identity guard')


def check_verifier():
    with tempfile.TemporaryDirectory(prefix='cl722-s11-verify-') as folder:
        root = Path(folder)
        batch = root / 'train-s02-batch-0012-a1'
        batch.mkdir()
        (batch / 'receipts').mkdir()
        (batch / 'streams').mkdir()
        names = ('0.h5', 'file_list.pkl', 'record_digests.jsonl')
        facts = {}
        for name in names:
            data = (name + '-payload').encode()
            facts[name] = {'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
            physical = 'streams/' + name + '.0.1.bin'
            (batch/physical).write_bytes(data)
            (batch/'receipts'/(name+'.0.json')).write_text(json.dumps({'name':name,'offset':0,'bytes':len(data),'sha256':facts[name]['sha256'],'physical':physical}))
        baseline = {'mode':'active','median_s':1,'steps':96,'offset':0}
        (batch/'binding.json').write_text(json.dumps({'files':facts,'prefix':[],'free_floor':0}))
        (batch/'0.h5').write_bytes(b'preserved-partial')
        class Window:
            def __init__(self,*args): self.rows=[]
            def assess(self,*args): return 12*2**20
        scope = definitions('relay_receipt_142_r3.py', {'CHUNK':128*2**20,'BLOCK':2**20,'FILES':names,'CAP':12*2**20,'FLOOR':2**20})
        scope.update(require_normal_completion=lambda: None, space_check=lambda: {},
                     recovery=lambda: {'original_baseline':baseline}, GuardWindow=Window,
                     mark=lambda: {'mode':'normal_completion'}, guard=lambda:'normal_completion')
        result = scope['verify'](batch,12*2**20,baseline)
        assert result['files'] == facts and (batch/'0.h5').read_bytes() == b'preserved-partial'
        assert Path(result['paths']['0.h5']).name.startswith('copy-')
        assert (batch/'complete.json').is_file()
        passed('small real streams assemble with fresh output and preserve residual bytes')
        altered = dict(baseline, median_s=2)
        must_raise(lambda: scope['verify'](batch,12*2**20,altered), 'original batch 0012 baseline changed')
        passed('changing the original 0012 baseline is refused')
        scope.update(ROOT=root, OLD=root, RESERVE=400_000_000_000)
        scope['completed'] = lambda batch: None
        scope['recovery'] = lambda: {'files':{'train-s02-batch-0012':facts},'verified':{}}
        scope['space_check'] = definitions('relay_receipt_142_r3.py', {})['space_check']
        scope['space_check'].__globals__.update(scope)
        free = shutil.disk_usage(root).free
        real_disk_usage = shutil.disk_usage
        try:
            shutil.disk_usage = lambda path: type('Usage',(),{'free':10**15})()
            budget = scope['space_check']()
            assert budget['retained_range_bytes'] == sum(f['bytes'] for f in facts.values())
            assert budget['residual_assembly_bytes'] > 0 and budget['remaining_output_bytes'] > 0
            shutil.disk_usage = lambda path: type('Usage',(),{'free':budget['required_free_bytes']-1})()
            must_raise(scope['space_check'], 'lacks space')
        finally:
            shutil.disk_usage = real_disk_usage
        passed('existing directory space check includes retained ranges, residual and new outputs')


def check_packaging():
    for path in HERE.glob('*.py'):
        compile(path.read_bytes(), str(path), 'exec')
    for filename in ('stage_womd_r3_241.sh','stage_relay_r3_142.sh'):
        text=(HERE/filename).read_text()
        for encoded in re.findall(r'base64.b64decode\((b[\'\"][A-Za-z0-9+/=]+[\'\"]), validate=True\)', text):
            payload=base64.b64decode(ast.literal_eval(encoded),validate=True)
            assert any(path.read_bytes()==payload for path in HERE.iterdir() if path.is_file())
    pc=(HERE/'relay_pc_r3.py').read_text()
    assert "OUT / 'relay_runner.lock'" in pc and 'msvcrt.LK_NBLCK' in pc
    receiver=(HERE/'relay_receipt_142_r3.py').read_text()
    assert "OLD / 'relay_operation_r3.lock'" in receiver and 'fcntl.LOCK_EX | fcntl.LOCK_NB' in receiver
    passed('candidate syntax, embedded stage bytes and shared nonblocking lock call sites')


def main():
    check_chain()
    check_windows()
    check_verifier()
    check_packaging()
    output={'result':'PASS','cases':RESULTS,'count':len(RESULTS),'scope':'local saved-metadata and small-stream synthetic checks only'}
    with (HERE/'acceptance_results.json').open('x',encoding='utf8',newline='\n') as stream:
        json.dump(output,stream,indent=2)
    print(json.dumps(output,indent=2))


if __name__ == '__main__':
    main()
