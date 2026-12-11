"""Build the supplement 03 handoff from raw receipts and local count outputs."""

import argparse
import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
T5 = HERE.parent
RECORDS = HERE / 'records/supp03_20261129'
LOG142 = 'cl447_wayformer_train_h5_build/remote/ssh142_log'
LOG241 = 'cl250_womd_eval_ledger_forward/phase_b/ssh_log'
DISPATCH = 'DISPATCH_CL722_SUPPLEMENT_03_SCHEDULE_MEASUREMENTS_r2.md'


def marker(path, tag):
    body = path.read_text(encoding='utf-8')
    return [json.loads(item) for item in re.findall(r'^' + tag + r' (\{.+\})$', body, re.M)]


def receipt(log, number, host, artifact='stdout.txt'):
    return T5 / log / f'{number:04d}_{host}' / artifact


def r142(number, artifact='stdout.txt'):
    return receipt(LOG142, number, '10.2.15.142', artifact)


def r241(number, artifact='stdout.txt'):
    return receipt(LOG241, number, '10.4.42.241', artifact)


def verify_receipts(receipts):
    forbidden = re.compile(r'\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|rm|rmdir|mv)\b')
    hits = []
    for file in receipts:
        metadata = json.loads(file.with_name('meta.json').read_bytes())
        request = file.with_name('request.txt').read_bytes().replace(b'\r\n', b'\n')
        for key, raw in (('request_sha256', request), ('stdout_sha256', file.read_bytes()),
                         ('stderr_sha256', file.with_name('stderr.txt').read_bytes())):
            if hashlib.sha256(raw).hexdigest() != metadata[key]:
                raise ValueError(f'Receipt digest mismatch: {file} {key}')
        hits.extend((file.parent.name, offset) for offset, line in enumerate(request.decode('utf-8').splitlines(), 1)
                    if forbidden.search(line))
    return hits


def t5(path):
    return 'T5\\' + str(path.relative_to(T5)).replace('/', '\\')


def row(*fields):
    return '| ' + ' | '.join(map(str, fields)) + ' |'


def table(*heads):
    return [row(*heads), row(*('---' for _ in heads))]


class Report:
    def __init__(self):
        self.claims = []

    def add(self, content):
        tag = f'C{len(self.claims) + 1:02d}'
        self.claims.append(tag + ' | ' + content)
        return f'[{tag}]'

    def file(self, path):
        return self.add(f'sha | {t5(path)} | {hashlib.sha256(path.read_bytes()).hexdigest()}')

    def output(self, path, pattern):
        return self.add(f'output | {t5(path)} | regex {pattern} | exactly 1')


