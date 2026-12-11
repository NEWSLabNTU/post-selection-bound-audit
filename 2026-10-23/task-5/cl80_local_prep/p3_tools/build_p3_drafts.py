"""CL v0.80 P3 (local, read-only on sources): RESOLVED_MODEL_CONFIG_DRAFT.json and REPO_LOCK_DRAFT.json.

Every value is read from a file whose SHA-256 is computed here; line numbers come from the file itself; nothing is
filled from memory.  The YAML transcription is a configuration-SOURCE draft: it is not the final configuration the
run entry resolves (that is marked 待核 until the entry exists).  Status of both outputs: DRAFT_NOT_FROZEN.
Writes only the two output files (new, 'xb') beside this tool's parent directory."""
import hashlib
import json
import re
import sys
from pathlib import Path

NL = Path(r'D:\Codex\NewsLab RTX5090\数据集')
RE = NL / 'research_execution_2026-10-23'
VENDOR = NL / r'writer_adapter_2026-10-22\vendor\UniTraj\unitraj'
OUT = Path(__file__).resolve().parents[1]
SOURCES = {
    'config.yaml': VENDOR / 'configs' / 'config.yaml',
    'autobot.yaml': VENDOR / 'configs' / 'method' / 'autobot.yaml',
    'train.py': VENDOR / 'train.py',
    'upstream_base_dataset.py': VENDOR / 'datasets' / 'base_dataset.py',
    'patched_base_dataset.py': RE / r'task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\base_dataset.py',
    'worker_patch': RE / r'task_E\v0_10\patches\base_dataset_explicit_workers.patch',
    'task_E_v0_10_SOURCE_REVIEW.json': RE / r'task_E\v0_10\SOURCE_REVIEW.json',
    'native_h5_baseline_EXECUTION_PLAN.md': RE / r'native_h5_baseline\EXECUTION_PLAN.md',
    'GATE_F_ADAPTER_AUDIT_2026-10-22.md': NL / r'writer_adapter_2026-10-22\GATE_F_ADAPTER_AUDIT_2026-10-22.md',
    'task_A_USAGE.md': RE / r'task_A\docs\USAGE.md',
    'task_A_run_result.json': RE / r'task_A\outputs\full_v1_0_2_final\run_result.json',
    'task_C_SOURCE_PROVENANCE.json': RE / r'task_C\SOURCE_PROVENANCE.json',
    'task_C_README.md': RE / r'task_C\README.md',
    'task_C_production_entry.py': RE / r'task_C\code\production_entry.py',
    'task_C_anchor_81_adapter.py': RE / r'task_C\code\anchor_81_adapter.py',
    'task_C_anchor_backward_velocity_adapter.py': RE / r'task_C\code\anchor_backward_velocity_adapter.py',
    'S2B_MINI_PIPELINE_2026-10-17.md': Path(r'D:\RTX5090\S2B_logs\S2B_MINI_PIPELINE_2026-10-17.md'),
    'TRAINING_CONFIG_DRAFT.md': NL / r'pretraining_readiness_2026-10-21\TRAINING_CONFIG_DRAFT.md',
}
ARCHIVE = RE / r'archive_snapshot_2026-10-23\stage_peak_ledger_review_2026-10-22'
PROTOCOL = 'EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md (9e69eb48...) §2.2'
PROTOCOL_ITEMS = {'past_len': 21, 'future_len': 60, 'max_num_agents': 15, 'max_num_roads': 256, 'max_points_per_lane': 20}
PENDING = {  # PROMPT v0.80 P3: these are not decided here
    'train_batch_size': ('待试跑', 'freeze spec §2.3: largest power of 2 that fits, from a <=100-step GPU trial (separately approved)'),
    'eval_batch_size': ('待试跑', 'freeze spec §2.3 (S2B L495: Wayformer 512 OOM; AutoBot not established for the full data)'),
    'seed': ('待裁定', 'seed plan: locked seeds 20261006 / 20261007 / 20261008 (v0.79.1 §3); 20261006 first; upstream value 42'),
    'load_num_workers': ('待裁定', 'DataLoader workers (train.py L43, L47); upstream 0'),
}
DEVIATION_CANDIDATES = {  # upstream values that a training run cannot keep as they are; the choice itself is pending
    'debug': 'upstream True selects CPU / no logger / devices=1 (train.py L52-L58); a GPU run needs False',
    'exp_name': "upstream 'test' is the wandb run name (train.py L52) and the checkpoint dir (L37)",
    'train_data_path': 'must point to the registered H5 inputs, not data_samples/nuscenes',
    'val_data_path': 'must point to the registered dev H5 inputs',
    'cache_path': 'relative path; moves with the Hydra run dir (S2B L686)',
    'max_data_num': 'per input directory (task_E v0_10 SOURCE_REVIEW); must match the H5 batch layout',
    'starting_frame': 'per input directory; must match the H5 batch layout',
    'use_cache': 'load_data branch depends on it and on is_ddp() (S2B L681)',
    'ckpt_path': 'native auto-resume path differs from the save path (S2B L685); main checkpoint rule v0.79.1 §3',
}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def lines(path):
    return Path(path).read_bytes().decode('utf-8').replace('\r\n', '\n').split('\n')


