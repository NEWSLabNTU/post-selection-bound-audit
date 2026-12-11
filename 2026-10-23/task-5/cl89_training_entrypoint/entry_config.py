#!/usr/bin/env python3
"""CL v0.89 run configuration: required fields, no defaults, pending markers refused outside `test` mode.

DRAFT_NOT_FROZEN.  `FIELDS` is the only place a field exists; RUN_CONFIG_TEMPLATE.json is generated from it
(python -B entry_config.py --write-template).  Values marked PENDING are the user's to decide; this module never
substitutes anything for them.  Synthetic fixture values live only in `synthetic_test_values` of a fixture file and
are refused by every mode except `test` (approval note line 35)."""
import json
import os
import re
import sys

SCHEMA = 'cl89-run-config-v1'
PENDING = '__PENDING_DECISION__'
LOCKED_SEEDS = (20261006, 20261007, 20261008)
FIRST_SEED = 20261006
FIXED_MAX_EPOCHS = 100
FORMAL_MODES = ('train', 'resume', 'segment')
MODES = FORMAL_MODES + ('test',)
SHA_RE = re.compile(r'^[0-9a-f]{64}$')
# Any key naming a validation/dev input is refused outright (prompt line 71); the entry has no dev path constant.
VALIDATION_KEY_RE = re.compile(r'(^|_)(val|validation|dev)(_(data|path|paths|root|roots|set|loader|dataloader|dataloaders|list|manifest|file|dir)|$)'
                               r'|eval_batch', re.I)
PATH_TOKEN_RE = re.compile(r'[-_./\\:]+')
FORBIDDEN_PATH_TOKENS = {'dev', 'val', 'validation'}


class ConfigRefused(RuntimeError):
    def __init__(self, problems):
        super().__init__('; '.join(problems))
        self.problems = list(problems)


def _is_sha(v):
    return isinstance(v, str) and bool(SHA_RE.match(v))


def _binding(v):
    return isinstance(v, dict) and set(v) == {'path', 'sha256'} and isinstance(v['path'], str) and bool(v['path']) \
        and _is_sha(v['sha256'])


def _pos_int(v):
    return type(v) is int and v > 0


def _nonneg_int(v):
    return type(v) is int and v >= 0


def _check_devices(v):
    return None if isinstance(v, list) and v and all(_nonneg_int(x) for x in v) else 'must be a nonempty list of ids'


def _check_roots(v):
    if not isinstance(v, list) or not v:
        return 'must be a nonempty list'
    need = {'root_id', 'artifact_sha256', 'train_data_path', 'h5_dir', 'h_count', 'max_data_num', 'starting_frame'}
    seen = set()
    for row in v:
        if not isinstance(row, dict) or set(row) != need:
            return 'each root needs exactly %s' % sorted(need)
        if row['root_id'] in seen:
            return 'duplicate root_id %r' % row['root_id']
        seen.add(row['root_id'])
        if not _is_sha(row['artifact_sha256']):
            return '%s: artifact_sha256 must be a full SHA-256' % row['root_id']
        if not _pos_int(row['h_count']):
            return '%s: h_count must be a positive int' % row['root_id']
        if type(row['starting_frame']) is not int:
            return '%s: starting_frame must be an explicit int' % row['root_id']
        cap = row['max_data_num']
        # null = no truncation (base_dataset.py line 532, data_list[:None]); an int must not cut below |H| (1357 line 23).
        if cap is not None and (type(cap) is not int or cap < row['h_count']):
            return '%s: max_data_num %r < |H| %r' % (row['root_id'], cap, row['h_count'])
    return None


def _check_segment(v):
    need = {'max_epochs', 'sample_indices_file', 'compare_checkpoint_epochs'}
    if not isinstance(v, dict) or set(v) != need:
        return 'needs exactly %s' % sorted(need)
    if not _pos_int(v['max_epochs']):
        return 'max_epochs must be a positive int'
    if not _binding(v['sample_indices_file']):
        return 'sample_indices_file must be {path, sha256}'
    epochs = v['compare_checkpoint_epochs']
    if not isinstance(epochs, list) or not epochs or not all(_pos_int(e) and e <= v['max_epochs'] for e in epochs):
        return 'compare_checkpoint_epochs must list epochs within the segment'
    return None


def _check_seed(v):
    return None if v in LOCKED_SEEDS and type(v) is int else 'seed must be one of %s' % (LOCKED_SEEDS,)


def _enum(*allowed):
    def check(v):
        return None if v in allowed else 'must be one of %r' % (allowed,)
    return check


