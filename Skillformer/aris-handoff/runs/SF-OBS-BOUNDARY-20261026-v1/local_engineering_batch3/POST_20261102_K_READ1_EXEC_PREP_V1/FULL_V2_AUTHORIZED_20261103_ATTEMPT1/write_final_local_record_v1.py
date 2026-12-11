"""One-time local report and user-preauthorized hold release after record-result."""
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

OUT = Path(__file__).resolve().parent
BASE = OUT.parent
sys.path.insert(0, str(BASE))
import k_read1_common_v4 as c

policy_path = c.HANDOFF/'config/execution_policy.json'
policy = json.loads(policy_path.read_bytes())
metrics = json.loads((OUT/'READ_ACCEPTANCE_AND_METRICS_V1.json').read_bytes())
allowed = {'PASS', 'MISSING_POSE_REQUIRES_USER', 'D2_GRID_MISMATCH_REQUIRES_USER'}
assert metrics['status'] in allowed
assert policy['k_read1_fv2up']['status'] == 'PASS'
assert policy['k_read1_fv2rd']['status'] == metrics['status']
for name in ('k_read1_fv2up', 'k_read1_fv2rd'):
    e = policy[name]
    assert e['execution_forbidden'] is True and e['attempts_started'] == 1
    assert e['active_action'] is None and e['active_approval'] is None
    assert all(e[k] is False for k in c.AUTH)
before = json.loads((OUT/'POLICY_BEFORE_INIT.json').read_bytes())
assert before == {k:v for k,v in policy.items() if k not in ('k_read1_fv2up','k_read1_fv2rd')}
audit = json.loads((OUT/'READ_RESULT_AUDIT_V1.json').read_bytes())
assert audit['result_status'] == metrics['status']
assert audit['policy_sha256_after'] == c.sha(policy_path)
assert audit['true_authorization_switches_after'] == []
locked_at = c.utc()
c.new_json(OUT/'FINAL_LOCK_CHECK_V1.json', {
    'at_utc': locked_at, 'policy_sha256': c.sha(policy_path),
    'upload_status': 'PASS', 'read_status': metrics['status'],
    'attempts_per_action': 1, 'both_entries_all_locked': True,
    'non_target_entries_unchanged_from_before_init': True,
    'record_result_audit_sha256': c.sha(OUT/'READ_RESULT_AUDIT_V1.json')})
released_at = c.utc()
c.new_json(OUT/'HOLD_RELEASE_RECORD_V1.json', {
    'occupancy_window_id': 'k-read1-full-hold-20261103', 'status': 'RELEASED',
    'released_at_utc': released_at,
    'released_at_local': datetime.fromisoformat(released_at).astimezone(timezone(timedelta(hours=8))).isoformat(),
    'basis': 'User preauthorized release after registered PASS or missing-pose/D2-mismatch finding; both actions recorded and locked first.',
    'read_status': metrics['status'], 'policy_sha256': c.sha(policy_path),
    'final_lock_check_sha256': c.sha(OUT/'FINAL_LOCK_CHECK_V1.json'),
    'server_connection_performed': False})

def local(value):
    return datetime.fromisoformat(value).astimezone(timezone(timedelta(hours=8))).isoformat()