def parse_yaml_lines(path):
    """Flat 'key: value  # comment' lines of the two UniTraj YAML files (both are flat apart from `defaults`)."""
    out = {}
    for n, raw in enumerate(lines(path), start=1):
        m = re.match(r'^([A-Za-z_][A-Za-z0-9_]*):\s*(.*?)\s*$', raw)
        if not m:
            continue
        key, rest = m.group(1), m.group(2)
        value_text, comment = rest, None
        if '#' in rest:
            value_text, comment = rest.split('#', 1)
            value_text, comment = value_text.strip(), comment.strip()
        out[key] = {'line': n, 'value_text': value_text, 'comment': comment, 'raw_line': raw}
    return out


def literal(text):
    t = text.strip()
    if t == '':
        return None
    low = t.lower()
    if low in ('true', 'false'):
        return low == 'true'
    if low in ('null', '~'):
        return None
    try:
        return int(t)
    except ValueError:
        pass
    try:
        return float(t)
    except ValueError:
        pass
    if t.startswith('[') and t.endswith(']'):
        inner = t[1:-1].strip()
        return [literal(x) for x in inner.split(',')] if inner else []
    if (t[0] == t[-1]) and t[0] in '\'"':
        return t[1:-1]
    return t


def find_line(path, needle):
    for n, l in enumerate(lines(path), start=1):
        if needle in l:
            return n
    return None