def _typed(pred, text):
    def check(v):
        return None if pred(v) else text
    return check


def _fixed(expected):
    def check(v):
        return None if v == expected and type(v) is type(expected) else 'ruled value is %r' % (expected,)
    return check


_str = _typed(lambda v: isinstance(v, str) and bool(v), 'must be a nonempty string')
_bool = _typed(lambda v: type(v) is bool, 'must be true or false')
_bytes = _typed(_pos_int, 'must be a positive byte count')
_bytes0 = _typed(_nonneg_int, 'must be a nonnegative byte count')
_bind = _typed(_binding, 'must be {path, sha256} with a full SHA-256')
_shamap = _typed(lambda v: isinstance(v, dict) and v and all(isinstance(k, str) and _is_sha(s) for k, s in v.items()),
                 'must map relative paths to full SHA-256')
_strmap = _typed(lambda v: isinstance(v, dict) and all(isinstance(k, str) and isinstance(s, str) for k, s in v.items()),
                 'must map names to strings (empty map allowed only by an explicit decision)')
_strlist = _typed(lambda v: isinstance(v, list) and v and all(isinstance(s, str) and s for s in v),
                  'must be a nonempty list of strings')
_positive_float = _typed(lambda v: type(v) is float and v > 0, 'must be a positive float')


def _pending(n):
    return '待裁定：CONFIG_DECISIONS_PENDING #%s' % n


