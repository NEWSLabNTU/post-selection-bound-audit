"""Build the Phase B report from verified result files and numbered receipts."""

import argparse
import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
RELEASE = 'cl756_cl722_prelaunch/RELEASE_CL722_PHASE_B_20261129_r3.md'
LOG = 'cl447_wayformer_train_h5_build/remote/ssh142_log'
SEGMENTS = ('R1r5', 'R2r5', 'R3r5', 'R4', 'R5')


def t5(path):
    return 'T5\\' + str(path).replace('/', '\\')


def log_path(number, artifact='stdout.txt'):
    return f'{LOG}/{number:04d}_10.2.15.142/{artifact}'


def bullet_table(headers):
    return ['| ' + ' | '.join(headers) + ' |', '| ' + ' | '.join('---' for _ in headers) + ' |']


def table_row(*fields):
    return '| ' + ' | '.join(map(str, fields)) + ' |'


def receipt_id(index):
    return f'B{index:02d}'


def sha_claim(cid, path, digest):
    return f'{cid} | sha | {t5(path)} | {digest}'


def output_claim(cid, number, regex):
    return f'{cid} | output | {t5(log_path(number))} | regex {regex} | exactly 1'


def details(window, field):
    stats = window[field]
    return f"{stats['mean']:.4f} / {stats['median']:.4f}" if 'median' in stats else f"{stats['mean']:.4f}"


def summary(row):
    return ' / '.join(f'{row[name]:.4f}' for name in ('mean', 'p50', 'p90', 'p95'))


def source_digest(relative):
    return hashlib.sha256((HERE.parent / relative).read_bytes()).hexdigest()


