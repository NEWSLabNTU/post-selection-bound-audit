"""CL v0.82 local analysis of the R1 / R2 server evidence (no server contact).
argv: <R1 stdout.jsonl> <R2 stdout.jsonl>
Writes into cl82_dev_v1_evidence\\ (new files only, 'x' mode):
  R1_NATIVE_LOG_EVIDENCE.json, R1_H5_IDENTITY_BY_SCENE.csv, R1_SHARD_COVERAGE.json,
  R2_TIME_AXIS_BINDING.md, R2_ELIGIBILITY_2915.csv, R2_SUMMARY.json, evidence/R1/native.log.server_copy
Registered values (receipt, HANDOFF) are only compared, never used as the source of H / T / R.
No R14 application, no MAPPED output, no acceptance of any missing item, no A5 ruling."""
import base64
import collections
import csv
import hashlib
import importlib.util
import io
import json
import re
import sys
import zlib
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
OUT = HERE.parent
T5 = OUT.parent
NL = Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23')
PROTO = Path(r'D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界')
MANIFEST = (T5 / 'cl81_b0_supplement/deploy/task_CL76_supplement_v1/inputs/dev_scene_manifest.json',
            '31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75')
RECEIPT = (T5 / 'cl75_driver_v4/stage_c/evidence/receipt_reads/dev-v1_BATCH_RECEIPT.json',
           '49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6')  # HANDOFF stop.receipt_sha256
CBOUND = (T5 / 'readonly_h5_inputs_and_filelock_20261026/originals/runtime/task_D_dev_conversion_2026-10-23_v1/lists/dev2915.cbound.json',
          '7ac982fa92afaf9b44642db754195a5a588f55d3080c478a6ba029c729e24e9d')  # v4 config sequence[dev-v1].start_tokens.sha256
ELIG = (NL / 'task_A/code/eligibility_v1_0_1.py', '0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945')
OUTPUT_ROOT = '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/dev-v1-autobot-full'
DATASET_PREFIX = 'dev-v1_sample-0-'
ANCHOR, HIST0 = 20, 0  # re-derived and asserted against the R2 time_axis row below
SCOPE_LABEL = '冻结 2,915 锚点范围内的 T/R'

