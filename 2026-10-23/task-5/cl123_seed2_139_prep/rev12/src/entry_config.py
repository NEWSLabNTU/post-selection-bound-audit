#!/usr/bin/env python3
"""CL v0.94 run configuration: required fields, no defaults, pending markers refused outside `test` mode.

DRAFT_NOT_FROZEN.  `FIELDS` is the only place a field exists; RUN_CONFIG_TEMPLATE_v2.json is generated from it
(python -B entry_config.py --write-template).  Values marked PENDING are the user's to decide; this module never
substitutes anything for them.  Synthetic fixture values live only in `synthetic_test_values` of a fixture file and
are refused by every mode except `test` (approval note line 35).

Each field carries stage_needed (13:38): L local implementation, S server test application, F before formal training, S/F
written for the test and decided again for formal.  run_phase picks what must be filled: a server_test config needs L and S
and must leave F-only fields pending.

CL v0.99 rev10: a formal config is refused as before unless it binds a formal run application (formal_run_application, path and
SHA).  With one bound, every F field must be filled, preregistered_recovery_reasons must be the three F7 classes word for word,
test_application stays pending (the formal application takes its place), and only the train and resume flows run.  The server_test
branch resolves to the same values as in rev9: none of the new fields enters its values."""
import json
import os
import re
import sys

import entry_env
import entry_stop

SCHEMA = 'cl94-run-config-v2'
PENDING = '__PENDING_DECISION__'
LOCKED_SEEDS = (20261006, 20261007, 20261008)
FIRST_SEED = 20261006
FIXED_MAX_EPOCHS = 100
FORMAL_MODES = ('train', 'resume', 'segment')
MODES = FORMAL_MODES + ('test',)
RUN_PHASES = ('server_test', 'formal')
# F7, RULINGS_2026-11-02_0940 (user's words, copied, not expanded): the three classes of evidenced recovery reasons.
F7_RECOVERY_REASONS = ['有证据的基础设施中断', 'checkpoint 完整性故障', '与评分无关的入口／运行错误']
FORMAL_FLOWS = ('train', 'resume')
STAGE_NAME = 'autobot_training'  # 13:38 point 1
STAGE_TEST_CAP_BYTES = 17_179_869_184  # 13:38 point 1: 16 GiB, test stage only; no size estimate and no promise it is enough
ACCEPTED_PTH = ('__editable__.metadrive_simulator-0.4.3.pth', '__editable__.scenarionet-0.0.1.pth',
                '_cuda_bindings_redirector.pth', 'distutils-precedence.pth')  # 13:38 point 2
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


class FormalRefused(ConfigRefused):
    pass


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
    if type(v) is int and v == 1:  # a device count, only for the cpu accelerator; check_flow holds each kind to its own form
        return None
    return None if isinstance(v, list) and v and all(_nonneg_int(x) for x in v) else 'must be a nonempty list of ids, or the count 1 on cpu'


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


def _check_pth(v):
    if not isinstance(v, dict) or set(v) != {'purelib', 'files'} or not isinstance(v['purelib'], str) or not v['purelib']:
        return 'needs exactly purelib and files'
    if not isinstance(v['files'], dict) or set(v['files']) != set(ACCEPTED_PTH) or not all(_is_sha(x) for x in v['files'].values()):
        return 'files must bind exactly %s by full SHA-256' % (ACCEPTED_PTH,)
    return None


def _check_endpoint(v):
    if isinstance(v, dict) and v.get('kind') == 'unix' and set(v) == {'kind', 'path'} and isinstance(v['path'], str) and v['path']:
        return None
    if isinstance(v, dict) and v.get('kind') == 'tcp' and set(v) == {'kind', 'host', 'port'} and _pos_int(v['port']):
        return None
    return 'must be {kind: unix, path} or {kind: tcp, host, port}'


def _check_parents(v):
    if not isinstance(v, list) or not v:
        return 'must be a nonempty list, parents first'
    seen = set()
    for row in v:
        if not isinstance(row, dict) or set(row) != {'root_id', 'path', 'lineage_sha256'}:
            return 'each parent root needs exactly root_id, path and lineage_sha256'
        if not _is_sha(row['lineage_sha256']) or not isinstance(row['path'], str) or not row['path'] or row['root_id'] in seen:
            return 'parent root %r: full SHA, a path and a unique identity' % (row.get('root_id'),)
        seen.add(row['root_id'])
    return None


