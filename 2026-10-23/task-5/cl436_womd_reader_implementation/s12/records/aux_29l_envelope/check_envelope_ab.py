"""New assembly, control receipt, raw source and receiver linkage only."""
import csv
import datetime
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
import sys
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
BASH = Path('C:/Program Files/Git/bin/bash.exe')


def check(label, actual, expected):
    print(f'{label}: observed={actual!r} expected={expected!r}', flush=True)
    if actual != expected:
        raise AssertionError(label)


def refuse(label, invoke, reason):
    try:
        invoke()
    except (ValueError, PermissionError) as exc:
        check(label, str(exc), reason)
        return
    raise AssertionError(label)


def digest(buf):
    return hashlib.sha256(buf).hexdigest()


def csv_bytes(fields, rows):
    dst = io.StringIO(newline='')
    w = csv.writer(dst, lineterminator='\r\n')
    w.writerow(fields)
    w.writerows(rows)
    return dst.getvalue().encode('utf-8-sig')


class Fabricated:
    def __init__(self, site, *, wrong_axis=False, wrong_gate=False, damaged_arm=False):
        self.gets, self.used, self.saves, self.written = [], set(), {}, set()
        n = site.COUNT
        self.keys = tuple(f'fabricated-envelope-{i:04d}' for i in range(n))
        from cell_k import fold_of
        armfields = ('scenario_id', 'fold', 'replaceable', 'C_eval_minus_S0_mm',
                     'S_F0_increment_mm', 'N6_F0_increment_mm', 'S_F0_total_mm',
                     'N6_F0_total_mm', 'CG_F0_total_mm', 'S_F0_action_row', 'S0_ADE_mm')
        qfields = ('window_id', 'L_w', 'n_occ', 'H_top1', 'S0_top1')
        outs = tuple(i % 4 for i in range(n))
        arms = csv_bytes(armfields, [
            (key, fold_of(key), int(bool(outside)), 1, int(bool(outside)), 0,
             1 + int(bool(outside)), 1, 1, 15 if outside else -1, 'unrequested')
            for key, outside in reversed(tuple(zip(self.keys, outs)))
        ])
        windows = csv_bytes(qfields, [
            (key, outside, 14 if outside else 5, 2 if outside else 0, 'unrequested')
            for key, outside in zip(self.keys, outs)
        ])
        data = {}
        for i, seed in enumerate(site.SEEDS):
            data[seed + 'ab-arm'] = arms
            data[seed + 'ab-q'] = windows
            gate = 'wrong-type' if wrong_gate and i == 0 else i != 1
            data[seed + 'ab-meta'] = site.encode(dict(seed=int(seed), n=n,
                                                     gate={'pass': gate}, unseen={'large': []}))
        self.pins = {name: [len(buf), digest(buf), [1, i, len(buf), 0, 0]]
                     for i, (name, buf) in enumerate(data.items(), 1)}
        data['prior'] = site.encode({'inputs': dict(self.pins, unapproved='unused'), 'private': []})
        nd_order = self.keys[1:] + self.keys[:1]
        pin = site.axis_nd.ordered_sha(nd_order)
        if wrong_axis:
            pin = '0' * 64
        data['nd-axis'] = site.encode({'axis': {'scheme': 'nd-key-rank-v1', 'ordered_sha': pin,
                                               'rank': list(range(1, n)) + [0]},
                                       'summary': ['unrequested']})
        if damaged_arm:
            data[site.SEEDS[0] + 'ab-arm'] += b'damaged'
        self.data = data

    def get(self, name, pin=None):
        if name in self.used:
            raise ValueError('one-read')
        self.used.add(name)
        self.gets.append(name)
        got = self.data[name]
        if name in self.pins and (pin != self.pins[name] or pin[:2] != [len(got), digest(got)]):
            raise ValueError('input-bytes')
        return got

    def save(self, name, buf):
        if name in self.written:
            raise ValueError('write-once')
        self.written.add(name)
        self.saves[name] = bytes(buf)
        if self.saves[name] != buf:
            raise ValueError('readback')