# (label, file, full SHA, line, required substring) -- every cited line is re-read and checked.
CITATIONS = [
    ('read config starting_frame', T5 / 'task_D_v0_47_scene_structure_readonly/autobot_read_config.json',
     'c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103', None, '"starting_frame": 0'),
    ('read config past_len', T5 / 'task_D_v0_47_scene_structure_readonly/autobot_read_config.json',
     'c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103', None, '"past_len": 21'),
    ('read config future_len', T5 / 'task_D_v0_47_scene_structure_readonly/autobot_read_config.json',
     'c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103', None, '"future_len": 60'),
    ('read config trajectory_sample_interval', T5 / 'task_D_v0_47_scene_structure_readonly/autobot_read_config.json',
     'c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103', None, '"trajectory_sample_interval": 1'),
    ('E CONFIG (= read config, enforced at write)', T5 / 'task_D_batch6_index_gate_native_v0_6/package/E/run_dynamic_autobot_sample.py',
     '74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c', 40, "'starting_frame': 0"),
    ('E CONFIG past/future/interval', T5 / 'task_D_batch6_index_gate_native_v0_6/package/E/run_dynamic_autobot_sample.py',
     '74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c', 41, "'past_len': 21, 'future_len': 60, 'trajectory_sample_interval': 1"),
    ('E writer sets ds.starting_frame', T5 / 'task_D_batch6_index_gate_native_v0_6/package/E/run_dynamic_autobot_sample.py',
     '74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c', 412, 'ds.starting_frame = OmegaConf.create(CONFIG), False, 0'),
    ('E writer: single process_data_chunk(0)', T5 / 'task_D_batch6_index_gate_native_v0_6/package/E/run_dynamic_autobot_sample.py',
     '74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c', 427, 'return ds.process_data_chunk(0)'),
    ('writer enforces read config == W.CONFIG', T5 / 'cl81_b0_supplement/deploy/task_CL76_supplement_v1/run_full_autobot_h5.py',
     'e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f', 222, "!= W.CONFIG"),
    ('base_dataset total_steps', T5 / 'task_D_v0_48_streaming_feasibility/sources/unitraj/datasets/base_dataset.py',
     'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3', 162, 'total_steps = past_length + future_length'),
    ('base_dataset starting frame', T5 / 'task_D_v0_48_streaming_feasibility/sources/unitraj/datasets/base_dataset.py',
     'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3', 163, 'starting_fame = self.starting_frame'),
    ('base_dataset ending frame', T5 / 'task_D_v0_48_streaming_feasibility/sources/unitraj/datasets/base_dataset.py',
     'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3', 164, 'ending_fame = starting_fame + total_steps'),
    ('base_dataset front padding when short', T5 / 'task_D_v0_48_streaming_feasibility/sources/unitraj/datasets/base_dataset.py',
     'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3', 186, 'np.pad(all_state, ((ending_fame - all_state.shape[0], 0), (0, 0)))'),
    ('base_dataset slice', T5 / 'task_D_v0_48_streaming_feasibility/sources/unitraj/datasets/base_dataset.py',
     'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3', 187, 'all_state = all_state[starting_fame:ending_fame]'),
    ('base_dataset ts truncation', T5 / 'task_D_v0_48_streaming_feasibility/sources/unitraj/datasets/base_dataset.py',
     'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3', 198, "scenario['metadata']['ts'] = scenario['metadata']['ts'][:total_steps]"),
    ('base_dataset current_time_index', T5 / 'task_D_v0_48_streaming_feasibility/sources/unitraj/datasets/base_dataset.py',
     'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3', 315, "ret['current_time_index'] = self.config['past_len'] - 1"),
    ('executed provenance copy current_time_index', T5 / 'cl81_b0_supplement/deploy/task_CL76_supplement_v1/base_dataset_provenance.py',
     '8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6', 320, "ret['current_time_index'] = self.config['past_len'] - 1"),
    ('eligibility WINDOW_CONFIG model interval', ELIG[0], ELIG[1], 22, '"model_observation_interval_us": 100_000'),
    ('eligibility WINDOW_CONFIG ego past incl. anchor', ELIG[0], ELIG[1], 28, '"ego_eval_past_frames_including_anchor": 21'),
    ('eligibility WINDOW_CONFIG ego future', ELIG[0], ELIG[1], 29, '"ego_eval_future_frames": 30'),
    ('eligibility WINDOW_CONFIG ego total', ELIG[0], ELIG[1], 30, '"ego_eval_total_frames": 51'),
    ('eligibility WINDOW_CONFIG ego anchor index', ELIG[0], ELIG[1], 31, '"ego_eval_anchor_index": 20'),
    ('eligibility function', ELIG[0], ELIG[1], 217, 'def ego_evaluation_eligibility('),
    ('eligibility 51-timestamp check', ELIG[0], ELIG[1], 226, 'if len(timestamps_us) != WINDOW_CONFIG["ego_eval_total_frames"]:'),
    ('eligibility 51-valid check', ELIG[0], ELIG[1], 231, 'if len(valid) != WINDOW_CONFIG["ego_eval_total_frames"]:'),
    ('eligibility future mask', ELIG[0], ELIG[1], 234, 'future_mask = valid[anchor_idx + 1:]'),
    ('eligibility type reason', ELIG[0], ELIG[1], 236, 'if track["type"] != "VEHICLE":'),
    ('eligibility anchor-valid guarantee', ELIG[0], ELIG[1], 238, 'if not valid[anchor_idx]:'),
    ('eligibility anchor-valid reason', ELIG[0], ELIG[1], 239, 'reasons.append("ego_anchor_invalid")'),
    ('eligibility no-future reason', ELIG[0], ELIG[1], 240, 'if not np.any(future_mask):'),
    ('eligibility eligible = no reason', ELIG[0], ELIG[1], 246, '"eligible": not reasons,'),
    ('protocol V1.2 30 scoring times', PROTO / 'EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md',
     '9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583', 51, '评估要求+0.1至+3.0秒的30个10Hz评分时刻有效'),
    ('protocol V1.2 §2.3 item 3', PROTO / 'EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md',
     '9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583', 67, '主评分未来为 anchor 后 +0.1 s 至 +3.0 s 的共同有效帧'),
    ('v0.79.1 §4 anchor = history index 20, Δ = 0.1 s', T5 / 'cl77_training_approval/INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md',
     'cdf34063614d79f62e654c4b28653f359d788965533f722a9a4e9b6bbfde44a6', 28, '记锚点帧为 t0（历史索引 20），Δ = 0.1 s'),
    ('v0.79.1 §4 CV pair rule', T5 / 'cl77_training_approval/INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md',
     'cdf34063614d79f62e654c4b28653f359d788965533f722a9a4e9b6bbfde44a6', 29, '否则取历史窗内最近的一对连续有效帧'),
    ('v0.79.1 §4 K=6 from the same v0', T5 / 'cl77_training_approval/INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md',
     'cdf34063614d79f62e654c4b28653f359d788965533f722a9a4e9b6bbfde44a6', 30, 's0 = |v0|'),
    ('v0.79.1 §4 subset, not population', T5 / 'cl77_training_approval/INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md',
     'cdf34063614d79f62e654c4b28653f359d788965533f722a9a4e9b6bbfde44a6', 31, '参照不可用只定义配对比较子集，不缩小评估总体'),
    ('81-frame timestamp rule [idx-40:idx+121][::2]', T5 / 'cl63_serial_driver/dev_inputs/DEV_INPUTS.json',
     '97f6c23ea25f9173815db2979b0b00ca43d33c42a0e069435c843203d56192a4', 70, 'rows[idx-40:idx+121][::2]'),
    ('dev_judgement log read mode', T5 / 'cl75_driver_v4/serial_driver.py',
     '567968a686765a4173adb3b8790b2ba998790c137edfbf161379917ecbcdfdd4', 424, "errors='replace'"),
]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def bound(item):
    data = item[0].read_bytes()
    if sha(data) != item[1]:
        raise SystemExit('SHA mismatch: %s' % item[0])
    return data


def check_citations():
    out, cache = [], {}
    for label, path, want, line, needle in CITATIONS:
        if path not in cache:
            data = path.read_bytes()
            if sha(data) != want:
                raise SystemExit('citation source SHA mismatch: %s' % path)
            cache[path] = data.decode('utf-8').splitlines()
        lines = cache[path]
        if line is None:
            hits = [i + 1 for i, l in enumerate(lines) if needle in l]
            if len(hits) != 1:
                raise SystemExit('citation not unique: %s %s' % (label, needle))
            line = hits[0]
        if needle not in lines[line - 1]:
            raise SystemExit('citation line does not hold the text: %s L%d' % (label, line))
        out.append({'label': label, 'file': str(path), 'sha256': want, 'line': line, 'text': lines[line - 1].strip()})
    return out


def rows_of(path):
    return [json.loads(l) for l in Path(path).read_text(encoding='utf-8').splitlines() if l.startswith('{')]


def collect(rows, kind):
    out = []
    for r in rows:
        if r['kind'] == kind:
            out.extend(r['rows'])
    return out


def one(rows, kind):
    got = [r for r in rows if r['kind'] == kind]
    if len(got) != 1:
        raise SystemExit('expected one %s row, got %d' % (kind, len(got)))
    return got[0]


def write_new(path, data):
    with open(path, 'xb') as h:
        h.write(data)
    return {'file': path.name, 'sha256': sha(data), 'bytes': len(data)}