# name: (template value, source, read_by, affected tests, validator, modes the field is required in)
ALL = MODES
FIELDS = {
    'max_epochs': (FIXED_MAX_EPOCHS, 'RULINGS_2026-10-28_1859.md 第 44 行（固定 100 epoch；上游抄录值，入口解析仍须核）',
                   'train_entry.resolve_model_config', ['test_max_epochs_must_be_100', 'test_resolved_max_epochs_checked'],
                   _fixed(FIXED_MAX_EPOCHS), ALL),
    'remove_outliers': (False, '协议 V1.2 第 60 行（明写进正式配置，不依赖缺省值）', 'train_entry.resolve_model_config',
                        ['test_flow_no_val_dataset_no_val_loader'], _fixed(False), ALL),
    'num_sanity_val_steps': (0, 'RULINGS_2026-10-30_1357 第 10 行', 'train_entry.build_trainer_kwargs',
                             ['test_trainer_kwargs_sanity_zero'], _fixed(0), ALL),
    'checkpoint_monitor': (None, 'RULINGS_2026-10-30_1357 第 14 行（monitor=None；保存参数服务器版本待核）',
                           'entry_checkpoint.build_publisher', ['test_callback_monitor_none_saves_every_epoch'],
                           _fixed(None), ALL),
    'seed_policy': ({'first': FIRST_SEED, 'required_followups': [20261007, 20261008]},
                    'RULINGS_2026-10-28_1859.md 第 45 行；批准附言第 22 行（不是批准现在训练）', 'entry_config.check_seed',
                    ['test_followup_seed_needs_first_seed_evidence'],
                    _fixed({'first': FIRST_SEED, 'required_followups': [20261007, 20261008]}), ALL),
    'seed': (PENDING, '本次运行指定：协议要求的三个锁定种子之一（顺序见 seed_policy）；运行前由批准写定',
             'train_entry.seed_all', ['test_seed_outside_locked_set_rejected'], _check_seed, ALL),
    'first_seed_lineage_sha256': (PENDING, '种子非 20261006 时必填：20261006 主链 RUN_LINEAGE 的 SHA；该种子本身填 null',
                                  'entry_config.check_seed', ['test_followup_seed_needs_first_seed_evidence'],
                                  _typed(lambda v: v is None or _is_sha(v), 'must be null or a full SHA-256'), ALL),
    'exp_name': (PENDING, _pending(1), 'train_entry.resolve_model_config', ['test_run_record_contents'], _str, ALL),
    'output_dir': (PENDING, _pending(1), 'train_entry（checkpoint、lineage、日志的根）', ['test_lineage_written_only_after_publish'],
                   _str, ALL),
    'write_domain': (PENDING, _pending(1), 'train_entry（output_dir 须在其内）', ['test_output_outside_write_domain_rejected'],
                     _str, ALL),
    'debug': (PENDING, _pending(4), 'train_entry.resolve_model_config', ['test_trainer_kwargs_sanity_zero'], _bool, ALL),
    'accelerator': (PENDING, _pending(4) + '；上游 debug=False 时为 gpu', 'train_entry.build_trainer_kwargs',
                    ['test_trainer_kwargs_sanity_zero'], _enum('gpu', 'cpu'), ALL),
    'devices': (PENDING, _pending(5), 'train_entry.build_trainer_kwargs；决定每卡 batch', ['test_sampler_record_written'],
                _check_devices, ALL),
    'strategy': (PENDING, _pending(5) + '（单卡 auto 还是上游 ddp；决定采样器与样本顺序）', 'train_entry.build_trainer_kwargs',
                 ['test_sampler_record_written', 'test_reconcile_distributed_padding'], _enum('auto', 'ddp'), ALL),
    'train_shuffle': (PENDING, _pending('5、#25') + '；上游 train.py 第 42–44 行未传 shuffle', 'train_entry.build_loader',
                      ['test_sampler_record_written'], _bool, ALL),
    'drop_last': (PENDING, _pending(25) + '；上游 train.py 第 43 行为 False', 'train_entry.build_loader',
                  ['test_reconcile_drop_last'], _bool, ALL),
    'use_cache': (PENDING, _pending(12), 'base_dataset.py 第 52 行', ['test_shuffle_trace_real_base_dataset_line_528'], _bool, ALL),
    'cache_path': (PENDING, _pending(9), 'base_dataset.py 第 48 行', ['test_shuffle_trace_real_base_dataset_line_528'], _str, ALL),
    'train_roots': (PENDING, _pending('7、#10、#11') + '（|H| 来自训练集冻结记录，未冻结）', 'entry_samples.check_membership；base_dataset.py 第 46–51 行',
                    ['test_max_data_num_below_H_rejected', 'test_membership_missing'], _check_roots, ALL),
    'frozen_h_manifest': (PENDING, '待裁定：训练集冻结记录（TRAINING_SET_FREEZE 未冻结）', 'entry_samples.check_membership',
                          ['test_membership_missing'], _bind, ALL),
    'load_num_workers': (PENDING, _pending(6), 'train_entry.build_loader', ['test_trainer_kwargs_sanity_zero'],
                         _typed(_nonneg_int, 'must be a nonnegative int'), ALL),
    'logger': (PENDING, _pending(21) + '（本实现只支持 none / csv；裁定外联须改版本）', 'train_entry.build_trainer_kwargs',
               ['test_trainer_kwargs_sanity_zero'], _enum('none', 'csv'), ALL),
    'profiler': (PENDING, '待裁定：入口偏离登记 #8（上游 simple）', 'train_entry.build_trainer_kwargs',
                 ['test_trainer_kwargs_sanity_zero'], _enum('none', 'simple'), ALL),
    'precision': (PENDING, _pending(22), 'train_entry.build_trainer_kwargs', ['test_run_record_contents'], _str, ALL),
    'float32_matmul_precision': (PENDING, _pending(22) + '；偏离 #9（上游 medium）', 'train_entry.run_inner', ['test_run_record_contents'],
                                 _enum('highest', 'high', 'medium'), ALL),
    'multistep_lr_adapter': (PENDING, _pending(23) + '（服务器版本确认报错时才需要；本实现只接受 none）', 'train_entry.run_inner',
                             ['test_multistep_adapter_other_than_none_rejected'], _enum('none'), ALL),
    'lr_scale_with_batch': (PENDING, _pending(14), 'train_entry.resolve_model_config', ['test_run_record_contents'], _bool, ALL),
    'learning_rate': (PENDING, _pending(14) + '（上游 0.00075）', 'train_entry.resolve_model_config', ['test_run_record_contents'],
                      _positive_float, ALL),
    'train_batch_size': (PENDING, _pending(15) + '（试跑产出）', 'train_entry.resolve_model_config', ['test_reconcile_drop_last'],
                         _typed(_pos_int, 'must be a positive int'), ALL),
    'required_process_env': (PENDING, '待核：RULINGS_2026-10-30_1403 第 9 行；取值按服务器 torch / CUDA 版本文档核定', 'entry_determinism.check_required_env',
                             ['test_required_env_mismatch_refused'], _strmap, ALL),
    'upstream_config_yaml': (PENDING, '待验证：服务器路径未读；本地 CRLF 副本 78211573… 不等于服务器字节', 'train_entry.resolve_model_config',
                             ['test_config_sha_mismatch_refused'], _bind, ALL),
    'method_yaml': (PENDING, '待验证：服务器路径未读；本地 CRLF 副本 86c649df… 不等于服务器字节', 'train_entry.resolve_model_config',
                    ['test_config_sha_mismatch_refused'], _bind, ALL),
    'unitraj_root': (PENDING, '待验证：服务器环境只读读取', 'train_entry.load_runtime', ['test_run_record_contents'], _str, ALL),
    'bound_source_sha256': (PENDING, '待验证：服务器上的 SHA 只有 base_dataset 已绑定（c190bd89…），其余读取后填', 'train_entry.check_bound_sources',
                            ['test_bound_source_mismatch_refused'], _shamap, ALL),
    'preregistered_recovery_reasons': (PENDING, '待裁定：RULINGS_2026-10-30_1417 第 19 行要求预先规定恢复理由，内容未裁定',
                                       'lineage_check（首个 run_start 行写入）', ['test_leaf_change_with_registered_reason_ok'], _strlist, ALL),
    'budget_reservation_bytes': (PENDING, '待裁定：输出预算（本任务不定值）', 'entry_budget.BudgetLimits', ['test_budget_reservation_short'], _bytes, ALL),
    'budget_save_hard_limit_bytes': (PENDING, '待裁定：单次保存写入硬限（不得取一次实测值当上界；批准附言第 31 行）', 'entry_budget.BoundedWriter',
                                     ['test_bounded_writer_stops_mid_write'], _bytes, ALL),
    'budget_log_reserve_bytes': (PENDING, '待裁定：日志预留', 'entry_budget.BudgetLimits', ['test_budget_reservation_short'], _bytes0, ALL),
    'budget_recovery_copy_reserve_bytes': (PENDING, '待裁定：last / 恢复副本预留', 'entry_budget.BudgetLimits', ['test_budget_reservation_short'], _bytes0, ALL),
    'budget_failure_retention_reserve_bytes': (PENDING, '待裁定：失败留存预留', 'entry_budget.BudgetLimits', ['test_failure_leftover_counted'], _bytes0, ALL),
    'segment': (PENDING, '待裁定：固定短段的 epoch 数与样本集合（只 segment 模式）', 'train_entry（segment）', ['test_two_independent_standin_runs_match'],
                _check_segment, ('segment',)),
    'coverage_declared': (PENDING, '待裁定：验收段预先列明的覆盖项（RULINGS_2026-10-30_1409 第 21 行；只 segment 模式）', 'compare_runs.coverage_report',
                          ['test_coverage_lists_uncovered'], _typed(lambda v: isinstance(v, dict), 'must be a map'), ('segment',)),
}
PATH_FIELDS = ('output_dir', 'write_domain', 'cache_path')