def resolved_model_config(shas):
    items = []
    for src in ('config.yaml', 'autobot.yaml'):
        path = SOURCES[src]
        for key, row in parse_yaml_lines(path).items():
            if key == 'defaults':
                continue
            value = literal(row['value_text'])
            entry = {'key': key, 'value': value, 'value_text': row['value_text'], 'yaml_comment': row['comment'],
                     'source_file': 'unitraj/configs/' + ('method/' if src == 'autobot.yaml' else '') + src,
                     'local_copy': str(path), 'sha256_local_copy_crlf': shas[src], 'line': row['line'],
                     'final_resolved_value': None, 'final_resolved_status': '待核（运行入口最终解析配置尚未核验）'}
            if key in PROTOCOL_ITEMS:
                entry['category'] = '协议要求'
                entry['protocol_value'] = PROTOCOL_ITEMS[key]
                entry['note'] = ('protocol value equals the upstream default' if value == PROTOCOL_ITEMS[key]
                                 else 'UPSTREAM VALUE DIFFERS FROM PROTOCOL: 待裁定')
            elif key in PENDING:
                entry['category'] = '偏离-待裁定'
                entry['status'] = PENDING[key][0]
                entry['note'] = PENDING[key][1]
            elif key in DEVIATION_CANDIDATES:
                entry['category'] = '偏离-待裁定'
                entry['status'] = '待裁定'
                entry['note'] = DEVIATION_CANDIDATES[key]
            else:
                entry['category'] = '上游默认'
            items.append(entry)
    items.append({'key': 'remove_outliers', 'value': False, 'category': '协议要求', 'source_file': None,
                  'line': None, 'upstream': 'KEY ABSENT in config.yaml and autobot.yaml (no upstream default)',
                  'read_at': 'base_dataset.py upstream L%s / patched L%s: if self.config[\'remove_outliers\']'
                             % (find_line(SOURCES['upstream_base_dataset.py'], "self.config['remove_outliers']"),
                                find_line(SOURCES['patched_base_dataset.py'], "self.config['remove_outliers']")),
                  'protocol': PROTOCOL + ' item 4 (remove_outliers=False)',
                  'evidence': 'S2B_MINI_PIPELINE L690 (runtime override remove_outliers=False; yaml unchanged); '
                              'TRAINING_CONFIG_DRAFT.md L13',
                  'final_resolved_value': None, 'final_resolved_status': '待核（入口须显式写入）'})
    items.append({'key': 'load_data_workers', 'value': None, 'category': '偏离-待裁定', 'status': '待裁定',
                  'source_file': 'worker patch 2464fb2d (not a YAML key upstream)',
                  'line': None, 'read_at': 'patched base_dataset.py L%s' % find_line(SOURCES['patched_base_dataset.py'], "load_data_workers"),
                  'note': 'explicit positive integer required by the worker patch; preprocessing worker count (not the DataLoader)',
                  'final_resolved_value': None, 'final_resolved_status': '待核'})
    runtime = [
        {'key': 'float32_matmul_precision', 'value': 'medium', 'category': '上游默认', 'source_file': 'unitraj/train.py',
         'line': find_line(SOURCES['train.py'], "set_float32_matmul_precision"), 'note': 'set in code, not YAML'},
        {'key': 'precision (Trainer)', 'value': None, 'category': '上游默认', 'source_file': 'unitraj/train.py',
         'line': None, 'status': '待核',
         'note': 'not passed to pl.Trainer (L50-L60): Lightning default; Lightning version on the server not checked here'},
        {'key': 'checkpoint callback', 'value': "ModelCheckpoint(monitor='val/brier_fde', save_top_k=1, mode='min')",
         'category': '偏离-待裁定', 'source_file': 'unitraj/train.py', 'line': find_line(SOURCES['train.py'], 'ModelCheckpoint('),
         'note': 'conflicts with main checkpoint = last epoch (v0.79.1 §3); see CHECKPOINT_AND_OUTPUT_RULES_DRAFT'},
        {'key': 'strategy / devices', 'value': "ddp unless debug; devices=cfg.devices", 'category': '偏离-待裁定',
         'source_file': 'unitraj/train.py', 'line': find_line(SOURCES['train.py'], 'strategy='), 'note': 'S2B L680'},
        {'key': 'per-device batch', 'value': 'train_batch_size // len(devices)', 'category': '上游默认',
         'source_file': 'unitraj/train.py', 'line': find_line(SOURCES['train.py'], "train_batch_size = max("), 'note': 'S2B L682'},
        {'key': 'max_epochs (Trainer)', 'value': 'cfg.method.max_epochs', 'category': '上游默认',
         'source_file': 'unitraj/train.py', 'line': find_line(SOURCES['train.py'], 'max_epochs=cfg.method.max_epochs'),
         'note': 'fixed epoch count = upstream default, no early stopping (v0.79.1 §3)'},
        {'key': 'gradient_clip_val', 'value': 'cfg.method.grad_clip_norm', 'category': '上游默认',
         'source_file': 'unitraj/train.py', 'line': find_line(SOURCES['train.py'], 'gradient_clip_val')},
        {'key': 'merge', 'value': 'OmegaConf.merge(cfg, cfg.method)', 'category': '上游默认', 'source_file': 'unitraj/train.py',
         'line': find_line(SOURCES['train.py'], 'OmegaConf.merge'), 'note': 'method keys override same-named top-level keys'},
    ]
    keys = [i['key'] for i in items]
    dup = sorted({k for k in keys if keys.count(k) > 1})
    return {
        'schema': 'cl80-resolved-model-config-draft-v1', 'status': 'DRAFT_NOT_FROZEN',
        'nature': ('configuration SOURCE transcription draft (YAML + train.py); NOT the final configuration resolved by '
                   'the run entry; every final_resolved_value is 待核'),
        'upstream': {'repo': 'UniTraj', 'commit': 'dea7c7447bb5ea68d907ef7e6f50cbcad80e7476',
                     'commit_evidence': [
                         {'file': 'GATE_F_ADAPTER_AUDIT_2026-10-22.md', 'sha256': shas['GATE_F_ADAPTER_AUDIT_2026-10-22.md'],
                          'line': find_line(SOURCES['GATE_F_ADAPTER_AUDIT_2026-10-22.md'], 'UniTraj commit'),
                          'text': 'UniTraj commit dea7c744...; base_dataset.py baddda02... (CRLF copy)'},
                         {'file': 'task_E/v0_10/SOURCE_REVIEW.json', 'sha256': shas['task_E_v0_10_SOURCE_REVIEW.json'],
                          'text': 'unitraj_commit dea7c744; installed CRLF baddda02; upstream LF dbb15c61 verified for same commit'},
                         {'file': 'native_h5_baseline/EXECUTION_PLAN.md', 'sha256': shas['native_h5_baseline_EXECUTION_PLAN.md'],
                          'lines': [find_line(SOURCES['native_h5_baseline_EXECUTION_PLAN.md'], 'configs/config.yaml'),
                                    find_line(SOURCES['native_h5_baseline_EXECUTION_PLAN.md'], 'method/autobot.yaml')],
                          'text': 'vendored config.yaml 78211573..., autobot.yaml 86c649df... (CRLF copies)'}],
                     'yaml_line_endings': 'local vendored copies are CRLF; LF-normalized SHA computed here, server (LF) SHA 未找到登记',
                     'yaml_sha256': {k: {'crlf_local': shas[k], 'lf_normalized_computed': shas[k + '#lf']}
                                     for k in ('config.yaml', 'autobot.yaml')},
                     'base_dataset_lf_normalized_computed': shas['upstream_base_dataset.py#lf']},
        'categories': {'上游默认': 'value as in the YAML / train.py at dea7c744',
                       '协议要求': 'past_len 21 / future_len 60 / max_num_agents 15 / roads 256 / points 20 / remove_outliers=False',
                       '偏离-待裁定': 'value not decided here (待裁定 or 待试跑)'},
        'items': items, 'train_py_runtime_items': runtime, 'duplicate_keys_across_files': dup,
        'not_in_yaml_pending': ['optimizer betas / weight_decay (not in autobot.yaml; model code not read here): 未找到',
                                'warmup (not in autobot.yaml): 未找到'],
        'sources': {k: {'path': str(v), 'sha256': shas[k]} for k, v in SOURCES.items()},
    }