def _check_bindings(v):
    return None if isinstance(v, list) and all(_binding(x) for x in v) else 'must be a list of {path, sha256}; an empty list means none exist'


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
GPU_BUS_RE = re.compile(r'^[0-9A-Fa-f]{8}:[0-9A-Fa-f]{2}:[0-9A-Fa-f]{2}\.[0-7]$')  # rev11
LEDGER_ONLY_FIELDS = ('ledger_endpoint', 'test_application')  # rev11: explicit null in the local budget mode


def _h5_map_problem(v):
    """rev11: null, or two different normal absolute prefixes with no trailing separator."""
    if v is None:
        return None
    if not isinstance(v, dict) or set(v) != {'from_prefix', 'to_prefix'}:
        return 'needs exactly from_prefix and to_prefix'
    for p in v.values():
        if not isinstance(p, str) or not p.startswith('/') or p.endswith('/') or '//' in p or '/./' in p or '/../' in p or p.endswith(('/.', '/..')):
            return 'prefix %r is not a normal absolute path' % (p,)
    return 'the two prefixes are equal' if v['from_prefix'] == v['to_prefix'] else None


def _local_budget_problem(v):
    """rev11: null, or the local budget mode's quota and disk floor."""
    if v is None:
        return None
    if not isinstance(v, dict) or set(v) != {'quota_bytes', 'free_floor_bytes'} or not all(_pos_int(x) for x in v.values()):
        return 'needs exactly quota_bytes and free_floor_bytes as positive ints'
    return None


CPU_NUMERICS_KEYS = ('ATEN_CPU_CAPABILITY', 'MKL_CBWR')  # rev12 (CL123 W9)
CPU_CAPABILITY_EXPECTED = {'avx2': 'AVX2', 'avx512': 'AVX512', 'default': 'DEFAULT'}  # rev12: ATEN_CPU_CAPABILITY -> torch.backends.cpu.get_cpu_capability()


def _cpu_numerics_problem(v):
    """rev12: null, or a map whose keys are among ATEN_CPU_CAPABILITY and MKL_CBWR, string values; ATEN_CPU_CAPABILITY one of avx2/avx512/default."""
    if v is None:
        return None
    if not isinstance(v, dict):
        return 'must be null or a map'
    unknown = sorted(set(v) - set(CPU_NUMERICS_KEYS))
    if unknown:
        return 'unknown keys %s: only %s' % (unknown, list(CPU_NUMERICS_KEYS))
    if not all(isinstance(x, str) and x for x in v.values()):
        return 'values must be nonempty strings'
    if 'ATEN_CPU_CAPABILITY' in v and v['ATEN_CPU_CAPABILITY'] not in CPU_CAPABILITY_EXPECTED:
        return 'ATEN_CPU_CAPABILITY must be one of %s' % sorted(CPU_CAPABILITY_EXPECTED)
    return None


def _pending(n):
    return '待裁定：CONFIG_DECISIONS_PENDING #%s' % n