def template():
    fields = {}
    for name, (value, source, read_by, tests, _check, modes) in FIELDS.items():
        fields[name] = {'value': value, 'source': source, 'read_by': read_by, 'affects_tests': tests,
                        'required_in_modes': list(modes)}
    return {'schema': SCHEMA, 'status': 'TEMPLATE_NOT_FROZEN',
            'notice': '模板不是配置冻结，也不批准训练。值为 %s 的字段尚未裁定；入口在 test 以外的模式一律拒绝。' % PENDING,
            'runtime_unverified': {
                'lightning_version': '待验证（服务器环境只读读取之后才知道）',
                'interpreter_path': '待验证',
                'save_restore_interface': '待验证（本机 pytorch-lightning 2.1.4 源码只作旁证，不作保证）',
                'landlock_abi': '服务器 Landlock ABI 4，来源为 10/30 两次运行时探测（CL87_REPORT.md 第 234、268 行；cl88_1_c2r_tools\\evidence\\polls\\poll_001.json）；服务器重启或更换内核后须重测'},
            'fields': fields}


def _scan_keys(node, trail, problems):
    if isinstance(node, dict):
        for key, value in node.items():
            if isinstance(key, str) and VALIDATION_KEY_RE.search(key):
                problems.append('validation input key refused: %s.%s' % (trail, key))
            _scan_keys(value, '%s.%s' % (trail, key), problems)
    elif isinstance(node, list):
        for i, value in enumerate(node):
            _scan_keys(value, '%s[%d]' % (trail, i), problems)


def _path_tokens(path):
    return {t.lower() for t in PATH_TOKEN_RE.split(path) if t}


def _path_problem(name, path, base):
    """A training path naming dev/val is refused (prompt line 71); `base` is left out of the check for fixtures."""
    rel = path
    if base and os.path.normcase(os.path.abspath(path)).startswith(os.path.normcase(os.path.abspath(base))):
        rel = os.path.relpath(path, base)
    bad = _path_tokens(rel) & FORBIDDEN_PATH_TOKENS
    return 'validation-like path refused in %s: %s' % (name, path) if bad else None