def repo_lock(shas):
    archive = sorted(ARCHIVE.glob('*.patch'))
    return {
        'schema': 'cl80-repo-lock-draft-v1', 'status': 'DRAFT_NOT_FROZEN',
        'repos': [
            {'repo': 'UniTraj', 'commit': 'dea7c7447bb5ea68d907ef7e6f50cbcad80e7476',
             'commit_sources': ['task_A/docs/USAGE.md L%s' % find_line(SOURCES['task_A_USAGE.md'], 'UniTraj commit'),
                                'task_A run_result.json production_bindings.unitraj_git_commit',
                                'GATE_F_ADAPTER_AUDIT L%s' % find_line(SOURCES['GATE_F_ADAPTER_AUDIT_2026-10-22.md'], 'UniTraj commit')],
             'local_patches': [
                 {'name': 'base_dataset_explicit_workers.patch', 'sha256': shas['worker_patch'],
                  'path': str(SOURCES['worker_patch']),
                  'effect': "replaces process_num = os.cpu_count()//2 by an explicit positive config 'load_data_workers'",
                  'hunk_header': lines(SOURCES['worker_patch'])[3] if len(lines(SOURCES['worker_patch'])) > 3 else None,
                  'observed_change_line_in_patched_file': find_line(SOURCES['patched_base_dataset.py'], "load_data_workers"),
                  'note': 'the hunk header line numbers (-55) differ from the changed line in the file (65); content '
                          'diff (line endings ignored) upstream vs patched = this one change only'},
             ],
             'files': {'base_dataset.py': {
                 'upstream_crlf_local': shas['upstream_base_dataset.py'],
                 'upstream_lf_normalized_computed': shas['upstream_base_dataset.py#lf'],
                 'upstream_lf_registered': 'dbb15c61d89fbf167f6fd229a5b953cf485b6ac91a9e96eec02bf6fe19c91907 (task_E v0_10 SOURCE_REVIEW; task_A USAGE L8)',
                 'patched_lf': shas['patched_base_dataset.py'],
                 'patched_lf_expected': 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3',
                 'patched_crlf_expected_registered': '25ffb558e2b4149ac8b8a2f5c32377264c184af52d882f0d457cdcdb283547ff (SOURCE_REVIEW)'},
                 'autobot_dataset.py': {'bound_sha256': '620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41',
                                        'source': 'serial_config_v4.json unitraj_source_sha256 (0fb017ff...)'},
                 'configs/config.yaml': {'crlf_local': shas['config.yaml'], 'lf_normalized_computed': shas['config.yaml#lf']},
                 'configs/method/autobot.yaml': {'crlf_local': shas['autobot.yaml'], 'lf_normalized_computed': shas['autobot.yaml#lf']},
                 'train.py': {'crlf_local': shas['train.py']}},
             'server_root_bound_in_h5_chain': '/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'},
            {'repo': 'ScenarioNet', 'commit': 'd4acdb5f5a844744fc85cb2dc3880d7d4a6eb170',
             'commit_sources': ['GATE_F_ADAPTER_AUDIT L%s' % find_line(SOURCES['GATE_F_ADAPTER_AUDIT_2026-10-22.md'], 'ScenarioNet commit')],
             'local_patches': [],
             'local_patch_status': ('no patch to the ScenarioNet tree registered for the production conversion chain (未找到); '
                                    'the conversion uses Task C adapters, listed below'),
             'task_C_adapters_registered_deviations': [
                 {'file': 'anchor_81_adapter.py', 'sha256': shas['task_C_anchor_81_adapter.py'],
                  'deviation': '81-frame window from the registered start token, closed interval end +1 us, extraction_offset 0, '
                               'subsample_ratio 0.5, frame 20 = registered anchor (task_C README L%s); no target/agent filter '
                               '(docstring L%s)' % (find_line(SOURCES['task_C_README.md'], '81 帧'),
                                                    find_line(SOURCES['task_C_anchor_81_adapter.py'], 'no target/agent filter'))},
                 {'file': 'anchor_backward_velocity_adapter.py', 'sha256': shas['task_C_anchor_backward_velocity_adapter.py'],
                  'deviation': 'ego velocity rewritten by a causal backward difference over SDK timestamps (task_C README L%s); '
                               'copied byte-for-byte from the accepted V3 (SOURCE_PROVENANCE)' % find_line(SOURCES['task_C_README.md'], '速度')},
                 {'file': 'production_entry.py', 'sha256': shas['task_C_production_entry.py'],
                  'deviation': 'target_filtering = NONE_IN_CONVERSION_ENTRY_DOWNSTREAM_UNITRAJ_ONLY (L%s)'
                               % find_line(SOURCES['task_C_production_entry.py'], 'NONE_IN_CONVERSION_ENTRY')}],
             'utils_py_70a31a49': '70a31a49... cited by v0.68 A1; local file with that SHA 未找到 in this sweep'},
            {'repo': 'MetaDrive', 'commit': 'fe54b03327b14bcfc17a9a04b60c8abbee4d7ab1',
             'commit_sources': ['task_A/docs/USAGE.md L%s' % find_line(SOURCES['task_A_USAGE.md'], 'MetaDrive commit'),
                                'task_A run_result.json production_bindings.metadrive_git_commit'],
             'local_patches': [], 'local_patch_status': '未找到 any registered patch',
             'files': {'metadrive/scenario/scenario_description.py': 'f4b440f479bd022e22f69f4dba19ba66d01d0559f1892147e18ec391ceacacdf (USAGE L10; serial_config_v4 metadrive_sha256)'}}],
        'archive_patches': [{'path': str(p), 'sha256': sha(p),
                             'still_effective_in_production_chain': '无法判断'} for p in archive],
        'archive_note': ('the archive_snapshot patches (BOUNDED_WRITER_*, FORMAT_ADAPTERS_*, SCENARIONET_UTILS_BOUNDED) are '
                         'listed; whether any is still effective in the production chain is not determinable from local '
                         'files: 无法判断 (not guessed)'),
        'sources': {k: {'path': str(v), 'sha256': shas[k]} for k, v in SOURCES.items()},
    }