# name: (template value, source, read_by, affected tests, validator, modes the field is required in)
ALL = MODES
FIELDS = {
    'run_phase': (PENDING, 'CL94 新增：由测试申请写定；formal 一律拒绝（正式训练未获批准）', 'entry_config.check_flow',
                  ['test_formal_phase_refused'], _enum(*RUN_PHASES), ALL),
    'stage_name': (STAGE_NAME, 'RULINGS_2026-10-31_1338 第 6 行', 'entry_ledger', ['test_stage_fields_fixed'], _fixed(STAGE_NAME), ALL),
    'stage_test_cap_bytes': (STAGE_TEST_CAP_BYTES, 'RULINGS_2026-10-31_1338 第 6–8 行；只用于测试阶段，不是体积估算，不承诺足够', 'entry_ledger',
                             ['test_stage_fields_fixed'], _fixed(STAGE_TEST_CAP_BYTES), ALL),
    'accumulate_grad_batches': (PENDING, 'RULINGS_2026-10-31_1338 第 13–14 行定第一组短段测试取 1；显式写入，不依赖 Lightning 缺省。值由测试申请写，segment 不为 1 即拒绝',
                                'train_entry.build_trainer_kwargs', ['test_segment_spec_refusals'], _typed(_pos_int, 'must be a positive int'), ALL),
    'approved_environment_exceptions': ([], 'CL94 rev2 用户 16:35 第 2 项：默认空表；条目逐项精确，实测后另批。空表时环境问题一律停', 'entry_env.evaluate_environment',
                                        ['test_empty_table_stops_every_issue'], _typed(lambda v: entry_env.approved_entry_problem(v) is None, 'must be a list of exact entries (kind, module, real_path, sha256; version kinds add both version fields); no wildcard or whole-class form'), ALL),
    'run_identity': (PENDING, 'CL94 新增：测试申请逐运行写定；一个身份 = 一个新根 = 一次预占', 'entry_ledger', ['test_application_identity_refused'], _str, ALL),
    'ledger_endpoint': (PENDING, 'CL94 新增：账本地址，部署后由测试申请写定', 'entry_ledger.SocketRpc', ['test_full_flow_on_real_ledger_semantics'], _typed(lambda v: _check_endpoint(v) is None, 'must be {kind: unix, path} or {kind: tcp, host, port}'), ALL),
    'test_application': (PENDING, 'CL94 新增：列清全部试跑预占的申请文件（13:38 第 8 行），按 SHA 绑定', 'entry_ledger.check_application', ['test_application_shared_cap'], _bind, ALL),
    'interpreter_path': (PENDING, '待核定：CL92 L5 观测值只是线索，由测试申请写定', 'entry_launcher', ['test_launcher_interpreter_refusals'], _str, ALL),
    'site_pth_bindings': (PENDING, 'RULINGS_2026-10-31_1338 第 11 行接受四个 .pth；purelib 与四个 SHA 由 T0 核定（CL92 L7–L10 只是线索）', 'entry_launcher.check_pth',
                          ['test_launcher_pth_refusals'], _check_pth, ALL),
    'entry_code_sha256': (PENDING, 'CL94 新增：测试代码目录内入口文件的 SHA，部署后由申请写定', 'entry_launcher.check_code', ['test_launcher_code_refused'], _shamap, ALL),
    'bound_import_sha256': (PENDING, '13:20 第 1 点：关键文件 SHA，由 T0 读取后写定，缺口不在本地补值', 'entry_env.import_report', ['test_import_report_sha_problem_stops'], _shamap, ALL),
    'frozen_root_record': (PENDING, '23:14 第 5 点：冻结记录的根清单、验收依据与 SHA；本地无真实记录', 'entry_samples.check_read_binding', ['test_read_binding_refusals'], _bind, ALL),
    'approved_verification_rule_version': (PENDING, '23:36：核验规则版本由批准写定，须与入口实现的版本精确一致', 'entry_checkpoint.verify_parent_chain', ['test_verification_rule_version_exact'], _str, ('resume',)),
    'parent_roots': (PENDING, '23:20 第 3 点：只读显式绑定的父根；由恢复申请写定', 'lineage_check.load_bound_roots', ['test_resume_new_root_cross_root_chain'], _check_parents, ('resume',)),
    'verification_roots': (PENDING, '23:36：核验记录的读取根显式绑定；空表 = 尚无记录', 'entry_verification.load_records', ['test_revoked_parent_refuses_resume'], _check_bindings, ('resume',)),
    'budget_verification_reserve_bytes': (PENDING, '提示 §2「四项子预留」的第四项：核验记录（23:24 计入预占）；本任务不定值', 'entry_budget.BudgetLimits', ['test_verification_reserve_charged'], _bytes0, ALL),
    'formal_stage_cap_bytes': (PENDING, '13:38 第 9 行：正式训练额度等试跑取得实际体积后再定；rev10：formal 分支必填，须与正式申请和账本阶段额度一致（是否另设账本阶段待裁定）', 'entry_ledger.check_application（formal）', ['test_formal_phase_refused', 'test_formal_needs_every_f_field'], _bytes, ('formal-only',)),
    'formal_run_application': (PENDING, 'CL v0.99 §1.1：正式运行申请（路径＋SHA）；未绑定则 formal 按 rev9 规则拒绝；server_test 保持 pending', 'entry_ledger.load_formal_application', ['test_formal_without_application_refused'], _bind, ('formal-only',)),
    'controlled_stop': (PENDING, 'RULINGS_2026-11-02_1423 第一部分第 4 点：本次运行专用、预先绑定的停止请求路径，位于训练产物根之外；server_test 保持 pending', 'entry_stop.check_at_start', ['test_request_present_at_start_refuses_the_start'], _typed(lambda v: entry_stop.config_problem(v) is None, 'must be {control_path} with a normal absolute path'), ('formal-only',)),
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
    'logger': (PENDING, _pending(21) + '（本实现只接受 none：Lightning 的 CSVLogger 不走受控写路径，不能满足 23:14 第 2 点；要日志器须另改）', 'train_entry.build_trainer_kwargs',
               ['test_trainer_kwargs_sanity_zero'], _enum('none'), ALL),
    'profiler': (PENDING, '待裁定：入口偏离登记 #8（上游 simple）', 'train_entry.build_trainer_kwargs',
                 ['test_trainer_kwargs_sanity_zero'], _enum('none', 'simple'), ALL),
    'precision': (PENDING, _pending(22), 'train_entry.build_trainer_kwargs', ['test_run_record_contents'], _str, ALL),
    'float32_matmul_precision': (PENDING, _pending(22) + '；偏离 #9（上游 medium）', 'train_entry.run_inner', ['test_run_record_contents'],
                                 _enum('highest', 'high', 'medium'), ALL),
    'multistep_lr_adapter': (PENDING, _pending(23) + '（附言 2875e012… 第 1 点裁定方案 A：drop_verbose_keyword_v1 只在 autobot 模块局部名称上删除 verbose；none 不适配，torch 2.11 上构造时报 TypeError）', 'entry_lr_adapter.install',
                             ['test_multistep_adapter_other_than_none_rejected'], _enum('none', 'drop_verbose_keyword_v1'), ALL),
    'gpu_allocator_limit_mib': (PENDING, 'RULINGS_2026-11-01_1129 与 T4–T6 草稿第 5 项：PyTorch 分配器上限，4,096 MiB；不含 CUDA 上下文。cpu 上必须为 null，不生效', 'train_entry.apply_gpu_allocator_limit',
                                ['test_field_rule'], _typed(lambda v: v is None or (type(v) is int and v > 0), 'must be null or a positive integer'), ALL),
    'lr_scale_with_batch': (PENDING, _pending(14), 'train_entry.resolve_model_config', ['test_segment_spec_refusals'], _bool, ALL),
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
    'preregistered_recovery_reasons': (PENDING, 'F7（RULINGS_2026-11-02_0940、14:10 第 5 条）：三类有证据的恢复原因，formal 分支须逐字为 F7_RECOVERY_REASONS；server_test 保持 pending',
                                       'lineage_check（首个 run_start 行写入）', ['test_leaf_change_with_registered_reason_ok', 'test_formal_recovery_reasons_exact'], _strlist, ALL),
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
    # rev11 (CL117, RULINGS_2026-11-10_0100 and PROMPT_CL117 point 5): four fields, each written explicitly; null (or data_order_seed = seed) keeps the rev10 path.
    'data_order_seed': (PENDING, 'CL117 第 5 条：必须显式给出；等于 seed 时与 rev10 逐字相同，不等于时只在构建数据集之前 np.random.seed 一次（D2 未裁定，formal 值不在此填写）',
                        'train_entry.build_data', ['test_data_order_seed_missing_refused', 'test_data_order_seed_equal_matches_rev10_bytes'],
                        _typed(lambda v: type(v) is int and 0 <= v < 2 ** 32, 'must be an int in [0, 2**32)'), ALL),
    'h5_path_map': (PENDING, 'CL117 裁定 1：null = 不映射（243）；{from_prefix, to_prefix} = 数据集建好后在内存里换 h5_path 前缀并逐根核对', 'entry_samples.map_h5_paths',
                    ['test_h5_map_all_mapped_passes', 'test_h5_map_count_differs_refused'], _typed(lambda v: _h5_map_problem(v) is None, 'must be null or {from_prefix, to_prefix}, two different normal absolute paths'), ALL),
    'local_budget': (PENDING, 'CL117 裁定 3：null = 账本模式（rev10 原样）；{quota_bytes, free_floor_bytes} = 本地预算模式，不用账本，登记为偏离', 'entry_budget.LocalBudgetBackend',
                     ['test_local_budget_start_short_refused', 'test_local_budget_after_save_below_floor_stops'], _typed(lambda v: _local_budget_problem(v) is None, 'must be null or {quota_bytes, free_floor_bytes} as positive ints'), ALL),
    'gpu_bus_id': (PENDING, 'CL117 P2：按 payload 指定 GPU bus id；null = 不核（rev10 原样）；字符串 = 入口在预占前核对逻辑 0 号卡的 PCI bus id', 'train_entry.check_gpu_bus',
                   ['test_gpu_bus_mismatch_refused'], _typed(lambda v: v is None or (isinstance(v, str) and bool(GPU_BUS_RE.match(v))), 'must be null or a PCI bus id like 00000000:04:00.0'), ALL),
    # rev12 (CL123 W9): one field, written explicitly; null keeps the rev11 path word for word.
    'cpu_numerics_env': (PENDING, 'CL123 rev12：必须显式给出，可为 null；null = 不读也不改任何环境变量（rev11 原样）；对象 = 启动器在解释器启动前写入子进程环境，入口在导入 torch 前核对 os.environ 与之完全一致（未列出的键必须不存在），导入后核对 cpu_capability',
                         'entry_determinism.check_cpu_numerics_env / check_cpu_capability',
                         ['test_cpu_numerics_null_matches_rev11', 'test_cpu_numerics_env_mismatch_refused', 'test_cpu_numerics_capability_mismatch_refused'],
                         _typed(lambda v: _cpu_numerics_problem(v) is None, 'must be null or a map of ATEN_CPU_CAPABILITY (avx2/avx512/default) and/or MKL_CBWR to strings'), ALL),
}
PATH_FIELDS = ('output_dir', 'write_domain', 'cache_path')
RULED_FIELDS = ('max_epochs', 'remove_outliers', 'num_sanity_val_steps', 'checkpoint_monitor', 'seed_policy', 'stage_name', 'stage_test_cap_bytes', 'approved_environment_exceptions')
STAGE_F_ONLY = ('first_seed_lineage_sha256', 'preregistered_recovery_reasons', 'formal_stage_cap_bytes', 'formal_run_application', 'controlled_stop')
FORMAL_BRANCH_FIELDS = ('formal_stage_cap_bytes', 'formal_run_application', 'controlled_stop')  # read only in the formal branch; never in server_test values
STAGE_S = ('run_phase', 'exp_name', 'output_dir', 'write_domain', 'run_identity', 'ledger_endpoint', 'test_application', 'debug',
           'accelerator', 'devices', 'strategy', 'train_shuffle', 'drop_last', 'use_cache', 'cache_path', 'load_num_workers', 'logger',
           'profiler', 'precision', 'float32_matmul_precision', 'multistep_lr_adapter', 'gpu_allocator_limit_mib', 'lr_scale_with_batch', 'required_process_env',
           'upstream_config_yaml', 'method_yaml', 'unitraj_root', 'bound_source_sha256', 'budget_reservation_bytes',
           'budget_save_hard_limit_bytes', 'budget_log_reserve_bytes', 'budget_recovery_copy_reserve_bytes',
           'budget_failure_retention_reserve_bytes', 'budget_verification_reserve_bytes', 'segment', 'coverage_declared', 'interpreter_path',
           'site_pth_bindings', 'entry_code_sha256', 'bound_import_sha256', 'approved_verification_rule_version', 'parent_roots', 'verification_roots')