up = json.loads((OUT/'UPLOAD_ACCEPTANCE_V1.json').read_bytes())
us = up['summary']
rd = metrics
lines = [f'# 全量读取一 full_v2 / v4 执行与验收：{rd["status"]}', '',
    '合同 SF-OBS-BOUNDARY-20261026-v1。2026-11-03，范围仅用户批准的 upload/read 各一次。', '',
    '用户明确确认 d0b09 已收尾并解除 K 线互斥；原文保存在 USER_APPROVAL_VERBATIM_V1.md。Claude Opus5.5 / Anthropic / cross-family / 非fresh，交付复审PASS；回复SHA `d0a4f60ece7e885c9fb671062bbb056f6402bf7de26bb0e20c57b4ba43877648` 已核对。common v3 未绑定的non-blocking仅登记，未改代码。', '',
    '两动作分别按全锁init→独立无参数rasdial提权检查→open→唯一runner提权→先close→本地验收→record-result执行；两次VPN检查输出均含NEWSLAB442、exit0。不重试、不重连、不清理，不设置宽泛提权prefix。read在15:20之前启动。', '',
    '## 起止时间', '',
    '| 动作/时钟 | 开始 | 结束 |', '|---|---|---|',
    f'| upload 本机+08 | {local(us["local_started_at"])} | {local(us["local_finished_at"])} |',
    f'| upload 服务器原始UTC | {us["server_started_at"]} | {us["server_finished_at"]} |',
    f'| read 本机+08 | {local(rd["local_started_at"])} | {local(rd["local_finished_at"])} |',
    f'| read 服务器原始UTC | {rd["server_started_at"]} | {rd["server_finished_at"]} |', '',
    '服务器时间为远端控制程序的原始时钟，未用本机时间替代；已存时钟offset=-242秒。', '',
    '## 上传与读取验收', '',
    f'- upload=PASS，10/10文件逐个回读SHA匹配；payload {up["method"]["payload_size"]:,} B < 2MiB，stderr0B。',
    f'- read reader exit={rd["reader_exit"]}，最终状态={rd["status"]}。',
    f'- {rd["parent_count"]}父日志（{rd["roles"]}），{rd["unique_shards"]}唯一分片；D2/D4访问={rd["D2_shard_visits"]}/{rd["D4_shard_visits"]}，合计{rd["total_shard_visits"]}。',
    f'- D2时间线{rd["D2_timeline_frames"]:,}行，网格{rd["D2_grid_count"]:,}；certificate={rd["D2_certificate_status"]}，{rd["D2_parent_count"]}父、不匹配{rd["D2_mismatch_parent_count"]}父。',
    '- checker v2逐父核数量、一一映射、唯一偏移严格<150ms及实际anchor偏差严格<150ms；原报告/certificate/网格均未改。逐父偏移在D2_PARENT_ACCEPTANCE_V1.json，完整逐行映射在KR1/k_read1_fv2rd/ATTEMPT1/D2_CERTIFICATE_ACCEPTANCE.json。',
    f'- D4覆盖{rd["D4_parent_count"]}父，缺pose父={rd["D4_missing_parent_count"]}，缺行总数={rd["D4_missing_row_count"]}；逐父计数/非零时的lidar时间戳在D4_PARENT_COUNTS_V1.json。',
    f'- 回传报告{rd["report_bytes"]:,} B < {rd["report_cap_bytes"]:,} B（128MiB），SSH stdout {rd["stdout_bytes"]:,} B < 180MiB，stderr0B；远端SHA/大小、落盘SHA及gate再次复核通过。',
    f'- 报告SHA `{rd["report_sha256"]}`；D2验收SHA `{rd["acceptance_sha256"]}`。', '',
    '## 耗时（工程均摊口径）', '',
    f'reader实际墙钟 {rd["reader_seconds"]:.9f} 秒，上限4500秒；试跑按分片访问最大外推约1505秒、用户指定约3倍余量4500秒，仅为预算依据，不是完成保证。', '',
    f'- 每唯一分片均摊 {rd["amortized_seconds_per_unique_shard"]:.9f} 秒。',
    f'- 每次分片访问均摊 {rd["amortized_seconds_per_shard_visit"]:.9f} 秒。',
    f'- 每D2帧均摊 {rd["amortized_microseconds_per_D2_frame"]:.6f} 微秒。', '',
    '上述均摊分子包含D2+D4、导入和输出，远端没有记录独立逐分片/逐帧耗时，不能解释为每片或每帧的独立测量。', '',
    '## 门禁、policy与hold', '',
    '全部资源门槛保持原样：load1≤24、MemAvailable≥8GiB、hard PSI some/full≤10/5、放行≤2/1；30秒采样、连续两次通过、最多1800秒。原始样本保存在两动作stdout.bin，未删失败样本。', '',
    f'两动作attempts各1，结果已登记、授权开关全false，execution_forbidden=true；最终policy SHA `{c.sha(policy_path)}`。与init前相比非目标条目逐项一致，8个gate审计原样保留。', '',
    f'按用户预设条件，在record-result及全锁核对后，hold `k-read1-full-hold-20261103` 于 {local(released_at)} 释放，见HOLD_RELEASE_RECORD_V1.json。', '',
    '服务器只在 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_read1_20261102_full_v2` 写入指定文件；DB只读范围为spec指定extracted下3295片。D2只D0/V0，A仅D4缺行存在性；未读B/地图/mini/数组/真实排除文件，不用GPU，未触及另一主线路径。未运行读取二、K、A4或训练，未改合同/预注册/K规则/统计方法。', '',
    '本地准备曾有两次Python stdin源码编码解析失败，均发生在脚本执行前；改用纯ASCII源码后完成本地记账，不涉及gate重复操作或服务器重试。', '']