def check_receiver(receiver, shell):
    when = datetime.datetime(2001, 1, 1, tzinfo=datetime.timezone.utc).isoformat()
    line = b'AUX29L-AB01 STORED\n'
    proc = SimpleNamespace(returncode=0, stderr=b'',
                           stdout=line + b'\n[ssh_log] #42 host=10.4.42.241 rc=0\n')
    audit = {'request.txt': shell, 'stdout.txt': line, 'stderr.txt': b'', 'meta.json': json.dumps({
        'n': 42, 'host': '10.4.42.241', 'start': when, 'end': when, 'rc': 0,
        'request_sha256': digest(shell), 'stdout_sha256': digest(line), 'stderr_sha256': digest(b''),
    }).encode()}
    called = []

    def load(n, name):
        called.append((n, name))
        return audit[name]

    accept = receiver['accept']
    receipt = accept(proc, shell, load)
    check('receiver_only_administrative',
          (receipt['state'], set(receipt), called),
          ('STORED', {'order','n','start','end','host','rc','request','state'},
           [(42, name) for name in ('request.txt','stdout.txt','stderr.txt','meta.json')]))
    proc.returncode = 7
    refuse('receiver_bad_exit', lambda: accept(proc, shell, load), 'wrapper')
    proc.returncode = 0
    proc.stdout = b'extra\n' + proc.stdout
    refuse('receiver_extra_stdout', lambda: accept(proc, shell, load), 'terminal')


def main():
    manifest = json.loads((HERE / 'PACKAGE_AB.json').read_bytes())
    shell = (HERE / 'request_ab_once.sh').read_bytes()
    inner = shell.split(b"<<'END_29L_AB'\n")[1].split(b'END_29L_AB\n')[0]
    check('shell_and_embedded_pins', (digest(shell), digest(inner), inner == (HERE / 'worker_ab.py').read_bytes()),
          (manifest['request_sha256'], manifest['worker_sha256'], True))
    syntax = subprocess.run([str(BASH), '--noprofile', '--norc', '-n', 'request_ab_once.sh'],
                            cwd=HERE, capture_output=True, check=False)
    check('local_shell_syntax', (syntax.returncode, syntax.stdout, syntax.stderr), (0, b'', b''))
    worker = runpy.run_path(str(HERE / 'worker_ab.py'))
    site, code = worker['load']()
    check('loaded_module_bytes', {name: digest(buf) for name, buf in code.items()}, manifest['members'])
    check('receiver_pin', digest((HERE / 'receive_ab_once.py').read_bytes()), manifest['receiver_sha256'])
    check_receiver(runpy.run_path(str(HERE / 'receive_ab_once.py')), shell)

    bad_gate = Fabricated(site, wrong_gate=True)
    refuse('bad_gate_before_draw',
           lambda: site.work(bad_gate, code, worker['expected_draw'], lambda _: None), 'metadata-gate')
    check('bad_gate_no_payload_or_writes', (bad_gate.gets, bad_gate.written),
          (['prior', site.SEEDS[0] + 'ab-meta'], set()))

    matrix = site.draw.build_matrix(site.COUNT)
    use_matrix = lambda _: matrix
    check('registered_draw_exact', site.draw.matrix_digest(matrix), worker['expected_draw'])
    positive = Fabricated(site)
    check('full_new_envelope', site.work(positive, code, worker['expected_draw'], use_matrix), 'STORED')
    check('only_authorized_input_reads', positive.gets, [
        'prior', *(s + 'ab-meta' for s in site.SEEDS), 'nd-axis',
        *(s + suffix for s in site.SEEDS for suffix in ('ab-arm','ab-q')),
    ])
    result = json.loads(positive.saves['summary'])
    receipt = json.loads(positive.saves['receipt'])
    check('aggregate_and_optional_H', (sorted(result), 'missing' not in result[site.entry.TAG], result['A26']),
          (['A25','A26','A27',site.entry.TAG], True, {'missing': 'original-H-or-bound-same-set'}))
    check('control_receipt', (set(positive.saves), set(receipt), receipt['summary'],
                             receipt['axis_before_and_after'], receipt['projection_calls'], receipt['readback']),
          ({'summary','receipt'},
           {'order','inputs','control_receipts','projection_calls','axis_before_and_after','draw_checked',
            'frozen_members_checked','summary','readback'},
           [len(positive.saves['summary']), digest(positive.saves['summary'])], True, 1, True))

    bad_draw = Fabricated(site)
    refuse('wrong_draw_before_CSV',
           lambda: site.work(bad_draw, code, '0' * 64, use_matrix), 'draw-binding')
    check('bad_draw_before_payload', (len(bad_draw.gets), bad_draw.written), (4, set()))
    for label, created, reason in (
        ('wrong_axis', Fabricated(site, wrong_axis=True), 'axis-hash'),
        ('changed_arm', Fabricated(site, damaged_arm=True), 'input-bytes'),
    ):
        refuse(label, lambda: site.work(created, code, worker['expected_draw'], use_matrix), reason)
        check(label + '_no_output', created.written, set())
    folder = str(HERE)
    reader = site.Local(folder, folder + '/prior.json', folder + '/nd.json', folder)
    sys.addaudithook(reader.guard)
    refuse('actual_audit_hook_denies_unlisted_open', lambda: (HERE / 'PACKAGE_AB.json').open('rb'), 'file')


if __name__ == '__main__':
    main()
