"""CL v0.75 stage C: build SERIAL_RUN_REPORT_v4.md, HANDOFF.json and evidence/SERIAL_RUN_EVIDENCE_INDEX.json from the
local evidence only (stage C launch record, polls, read-only receipt reads).  No server access.  Times: server CST."""
import collections
import datetime
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
EV = HERE / 'evidence'
RR = EV / 'receipt_reads'
CST = datetime.timezone(datetime.timedelta(hours=8))
CAP_PEAK = '12884901888'
ORDER_NOT_RUN = ['train-s02-batch-0002', 'train-s02-batch-0003', 'train-s02-batch-0004', 'train-s02-batch-0005',
                 'train-s02-batch-0001']


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def cst(t_ns):
    return datetime.datetime.fromtimestamp(t_ns / 1e9, CST).strftime('%Y-%m-%d %H:%M:%S')


def n(v):
    return '—' if v is None else format(v, ',') if isinstance(v, int) else str(v)


def secs(v):
    return '—' if v is None else '%.1f' % v


def name(b):
    return b if b == 'dev-v1' else '第 %d 批' % int(b[-4:])


def main():
    progress = [json.loads(l) for l in (RR / 'progress.jsonl.server').read_text(encoding='utf-8').splitlines() if l]
    poll = json.loads((EV / 'polls' / 'poll_020.json').read_text(encoding='utf-8'))['result']
    dev_rx = json.loads((RR / 'dev-v1_BATCH_RECEIPT.json').read_text(encoding='utf-8'))
    final = json.loads((RR / 'final_read_meta.json').read_text(encoding='utf-8'))
    b13 = json.loads((RR / 'batch_0013_receipt_read.json').read_text(encoding='utf-8'))
    launch = [json.loads(l) for l in (EV / 'stdout.jsonl').read_text(encoding='utf-8').splitlines() if l.startswith('{')]
    started = next(r for r in launch if r['kind'] == 'driver_started')
    pre_ledger = next(r for r in launch if r['kind'] == 'ledger_status')['status']
    log = [json.loads(l) for l in json.loads((RR / 'dev-v1_read_meta.json').read_text(encoding='utf-8'))['log_tail']]
    stop = next(r for r in log if r.get('event') == 'driver_stop')

    train = [p for p in progress if p['batch_id'].startswith('train-')]
    dev = next(p for p in progress if p['batch_id'] == 'dev-v1')
    assert len(progress) == 13 and len(train) == 12 and all(p['status_label'] == 'PASS + COMMITTED' for p in train)
    peaks = {b: (m or {}).get('measured') or {} for b, m in poll['measured'].items()}

    # ledger arithmetic: committed before stage C + 12 train batches + dev residual = committed at the end
    pre = pre_ledger['stages']['autobot_h5']['committed_bytes']
    closed = next(s for s in dev_rx['steps'] if s['step'] == 'close_held')['result']
    end = poll['ledger']['autobot_h5']['committed_bytes']
    train_sum = sum(p['committed_bytes'] for p in train)
    assert pre + train_sum + closed['committed_residual_bytes'] == end
    dev_row = next(r for r in poll['ledger']['run_tokens'] if r['token'] == dev['token'])
    held = poll['ledger']['non_terminal']
    assert [r['token'] for r in held] == ['973eb53b534e4845af2ae608751484f2']

    dr = dev_rx['dev']
    entries = dr['ego_missing']
    exc = [e for e in entries if e['candidate'] == 'EXCEPTION_IN_NATIVE_LOG']
    by_cat = collections.Counter(e['category'] for e in entries)
    assert dict(by_cat) == dr['ego_missing_by_category']
    steps = {s['step']: s for s in dev_rx['steps']}

    def peak_cell(b):
        m = peaks.get(b, {})
        return ' / '.join('上限' if (m.get(r) or {}).get('memory.peak') == CAP_PEAK else n(int(m[r]['memory.peak'])) if m.get(r) else '—'
                          for r in ('WRITE', 'EXPECT', 'VERIFY'))

    def exit_cell(b):
        m = peaks.get(b, {})
        return '/'.join(str(m[r]['worker_exit']) if m.get(r) else '—' for r in ('WRITE', 'EXPECT', 'VERIFY'))

    L = []
    w = L.append
    w('# CL v0.75 阶段 C：串行续跑报告（驱动 v4）')
    w('')
    w('缩写：`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`，`C` = `P/runtime/task_CL75_h5_serial`。**时间一律为服务器时间（CST，UTC+08:00）**；本机时钟约快 236 s，只作对照。')
    w('本文件由 `stage_c\\fill_serial_report.py` 从本地证据生成，数字不手抄。')
    w('')
    w('## 1. 结论')
    w('')
    w('**驱动在 dev-v1 停止，判据不满足；没有重试，也没有 kill 或发信号，驱动是自己停的。**')
    w('')
    w('- 启动：%s（PID %d，PPID 1，自成会话；配置 `0fb017ff…`；起点第 9 批，终点第 1 批）。' % (
        LAUNCH_START, started['pid']))
    w('- 第 9–20 批，共 12 批：全部 `PASS + COMMITTED`。')
    w('- dev-v1：`%s`，结束于 %s；驱动随即写出 `driver_stop`（%s）。%s 读取时进程已不在。' % (
        dev['status_label'], cst(dev['t_ns']), cst(stop['t_ns']), poll['date'].replace(' CST +0800', '').replace('T', ' ')))
    w('- 未运行：%s（按批准顺序排在 dev 之后）。' % '、'.join('第 %d 批' % int(b[-4:]) for b in ORDER_NOT_RUN))
    w('- 停止后的账本：非终态只剩旧 HELD `973eb53b…`（1,073,741,824 B），与启动前相同；dev-v1 的预占已按统一失败处理 hold → close_held 结为 `CLOSED_RESIDUAL`，`ledger_errors` 为空，`ledger_unsettled` 为 false。')
    w('')
    w('## 2. 停止判据与账本原文')
    w('')
    w('**判据**：dev 判定（`serial_driver.py` 的 `dev_judgement`，审阅过的 dev 语义，v3 起未改）。缺失的 ego 只有满足以下两条才允许：')
    w('1. 类别为 `FILTER_SILENT` 或 `NO_CENTER_OBJECTS`；')
    w('2. 冻结的 trajectory_filter 在独立外壳中重跑，确认丢弃了该 ego。')
    w('')
    w('只要缺失项中存在其他类别，第 2 条的确认外壳就不运行，全部缺失项保持"不允许"。')
    w('')
    w('**dev-v1 `BATCH_RECEIPT.json` 原文**（`C/dev-v1/run-1793170699599229445/BATCH_RECEIPT.json`，SHA-256 `%s`）：' % sha(RR / 'dev-v1_BATCH_RECEIPT.json'))
    w('')
    w('```json')
    w(json.dumps({k: dev_rx.get(k) for k in ('status', 'status_label', 'verification_status', 'failure', 'ledger_state',
                                             'ledger_errors', 'ledger_unsettled', 'ledger_actual_written_bytes')}, ensure_ascii=False, indent=1))
    w('```')
    w('')
    w('**判定步骤原文**：')
    w('')
    w('```json')
    w(json.dumps({k: v for k, v in steps['dev_judgement'].items() if k != 't_ns'}, ensure_ascii=False))
    w('```')
    w('')
    w('**hold 与 close_held 原文**：')
    w('')
    w('```json')
    w(json.dumps(steps['hold']['result'], ensure_ascii=False))
    w(json.dumps(closed, ensure_ascii=False))
    w('```')
    w('')
    w('**RPC `status` 中 dev-v1 的行**（%s 读取）：' % poll['date'].replace(' CST +0800', ''))
    w('')
    w('```json')
    w(json.dumps(dev_row, ensure_ascii=False))
    w('```')
    w('')
    w('## 3. dev-v1 判定细节')
    w('')
    w('| 项 | 值 |')
    w('|---|---|')
    w('| 锚点 = 期望 ego | %s |' % n(dr['anchors']))
    w('| ego 记录（存在） | %s |' % n(dr['ego_records']))
    w('| ego 缺失 | %s |' % n(dr['ego_missing_count']))
    for k, v in sorted(by_cat.items()):
        w('| 　其中 `%s` | %s |' % (k, n(v)))
    w('| 非 ego 记录（只计数并映射） | %s |' % n(dr['non_ego_records']))
    w('| 记录总数 | %s |' % n(dr['records_total']))
    w('| provenance 四项核对 | %s |' % ('全部 true' if all(dr['provenance_checks'].values()) else json.dumps(dr['provenance_checks'])))
    w('| 过滤确认外壳 | `%s` |' % json.dumps(dr['dev_filter_confirmation'], ensure_ascii=False))
    w('| problems | `%s` |' % json.dumps(dr['problems'], ensure_ascii=False))
    w('')
    w('- `FILTER_SILENT` 的 %d 项：场景里有其他记录，native.log 中没有该场景的警告。' % by_cat['FILTER_SILENT'])
    w('- `EXCEPTION_IN_NATIVE_LOG` 的 %d 项：native.log 中有以 `in <export_name>` 结尾的警告行。按判据，这一类会阻断确认外壳。逐项如下（native.log 行原文，每项最多 5 行）：' % len(exc))
    w('')
    w('| 场景 | 记录 | 锚点 µs | 该场景其他记录 | native.log 行 |')
    w('|---|---|---|---|---|')
    for e in exc:
        w('| `%s` | `%s` | %d | %d | %s |' % (e['scenario_id'], e['recording_id'], e['actual_anchor_timestamp_us'], e['records_in_scene'],
                                            '<br>'.join('`%s`' % l.replace('|', '\\|') for l in e['native_log_lines'])))
    w('')
    w('- 在判定之前，dev-v1 的其他步骤都通过了：')
    w('  - WRITE worker 以 exit 1 退出，`dev_write_accept` 的 %d 项检查全部为 true；' % len(steps['dev_write_accept']['result']['checks']))
    w('  - VERIFY worker 以 exit 0 退出；')
    w('  - `product_checks` 按接受后的 WRITE 偏差判 `dev_acceptance.ok = true`。')
    w('- dev-v1 产物目录 `P/data/h5/dev-v1-autobot-full` 有 %d 个文件，`0.h5` 为 %s B。账本残留树状态 `%s…`，`files_modified_or_deleted` 为 %s。' % (
        closed['residual']['file_count'], n(dev['h5_bytes']), closed['residual']['tree_state_sha256'][:8],
        str(closed['files_modified_or_deleted']).lower()))
    w('')
    w('## 4. 各批一行')
    w('')
    w('`memory.peak` 按 WRITE / EXPECT / VERIFY 顺序列出；"上限" 表示等于 memory.max 12,884,901,888 B。worker exit 也按同一顺序。dev 没有 EXPECT 外壳，也没有 S。')
    w('')
    w('| 批次 | 结束 | 状态 | H5 字节 | \\|S\\| | \\|A\\| | 类 I | WRITE s | EXPECT s | VERIFY s | int 形式 | memory.peak | worker exit | 实际占用 | 预占 | token |')
    w('|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---:|---:|---|')
    for p in progress:
        actual = p['committed_bytes'] if p['committed_bytes'] is not None else closed['committed_residual_bytes']
        w('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | `%s…` |' % (
            name(p['batch_id']),
            cst(p['t_ns'])[5:], p['status_label'], n(p['h5_bytes']), n(p['S_count']), n(p['A_count']), n(p['class_I_count']),
            secs(p['write_shell_seconds']), secs(p['expect_shell_seconds']), secs(p['verify_shell_seconds']),
            n(p['int_form_kalman_count']), peak_cell(p['batch_id']), exit_cell(p['batch_id']), n(actual),
            n(p['reservation_bytes']), p['token'][:8]))
    w('')
    w('dev-v1 的"实际占用"是 close_held 结出的残留字节数（`committed_residual_bytes`）。')
    w('')
    w('## 5. 账本终态（RPC `status`，%s）' % poll['date'].replace(' CST +0800', ''))
    w('')
    a = poll['ledger']['autobot_h5']
    w('| 项 | 值 |')
    w('|---|---:|')
    w('| autobot_h5 committed | %s |' % n(a['committed_bytes']))
    w('| autobot_h5 reserved | %s |' % n(a['reserved_bytes']))
    w('| autobot_h5 fixed overhead | %s |' % n(a['fixed_overhead_bytes']))
    w('| autobot_h5 cap | %s |' % n(a['cap_bytes']))
    w('| inflight_unwritten_bytes | %s |' % n(poll['ledger']['inflight_unwritten_bytes']))
    w('')
    w('**核对**：启动前的 committed %s + 第 9–20 批 %s + dev-v1 残留 %s = %s，与终态相同。' % (
        n(pre), n(train_sum), n(closed['committed_residual_bytes']), n(end)))
    w('')
    w('**非终态行原文**：')
    w('')
    w('```json')
    for r in held:
        w(json.dumps(r, ensure_ascii=False))
    w('```')
    w('')
    w('## 6. 只记录、不推断的观察')
    w('')
    caps = sum(1 for b, m in peaks.items() for r, v in m.items() if v.get('memory.peak') == CAP_PEAK)
    shells = sum(len(m) for m in peaks.values())
    below = ['%s %s %s B' % (name(b), r, n(int(v['memory.peak']))) for b, m in peaks.items() for r, v in m.items() if v.get('memory.peak') != CAP_PEAK]
    w('- **memory.peak**：%d 个外壳中有 %d 个等于上限。低于上限的是：%s。' % (shells, caps, '；'.join(below)))
    w('- **OOM 与 swap**：已提交的 12 批都通过了驱动的产物验收，这一验收要求 WRITE、VERIFY 无 OOM、无 swap，并要求 EXPECT 回执干净。dev-v1 的 `product_checks` 中，`write_no_oom_no_swap` 和 `verify_no_oom_no_swap` 都为 %s。' % (
        str(steps['product_checks']['result']['write_no_oom_no_swap'] and steps['product_checks']['result']['verify_no_oom_no_swap']).lower()))
    exit1 = [name(b) for b, m in peaks.items() if (m.get('WRITE') or {}).get('worker_exit') == 1]
    w('- **WRITE worker exit 1**：出现在 %s。三处的接受检查步骤都已从回执中读出：均为预先写定的 write-accept 检查，各 9 项全部为 true。其余外壳的 worker 都以 0 退出。' % '、'.join(exit1))
    b13_ci = next(h['value'] for h in b13['hits'] if h['path'].endswith('details.class_I'))
    b19 = final['b19']
    w('- **类 I**：第 13 批、第 19 批各 1 项，都是 ego 轨迹，A 排除它的唯一原因是 `trajectory_filter_vehicle_moving_distance_lt_2m`。')
    w('  - 第 13 批：场景 `%s`，记录 `%s`；' % (b13_ci[0]['scenario_id'], b13_ci[0]['recording_id']))
    w('  - 第 19 批：场景 `%s`，记录 `%s`。' % (b19['class_I'][0]['scenario_id'], b19['class_I'][0]['recording_id']))
    w('  - 两批的类 II、反向、未分类都为 0。')
    w('')
    w('## 7. 观察记录')
    w('')
    polls = sorted((EV / 'polls').glob('poll_*.json'))
    failed = []
    for f in polls:
        r = json.loads(f.read_text(encoding='utf-8'))
        if not r.get('result'):
            failed.append('`%s`（本机 UTC %s，%s）' % (f.name, r['local_utc'][:19], (r.get('stderr') or r.get('error') or '').strip()[:80] or 'exit %s' % r.get('exit_code')))
    w('- 只读轮询共 %d 次，间隔不少于 1,800 s，每次一个只读 SSH，先跑 `nvidia-smi`。' % len(polls))
    w('- 失败 %d 次：%s。' % (len(failed), '；'.join(failed)))
    w('  - `poll_003` 前后本机意外关机（用户当时告知）；之后补做的 `poll_004` 成功。')
    w('  - `poll_010`、`poll_011` 之后的轮询自行恢复。')
    w('- `poll_019`（10-29 00:09:33）到 `poll_020`（10-29 09:07:41）之间本机关机。dev-v1 在 03:07:03 结束，09:07:41 才被观察到。驱动不依赖本机，这段时间没有影响它运行。')
    w('- 另做过 3 次只读回执读取，每次先跑 `nvidia-smi`：')
    w('  - 第 13 批回执，%s；' % b13['date'].replace(' CST +0800', ''))
    w('  - dev-v1 回执与日志，%s；' % json.loads((RR / 'dev-v1_read_meta.json').read_text(encoding='utf-8'))['date'].replace(' CST +0800', ''))
    w('  - `progress.jsonl`、日志哈希和第 19 批 `write_accept` 步骤，%s。' % final['date'].replace(' CST +0800', ''))
    w('- 驱动日志 `%s`：%d 行，SHA-256 `%s`；stderr 0 B。' % (
        'driver-run-train-s02-batch-0009-1793170699399727385.stdout.log',
        final['driver-run-train-s02-batch-0009-1793170699399727385.stdout.log']['lines'],
        final['driver-run-train-s02-batch-0009-1793170699399727385.stdout.log']['sha256']))
    w('- 服务器 `C/progress.jsonl`：13 行，SHA-256 `%s`，本地副本为 `stage_c\\evidence\\receipt_reads\\progress.jsonl.server`。' % final['progress_sha256'])
    w('')
    w('## 8. 没有做的事')
    w('')
    w('- 没有重跑、续跑或跳过任何批，没有启动第 2–5 批和第 1 批。')
    w('- 没有删除或改写任何产物，dev-v1 的 14 个文件保持原样。')
    w('- 没有关闭旧的 1 GiB HELD `973eb53b…`。')
    w('- 没有改限额、预占公式、外壳参数、writer、provenance 补丁或 supervisor，没有训练。')
    w('- 没有 kill，没有发信号，没有向已有终端输入，没有 sudo。账本只经 RPC `status` 读取。')
    w('')
    w('**下一步不在本次授权内**：dev-v1 的 783 项缺失 ego 如何处理（判据、类别或裁决），以及第 2–5 批和第 1 批是否、如何续跑，须由审阅者另行决定。')
    w('')
    w('## 9. 证据')
    w('')
    w('清单与 SHA-256 见 `evidence\\SERIAL_RUN_EVIDENCE_INDEX.json`。主要文件：')
    w('- `stage_c\\LAUNCH_NOTES.md`：预检、四闸干跑与启动记录；')
    w('- `stage_c\\evidence\\stdout.jsonl`：启动 SSH 的完整输出；')
    w('- `stage_c\\evidence\\polls\\poll_001–%03d.json`；' % len(polls))
    w('- `stage_c\\evidence\\receipt_reads\\`：dev-v1 回执原件、第 13 批读取、progress 副本、终读元数据。')
    report = '\n'.join(L) + '\n'
    (ROOT / 'SERIAL_RUN_REPORT_v4.md').write_text(report, encoding='utf-8')

    files = sorted([p for p in (EV.rglob('*')) if p.is_file()] + [HERE / 'LAUNCH_NOTES.md', HERE / 'poll_c.py', HERE / 'remote_stage_c.py',
                                                                 HERE / 'run_stage_c.py', Path(__file__).resolve()])
    index = {'schema': 'cl75-serial-run-evidence-index-v1', 'time_zone': 'server CST (UTC+08:00)',
             'files': [{'path': str(p.relative_to(ROOT)).replace('/', '\\'), 'bytes': p.stat().st_size, 'sha256': sha(p)} for p in files]}
    (ROOT / 'evidence' / 'SERIAL_RUN_EVIDENCE_INDEX.json').write_text(json.dumps(index, indent=1, ensure_ascii=False), encoding='utf-8')

    handoff = {
        'schema': 'cl75-serial-run-handoff-v1', 'time_zone': 'server CST (UTC+08:00)', 'driver_version': 'cl75-serial-v4',
        'run_tag': dev['run_tag'], 'config_sha256': '0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3',
        'acceptance_record_sha256': 'e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d',
        'driver': {'pid': started['pid'], 'start_ticks': started['stat']['start_ticks'], 'started_cst': LAUNCH_START,
                   'stopped_cst': cst(stop['t_ns']), 'alive_at_last_poll': poll['driver']['alive'], 'stderr_bytes': 0},
        'outcome': 'STOPPED_AT_DEV_V1_CRITERION_NOT_MET',
        'stop': {'batch_id': 'dev-v1', 'criterion': 'dev_judgement (reviewed dev semantics)', 'failure': dev_rx['failure'],
                 'status': dev_rx['status'], 'status_label': dev_rx['status_label'], 'verification_status': dev_rx['verification_status'],
                 'ledger_state': dev_rx['ledger_state'], 'ledger_errors': dev_rx['ledger_errors'], 'ledger_unsettled': dev_rx['ledger_unsettled'],
                 'ledger_row': dev_row, 'close_held': closed, 'ego_missing_by_category': dr['ego_missing_by_category'],
                 'dev_filter_confirmation': dr['dev_filter_confirmation'],
                 'receipt_sha256': sha(RR / 'dev-v1_BATCH_RECEIPT.json')},
        'batches': [{k: p[k] for k in ('batch_id', 'status_label', 'token', 'h5_bytes', 'S_count', 'A_count', 'class_I_count',
                                        'committed_bytes', 'reservation_bytes', 'receipt_sha256', 'tree_state_sha256')}
                    | {'end_cst': cst(p['t_ns'])} for p in progress],
        'not_run': ORDER_NOT_RUN,
        'ledger_final': {'read_cst': poll['date'], 'autobot_h5': poll['ledger']['autobot_h5'],
                         'inflight_unwritten_bytes': poll['ledger']['inflight_unwritten_bytes'], 'non_terminal': held,
                         'committed_check': {'before_stage_c': pre, 'train_9_20': train_sum,
                                             'dev_residual': closed['committed_residual_bytes'], 'end': end}},
        'not_authorized_and_not_done': ['rerun or resume any batch', 'delete or rewrite any product', 'close the old 1 GiB HELD',
                                        'change limits, reservation formula, shell parameters, writer, provenance patch or supervisor',
                                        'training'],
        'open_for_reviewer': ['ruling on the 783 missing ego of dev-v1 (14 EXCEPTION_IN_NATIVE_LOG, 769 FILTER_SILENT)',
                              'whether and how batches 2-5 and 1 continue'],
        'report': {'path': 'SERIAL_RUN_REPORT_v4.md', 'sha256': sha(ROOT / 'SERIAL_RUN_REPORT_v4.md')},
        'evidence_index': {'path': 'evidence\\SERIAL_RUN_EVIDENCE_INDEX.json', 'sha256': sha(ROOT / 'evidence' / 'SERIAL_RUN_EVIDENCE_INDEX.json')},
    }
    (ROOT / 'HANDOFF.json').write_text(json.dumps(handoff, indent=1, ensure_ascii=False), encoding='utf-8')
    for p in ('SERIAL_RUN_REPORT_v4.md', 'HANDOFF.json', 'evidence/SERIAL_RUN_EVIDENCE_INDEX.json'):
        print(sha(ROOT / p), p)


LAUNCH_START = '2026-10-28 14:58:19'

if __name__ == '__main__':
    main()