STAGE_S_F = ('seed', 'learning_rate', 'train_batch_size', 'train_roots', 'frozen_h_manifest', 'frozen_root_record',
             'data_order_seed', 'h5_path_map', 'local_budget', 'gpu_bus_id',  # rev11: these four
             'cpu_numerics_env')  # rev12
SEGMENT_FLOW_FIELDS = ('segment', 'coverage_declared')
IMPORTS_ONLY_FIELDS = ('run_phase', 'accelerator', 'approved_environment_exceptions', 'interpreter_path', 'site_pth_bindings', 'entry_code_sha256',
                       'bound_import_sha256', 'required_process_env', 'unitraj_root', 'bound_source_sha256')  # what --stop-after imports reads


def stage_needed(name):
    if name in STAGE_F_ONLY:
        return 'F'
    if name in STAGE_S_F:
        return 'S/F'
    if name in STAGE_S:
        return 'S'
    return 'L'


def template():
    fields = {}
    for name, (value, source, read_by, tests, _check, modes) in FIELDS.items():
        fields[name] = {'value': value, 'stage_needed': stage_needed(name), 'source': source, 'read_by': read_by, 'affects_tests': tests,
                        'required_in_modes': list(modes)}
    return {'schema': SCHEMA, 'status': 'TEMPLATE_NOT_FROZEN',
            'notice': '模板不是配置冻结，也不批准部署、测试或训练。值为 %s 的字段尚未裁定，入口拒绝缺失的必需值。stage_needed：L 本地实现、S 服务器测试申请前、F 正式训练前、S/F 测试写定且正式另定。' % PENDING,
            'runtime_unverified': {
                'lightning_version': '待验证：CL92 L12 元数据读到 pytorch-lightning 2.6.6，不等于实际导入版本',
                'interpreter_path': '待验证：CL92 L5 观测 …/envs/unitraj_cu128/bin/python 3.10.22，实际启动方式由 T1 核',
                'save_restore_interface': '待验证：部分文件只有 SHA，真实行为由 T2、T5 核',
                'precision_resolution': '待验证：只显式取值并登记解析结果，不推断 None 解析成什么；解析链证据由 T0 读取',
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
    declared_phase = (fields.get('run_phase') or {}).get('value') if isinstance(fields.get('run_phase'), dict) else None
    test_values = doc.get('synthetic_test_values') if mode == 'test' and isinstance(doc.get('synthetic_test_values'), dict) else {}
    branch_phase = test_values.get('run_phase') if mode == 'test' and declared_phase == PENDING else declared_phase
    # Without a bound application a formal config takes rev9's path exactly: every problem listed, then check_flow refuses the phase.
    formal_branch = branch_phase == 'formal' and (_filled(fields.get('formal_run_application')) if mode != 'test' else 'formal_run_application' in test_values)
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
    local_entry = fields.get('local_budget')
    local_mode = mode != 'test' and isinstance(local_entry, dict) and isinstance(local_entry.get('value'), dict)  # rev11
    for name, spec in FIELDS.items():
        check, modes = spec[4], spec[5]
        if name in FORMAL_BRANCH_FIELDS and not formal_branch:
            if mode != 'test' and declared_phase == 'server_test' and name != 'formal_stage_cap_bytes' and _filled(fields.get(name)):
                problems.append('%s is an F field and stays pending in a server_test config' % name)
            continue  # rev9: formal_stage_cap_bytes was never read outside a formal run; the two rev10 fields join it
        if formal_branch and mode != 'test' and name == 'test_application':
            if _filled(fields.get(name)):
                problems.append('test_application stays pending in a formal config: the formal run application takes its place')
            values[name] = None
            continue
        if local_mode and name in LEDGER_ONLY_FIELDS:  # rev11: the local budget mode has no ledger, so these are written as null
            entry = fields.get(name)
            if not (isinstance(entry, dict) and 'value' in entry and entry['value'] is None):
                problems.append('%s must be an explicit null in the local budget mode' % name)
            values[name] = None
            continue
        if mode != 'test' and name in STAGE_F_ONLY and declared_phase == 'server_test':
            entry = fields.get(name)
            if isinstance(entry, dict) and entry.get('value') != PENDING:
                problems.append('%s is an F field and stays pending in a server_test config' % name)
            values[name] = [] if name == 'preregistered_recovery_reasons' else None
            continue
        if mode != 'test' and mode not in modes and not (name in SEGMENT_FLOW_FIELDS and mode == 'resume' and declared_phase == 'server_test') \
                and not (formal_branch and name in FORMAL_BRANCH_FIELDS):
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
                if name in SEGMENT_FLOW_FIELDS or name in ('parent_roots', 'verification_roots', 'approved_verification_rule_version'):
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
    if isinstance(values.get('local_budget'), dict):  # rev11
        if mode == 'test':
            problems.append('test mode takes no local budget: the fixture backend stands in for every budget backend')
        elif values['local_budget']['quota_bytes'] != values.get('budget_reservation_bytes'):
            problems.append('local_budget quota_bytes %r differs from budget_reservation_bytes %r' % (values['local_budget']['quota_bytes'], values.get('budget_reservation_bytes')))
    if formal_branch:
        problems.extend(formal_problems(values))
    limits = [values.get(k) for k in ('budget_log_reserve_bytes', 'budget_recovery_copy_reserve_bytes', 'budget_failure_retention_reserve_bytes',
                                      'budget_verification_reserve_bytes', 'budget_save_hard_limit_bytes', 'budget_reservation_bytes')]
    if all(type(v) is int for v in limits) and sum(limits[:4]) + 2 * limits[4] > limits[5]:
        problems.append('reservation %d cannot hold the four sub-reserves plus a two-copy save peak' % limits[5])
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


def _filled(entry):
    return isinstance(entry, dict) and 'value' in entry and entry['value'] != PENDING


def is_formal_branch(values):
    """The formal branch: phase formal with a formal run application bound.  Without one a non-test mode never gets here (resolve refuses)."""
    return values.get('run_phase') == 'formal' and isinstance(values.get('formal_run_application'), dict)


def formal_problems(values):
    """What the formal branch adds on top of the field checks (section 1.2): the F fields really filled and F7 word for word."""
    problems = []
    for name in ('formal_run_application', 'controlled_stop', 'formal_stage_cap_bytes', 'preregistered_recovery_reasons', 'first_seed_lineage_sha256'):
        if name not in values:
            problems.append('formal: %s is not filled' % name)
    if 'preregistered_recovery_reasons' in values and values['preregistered_recovery_reasons'] != F7_RECOVERY_REASONS:
        problems.append('formal: preregistered_recovery_reasons must be the three F7 classes word for word: %s' % (F7_RECOVERY_REASONS,))
    return problems


def resolve_imports_only(doc):
    """CL v0.98 (18:11 point 3, 18:26 points 1-2): `--mode segment --stop-after imports` validates only what that stop really uses.  Same launcher,
    same import report, same approval table, same integrity refusals; no ledger backend; no training, recovery, budget or output field is
    read, so none has to be filled and none may be invented.  Any other field may stay pending.  A formal phase is refused as on the full path,
    and this path only takes accelerator cpu: this T1 does not call the CUDA runtime.  T2 onward goes through resolve() and check_flow()."""
    problems = []
    if not isinstance(doc, dict) or doc.get('schema') != SCHEMA:
        raise ConfigRefused(['schema must be %s' % SCHEMA])
    extra_top = set(doc) - {'schema', 'status', 'notice', 'runtime_unverified', 'fields'}
    if extra_top:
        problems.append('unknown top-level keys: %s' % sorted(extra_top))
    _scan_keys({k: v for k, v in doc.items() if k != 'notice'}, '$', problems)
    fields = doc.get('fields')
    if not isinstance(fields, dict):
        raise ConfigRefused(problems + ['fields must be a map'])
    unknown = set(fields) - set(FIELDS)
    if unknown:
        problems.append('unknown fields: %s' % sorted(unknown))
    values = {}
    for name in IMPORTS_ONLY_FIELDS:
        entry = fields.get(name)
        if not isinstance(entry, dict) or 'value' not in entry:
            problems.append('required field missing: %s' % name)
            continue
        value = entry['value']
        if value == PENDING:
            problems.append('field still pending a decision: %s (%s)' % (name, FIELDS[name][1]))
            continue
        error = FIELDS[name][4](value)
        if error:
            problems.append('%s: %s' % (name, error))
            continue
        values[name] = value
    if values.get('run_phase') == 'formal':
        raise FormalRefused(['run_phase formal is refused: formal training has no approval'])
    if 'accelerator' in values and values['accelerator'] != 'cpu':
        problems.append('the imports stop only takes accelerator cpu, found %r' % (values['accelerator'],))
    if problems:
        raise ConfigRefused(problems)
    return values


SEGMENT_GPU_BATCH_SIZES = (1, 64, 128)  # 1 for T4-T6; 64 and 128 the two T7 candidates of RULINGS_2026-11-01_1614; on cpu still only 1


def is_short_test_flow(values, flow):
    """segment, and in the test phase a resume, which must stop at the same fixed length."""
    return flow == 'segment' or (flow == 'resume' and values.get('run_phase') == 'server_test')


def check_flow(values, flow, mode):
    """Rules that depend on the flow.  Approval note item 1: on gpu, devices is a one-element list of the application's GPU id, never
    the integer 1, which would mean a device count in a field the entry treats as ids.  On cpu there are no ids: the count 1 (note 5d0f2669... part three)."""
    problems = []
    phase = values.get('run_phase')
    if values.get('accelerator') == 'cpu' and values.get('gpu_allocator_limit_mib') is not None:
        problems.append('gpu_allocator_limit_mib must be null on cpu, found %r' % (values.get('gpu_allocator_limit_mib'),))
    if values.get('accelerator') == 'cpu' and values.get('gpu_bus_id') is not None:  # rev11
        problems.append('gpu_bus_id must be null on cpu, found %r' % (values.get('gpu_bus_id'),))
    if mode != 'test' and phase == 'formal' and not is_formal_branch(values):
        raise FormalRefused(['run_phase formal is refused: formal training has no approval'])
    if is_formal_branch(values) and flow not in FORMAL_FLOWS:
        problems.append('the formal branch runs only the %s flows, not %s' % ('/'.join(FORMAL_FLOWS), flow))
    if mode != 'test' and phase == 'server_test' and flow == 'train':
        problems.append('train flow is refused in the test phase: full-length runs are not part of the test group')
    if is_short_test_flow(values, flow):
        devices = values.get('devices')
        if values.get('accelerator') == 'cpu':
            if not (type(devices) is int and devices == 1):
                problems.append('segment on cpu needs devices as the count 1, found %r' % (devices,))
        elif not (isinstance(devices, list) and len(devices) == 1):
            problems.append('segment needs devices as a one-element list of the bound GPU id, found %r' % (devices,))
        if values.get('train_batch_size') not in ((1,) if values.get('accelerator') == 'cpu' else SEGMENT_GPU_BATCH_SIZES):
            problems.append('segment needs per-device batch_size 1 (on gpu also 64 or 128), found train_batch_size %r' % (values.get('train_batch_size'),))
        if values.get('accumulate_grad_batches') != 1:
            problems.append('segment needs accumulate_grad_batches 1 written explicitly, found %r' % (values.get('accumulate_grad_batches'),))
        if values.get('lr_scale_with_batch') is not False:
            problems.append('segment needs lr_scale_with_batch false written explicitly, found %r' % (values.get('lr_scale_with_batch'),))
        if not isinstance(values.get('segment'), dict):
            problems.append('segment configuration is missing')
    if flow == 'resume':
        for name in ('parent_roots', 'verification_roots', 'approved_verification_rule_version'):
            if name not in values:
                problems.append('resume needs %s' % name)
    if problems:
        raise ConfigRefused(problems)


if __name__ == '__main__':
    if sys.argv[1:] == ['--write-template']:
        path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'RUN_CONFIG_TEMPLATE_v2.json')
        with open(path, 'x', encoding='utf-8', newline='\n') as handle:
            json.dump(template(), handle, ensure_ascii=False, indent=1)
            handle.write('\n')
        print(path)
    else:
        print('usage: entry_config.py --write-template')
        sys.exit(2)
