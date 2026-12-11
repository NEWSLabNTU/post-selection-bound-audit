"""Append §8 (read-only localisation) to STAGE1_REPORT.md and add it to HANDOFF.json. Local only; run once."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
S1 = HERE.parents[1]
d = json.loads((HERE / 'LOCATE_RESULT.json').read_text(encoding='utf-8'))
ex = json.loads((HERE / 'SSH_EXIT.json').read_text(encoding='utf-8'))
ex1 = json.loads((HERE / 'attempt1_failed_line1/SSH_EXIT.json').read_text(encoding='utf-8'))
report = S1 / 'STAGE1_REPORT.md'
text = report.read_text(encoding='utf-8')
assert '## 8.' not in text, 'section 8 already appended'

L = []
L.append('\n## 8. 只读定位（用户 2026-10-27 批准）\n')
L.append('**执行情况：**')
L.append('- 第 1 次 SSH 在脚本第 1 行就失败了（`NameError: null`，我嵌入 JSON 的方式写错）：服务器上没有执行任何命令（连 `nvidia-smi` 也没有），没有打开任何文件。证据见 `evidence\\locate\\attempt1_failed_line1\\`。')
L.append('- 修正后第 2 次 SSH 完成：exit %d，stderr 0 B，耗时约 17.5 分钟（%s → %s）。' % (ex['exit_code'], ex['local_start_utc'][11:19], ex['local_end_utc'][11:19]))
L.append('- 打开的文件，全部以只读模式：本批 `0.h5`、`provenance.jsonl`，以及第 4 项所需的第 6 批样本 `0.h5`。')
L.append('- 没有导入 UniTraj 或 SDK；三个文件读取前后的 stat 都不变：%s。' % d['files_unchanged_during_read'])
L.append('- 签名的取法与 `verify_full_h5.py` 相同：bytes 类型的 dataset 记为字符串，其余记为 dataset 的 dtype 与 shape。参照签名是 `verification.json` 中的 `reference_signature`，即样本第 0 条记录（`verify_full_h5.py` 中 `ref = signature(sample_ds[0])`）。')
L.append('- 结果文件：`evidence\\locate\\LOCATE_RESULT.json`。\n')

L.append('### 8.1 差异模式（已核）\n')
L.append('| 键 | 参照 dtype/shape | 实际 dtype/shape | 实际值 | 记录数 |')
L.append('|---|---|---|---|---:|')
for p in d['patterns']:
    for key, ref, act in p['pattern']:
        L.append('| `%s` | `%s %s` | `%s %s` | %s | %d |' % (key, ref[0], ref[1], act[0], act[1], ', '.join('`%s` ×%d' % (k, v) for k, v in d['actual_values'].items()), p['records']))
L.append('')
L.append('- 只有 1 种差异模式。所有 273 条记录除 `kalman_difficulty` 之外的键，签名都与参照相同。')
L.append('- 273 条的 `(scenario_id, center_objects_id)` 与 provenance 对应行一致：%d/273。' % d['provenance_pair_matches'])
L.append('- 每条记录的明细见本节末尾的附表。\n')

L.append('### 8.2 场景与 recording 分布（已核）\n')
L.append('- 涉及 %d 个场景，本批共 %d 个场景。' % (d['scenes_with_mismatch'], d['scenes_total']))
L.append('- 没有哪个场景是全部记录都不一致（%d 个）；%d 个场景都只有部分目标不一致：其中 225 个场景各 1 条，24 个场景各 2 条。' % (d['scenes_all_records_mismatch'], d['scenes_partial_mismatch']))
L.append('- 涉及 %d 条 recording，本批共 %d 条。场景到 recording 的对应来自第 6 批 conversion binding 的本地副本（SHA `2bb4283a…`，`start_token` 等于 scenario_id）。\n' % (d['recordings_with_mismatch'], d['recordings_total']))
L.append('| recording_id | 不一致场景数 | 不一致记录数 | 该 recording 在本批的场景数 |')
L.append('|---|---:|---:|---:|')
for p in d['per_recording']:
    L.append('| %s | %d | %d | %d |' % (p['recording_id'], p['scenes_with_mismatch'], p['mismatched_records'], p['scenes_in_batch']))
L.append('')

L.append('### 8.3 产生该键的源码（只引用源码）\n')
L.append('`kalman_difficulty` 不是在 `base_dataset.py` 里计算的。`base_dataset.py`（`c190bd89`）中与它相关的行如下：')
L.append('- `:465`：`postprocess` 调用 `get_kalman_difficulty(output)`。')
L.append('- `:140-143`：每条记录的每个键按原值写成 dataset，写出时不转换 dtype。')
L.append('- `:145-146`：`np.stack(...)` 后存入 `file_info`。\n')
L.append('计算本身在 `common_utils.py`，引用的是本地副本 `readonly_consumer_binding_20261026\\originals\\project\\unitraj\\datasets\\common_utils.py`（SHA `f26f3866…`）：')
L.append('- `:361`：三个值初始化为 Python 整数 `-1`。')
L.append('- `:359`：`valid_future = int(center_gt_final_valid_idx)`。`center_gt_final_valid_idx` 在 `base_dataset.py:615-618` 计算：是中心目标未来掩码中最后一个有效帧的下标；一个有效帧都没有时为 0。')
L.append('- `:363`、`:369`、`:374`：只有当 `valid_future` 分别 ≥ 19、≥ 39、≥ 59 时，才把 2 s、4 s、6 s 三个值依次改为 `calculate_epe(...)` 的返回值。')
L.append('- `:328-332`：`calculate_epe` 返回 `math.sqrt(...)`，类型是 Python float。')
L.append('- `:378-379`：try 块中出现任何异常，三个值都重置为整数 `-1`。')
L.append('- `:380`：`np.array([k2, k4, k6])`，dtype 由这三个元素的类型决定。\n')
L.append('**由源码可得：**')
L.append('- 三个值都保持整数 `-1` 时（`valid_future < 19`，或 try 块中出现异常），数组为整数类型，本次观测为 `<i8`；')
L.append('- 只要至少一个值被赋为 `calculate_epe` 的 float，数组即为 `<f8`。')
L.append('- 本次 273 条的实际值都是 `[-1, -1, -1]`。它们分别对应 `valid_future < 19` 还是异常分支：**无法判断**，因为这次没有读取 `center_gt_final_valid_idx` 的值。')
L.append('- 本次运行实际用的 UniTraj 根目录（`P/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch`）里的 `common_utils.py` 没有打开；它与上面引用的本地副本是否相同：**无法判断**。\n')

L.append('### 8.4 第 6 批样本与内存（已核 / 未找到）\n')
s = d['sample']
L.append('- **样本 `0.h5`（`98aca37d…`，859 条）不是全部同签名（已核）：** %d/859 与参照签名相同；另有 3 条 `kalman_difficulty` 为 `<i8 [3]`，其余键与参照相同。这 3 条的 group 是：%s。' % (s['signature_equals_reference'], '、'.join('`%s`' % g['group'] for g in s['differing_groups'])))
L.append('  - 按 `verify_full_h5.py` 的比较规则推出：§1.1 对照逐键比较时包含 dtype，且 859/859 相等，所以全量 H5 中与这 3 条对应的记录，其 `kalman_difficulty` 也是 `<i8`，即它们在上面的 273 条之内。这次 SSH 没有逐条核对这一对应关系。')
L.append('- **WRITE worker 的峰值 RSS：未找到。** supervisor 回执中没有 RSS 字段，也没有采集 `ru_maxrss`。')
L.append('- 可列出的是 cgroup 数值（整个 scope 合计，与 RSS 是两回事）：')
L.append('  - WRITE：`memory.peak` 12,884,901,888，采样到的 `memory.current` 最大值 12,884,901,888，写回执时（worker 已退出）`memory.current` 12,225,339,392；')
L.append('  - VERIFY：`memory.peak` 12,884,901,888，采样最大值 12,884,881,408。\n')

L.append('### 8.5 附表：273 条记录\n')
L.append('| # | scenario_id | center_objects_id | recording_id | group | n_valid_slots |')
L.append('|---:|---|---|---|---|---:|')
for i, r in enumerate(sorted(d['records'], key=lambda x: (x['recording_id'], x['scenario_id'], x['center_objects_id'])), 1):
    L.append('| %d | %s | %s | %s | %s | %s |' % (i, r['scenario_id'], r['center_objects_id'], r['recording_id'], r['group'], r['n_valid_slots']))
L.append('')
report.write_text(text.rstrip('\n') + '\n' + '\n'.join(L), encoding='utf-8')

h = json.loads((S1 / 'HANDOFF.json').read_text(encoding='utf-8'))
h['readonly_localisation'] = {
    'approved': 'user 2026-10-27', 'attempts': [{'attempt': 1, 'result': 'NameError at line 1, nothing executed on server', **ex1},
                                                {'attempt': 2, **ex}],
    'result_file': str(HERE / 'LOCATE_RESULT.json'),
    'result_sha256': hashlib.sha256((HERE / 'LOCATE_RESULT.json').read_bytes()).hexdigest(),
    'summary': {k: d[k] for k in ('mismatch_records', 'patterns', 'actual_values', 'scenes_with_mismatch', 'scenes_total',
                                  'scenes_all_records_mismatch', 'scenes_partial_mismatch', 'recordings_with_mismatch',
                                  'recordings_total', 'sample')},
    'worker_peak_rss': 'not recorded (no RSS field in supervisor receipt, ru_maxrss not captured)',
}
(S1 / 'HANDOFF.json').write_text(json.dumps(h, ensure_ascii=False, indent=1, default=str), encoding='utf-8')
print('appended; report lines', len(report.read_text(encoding='utf-8').splitlines()),
      'HANDOFF', hashlib.sha256((S1 / 'HANDOFF.json').read_bytes()).hexdigest())
