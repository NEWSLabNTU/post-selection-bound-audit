"""Render the verified Phase C evidence and bind the delivery claims."""

import argparse
import hashlib
import json
import math
import re
from pathlib import Path

from prepare_phase_c_20261129 import ACCEPTANCE, ADDENDUM, BINDING, DIFF, GATE, RECORDS, RULING, T5


LOG = 'cl447_wayformer_train_h5_build/remote/ssh142_log'
HERE = Path(__file__).resolve().parent
FORWARD_COUNTS = 'cl684_design_r7_section8/count_forwards_cl684_run1.txt'
NATIVE = {'training_step', 'forward', 'decoder_loss', 'training_log_info', 'backward', 'gradient_clip', 'optimizer_step'}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def t5(path):
    relative = path.relative_to(T5).as_posix() if path.is_absolute() else path.as_posix()
    return 'T5\\' + relative.replace('/', '\\')


def receipt(number, name='stdout.txt'):
    return T5 / LOG / f'{number:04d}_10.2.15.142' / name


def table(headers):
    return [row(*headers), row(*('---' for _ in headers))]


def row(*fields):
    return '| ' + ' | '.join(map(str, fields)) + ' |'


def short_stats(stats):
    if stats is None:
        return 'Unavailable'
    return ' / '.join(f"{stats[k]:.4f}" for k in ('mean', 'p50', 'p90', 'p95'))


def r7_stats(window, key):
    if key not in window:
        return 'Unavailable'
    values = window[key]
    return ' / '.join(f'{values[k]:.4f}' for k in ('mean', 'median') if k in values)


def where(peak):
    step = peak['step']
    return f"{peak['bytes'] / 2**20:,.2f} @ {step if step is not None else 'outside batch'}"


class Report:
    def __init__(self):
        self.claims = []

    def add(self, expression):
        cid = f'C{len(self.claims)+1:02d}'
        self.claims.append(cid + ' | ' + expression)
        return f'[{cid}]'

    def file(self, path, expected=None):
        actual = sha(path.read_bytes())
        if expected is not None and actual != expected:
            raise ValueError(f'Delivery evidence SHA-256 differs at {path}')
        return self.add(f'sha | {t5(path)} | {actual}')

    def output(self, file, pattern):
        return self.add(f'output | {t5(file)} | regex {pattern} | exactly 1')


def gather(readback):
    label = readback['label'].lower()
    directory = RECORDS / 'fetched' / f'trial_{label}'
    found = {}
    for name in ('before.json', 'after.json', 'trial_result.json', 'r7_wayformer_timing.json'):
        path = directory / name
        raw = path.read_bytes()
        expected = readback['artifacts'][f'trial_{label}/{name}']
        if sha(raw) != expected['sha256'] or len(raw) != expected['bytes']:
            raise ValueError(f'Receipt and local copy differ for {path}')
        found[name] = json.loads(raw)
    if found['before.json']['wayformer'] != found['after.json']['wayformer']:
        raise ValueError('Formal Wayformer state changed within ' + label)
    if readback['pre']['wayformer'] != readback['post']['wayformer'] or readback['post']['task_pids']:
        raise ValueError('Formal Wayformer identity or process evidence differs for ' + label)
    r7 = found['r7_wayformer_timing.json']
    floor, first = r7['previous_end_offset'], r7['preceding_first_offset']
    if first is None and r7['preceding']['steps'] or first is not None and first < floor:
        raise ValueError('R7 validation differs for ' + label)
    return found, directory


def pass_rows(result):
    expected = {'C1': (128, 768, 123), 'C2': (256, 256, 61), 'C3': (64, 768, 246)}
    for label, value in expected.items():
        entry = result[label]['trial_result.json']
        assert (entry['batch_size'], entry['polylines'], entry['requested_steps']) == value
        assert entry['allocator'] == 'expandable_segments:True' and entry['workers'] == 8 and entry['warmup_steps'] == 4
        assert len(entry['rows']) == entry['completed_measured_steps']
        if entry['completed_steps']:
            assert set(entry['native_calls']) == NATIVE
        if entry['status'] == 'complete':
            assert entry['completed_steps'] == entry['requested_steps']
        yield label, entry