def check_seed(values):
    seed, evidence = values.get('seed'), values.get('first_seed_lineage_sha256')
    if seed == FIRST_SEED and evidence is not None:
        return ['first_seed_lineage_sha256 must be null for the first seed']
    if seed in LOCKED_SEEDS and seed != FIRST_SEED and evidence is None:
        return ['seed %s needs first_seed_lineage_sha256: 20261006 goes first (1859 line 45)' % seed]
    return []


def resolve(doc, mode):
    """Return the validated field values for `mode`; raise ConfigRefused listing every problem found."""
    if mode not in MODES:
        raise ConfigRefused(['unknown mode %r' % (mode,)])
    problems = []
    if not isinstance(doc, dict) or doc.get('schema') != SCHEMA:
        raise ConfigRefused(['schema must be %s' % SCHEMA])
    extra_top = set(doc) - {'schema', 'status', 'notice', 'runtime_unverified', 'fields', 'synthetic_fixture',
                            'synthetic_test_values'}
    if extra_top:
        problems.append('unknown top-level keys: %s' % sorted(extra_top))
    _scan_keys({k: v for k, v in doc.items() if k != 'notice'}, '$', problems)
    fields = doc.get('fields')
    if not isinstance(fields, dict):
        raise ConfigRefused(problems + ['fields must be a map'])
    unknown = set(fields) - set(FIELDS)
    if unknown:
        problems.append('unknown fields: %s' % sorted(unknown))
    synthetic = doc.get('synthetic_test_values')
    fixture = doc.get('synthetic_fixture')
    if mode == 'test':
        if fixture is not True or not isinstance(synthetic, dict) or not synthetic.get('fixture_root'):
            problems.append('test mode needs synthetic_fixture=true and synthetic_test_values.fixture_root')
            synthetic = {}
    elif fixture is not None or synthetic is not None:
        problems.append('synthetic values are refused in mode %s (approval note line 35)' % mode)
        synthetic = {}
    values = {}
    for name, spec in FIELDS.items():
        check, modes = spec[4], spec[5]
        if mode != 'test' and mode not in modes:
            continue
        entry = fields.get(name)
        if not isinstance(entry, dict) or 'value' not in entry:
            if mode == 'test' and name in (synthetic or {}):
                entry = {'value': PENDING}
            elif mode == 'test' and mode not in modes:
                continue
            else:
                problems.append('required field missing: %s' % name)
                continue
        value = entry['value']
        if value == PENDING:
            if mode != 'test':
                problems.append('field still pending a decision: %s (%s)' % (name, spec[1]))
                continue
            if name not in (synthetic or {}):
                if name in ('segment', 'coverage_declared'):
                    continue
                problems.append('test mode: pending field %s has no synthetic value' % name)
                continue
            value = synthetic[name]
        error = check(value)
        if error:
            problems.append('%s: %s' % (name, error))
            continue
        values[name] = value
    base = (synthetic or {}).get('fixture_root') if mode == 'test' else None
    for name in PATH_FIELDS:
        if isinstance(values.get(name), str):
            issue = _path_problem(name, values[name], base)
            if issue:
                problems.append(issue)
    for row in values.get('train_roots') or []:
        for key in ('train_data_path', 'h5_dir'):
            issue = _path_problem('train_roots.%s' % key, row[key], base)
            if issue:
                problems.append(issue)
    problems.extend(check_seed(values))
    domain, output = values.get('write_domain'), values.get('output_dir')
    if isinstance(domain, str) and isinstance(output, str):
        d, o = os.path.abspath(domain), os.path.abspath(output)
        if os.path.normcase(o) != os.path.normcase(d) and not os.path.normcase(o).startswith(os.path.normcase(d) + os.sep):
            problems.append('output_dir %s is outside write_domain %s' % (output, domain))
    if mode == 'test' and base:
        for name in PATH_FIELDS:
            if isinstance(values.get(name), str) and not os.path.normcase(os.path.abspath(values[name])).startswith(
                    os.path.normcase(os.path.abspath(base))):
                problems.append('test mode: %s must stay under the fixture root' % name)
    if problems:
        raise ConfigRefused(problems)
    return values


if __name__ == '__main__':
    if sys.argv[1:] == ['--write-template']:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'RUN_CONFIG_TEMPLATE.json')
        with open(path, 'x', encoding='utf-8', newline='\n') as handle:
            json.dump(template(), handle, ensure_ascii=False, indent=1)
            handle.write('\n')
        print(path)
    else:
        print('usage: entry_config.py --write-template')
        sys.exit(2)