def disk_field(stats, key):
    observed = stats.get(key)
    return 'Unavailable' if observed is None else f"{observed['mean']:.4f} / {observed['median']:.4f}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--disk-receipt', action='append', type=int, default=[])
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    report = Report()
    req = report.file(HERE / DISPATCH)
    mounts = report.file(RECORDS / '142_mount_inventory.tsv')
    storage = report.file(RECORDS / 'tensor_estimate_r2.txt')
    noise = report.file(RECORDS / 'noise_counts.txt')
    v142 = report.output(r142(162), '^CL722_FORMAL_CONFIG_TRAIN_ROOTS ')
    v241 = report.output(r241(151), '^CL722_WOMD_IDENTITY_MANIFEST ')
    deployed = report.output(r142(163), '^src/unitraj/datasets/base_dataset\.py: OK$')
    case1 = report.output(r142(162), '^CL722_MTR_BATCH_0001_MANIFEST ')
    p1 = report.output(T5 / 'cl680_cl678_mtr_pilot_build_exec/fetched_r2/a/checks_r2/p1_stdout.txt', '^P1_COUNTS ')
    cl447 = report.file(T5 / 'cl447_wayformer_train_h5_build/REPORT_CL447_FINAL20_20261123_1255.md')
    cl211 = report.file(T5 / 'cl211_womd_train_repilot/REPORT_CL211.md')
    womd_design = report.file(T5 / 'cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md')
    cfg = report.file(T5 / 'cl680_cl678_mtr_pilot_build_exec/code/mtr_read_config.json')
    map_opts = report.file(T5 / 'cl695_design_r9/DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md')
    ref_3103 = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log/3103_10.4.42.243'
    ref_shape = report.output(ref_3103 / 'stdout.txt', '^MAX_TENSOR_BYTES_PER_RECORD ')
    ref_shape_req = report.file(ref_3103 / 'request.txt')
    tools = ''.join(report.file(HERE / name) for name in (
        'supp03_142_mounts_20261129.sh', 'supp03_142_metadata_r2_20261129.sh',
        'supp03_142_dataset_source_20261129.sh',
        'supp03_241_metadata_20261129.sh', 'supp03_241_cached_sample_count_20261129.sh',
        'supp03_mount_inventory_20261129.py', 'supp03_tensor_estimate_r2_20261129.py', 'supp03_noise_counts_20261129.py'))
    fixture = report.file(RECORDS / 'cl684_readback.txt')
    scan = verify_receipts([r142(n) for n in (161, 162, 163, *args.disk_receipt)] + [r241(150), r241(151)])

    tensor_out = RECORDS / 'tensor_estimate_r2.txt'
    tensors = marker(tensor_out, 'TRAINING_NUMERIC_BUDGET')
    noise_out = RECORDS / 'noise_counts.txt'
    counts = {(value['K'], value['batch']): value for value in marker(noise_out, 'NOISE_TOTAL')}
    atoms = [value for value in marker(noise_out, 'NOISE_ARM') if value['K'] == 31 and value['batch'] == 128]
    rows = [m for number in args.disk_receipt for m in marker(r142(number), 'CL722_DIRECT_DISK')]
    out = ['# CL722 supplement 03 schedule measurements', '',
           'Tier 1 - wrong rates or counts can distort the schedule and both open MTR rulings. The original inputs, receipts and scripts allow the measurements to be reproduced.',
           'Action: none', '', f'The supplied dispatch matched its SHA-256 and adjoining PASS receipt. This delivery covers disk space and formal I/O paths, numeric tensor and sample counts, and registered noise-control forwards. {req}', '',
           '## 1. 142 mounts and direct I/O', '',
           f'The mount inventory has 94 rows and retains the source, mount point, filesystem type, major/minor number, size, user-available bytes and block device rotation flag. A blank size or flag means the host did not provide a value or the mount has no matching block device. Receipt 0161 captured these tables before its later formal-config parsing error. {mounts}', '',
           *table('Filesystem', 'Block device', 'Capacity B', 'Available B', 'Rotational', 'Observed formal use'),
           row('/tmp3', '/dev/sdc', '5,952,694,763,520', '3,475,600,322,560', 'Yes', '20 training roots, output and timing'),
           row('/home', '/dev/sda1', '19,919,927,513,088', '10,131,574,784', 'Yes', 'Working directory, deployed source and environment'),
           row('/', '/dev/mapper/ubuntu--vg-ubuntu--lv', '1,885,859,434,496', '51,194,519,552', 'No', 'System filesystem'), '',
           f'The sole eligible mounted filesystem at the decimal 1.5 TB threshold was `/tmp3`. Formal seed `formal-s20261008-v1` was live as PID 1040823 on GPU 1 at both readbacks. Receipt 0161 observed two write descriptors on `/tmp3` and device descriptors on `/dev`. The corrected configuration readback 0162 identified all 20 training roots plus the run output and timing record on `/tmp3`. {mounts}{v142}', '']
    if rows:
        if [value['readers'] for value in rows] != [1, 8]:
            raise ValueError('Both released direct-I/O modes are required')
        ruling = report.file(HERE / 'RULING_CL722_SUPP03_COLD_READ_SOURCE.md')
        accepted = report.file(HERE / 'DELIVERY_CL722_SUPPLEMENT_03_PARTIAL_20261129.md')
        driver = report.file(HERE / 'supp03_disk_direct_20261129.py')
        runner = report.file(HERE / 'run_supp03_disk_20261129.py')
        source_check = report.output(RECORDS / 'cold_read_local_check.txt', '^CL722_COLD_READ_PREFLIGHT_PASS ')
        ledger = report.file(RECORDS / 'cold_read_receipts.json')
        last_c = report.file(HERE / 'records/phase_c_20261129/fetched/trial_c4w8/r7_wayformer_timing.json')
        out += [f'The source ruling accepts the partial delivery and permits the bound `0.h5` as an opaque direct-I/O input. The read-only descriptors used `O_DIRECT`, and the anonymous buffer contents were discarded without HDF5 parsing. The modes assigned one span of up to 16 GiB or eight disjoint spans of up to 2 GiB each. MB/s uses decimal megabytes. Both measured under the observed concurrent Wayformer load. {ruling}{accepted}{driver}{runner}{source_check}', '',
                *table('Mode', 'Receipt', 'Bytes read', 'Elapsed s', 'Aggregate MB/s')]
        rendered = []
        previous_end = json.loads((HERE / 'records/phase_c_20261129/fetched/trial_c4w8/r7_wayformer_timing.json').read_bytes())['after_snapshot']
        for number, segment in zip(args.disk_receipt, rows):
            ref = report.output(r142(number), '^CL722_DIRECT_DISK ')
            result = segment['observed']
            assert result['direct'] and len(result['per_reader']) == segment['readers']
            assert result['total_bytes'] == sum(x['read_bytes'] for x in result['per_reader'])
            assert result['total_bytes'] <= 16 * 2**30 and 0 < result['elapsed_s'] <= 60
            assert abs(result['total_bytes'] / result['elapsed_s'] / 1e6 - result['mb_s']) < 1e-9
            native_r7 = segment['wayformer_timing']
            assert native_r7['previous_end_offset'] == previous_end['offset']
            assert native_r7['preceding_first_offset'] >= previous_end['offset']
            assert native_r7['baseline_offset_check'] == 'pass'
            assert all(native_r7['after_snapshot'][k] == previous_end[k] for k in ('device', 'inode'))
            previous_end = native_r7['after_snapshot']
            mode = '1 sequential' if segment['readers'] == 1 else '8 concurrent'
            out.append(row(mode, f'{number:04d} {ref}', f"{result['total_bytes']:,}",
                           f"{result['elapsed_s']:.3f}", f"{result['mb_s']:.2f}"))
            rendered.append((mode, native_r7, ref))
        assert rows[0]['formal'] == rows[1]['formal']
        out += ['', f'The runner left a 60-second gap after the first wrapper returned. The preceding window admitted complete rows at or beyond the previous end offset. The floors were the saved Phase C closeout and the first direct-I/O closeout, respectively. Both measurements kept the same formal seed identity, PID, running state, GPU card and timing file identity. Each numbered stdout also contains the reader offsets, the assigned and completed bytes, and the GPU 1 compute PID checks. {ledger}{last_c}', '',
                *table('Mode', 'Previous-end / first-baseline offset', 'Offset check', 'Before / during step counts',
                       'Before → during wait mean / median s', 'Before → during step mean / median s')]
        for mode, timing, ref in rendered:
            prior, during = (timing[a] for a in ('preceding', 'during'))
            out.append(row(mode, f"{timing['previous_end_offset']} / {timing['preceding_first_offset']}",
                           timing['baseline_offset_check'] + ' ' + ref, f"{prior['steps']} / {during['steps']}",
                           ' → '.join(disk_field(w, 'before_batch_s') for w in (prior, during)),
                           ' → '.join(disk_field(w, 'batch_s') for w in (prior, during))))
    else:
        out += [f'**Pending direct I/O.** Both task-local files larger than 32 MiB are copies of the MTR training HDF5. The dispatch requires existing files and prohibits label reads. The executor requested a ruling on using the bound file as opaque raw blocks or an existing label-free measurement file. No benchmark rate or associated formal timing window is available. {req}{v142}']
    out += ['', '## 2. Tensor bytes and training sample counts', '',
            f'The deployed layout has 21 history frames, 60 future frames, 32 object slots including the target, and 20 points per map polyline. History and future are the existing WOMD training settings and the bound MTR/nuPlan read settings. No separate signed WOMD MTR build config was located among the bound files. The two active map candidates use the same history, horizon, slots and points, with 768 or 256 polylines. {cfg}{womd_design}{map_opts}', '',
            f'Agent history channels are 6 state, 5 type/role, 22 time, 2 heading, 2 velocity and 2 acceleration. Fixed-width float32, int64/float64 and bool contribute 4, 8 and 1 bytes per numeric element. The output retains all per-field dimensions and byte contributions via the script and 243 field-shape receipt. Receipt 0163 verifies the deployed dataset source and records the numbered shape and selection code. The numeric-only reference excludes string identifiers and `center_objects_type`, a categorical field present in the HDF5 metadata. First applying the formula to nuPlan reproduces 1,957,464 B and 753,240 B at 768 and 256 polylines. {storage}{ref_shape}{ref_shape_req}{deployed}', '',
            *table('Map cap', 'Numeric B/sample', 'WOMD at 486,484 rows B', 'nuPlan batch 0001 B', 'nuPlan historical full-count projection B')]
    for value in tensors:
        keys = ('polylines', 'bytes_per_row', 'womd_cached_count_bytes', 'nuplan_mtr_batch_0001_bytes',
                'nuplan_comparator_full_build_bytes')
        out.append(row(*(f'{value[key]:,}' for key in keys)))
    out += ['', f'**WOMD.** The live identity manifest had 486,484 rows and the SHA-256 bound in the 100-shard CL211 report. The CL211 and MTR pilot build receipts bind identical `base_dataset.py` bytes. The registered `only_train_on_ego=False` path on converted training scenes without `tracks_to_predict` uses the shared `trajectory_filter` followed by the vehicle and current-validity filter. This runs before the object cap and map tensor construction. CL211 recorded 69 preprocessing skips, including map and difficulty errors. The 486,484 figure is the verified existing-cache count for the shared selection rule and a size basis. A separate count of rows emitted by a new MTR build remains open because map/preprocessing success can differ. {storage}{v241}{cl211}{womd_design}', '',
            f'**nuPlan.** MTR batch 0001 has 15,772 records in the bound manifest and build receipt. Its keys are identical to Wayformer batch 0001 in the paired check. The independently built 20-root Wayformer/AutoBot key count was 705,832, six above the 705,826 registered pre-build targets. The last table column uses this observed comparator as a planning projection. The MTR pipeline has a verified build for batch 0001. The existing 768-polyline MTR HDF5 for that batch is 31,018,435,554 B. The numeric tensor totals are uncompressed tensor sums, and exclude serialization overhead. {storage}{case1}{p1}{cl447}', '',
            '## 3. Registered noise-control forwards per seed', '',
            f'For each window with object count N, L = max(N−K,0). The N1/N1b group uses K·L actions. The full N2 ledger uses 1 + min(N,K) + K·L, with one ceiling division by batch size per window. Wayformer uses one action per model call under the owner ruling. MTR and Wayformer have the same action counts by construction. The B=128 column gives the MTR batch alternative while its batching ruling remains open. {req}{noise}{fixture}', '',
            *table('Arm', 'Amplitude m', 'Windows with forwards', 'Sample forwards / B=1 calls', 'B=128 calls')]
    for value in atoms:
        out.append(row(value['arm'], value['amplitude_m'], f"{value['windows']:,}",
                       f"{value['actions']:,}", f"{value['model_calls']:,}"))
    out.append(row('Total', 'per seed', '—', f"{counts[(31, 1)]['actions']:,}", f"{counts[(31, 128)]['model_calls']:,}"))
    out += ['', f'The R zero-amplitude pass is shared by N1 and N1b. P compares inputs and K uses a stub. The fixed U32 control reuses the baseline and the perturbation prefixes. Scheme C looks up the same keys in the two existing perturbed target ledgers. These add zero model forwards. The AutoBot K=14 check reproduced R at 2,455 windows, 14,066 batches and 1,647,996 rows, and N2 V at 2,915 windows, 14,828 batches and 1,688,922 actions. The same check reproduced the recorded positive N1, N1b and N2 counts. {noise}', '',
            f'No WOMD noise arm is registered in the checked scope. The search covered `WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` and Addenda 01–03, the Wayformer plan §2.4 and source register NC through NC3, and the MTR design r9. The positive and zero-amplitude controls in these sources are assigned to nuPlan development. {noise}{map_opts}', '',
            '## 4. Premises and records', '',
            f'- Configuration, scope and numerical authority are bound above. The raw stdout, stderr, request digest and exit status are in the numbered wrapper folders for 142 receipts 0161–0163 and 241 receipts 0150–0151. {req}{mounts}{v142}{v241}{deployed}',
            f'- The first 142 request captured the filesystem and block-device tables, then stopped at a `train_roots` key error. Receipt 0162 used the accepted `formal_fields()` reader for the wrapped config and preserved the existing mount evidence. The first tensor calculation was 8 B high because it included a categorical scalar. The next calculation applied the explicit 3103 exclusion. Both outputs and the tensor diff remain under `records/supp03_20261129`. {tools}{ref_shape_req}{storage}',
            f'- The authoring and local execution scope comprised these label-free counting and readback scripts, the released CL684 counter, and the active commit checker. The network calls were read-only and used the existing host-key-pinned tools. The verifier compared their request, stdout and stderr digests. Its scoped administrative-command scan matched `{scan}`. {tools}{fixture}', '',
            '```claims', *report.claims, '```', '']
    with args.output.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write('\n'.join(out))
    print('CL722_SUPP03_REPORT_WRITTEN', len(report.claims), 'claims', len(rows), 'disk measurements')


if __name__ == '__main__':
    main()