def add_bound(claims, cid, relative):
    claims.append(sha_claim(cid, relative, source_digest(relative)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle', type=Path, required=True)
    ap.add_argument('--inventory-receipt', type=int, required=True)
    ap.add_argument('--special-nodes-receipt', type=int, required=True)
    ap.add_argument('--output', type=Path, required=True)
    args = ap.parse_args()
    data = json.loads(args.bundle.read_bytes())
    attempt = data['attempts']
    root = 'cl722_mtr_trial_dispatch'
    records = root + '/records/phase_b_20261129'
    claims = []
    for cid, relative in (
        ('L01', RELEASE), ('L02', root + '/trial_input_plan_142_r3_20261128.json'),
        ('L03', root + '/ACCEPTANCE_PLAN_CL722_PHASE_A_r4_20261128.md'),
        ('L04', root + '/TRIAL_PHASE_B_RELEASE_ADDENDUM_R5_20261129.md'),
        ('L05', root + '/trial_phase_b_r4_to_r5_20261129.diff'),
        ('L06', root + '/trial_phase_b_binding_r5_20261129.json'),
        ('L07', records + '/' + args.bundle.name),
        ('L08', root + '/collect_phase_b_records_20261129.py'),
        ('L09', root + '/RULING_CL722_STEP1_SSH_PERMISSION.md'),
        ('L10', root + '/check_phase_b_lambda_lr_r5.py'),
        ('L11', 'cl756_cl722_prelaunch/CLAIMS_RELEASE_CL722_PHASE_B_20261129_r3_2.txt'),
    ):
        add_bound(claims, cid, relative)
    claims.extend((output_claim('P01', 68, r'^R1_SAMPLER \{.*"status": 0'),
                   output_claim('P02', 69, r'^RELEASE_READBACK '),
                   output_claim('P03', 73, r'^TypeError: LambdaLR\.__init__\(\) got an unexpected keyword argument'),
                   output_claim('P04', 75, r'^CL722_R5_CPU_COMPATIBILITY_PASS$'),
                   output_claim('P05', args.inventory_receipt, r'^PHASE_B_REGULAR_FILES_MTIME_SINCE_PREFLIGHT '),
                   output_claim('P06', args.special_nodes_receipt, r'^PHASE_B_SPECIAL_NODES_MTIME_SINCE_PREFLIGHT ')))

    out = [
        '# CL722 Phase B delivery — MTR trial and forward throughput', '',
        'Tier 2 - a wrong reading can misattribute timing or memory under shared load. The verified raw evidence and released settings permit review of each reading.',
        'Action: none', '',
        'R1 and R2 returned CUDA out-of-memory readings at 768 polylines. R3 completed the 24-step trial with the first 256 polylines, and both forward-throughput segments completed. The formal Wayformer ran on GPU 1 throughout the segment readbacks. [L07]', '',
        '## 1. Release, preconditions and disposition', '',
        'The r3 release and its PASS receipt matched locally. Receipt 0069 verified the byte-identical 142 copy. Receipt 0068 matched the remote entry and input-plan bindings, confirmed the formal seed and idle MIG, and ran the exact R1 sampler query once. It returned status 0, stdout `1` followed by a newline, and empty stderr. [L01][L02][L11][P01][P02]', '',
        '142 writes were confined to `/tmp3/thsxw_cl722_mtr_trial_20261128`. R1–R4 used its MTR training products, and R5 used the formal Wayformer batch 0001 training cache. The runner retained the native forward and training computations, used training labels in the specified boundaries, and collected no metric values, trajectory values or checkpoints. [L01][L02][L03][L06]', '',
        'Each stage below records status after the detached process exited. Before and after every listed attempt the readbacks identified `formal-s20261008-v1`, PID 1040823, `running`, on GPU 1. GPU 0 had zero compute applications and no CL722 workload process remained at the readback boundaries. The selected GPU 0 query returned the authorized exact status 14 and warning throughout. All times are local to Taipei. [L02][L07]', '',
        *bullet_table(('Selection', 'Actual label', 'Before', 'After', 'Terminal time and status')),
    ]
    for index, label in enumerate(('R1', *SEGMENTS), 1):
        pre, post = (attempt[label][stage] for stage in ('pre', 'post'))
        bid = receipt_id(index)
        aid = f'A{index:02d}'
        claims.extend((output_claim(bid, pre['receipt'], f'^CL722_PHASE_B_READBACK_PASS {label} pre$'),
                       output_claim(aid, post['receipt'], f'^CL722_PHASE_B_READBACK_PASS {label} post$')))
        out.append(table_row(label[:2], label, f"{pre['timestamp'][11:19]} / {pre['receipt']:04d} [{bid}]",
                             f"{post['timestamp'][11:19]} / {post['receipt']:04d} [{aid}]", post['terminal']))
    out += ['', 'The original R1 label was consumed by an optimizer setup error before the first batch. In Torch 2.11.0+cu128, the native scheduler constructor rejected its legacy `verbose=True` argument. Receipt 0075 reproduced the failure on CPU, then confirmed the same AdamW and LambdaLR classes, the expected six learning-rate values, and restoration of the original constructor [P04][L10]. Release section 5 revision 1 scoped the API adapter to the CL722 trial process. The revised launcher covered R1r5, R2r5 and R3r5. The original launcher covered R4 and R5. [P03][P04][L04][L05][L06][L10]', '',
            '## 2. MTR training and MIG memory', '',
            'The MIG total was 40,443 MiB in nvidia-smi and 42,406,903,808 B in Torch. Each run requested 24 steps with 4 warmup steps, eight workers, prefetch 2, Lightning `32-true` precision and `medium` fp32 matmul. The R3 native-step trace contained all seven required calls. [L02][L03][L07]', '',
            *bullet_table(('Reading', 'Batch / polylines', 'Outcome', 'Measured steps', 'Allocated peak MiB', 'Reserved peak MiB', 'Sampled parent peak MiB'))]
    for label in SEGMENTS[:3]:
        result = attempt[label]['post']['jsons']['trial_result.json']
        out.append(table_row(label[:2], f"{result['batch_size']} / {result['polylines']}", result['status'],
                             result.get('completed_measured_steps', len(result.get('rows', []))),
                             f"{result['peak_allocated_bytes'] / 2**20:.2f}",
                             f"{result['peak_reserved_bytes'] / 2**20:.2f}", result['nvidia_smi_gpu0_parent_peak_mib']))
    out += ['', 'The original OOM messages and parent memory samples are retained in each result. The driver records the measured-step count when OOM occurs and omits incomplete timing summaries. R2 reached 15 of the 20 measured steps before OOM. [L07]', '',
            *bullet_table(('Reading', 'HDF5 resident bytes before launch', 'Resident fraction', 'wait_s mean / p50 / p90 / p95', 'compute_s mean / p50 / p90 / p95'))]
    for label in SEGMENTS[:3]:
        result = attempt[label]['post']['jsons']['trial_result.json']
        cache = attempt[label]['pre']['page_cache']
        out.append(table_row(label[:2], f"{cache['resident_bytes']:,} / {cache['file_bytes']:,}",
                             f"{cache['resident_fraction']:.2%}",
                             summary(result['wait_s']) if 'wait_s' in result else 'Unavailable (OOM)',
                             summary(result['compute_s']) if 'compute_s' in result else 'Unavailable (OOM)'))
    r4 = attempt['R4']['post']['jsons']['trial_result.json']['throughput']
    rate = {r['input_boundary']: r['elapsed_seconds'] / r['timed_batches'] for r in r4
            if r['batch_size'] == 128 and r['forward_boundary'] == 'native_forward_with_loss'}
    out += ['', f"**Collation plus host-to-device copy, derived estimate from R4 at MTR batch 128.** The full-forward RAM loop averaged {rate['ram_collate_transfer'] * 1000:.2f} ms/batch and the GPU-resident loop averaged {rate['gpu_resident'] * 1000:.2f} ms/batch. Their difference was {(rate['ram_collate_transfer'] - rate['gpu_resident']) * 1000:.2f} ms/batch. The GPU-resident loop reused one batch, while the RAM loop cycled the prepared records, so workload differences can enter the estimate. [L01][L07]", '',
            'Fincore measured residency without dropping caches. These R1–R3 readings were obtained with a mostly resident input file and Wayformer active on the same host. R3 read the existing 768-polyline records and sliced them in the loader. Its `wait_s` describes that path. A 256-polyline HDF5 file would require a separate loading measurement. Device transfer is outside both training timing columns. [L01][L02][L07]', '',
            *bullet_table(('Reading', 'Worker-shared bound B', 'Free /dev/shm B', 'Host tensor bound B', 'Available host B'))]
    for label in SEGMENTS[:3]:
        mem = attempt[label]['pre']['memory']
        out.append(table_row(label[:2], *(f'{mem[key]:,}' for key in ('shm_bound', 'shm_free_bytes', 'host_bound', 'ram_available_bytes'))))

    out += ['', '## 3. R4 and R5 throughput', '',
            'Both models used untrained weights and 384 preloaded training records, eval mode, no gradients and synchronized timing. The timed loops performed no HDF5 reads. Full native forward includes loss computation and is the primary boundary. The second boundary ends at final predictions. [L01][L03][L07]', '',
            *bullet_table(('Segment / model', 'Batch', 'Input', 'Forward boundary', 'Warmup / timed batches', 'Timed samples', 'Elapsed s', 'Samples/s'))]
    for label in SEGMENTS[3:]:
        result = attempt[label]['post']['jsons']['trial_result.json']
        assert len(result['throughput']) == 8 and result['disk_during_timed_loops'] is False
        for row in result['throughput']:
            out.append(table_row(f"{label} {result['model']}", row['batch_size'], row['input_boundary'], row['forward_boundary'],
                                 f"{row['warmup_batches']} / {row['timed_batches']}", row['samples'],
                                 f"{row['elapsed_seconds']:.4f}", f"{row['samples_per_second']:.2f}"))
    out += ['', '## 4. R7 formal Wayformer timing', '',
            'Each before/during pair uses the same number of complete lines from the formal seed’s timing file. The driver checked file identity and paired adjacent windows by byte offset. The eval measurement windows begin after input preload. These are observed windows under concurrent load. [L01][L03][L07]', '',
            *bullet_table(('Trial', 'Steps per window', 'Before wait s', 'During wait s', 'Before step s', 'During step s'))]
    for label in ('R1', *SEGMENTS):
        r7 = attempt[label]['post']['jsons']['r7_wayformer_timing.json']
        before, during = r7['preceding'], r7['during']
        assert before['steps'] == during['steps']
        out.append(table_row(label if label != 'R1' else 'R1 setup failure', before['steps'],
                             details(before, 'before_batch_s'), details(during, 'before_batch_s'),
                             details(before, 'batch_s'), details(during, 'batch_s')))
    out += ['', 'R1–R3 cells show mean / median. R4–R5 cells show the mean. Wait is the formal run’s `before_batch_s`. Step is its `batch_s`. [L07]', '',
            '## 5. Artifact digests and readback scope', '',
            'Remote result paths are relative to the CL722 task folder. The audit bundle retains all reported artifact hashes, sizes, readback times, and metadata for each SSH request. Copies below were reconstructed from the receipt, then checked against the remote SHA-256. [L07][L08]', '',
            *bullet_table(('Label', 'Remote file', 'Bytes', 'SHA-256'))]
    fetch = HERE.parent / records / 'fetched'
    copy_id = 0
    for label in ('R1', *SEGMENTS):
        post = attempt[label]['post']
        for relative, meta in post['artifacts'].items():
            name = Path(relative).name
            if name not in post['jsons']:
                continue
            raw = (json.dumps(post['jsons'][name], indent=2, sort_keys=True) + '\n').encode('utf-8')
            assert len(raw) == meta['size_bytes'] and hashlib.sha256(raw).hexdigest() == meta['sha256']
            target = fetch / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open('xb') as stream:
                stream.write(raw)
            copy_id += 1
            cid = f'J{copy_id:02d}'
            path = target.relative_to(HERE.parent).as_posix()
            claims.append(sha_claim(cid, path, meta['sha256']))
            out.append(table_row(label, relative, meta['size_bytes'], f"`{meta['sha256']}` [{cid}]"))
    calls = data['receipt_scan']
    matches = [(x['receipt'], x['request_lines_matching_admin_or_watched_patterns']) for x in calls
               if x['request_lines_matching_admin_or_watched_patterns']]
    inventory = (HERE.parent / log_path(args.inventory_receipt)).read_text(encoding='utf-8')
    regular = inventory.split('PHASE_B_REGULAR_FILES_MTIME_SINCE_PREFLIGHT', 1)[1]
    regular = regular.split('PHASE_B_DIRECTORY_MTIME_SINCE_PREFLIGHT', 1)[0]
    byte_sizes = re.findall(r'^(\d+) \S', regular, re.M)
    special = (HERE.parent / log_path(args.special_nodes_receipt)).read_text(encoding='utf-8')
    nodes = re.findall(r'^([bclps]) (\d+) (.+)$', special, re.M)
    node_note = 'The special-file inventory was empty.' if not nodes else 'The task retains ' + ', '.join(
        f'`{path}` (type `{kind}`, {size} B)' for kind, size, path in nodes) + '.'
    out += ['', f"Inventory receipt {args.inventory_receipt:04d} lists {len(byte_sizes)} regular files totaling {sum(map(int, byte_sizes)):,} B and the task directories modified since the Phase B preflight. Receipt {args.special_nodes_receipt:04d} records the special-file scan. {node_note} [P05][P06]", '',
            '## 6. Acceptance, premises and command scan', '',
            '- **Acceptance.** The Phase A r4 acceptance plan binds the live native-step, dimension, device and timing checks. The r5 CPU check adds the exact failing constructor signature, restoration, the learning-rate sequence and refusal of an unexpected `verbose` value. [L03][L05][L10][P04]',
            '- **Premises for release and launch.** The release and its PASS gate, input plan, r5 binding and task-local digests establish the authority and settings for the submitted segments. The binding preserves the failed R1 evidence and the r4-to-r5 diff. [L01][L02][L04][L05][L06][P01][P02][P03]',
            '- **Premises for results.** The segment receipts establish process and GPU state, resource margins, page residency, terminal outcomes and JSON content. The audit bundle provides the numbered requests and their timestamps. The original R1 result JSON and both OOM timing summaries are the absent outputs listed above. [L07][L08]',
            '- **Tooling.** The existing pinned-host SSH wrapper and the local monitor produced the numbered records. Network access was approved through the workspace permission path used for this task, under the prior SSH-permission ruling. [L07][L09]',
            f"- **Command scan.** The local verifier checked the request, stdout and stderr digests for receipts 0068–{args.special_nodes_receipt:04d} and scanned their request lines for administrative, deletion and watched-process names. Matching receipt/line entries were `{matches}`. Separately, review of the bound launchers identifies `timeout -k 10s 1200s` as the cap for their own detached child groups. The scanner’s scope is the numbered wrapper requests. The local generators, monitor and decoded revision diff are identified in the record and were read directly. [L01][L05][L06][L07][L08]", '',
            ]
    claim_ids = {claim.split(' ', 1)[0]: f'C{index:02d}' for index, claim in enumerate(claims, 1)}
    out = [re.sub(r'\[([A-Z][0-9]+)\]', lambda match: '[' + claim_ids[match[1]] + ']', line) for line in out]
    out += ['```claims', *(claim_ids[claim.split(' ', 1)[0]] + claim[claim.index(' '):] for claim in claims), '```', '']
    with args.output.open('x', encoding='utf-8', newline='\n') as result:
        result.write('\n'.join(out))
    print('CL722_PHASE_B_REPORT_WRITTEN', len(claims), 'claims', args.output)


if __name__ == '__main__':
    main()