report_path = OUT/'FULL_READ1_EXECUTION_AND_ACCEPTANCE_REPORT_V1.md'
with report_path.open('x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(lines))
tracker = c.HANDOFF/'refine-logs/EXPERIMENT_TRACKER.md'
tracker_entry = f'\n- **2026-11-03 全量读取一 full_v2/v4 upload/read 各唯一一次执行，最终 {rd["status"]}，登记全锁后释放hold**：本机read {local(rd["local_started_at"])} 至 {local(rd["local_finished_at"])}；服务器原始UTC {rd["server_started_at"]} 至 {rd["server_finished_at"]}。upload10/10文件SHA通过，随后read仅spec的352父/3295分片，reader exit{rd["reader_exit"]}、wall {rd["reader_seconds"]:.6f}s；D2共{rd["D2_parent_count"]}父、{rd["D2_grid_count"]}网格与固定certificate={rd["D2_certificate_status"]}，逐父偏移/映射保留，原网格未改；D4全部{rd["D4_parent_count"]}父缺pose共{rd["D4_missing_row_count"]}行。报告{rd["report_bytes"]}B、SHA `{rd["report_sha256"]}`，回传及落盘SHA/大小一致、stderr0B。两动作各init/open/runner一次/先close/验收/record-result，真实policy最终SHA `{c.sha(policy_path)}`、全部授权开关false、非目标条目不变；hold `k-read1-full-hold-20261103` 于 {local(released_at)} 依用户条件释放。报告 `POST_20261102_K_READ1_EXEC_PREP_V1/FULL_V2_AUTHORIZED_20261103_ATTEMPT1/FULL_READ1_EXECUTION_AND_ACCEPTANCE_REPORT_V1.md` SHA `{c.sha(report_path)}`；原始证据 `KR1/k_read1_fv2up/ATTEMPT1` 和 `KR1/k_read1_fv2rd/ATTEMPT1`。无重试/清理/重连，不读B/数组/地图/排除文件、不用GPU，不运行读取二/K/A4/训练。\n'
with tracker.open('a', encoding='utf-8', newline='\n') as f:
    f.write(tracker_entry)
manifest = ['# 全量读取一 v4 执行 manifest', '', '本清单生成于最终登记、全锁及hold释放后；不包含清单自身。tracker/policy为本时刻快照SHA。', '', '| 文件 | 字节 | SHA-256 |', '|---|---:|---|']
paths = [p for p in OUT.iterdir() if p.is_file()]
for name in ('k_read1_fv2up','k_read1_fv2rd'):
    paths.extend(p for p in (BASE.parent/'KR1'/name/'ATTEMPT1').iterdir() if p.is_file())
paths.extend((tracker,policy_path))
for path in sorted(paths,key=str):
    manifest.append(f'| {path.as_posix()} | {path.stat().st_size} | `{c.sha(path)}` |')
manifest_path = OUT/'MANIFEST_FULL_READ1_EXECUTION_V1.md'
with manifest_path.open('x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(manifest)+'\n')
print(json.dumps({'status':rd['status'],'hold_released_at_local':local(released_at),'policy_sha256':c.sha(policy_path),'report_sha256':c.sha(report_path),'manifest_sha256':c.sha(manifest_path),'tracker_sha256':c.sha(tracker)},indent=2))