# ---------- native.log ----------
RX = [('progress', re.compile(r'^(\d+)/(\d+) data processed$')),
      ('no_center_objects', re.compile(r'^Warning: no center objects at time step (\d+), scene_id=(\S+)$')),
      ('obj_idx_not_valid', re.compile(r'^Warning: obj_idx=(\d+) is not valid at time step (\d+), scene_id=(\S+)$')),
      ('object_type_not_selected', re.compile(r'^Warning: object type in data is not a selected type for scene_id=(\S+)$')),
      ('nonetype_not_iterable', re.compile(r"^Warning: 'NoneType' object is not iterable in (\S+)$")),
      ('other_exception_in_file', re.compile(r'^Warning: (.*) in (\S+\.pkl)$')),
      ('other_warning', re.compile(r'^Warning:')),
      ('traceback_like', re.compile(r'^(Traceback|  File |\w+Error\b)'))]
HEX16 = re.compile(r'(?<![0-9a-f])[0-9a-f]{16}(?![0-9a-f])')


def classify(line):
    for name, rx in RX:
        if rx.search(line):
            return name
    return 'other'


def log_evidence(nl_row, manifest, categories):
    raw = zlib.decompress(base64.b64decode(nl_row['zlib_b64']))
    if sha(raw) != nl_row['sha256'] or len(raw) != nl_row['bytes']:
        raise SystemExit('native.log copy differs from the server SHA')
    text = raw.decode('utf-8', 'replace')  # same read as serial_driver dev_judgement L424
    lines = text.splitlines()
    types_ = [classify(l) for l in lines]
    type_counts = collections.Counter(types_)
    other_texts = collections.Counter(l for l, t in zip(lines, types_) if t in ('other', 'other_warning', 'traceback_like'))
    exc_texts = collections.Counter(RX[5][1].match(l).group(1) for l, t in zip(lines, types_) if t == 'other_exception_in_file')
    progress = [(i + 1, int(RX[0][1].match(l).group(1)), int(RX[0][1].match(l).group(2))) for i, (l, t) in enumerate(zip(lines, types_)) if t == 'progress']
    prog_lines = [p[0] for p in progress]
    order = {r['scenario_id']: i for i, r in enumerate(manifest)}

    def near_progress(n):
        before = [p for p in progress if p[0] < n]
        after = [p for p in progress if p[0] > n]
        return {'before': list(before[-1]) if before else None, 'after': list(after[0]) if after else None}

    plain_newlines = '\r' not in text and all(ch not in text for ch in '\x0b\x0c\x1c\x1d\x1e\x85\u2028\u2029')

    def lines_referencing(sid):
        """Full-text substring search, 1-based line numbers of the splitlines() view."""
        return [i + 1 for i, l in enumerate(lines) if sid in l]

    per_scene = {}
    for cat, sids in categories.items():
        for sid in sids:
            export = 'sd_nuplan_v1.1_%s.pkl' % sid
            nums = lines_referencing(sid)
            items = [{'line': n, 'type': types_[n - 1], 'text': lines[n - 1], 'has_export_name': export in lines[n - 1],
                      'has_scene_id_eq': ('scene_id=%s' % sid) in lines[n - 1]} for n in nums]
            rec = {'scenario_id': sid, 'export_name': export, 'category_registered': cat, 'manifest_index': order[sid],
                   'reference_line_count': len(nums), 'type_counts': dict(collections.Counter(i['type'] for i in items)),
                   'export_name_line_count': sum(i['has_export_name'] for i in items), 'lines': items}
            if cat == 'EXCEPTION_IN_NATIVE_LOG' and nums:
                lo, hi = nums[0], nums[-1]
                rec['span_first_to_last_reference'] = [lo, hi]
                rec['lines_strictly_between_first_and_last'] = [{'line': n, 'type': types_[n - 1], 'text': lines[n - 1]} for n in range(lo + 1, hi)]
                pairs = []
                nc = [i['line'] for i in items if i['type'] == 'no_center_objects']
                nt = [i['line'] for i in items if i['type'] == 'nonetype_not_iterable']
                for a in nc:
                    nxt = [b for b in nt if b > a]
                    if nxt:
                        b = nxt[0]
                        pairs.append({'no_center_line': a, 'nonetype_line': b,
                                      'between': [{'line': n, 'type': types_[n - 1], 'text': lines[n - 1]} for n in range(a + 1, b)]})
                rec['no_center_to_next_nonetype'] = pairs
                rec['context_lines'] = [{'line': n, 'type': types_[n - 1], 'text': lines[n - 1]}
                                        for n in range(max(1, lo - 3), min(len(lines), hi + 3) + 1)]
                rec['adjacent_progress'] = near_progress(lo)
            elif cat == 'EXCEPTION_IN_NATIVE_LOG':
                rec['adjacent_progress'] = None
            per_scene[sid] = rec

    # all 2,915 scenes: token-level references, log order vs manifest order (context evidence only)
    seq = []
    for i, l in enumerate(lines):
        for m in HEX16.finditer(l):
            if m.group(0) in order:
                seq.append((i + 1, m.group(0)))
    scenes_referenced = collections.Counter(s for _, s in seq)
    returns, inversions, last_idx, seen_done, prev = 0, 0, -1, set(), None
    for _, s in seq:
        if s != prev:
            if s in seen_done:
                returns += 1
            if prev is not None:
                seen_done.add(prev)
            if order[s] < last_idx:
                inversions += 1
            last_idx = max(last_idx, order[s])
            prev = s
    worker_marks = {name: sum(1 for l in lines if rx.search(l)) for name, rx in (
        ('word_worker', re.compile(r'\bworker\b', re.I)), ('pid_eq', re.compile(r'\bpid[=: ]', re.I)),
        ('process_name', re.compile(r'\b(ForkPoolWorker|SpawnPoolWorker|Process-\d+|MainProcess)\b')),
        ('bracket_number_prefix', re.compile(r'^\[\d+\]')), ('rank', re.compile(r'\brank\b', re.I)))}
    prog_n = [p[1] for p in progress]
    context = {
        'line_identifiers': worker_marks,
        'line_identifiers_note': 'counts of lines carrying a worker / process / pid marker; 0 everywhere = lines carry no such identifier',
        'progress_lines': [list(p) for p in progress],
        'progress_strictly_increasing': all(b > a for a, b in zip(prog_n, prog_n[1:])),
        'progress_steps': sorted(set(b - a for a, b in zip(prog_n, prog_n[1:]))),
        'progress_denominators': sorted({p[2] for p in progress}),
        'scene_reference_sequence_length': len(seq),
        'scenes_with_any_reference': len(scenes_referenced),
        'scene_returns_after_other_scene': returns,
        'manifest_order_inversions_in_reference_sequence': inversions,
        'note': '只记录，不判定（待裁定 #2）',
    }
    nonzero_769 = {sid: r for sid, r in per_scene.items() if r['category_registered'] == 'FILTER_SILENT' and r['reference_line_count']}
    ev = {'scope': 'R1 native.log full-text evidence; no R14 application, no MAPPED / NOT_MAPPED output',
          'log': {'path': OUTPUT_ROOT + '/native.log', 'sha256': nl_row['sha256'], 'bytes': nl_row['bytes'],
                  'lines_splitlines': len(lines), 'newline_count': nl_row['newline_count'], 'server_splitlines_count': nl_row['splitlines_count'],
                  'strict_utf8': nl_row['strict_utf8'], 'ends_with_newline': nl_row['ends_with_newline'],
                  'only_newline_line_breaks': plain_newlines, 'read_mode': "utf-8, errors='replace', splitlines() (serial_driver L424)"},
          'line_type_counts': dict(type_counts),
          'warning_type_counts': {k: v for k, v in type_counts.items() if k not in ('progress', 'other')},
          'other_exception_texts': dict(exc_texts.most_common()),
          'other_line_texts': dict(other_texts.most_common(200)),
          'exception_14': [per_scene[s] for s in categories['EXCEPTION_IN_NATIVE_LOG']],
          'filter_silent_769': {'scenes': len(categories['FILTER_SILENT']),
                                'scenes_with_any_reference_line': len(nonzero_769),
                                'reference_lines_total': sum(r['reference_line_count'] for r in per_scene.values() if r['category_registered'] == 'FILTER_SILENT'),
                                'per_scene_counts': {s: per_scene[s]['reference_line_count'] for s in categories['FILTER_SILENT']},
                                'nonzero_scenes_full': nonzero_769},
          'all_2915_reference_counts': {r['scenario_id']: scenes_referenced.get(r['scenario_id'], 0) for r in manifest},
          'context_evidence_for_pending_2': context}
    return ev, raw, scenes_referenced