def validate_workers(entry):
    if entry['status'] != 'complete':
        return
    workers = entry['workers']
    assert len(workers) == entry['processes']
    assert sorted(w['preload_first'] for w in workers) == list(range(len(workers)))
    assert all(w['preload_stride'] == len(workers) for w in workers)
    assert sum(w['preload_records'] for w in workers) == 384
    assert len({w['pid'] for w in workers}) == len(workers)
    count = sum(w['common_window_samples'] for w in workers)
    assert count == entry['common_window_samples']
    assert math.isclose(count / entry['common_window_seconds'], entry['samples_per_second'], rel_tol=1e-12)


def scan(last):
    blocked = re.compile(r'\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|docker|podman|rm|rmdir|mv)\b')
    watched = re.compile(r'train_entry\.py|formal_daemon.*\.py|repack_daemon\.sh')
    matches = []
    for number in range(102, last + 1):
        meta = json.loads(receipt(number, 'meta.json').read_bytes())
        request = receipt(number, 'request.txt').read_bytes().replace(b'\r\n', b'\n')
        assert meta['request_sha256'] == sha(request)
        assert meta['stdout_sha256'] == sha(receipt(number).read_bytes())
        assert meta['stderr_sha256'] == sha(receipt(number, 'stderr.txt').read_bytes())
        matches.extend((number, line_no) for line_no, line in enumerate(request.decode('utf-8').splitlines(), 1)
                       if blocked.search(line) or watched.search(line))
    return matches


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--inventory-receipt', type=int, required=True)
    p.add_argument('--output', type=Path, required=True)
    args = p.parse_args()
    report = Report()
    governing = ''.join(report.file(HERE / file) for file in (GATE, RULING, ADDENDUM, DIFF, BINDING))
    acceptance = report.file(HERE / ACCEPTANCE) + report.output(RECORDS / 'candidate_check.txt', '^CL722_PHASE_C_LOCAL_CHECK_PASS$')
    ledger = RECORDS / 'monitor.jsonl'
    ledger_ref = report.file(ledger)
    ordered = [json.loads(line) for line in ledger.read_text(encoding='utf-8').splitlines()]
    assert [entry['label'] for entry in ordered] == ['C1', 'C2', 'C3', 'C4m1', 'C4m4', 'C4m8', 'C4w1', 'C4w4', 'C4w8']
    observed = {entry['label']: entry for entry in ordered if 'post_receipt' in entry}
    payloads, roots = {}, {}
    for label, entry in observed.items():
        payloads[label], roots[label] = gather(entry)
    inv = receipt(args.inventory_receipt)
    inv_ref = report.output(inv, '^PHASE_C_INVENTORY ')
    scan_result = scan(args.inventory_receipt)
    inventory = inv.read_text(encoding='utf-8')
    files = re.findall(r'^f (\d+) \S', inventory, re.M)
    nodes = re.findall(r'^([bclps]) (\d+) (.+)$', inventory, re.M)
    if re.search(r'expandable_segments.*not supported', inventory, re.I):
        raise ValueError('Live stderr reports an unsupported requested allocator mode')
    source = T5 / FORWARD_COUNTS
    source_text = source.read_text(encoding='utf-8')
    counts = [int(re.search(r'^' + label + r' K=31 batch=128 \{"actions": (\d+)', source_text, re.M)[1])
              for label in ('NUPLAN_DEV', 'WOMD')]
    rates_ref = report.file(source)
    out = ['# CL722 Phase C delivery', '',
           'Tier 2 - incorrect step, memory or timing evidence can distort the map and evaluation decisions. The released configuration and raw receipts permit rechecking all reported readings.',
           'Action: none', '',
           f'Phase C ran the full-pass and concurrency segments under Supplement 02 and the subsequent Step 0 ruling. The addendum and diff bind the task-local revision. All recorded pre/post reads found the formal Wayformer at PID 1040823 on GPU 1 and the GPU 0 MIG idle. {governing}{ledger_ref}', '',
           '## 1. Launch and terminal readbacks', '',
           'Each readback is retained in the pinned SSH wrapper log. The monitor ledger includes complete pre/post process, device and resource readbacks, the wall time required and observed before each next launch, and all output digests. Phase C used the closing R5 snapshot from Phase B as its initial R7 floor. The live timing file reproduced the bound R5 statistics at that offset. ' + ledger_ref, '',
           *table(('Label', 'Before / launch / after receipt', 'Terminal Taipei time and status', 'Classification', 'Required / observed cooldown s'))]
    for entry in ordered:
        label = entry['label']
        if label not in observed:
            out.append(row(label, '—', '—', entry['status'], '—'))
            continue
        terminal_ref = report.output(receipt(entry['post_receipt']), f'^PHASE_C_TERMINAL {label} ')
        cooldown = payloads[label]['before.json']['cooldown']
        dwell = f"{cooldown['required_s']:.2f} / {cooldown['actual_s']:.2f}" if cooldown else 'Initial Phase C segment'
        out.append(row(label, ' / '.join(f"{entry[k]:04d}" for k in ('pre_receipt', 'launch_receipt', 'post_receipt')),
                       entry['terminal'] + ' ' + terminal_ref, entry['status'], dwell))

    out += ['', '## 2. C1–C3 full-pass MTR training', '',
            'All segments used file order, drop-last, eight workers, prefetch two, four warmup steps, `32-true` precision and the requested `expandable_segments:True` allocator setting. Peak step indices are zero-based. Allocation and reservation are divided by 2²⁰ and compared with the Torch capacity of 40,442 MiB. The observed step is the first batch boundary at which the cumulative maximum increased to that value. ' + acceptance + ledger_ref, '',
            *table(('Label', 'Batch / polylines', 'Complete / requested steps', 'Timed rows', 'Dropped tail', 'OOM index', 'Allocated MiB @ step', 'Reserved MiB @ step', 'GPU 0 sampled MiB'))]
    for label, entry in pass_rows(payloads):
        out.append(row(label, f"{entry['batch_size']} / {entry['polylines']}", f"{entry['completed_steps']} / {entry['requested_steps']}",
                       entry['completed_measured_steps'], entry['drop_last_tail_records'], entry['oom_step_index'],
                       where(entry['peaks']['allocated']), where(entry['peaks']['reserved']), entry['nvidia_smi_gpu0_parent_peak_mib']))
    out += ['', 'The result JSONs retain all recorded timing rows, the first native-step trace, the sampled GPU series and the original OOM messages where applicable. ' + ledger_ref, '',
            *table(('Label', 'HDF5 resident bytes / total before launch', 'wait_s mean / p50 / p90 / p95', 'compute_s mean / p50 / p90 / p95', 'Shared bound / free B', 'Host bound / available B'))]
    for label, entry in pass_rows(payloads):
        cache = observed[label]['pre']['page_cache']
        resources = observed[label]['pre']['resources']
        cache_text = 'Unavailable' if 'fraction' not in cache else f"{cache['resident_bytes']:,} / {cache['file_bytes']:,} ({cache['fraction']:.2%})"
        out.append(row(label, cache_text, short_stats(entry['wait_s']), short_stats(entry['compute_s']),
                       f"{resources['shared_tensor_bound_bytes']:,} / {resources['shm_free_bytes']:,}",
                       f"{resources['ram_tensor_bound_bytes']:,} / {resources['ram_available_bytes']:,}"))
    out += ['', 'C2 reads the 768-polyline file and slices to the first 256, so its wait describes that loader path. Training compute begins after device transfer. The earlier Phase B R4 derivation of 69.01 ms per batch describes the measured difference between MTR full-forward loops at batch 128 and provides a separate collation plus copy estimate. ' + ledger_ref, '',
            '## 3. C4 concurrent batch-one throughput', '',
            f'Each worker ran full native forward in eval mode, without gradients, on untrained weights. The workers preloaded disjoint shares of 384 records and cycled through their own RAM records. Rates count samples wholly inside the observed overlap of all timed loops. Hours per seed are estimates using {counts[0]:,} nuPlan development and {counts[1]:,} WOMD forwards, excluding noise-control forwards. {ledger_ref}{rates_ref}', '',
            *table(('Model', 'N', 'Outcome', 'Overlap s', 'Samples', 'Samples/s', 'nuPlan h/seed', 'WOMD h/seed', 'GPU 0 sampled MiB', 'Per-worker allocated peaks MiB'))]
    for entry in ordered[3:]:
        label = entry['label']
        mode = {'m': 'MTR', 'w': 'Wayformer'}[label[2]]
        if label not in observed:
            out.append(row(mode, label[3], entry['status'], *('—' for _ in range(7))))
            continue
        result = payloads[label]['trial_result.json']
        validate_workers(result)
        rate = result.get('samples_per_second')
        peaks = ', '.join(f"{worker['worker']}={worker['peak_allocated_bytes'] / 2**20:.1f}"
                          for worker in result['workers'] if 'peak_allocated_bytes' in worker)
        throughput = (f"{result['common_window_seconds']:.4f}", result['common_window_samples'], f'{rate:.2f}',
                      *(f'{count / rate / 3600:.2f}' for count in counts)) if rate else ('—',) * 5
        out.append(row(mode, label[3], result['status'], *throughput, result['nvidia_smi_gpu0_parent_peak_mib'], peaks))
    out += ['', '## 4. R7 clean Wayformer timing windows', '',
            'Each preceding window uses complete rows beginning at or beyond the prior segment’s end, up to the current during count. Training summaries show mean and median. Eval summaries show means and bracket the timed loops, with the recorded startup interval for a startup failure. ' + ledger_ref, '',
            *table(('Label', 'Prior end offset', 'First preceding row offset', 'Check', 'Preceding / during counts',
                    'Preceding wait s', 'During wait s', 'Preceding step s', 'During step s'))]
    for label in observed:
        result = payloads[label]['r7_wayformer_timing.json']
        before, during = result['preceding'], result['during']
        out.append(row(label, result['previous_end_offset'], result['preceding_first_offset'], result['baseline_offset_check'],
                       f"{before['steps']} / {during['steps']}", r7_stats(before, 'before_batch_s'), r7_stats(during, 'before_batch_s'),
                       r7_stats(before, 'batch_s'), r7_stats(during, 'batch_s')))

    out += ['', '## 5. Result digests, acceptance and closeout', '',
            'Local copies below match the remote SHA-256 and size in the post readbacks. Worker logs and detailed per-forward event streams on 142 are listed with their digests in the ledger. ' + ledger_ref, '',
            *table(('Label', 'Result JSON', 'SHA-256'))]
    for label, entry in observed.items():
        for name in payloads[label]:
            root = roots[label]
            remote = f'{root.name}/{name}'
            expected = entry['artifacts'][remote]['sha256']
            ref = report.file(root / name, expected)
            out.append(row(label, remote, f'`{expected}` {ref}'))
    out += ['', f'The read-only inventory is receipt {args.inventory_receipt:04d}. It records {len(files)} modified or new regular files totaling {sum(map(int, files)):,} B and {len(nodes)} non-regular file nodes under the task root since staging. The allocator diagnostic scan is in the same receipt. {inv_ref}', '',
            f'The acceptance record binds the local boundary fixtures and the production guards. Live first steps with completed training validated the native seven-call trace. The numbered requests and raw wrapper streams were checked against the tool metadata for receipts 0102–{args.inventory_receipt:04d}. The scoped request scan has administrative or watched-process keyword hits `{scan_result}`. The runner and staged diff separately preserve the launcher’s own bounded child groups. {governing}{acceptance}{ledger_ref}', '',
            '```claims', *report.claims, '```', '']
    with args.output.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write('\n'.join(out))
    print('CL722_PHASE_C_REPORT_WRITTEN', len(report.claims), 'claims')


if __name__ == '__main__':
    main()