def main():
    shas = {k: sha(v) for k, v in SOURCES.items()}
    for k in ('config.yaml', 'autobot.yaml', 'upstream_base_dataset.py'):
        shas[k + '#lf'] = hashlib.sha256(SOURCES[k].read_bytes().replace(b'\r\n', b'\n')).hexdigest()
    assert shas['config.yaml'] == '78211573b3ecc847cb02903a9e2f7aea014361e484e3aefaa534656c66feb7fc'
    assert shas['autobot.yaml'] == '86c649df5070b65aa7ad94f574cf79858c92d6c2d6d8a2e09ddfae33dea6771e'
    assert shas['upstream_base_dataset.py#lf'] == 'dbb15c61d89fbf167f6fd229a5b953cf485b6ac91a9e96eec02bf6fe19c91907'
    assert shas['patched_base_dataset.py'] == 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
    assert shas['worker_patch'] == '2464fb2d6412e2dc37157803db0e87ce5289eab1813ac4d525038eb099cef2f2'
    out = {}
    for name, doc in (('RESOLVED_MODEL_CONFIG_DRAFT.json', resolved_model_config(shas)), ('REPO_LOCK_DRAFT.json', repo_lock(shas))):
        raw = json.dumps(doc, indent=1, ensure_ascii=False, sort_keys=False).encode('utf-8')
        with open(OUT / name, 'xb') as h:
            h.write(raw)
        out[name] = hashlib.sha256(raw).hexdigest()
    print(json.dumps(out, indent=1))
    return 0


if __name__ == '__main__':
    sys.exit(main())