# ---------- R rule (v0.79.1 §4) ----------
def reference(valid, in_t):
    """R ⊆ T.  CV: (t0-Δ, t0) if both valid, else the nearest consecutive valid pair (t_j-Δ, t_j) inside the history
    window; lag = t0 - t_j.  K=6 uses the same v0, so the same pair.  No pair -> unavailable."""
    if in_t is None:
        return {'R': None, 'reason': 'T_not_computed'}
    if not in_t:
        return {'R': False, 'reason': 'not_in_T'}
    if valid[ANCHOR] != '1':
        raise AssertionError('T member with an invalid anchor: the T guarantee does not hold')
    for j in range(ANCHOR, HIST0, -1):
        if valid[j - 1] == '1' and valid[j] == '1':
            return {'R': True, 'reason': None, 'pair': [j - 1, j], 'lag_frames': ANCHOR - j, 'lag_seconds': round(0.1 * (ANCHOR - j), 1)}
    return {'R': False, 'reason': 'no_consecutive_valid_pair_in_history_window'}


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    r1p, r2p = Path(sys.argv[1]), Path(sys.argv[2])
    r1, r2 = rows_of(r1p), rows_of(r2p)
    for name, rows in (('R1', r1), ('R2', r2)):
        done = one(rows, 'done')
        if done['result'] != 'FINISHED':
            raise SystemExit('%s did not finish cleanly: %s' % (name, done))
    manifest = json.loads(bound(MANIFEST))['scenes']
    receipt = json.loads(bound(RECEIPT))
    cbound = json.loads(bound(CBOUND))['rows']
    citations = check_citations()
    by_sid = {r['scenario_id']: i for i, r in enumerate(manifest)}
    categories = collections.OrderedDict((c, [e['scenario_id'] for e in receipt['dev']['ego_missing'] if e['category'] == c])
                                         for c in ('EXCEPTION_IN_NATIVE_LOG', 'FILTER_SILENT'))
    produced = []

    # ===== R1 shard coverage =====
    before = one(r1, 'objects_before')
    after = one(r1, 'objects_after')
    pre1 = one(r1, 'preflight')
    fls = one(r1, 'file_list_summary')
    fl_keys = collect(r1, 'file_list_keys')
    prov = collect(r1, 'provenance_rows')
    h5sum = [r for r in r1 if r['kind'] == 'h5_summary']
    h5rows = collect(r1, 'h5_rows')
    cp = one(r1, 'checker_plan')
    groups = {r[0]: r for r in h5rows}
    prov_by = {r[0]: r for r in prov}
    fl_names = [k for k, _ in fl_keys]
    parse_bad, cnt_mismatch, prov_mismatch = [], [], []
    per_scene = collections.defaultdict(list)
    for name, scen, cent, _ in h5rows:
        m = re.fullmatch(re.escape(DATASET_PREFIX) + r'(\d+)-(\d+)', name)
        if not m:
            parse_bad.append(name)
        else:
            cnt = int(m.group(1))
            if cnt >= len(manifest) or manifest[cnt]['scenario_id'] != scen:
                cnt_mismatch.append([name, scen])
        p = prov_by.get(name)
        if p is None or (p[1], p[2]) != (scen, cent):
            prov_mismatch.append([name, scen, cent, p])
        per_scene[scen].append(cent)
    target = [b.get('target_artifact') for b in cp['content'].get('batches', [])]
    shard_shas = {n: before['objects'][n]['sha256'] for n in before['h5_shards']}
    coverage = {
        'scope': 'R1 shard coverage of dev-v1-autobot-full; registered values only compared',
        'product_dir': OUTPUT_ROOT,
        'tree_state_before': pre1['info']['tree_state'], 'tree_state_after': after['tree_state_after'],
        'tree_state_bound': 'c9257f7bb1e18aa94db40ef39e877f4788fd0f9e526b1d3541a2f38cf5159e46 (HANDOFF stop.close_held.residual)',
        'tree_state_equal_before_after_bound': pre1['info']['tree_state']['tree_state_sha256'] == after['tree_state_after']['tree_state_sha256'] == 'c9257f7bb1e18aa94db40ef39e877f4788fd0f9e526b1d3541a2f38cf5159e46',
        'objects': {n: {'sha256': o['sha256'], 'stat_before': o['stat_before'], 'stat_after': after['stat_after'][n]} for n, o in before['objects'].items()},
        'stat_changed': after['changed'], 'listing_unchanged': after['listing_unchanged'],
        'directory_entries': sorted(before['listing']),
        'h5_shards_in_dir': before['h5_shards'],
        'groups_per_shard': {s['shard']: s['groups'] for s in h5sum},
        'non_group_top_level_keys': {s['shard']: s['non_group_keys'] for s in h5sum},
        'h5_dataset_signatures': {s['shard']: s['dataset_signatures'] for s in h5sum},
        'h5_root_attrs': {s['shard']: s['root_attrs'] for s in h5sum},
        'file_list': {'sha256': fls['sha256'], 'pickle_protocol': fls['pickle_protocol'], 'type': fls['type'], 'entries': fls['entries'],
                      'h5_path_counts': fls['h5_path_counts'], 'value_key_signatures': fls['value_key_signatures'],
                      'kalman_difficulty_shapes': fls['kalman_difficulty_shapes'], 'unpickle_globals': fls['unpickle_globals']},
        'provenance': {'sha256': one(r1, 'provenance_summary')['sha256'], 'lines': len(prov), 'key_sets': one(r1, 'provenance_summary')['key_sets']},
        'checker_plan_target_artifact': target,
        'h5_sha_eq_checker_plan_binding': [t.get('sha256') for t in target if t] == [shard_shas.get('0.h5')],
        'proofs': {
            'every_file_list_h5_path_is_a_shard_in_dir': all(p in {OUTPUT_ROOT + '/' + s for s in before['h5_shards']} for p in fls['h5_path_counts']),
            'file_list_keys_unique': len(set(fl_names)) == len(fl_names),
            'file_list_keys_eq_provenance_groups': set(fl_names) == set(prov_by),
            'file_list_keys_eq_h5_groups': set(fl_names) == set(groups),
            'provenance_groups_eq_h5_groups': set(prov_by) == set(groups),
            'record_count_h5': len(groups), 'record_count_file_list': len(fl_names), 'record_count_provenance': len(prov),
            'group_names_not_parsed': parse_bad,
            'group_cnt_to_manifest_scenario_mismatch': cnt_mismatch,
            'provenance_pair_ne_h5_pair': prov_mismatch,
            'h5_scenario_ids_outside_manifest': sorted(set(per_scene) - set(by_sid)),
            'manifest_scenes_with_records': sum(1 for r in manifest if per_scene.get(r['scenario_id'])),
            'manifest_scenes_with_zero_records': sum(1 for r in manifest if not per_scene.get(r['scenario_id'])),
        },
        'registered_for_comparison': {'receipt.dev.records_total': receipt['dev']['records_total'], 'receipt.dev.anchors': receipt['dev']['anchors'],
                                      'receipt.summary.records': receipt['summary']['records'], 'prompt_manifest_scenes': 2915, 'prompt_records': 32895},
    }
    coverage['proofs']['shards_cover_all_records'] = (coverage['proofs']['every_file_list_h5_path_is_a_shard_in_dir']
                                                      and coverage['proofs']['file_list_keys_eq_h5_groups']
                                                      and coverage['proofs']['file_list_keys_eq_provenance_groups'])

    # ===== R2 =====
    axis = one(r2, 'time_axis')
    if not axis['ok'] or axis['anchor_scene_index'] != ANCHOR or axis['history_scene_indices'] != [HIST0, ANCHOR]:
        raise SystemExit('R2 time axis differs from the analysis constants: %s' % axis)
    scenes = {r['scenario_id']: r for r in r2 if r['kind'] == 'scene'}
    pre2 = one(r2, 'preflight')
    E = None
    spec = importlib.util.spec_from_loader('eligibility_v1_0_1_local', loader=None)
    E = importlib.util.module_from_spec(spec)
    sys.modules['eligibility_v1_0_1_local'] = E
    exec(compile(bound(ELIG), str(ELIG[0]), 'exec'), E.__dict__)
    import numpy as np

    # ===== native.log =====
    nl_row = one(r1, 'native_log')
    log_ev, raw_log, refs_all = log_evidence(nl_row, manifest, categories)

    rows, local_t_mismatch, guarantee_violations = [], [], []
    cat_of = {s: c for c, ss in categories.items() for s in ss}
    for i, m in enumerate(manifest):
        sid = m['scenario_id']
        s = scenes.get(sid) or {}
        cb = cbound[i]
        t = s.get('T')
        valid = s.get('ego_valid') or ''
        in_t = t['eligible'] if t else None
        if t:
            loc = E.ego_evaluation_eligibility({'metadata': {'sdc_id': s['sdc_id']},
                                                'tracks': {s['sdc_id']: {'type': s['ego_type'], 'state': {'valid': np.array([c == '1' for c in valid[0:51]])}}}},
                                               t['ts51_us'])
            if loc['eligible'] != t['eligible'] or loc['reasons'] != t['reasons'] or loc['future_scoring_mask'] != t['future_scoring_mask']:
                local_t_mismatch.append(sid)
            if t['eligible'] and valid[ANCHOR] != '1':
                guarantee_violations.append(sid)
        ref = reference(valid, in_t)
        sdc = s.get('sdc_id')
        cents = per_scene.get(sid, [])
        ego_n = sum(1 for c in cents if sdc is not None and c == sdc) if sdc is not None else None
        summ = s.get('ego_object_summary') or {}
        rows.append({
            'idx': i, 'scenario_id': sid, 'recording_id': m['recording_id'], 'actual_anchor_timestamp_us': m['actual_anchor_timestamp_us'],
            'export_name': m['export_name'], 'registered_missing_category': cat_of.get(sid, ''),
            'scene_sha_eq_manifest': s.get('sha_eq_manifest'), 'scene_stat_stable': s.get('stat_stable'),
            'metadata_scenario_id_eq_manifest': (s.get('time_axis_checks') or {}).get('metadata_scenario_id_eq_manifest'),
            'cbound_anchor_minus_start_us': cb['actual_anchor_timestamp_us'] - cb['start_timestamp_us'],
            'ego_valid_len': len(valid) if valid else None, 'track_valid_lengths': s.get('track_valid_lengths'),
            'ts_len': len(s.get('ts') or []), 'ts_max_abs_dev_s': s.get('ts_max_abs_dev_from_0_1_grid_s'),
            'time_axis_closed': s.get('time_axis_closed'), 'sdc_id': sdc, 'ego_type': s.get('ego_type'),
            'ego_valid_at_anchor': (valid[ANCHOR] == '1') if len(valid) > ANCHOR else None,
            'history_valid_mask_0_20': valid[0:21] if valid else '', 'scoring_valid_frames_21_50': valid[21:51].count('1') if valid else None,
            'ego_valid_81': valid,
            'T_in': in_t, 'T_reasons': ';'.join(t['reasons']) if t else ('NOT_COMPUTED: ' + (s.get('T_not_computed') or s.get('skipped') or s.get('error') or 'scene not read')),
            'R_in': ref['R'], 'R_pair_scene_idx': ('%d,%d' % tuple(ref['pair'])) if ref.get('pair') else '',
            'R_pair_offsets_s': ('%.1f,%.1f' % ((ref['pair'][0] - ANCHOR) / 10, (ref['pair'][1] - ANCHOR) / 10)) if ref.get('pair') else '',
            'R_lag_frames': ref.get('lag_frames'), 'R_lag_seconds': ref.get('lag_seconds'), 'R_unavailable_reason': ref.get('reason') or '',
            'K6_pair_scene_idx': ('%d,%d' % tuple(ref['pair'])) if ref.get('pair') else '', 'K6_lag_frames': ref.get('lag_frames'),
            'summary_type': summ.get('type'), 'summary_moving_distance': summ.get('moving_distance'),
            'summary_valid_length': summ.get('valid_length'), 'summary_track_length': summ.get('track_length'),
            'h5_records_in_scene': len(cents), 'h5_ego_records_in_scene': ego_n, 'H_in': (ego_n > 0) if ego_n is not None else None,
            'h5_distinct_centers': len(set(cents)), 'native_log_reference_lines': refs_all.get(sid, 0),
        })
    H = [r for r in rows if r['H_in']]
    T = [r for r in rows if r['T_in']]
    R = [r for r in rows if r['R_in']]
    ident = lambda r: {'scenario_id': r['scenario_id'], 'recording_id': r['recording_id'], 'actual_anchor_timestamp_us': r['actual_anchor_timestamp_us'],
                       'registered_missing_category': r['registered_missing_category']}
    t_minus_h = [ident(r) for r in rows if r['T_in'] and r['H_in'] is False]
    r_minus_h = [ident(r) for r in rows if r['R_in'] and r['H_in'] is False]
    summary = {
        'scope': SCOPE_LABEL + '（本批准计算该范围；不批准该范围即协议全部评估总体；不应用 R14；不接受 dev 残留；不裁定 A5）',
        'anchors': len(rows),
        'scene_reads': {'sha_eq_manifest': sum(1 for r in rows if r['scene_sha_eq_manifest']), 'stat_stable': sum(1 for r in rows if r['scene_stat_stable']),
                        'metadata_scenario_id_eq_manifest': sum(1 for r in rows if r['metadata_scenario_id_eq_manifest']),
                        'time_axis_closed': sum(1 for r in rows if r['time_axis_closed']),
                        'errors_or_skips': {r['scenario_id']: r['T_reasons'] for r in rows if r['T_in'] is None}},
        'time_axis_per_scene': {'ego_valid_len_counts': dict(collections.Counter(r['ego_valid_len'] for r in rows)),
                                'track_valid_length_sets': dict(collections.Counter(str(r['track_valid_lengths']) for r in rows)),
                                'ts_len_counts': dict(collections.Counter(r['ts_len'] for r in rows)),
                                'ts_max_abs_dev_s_max': max((r['ts_max_abs_dev_s'] or 0) for r in rows),
                                'cbound_anchor_minus_start_us_min_max': [min(r['cbound_anchor_minus_start_us'] for r in rows), max(r['cbound_anchor_minus_start_us'] for r in rows)],
                                'cbound_within_2s_pm_25ms': sum(1 for r in rows if abs(r['cbound_anchor_minus_start_us'] - 2_000_000) <= 25_000)},
        'sdc_ids': dict(collections.Counter(r['sdc_id'] for r in rows)), 'ego_types': dict(collections.Counter(r['ego_type'] for r in rows)),
        'T': {'true': len(T), 'false': sum(1 for r in rows if r['T_in'] is False), 'not_computed': sum(1 for r in rows if r['T_in'] is None),
              'reason_counts': dict(collections.Counter(x for r in rows if r['T_in'] is False for x in r['T_reasons'].split(';'))),
              'local_recompute_mismatch': local_t_mismatch},
        'T_anchor_valid_guarantee': {'source': 'eligibility_v1_0_1.py L238-239 (ego_anchor_invalid) + L246 (eligible = not reasons)',
                                     'assertion': 'every T member has ego valid at scene index 20', 'T_members_checked': len(T),
                                     'violations': guarantee_violations},
        'R': {'true': len(R), 'false': sum(1 for r in rows if r['R_in'] is False), 'not_computed': sum(1 for r in rows if r['R_in'] is None),
              'unavailable_reason_counts': dict(collections.Counter(r['R_unavailable_reason'] for r in rows if r['R_in'] is False)),
              'lag_frame_counts': dict(collections.Counter(r['R_lag_frames'] for r in R)),
              'R_subset_of_T': all(r['T_in'] for r in R),
              'T_but_not_R': [ident(r) for r in rows if r['T_in'] and not r['R_in']]},
        'H': {'count': len(H), 'source': 'R1 real H5 identities: group scenario_id == anchor scenario_id and center_objects_id == R2 metadata.sdc_id',
              'unknown': sum(1 for r in rows if r['H_in'] is None), 'registered_receipt_ego_records': receipt['dev']['ego_records']},
        'T_minus_H': {'count': len(t_minus_h), 'items': t_minus_h},
        'R_minus_H': {'count': len(r_minus_h), 'items': r_minus_h},
        'H_minus_T': {'count': sum(1 for r in rows if r['H_in'] and r['T_in'] is False), 'items': [ident(r) for r in rows if r['H_in'] and r['T_in'] is False]},
        'missing_783_by_registered_category': {c: {'scenes': len(ss), 'h5_records_total': sum(len(per_scene.get(s, [])) for s in ss),
                                                   'h5_ego_records_total': sum((rows[by_sid[s]]['h5_ego_records_in_scene'] or 0) for s in ss),
                                                   'scenes_with_zero_records': sum(1 for s in ss if not per_scene.get(s)),
                                                   'T_true': sum(1 for s in ss if rows[by_sid[s]]['T_in']),
                                                   'R_true': sum(1 for s in ss if rows[by_sid[s]]['R_in'])} for c, ss in categories.items()},
        'not_judged_here': ['T ⊆ 2,915（待裁定 #8）', 'R14 应用', '过滤缺失接受', 'dev 残留验收', 'A5'],
        'unpickle_globals': one(r2, 'scene_signatures')['unpickle_globals'],
        'scene_top_level_signatures': one(r2, 'scene_signatures')['top_level'],
        'scene_metadata_signatures': one(r2, 'scene_signatures')['metadata'],
        'eligibility_module': {'path_local': str(ELIG[0]), 'sha256': ELIG[1], 'function': 'ego_evaluation_eligibility L217-253',
                               'server_version': axis['eligibility_version'], 'server_sha256': axis['eligibility_sha256']},
        'preflight_R2': {'tree_state': pre2['info']['tree_state']['tree_state_sha256'], 'ledger_states': pre2['info']['ledger']['states']},
    }

    # ===== identity by scene CSV (R1) =====
    id_fields = ['idx', 'scenario_id', 'export_name', 'recording_id', 'actual_anchor_timestamp_us', 'registered_missing_category',
                 'h5_records_in_scene', 'sdc_id', 'h5_ego_records_in_scene', 'H_in', 'h5_distinct_centers', 'native_log_reference_lines']
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=id_fields, lineterminator='\n')
    w.writeheader()
    for r in rows:
        w.writerow({k: r[k] for k in id_fields})
    for cat, ss in categories.items():
        log_ev.setdefault('h5_identity_check', {})[cat] = {
            'scenes': len(ss), 'records_total': sum(len(per_scene.get(s, [])) for s in ss),
            'ego_records_total': sum((rows[by_sid[s]]['h5_ego_records_in_scene'] or 0) for s in ss),
            'scenes_with_zero_records': sum(1 for s in ss if not per_scene.get(s)),
            'per_scene': {s: [len(per_scene.get(s, [])), rows[by_sid[s]]['h5_ego_records_in_scene']] for s in ss}}
    log_ev['h5_identity_check']['exception_14_all_zero_records'] = all(not per_scene.get(s) for s in categories['EXCEPTION_IN_NATIVE_LOG'])
    elig_fields = list(rows[0].keys())
    buf2 = io.StringIO()
    w2 = csv.DictWriter(buf2, fieldnames=elig_fields, lineterminator='\n')
    w2.writeheader()
    for r in rows:
        w2.writerow(r)

    # ===== time-axis binding md =====
    md = ['# R2 时间轴绑定（%s）' % SCOPE_LABEL, '',
          '由 `scripts\\analyze_cl82.py` 生成；每条引用行均由脚本按全 SHA 重读源文件并核对行文本。服务器端同名文件的 SHA 由预检 `bound_sources` 核对（见 CL82_REPORT.md §3）。', '',
          '## 1. 推导值', '',
          '| 量 | 值 | 推导 |', '|---|---|---|',
          '| `starting_frame` | %d | 读取配置 `starting_frame`；E 第 412 行 `ds.starting_frame = 0` |' % axis['starting_frame'],
          '| `past_len` / `future_len` | %d / %d | 读取配置；E CONFIG 第 41 行 |' % (axis['past_len'], axis['future_len']),
          '| `trajectory_sample_interval` | %d | 读取配置（=1：模型不再抽帧） |' % axis['trajectory_sample_interval'],
          '| `current_time_index`（模型窗内） | %d | c190bd89 第 315 行 `past_len - 1`（执行副本 8eb457b6 第 320 行相同） |' % axis['current_time_index'],
          '| `ending_frame` | %d | c190bd89 第 162–164 行 `starting_frame + past_len + future_len` |' % axis['ending_frame'],
          '| 锚点的场景帧索引 | %d | `starting_frame + current_time_index`（第 187 行切片 `[starting_frame:ending_frame]`，前提：场景长度 ≥ `ending_frame`，否则第 186 行在前端补零、索引平移） |' % axis['anchor_scene_index'],
          '| 历史窗（含锚点，21 帧） | 场景帧 %d–%d | `[starting_frame, 锚点]` |' % tuple(axis['history_scene_indices']),
          '| 未来窗（60 帧） | 场景帧 %d–%d | `锚点+1 … ending_frame−1` |' % tuple(axis['future_scene_indices']),
          '| 评分窗（协议 +0.1–3.0 s，30 帧） | 场景帧 %d–%d | 锚点 +1…+30（Δ = 0.1 s） |' % tuple(axis['scoring_scene_indices']),
          '| T 函数输入窗（51 帧，[−2 s, +3 s]） | 场景帧 %d–%d | `锚点 − ego_eval_anchor_index` 起 `ego_eval_total_frames` 帧；函数内锚点索引 20 = 场景帧 20 |' % tuple(axis['ego_eval_window_scene_indices']),
          '| 采样间隔 | 0.1 s | 场景 `metadata.ts` 逐场景核对（下表）；T 函数 `model_observation_interval_us` 100,000；时间戳规则 `[idx-40:idx+121][::2]`（20 Hz 源每隔一行） |',
          '', '## 2. 逐场景闭合核对（R2 实读，2,915 个）', '',
          '| 核对项 | 结果 |', '|---|---|',
          '| 场景 SHA = manifest | %d / 2,915 |' % summary['scene_reads']['sha_eq_manifest'],
          '| 读前读后 stat（size、mtime、inode）不变 | %d / 2,915 |' % summary['scene_reads']['stat_stable'],
          '| `metadata.scenario_id` = manifest（= cbound `start_token`，即首帧 token） | %d / 2,915 |' % summary['scene_reads']['metadata_scenario_id_eq_manifest'],
          '| ego `valid` 长度分布 | %s |' % summary['time_axis_per_scene']['ego_valid_len_counts'],
          '| 全部轨迹 `valid` 长度集合分布 | %s |' % summary['time_axis_per_scene']['track_valid_length_sets'],
          '| `metadata.ts` 长度分布 | %s |' % summary['time_axis_per_scene']['ts_len_counts'],
          '| `ts[0:81]` 相对 0.1 s 网格最大偏差 | %.3g s |' % summary['time_axis_per_scene']['ts_max_abs_dev_s_max'],
          '| cbound：锚点 − 首帧时间（µs，min / max） | %s |' % summary['time_axis_per_scene']['cbound_anchor_minus_start_us_min_max'],
          '| cbound：锚点 − 首帧在 2 s ± 25 ms（半个 20 Hz 间隔）内 | %d / 2,915 |' % summary['time_axis_per_scene']['cbound_within_2s_pm_25ms'],
          '| 时间轴闭合（以上逐场景条件全部成立） | %d / 2,915 |' % summary['scene_reads']['time_axis_closed'],
          '', '闭合不成立的场景不计算 T/R（CSV 中 `T_in` 为空并写明原因），不以任何替代位置计算。', '',
          '## 3. 引用行（脚本核对）', '', '| 项 | 文件 | SHA-256 | 行 | 原文 |', '|---|---|---|---:|---|']
    for c in citations:
        md.append('| %s | `%s` | `%s` | %d | `%s` |' % (c['label'], c['file'].replace(str(T5), 'T5').replace(str(NL), 'NL'), c['sha256'], c['line'],
                                                 c['text'].replace('|', '\\|')[:160]))
    md.append('')
    produced.append(write_new(OUT / 'R1_SHARD_COVERAGE.json', json.dumps(coverage, indent=1, ensure_ascii=False, sort_keys=True).encode('utf-8')))
    produced.append(write_new(OUT / 'R1_H5_IDENTITY_BY_SCENE.csv', buf.getvalue().encode('utf-8')))
    produced.append(write_new(OUT / 'R1_NATIVE_LOG_EVIDENCE.json', json.dumps(log_ev, indent=1, ensure_ascii=False, sort_keys=True).encode('utf-8')))
    produced.append(write_new(OUT / 'R2_TIME_AXIS_BINDING.md', '\n'.join(md).encode('utf-8')))
    produced.append(write_new(OUT / 'R2_ELIGIBILITY_2915.csv', buf2.getvalue().encode('utf-8')))
    produced.append(write_new(OUT / 'R2_SUMMARY.json', json.dumps(summary, indent=1, ensure_ascii=False, sort_keys=True).encode('utf-8')))
    produced.append(write_new(r1p.parent / 'native.log.server_copy', raw_log))
    meta = {'inputs': {'R1_stdout': {'path': str(r1p), 'sha256': sha(r1p.read_bytes())}, 'R2_stdout': {'path': str(r2p), 'sha256': sha(r2p.read_bytes())},
                       'manifest': MANIFEST[1], 'receipt': RECEIPT[1], 'cbound': CBOUND[1], 'eligibility': ELIG[1]},
            'analyze_cl82_sha256': sha(Path(__file__).read_bytes()), 'outputs': produced, 'citations': citations}
    write_new(OUT / 'evidence' / 'ANALYSIS_OUTPUTS.json', json.dumps(meta, indent=1, ensure_ascii=False).encode('utf-8'))
    print(json.dumps({'outputs': produced, 'T': summary['T'], 'R': {k: v for k, v in summary['R'].items() if k != 'T_but_not_R'},
                      'H': summary['H'], 'T_minus_H': summary['T_minus_H']['count'], 'R_minus_H': summary['R_minus_H']['count'],
                      'coverage_proofs': {k: v for k, v in coverage['proofs'].items() if not isinstance(v, list) or v}}, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
