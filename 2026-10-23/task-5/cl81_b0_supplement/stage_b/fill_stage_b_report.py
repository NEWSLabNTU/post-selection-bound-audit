"""Fills cl81_b0_supplement/STAGE_B_REPORT.md from stage_b/evidence (the one stage B SSH).  Numbers are read from
the evidence files, not copied by hand.  Asserts the cross-checks the report states: unpacked files = server SHAs;
records' bound SHAs = the collected files; register lines = the server records.  Handles every stop point (preflight,
deploy, deploy verification, tool exit 1 / 4 / other, timeout)."""
import datetime
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
B0 = HERE.parent
T5 = B0.parent
EV = HERE / 'evidence'
SUP = EV / 'files' / 'supplement'
REPORT = B0 / 'STAGE_B_REPORT.md'
REGISTER = T5 / 'cl74_contract_revision/SUPPLEMENT_LEDGER.jsonl'
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
CST = datetime.timezone(datetime.timedelta(hours=8))
NAMES = {'train-s02-batch-0006': '第 6 批 r2', 'train-s02-batch-0007': '第 7 批'}


def sha_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def cst(t_ns, ms=True):
    if not isinstance(t_ns, int):
        return '—'
    d = datetime.datetime.fromtimestamp(t_ns / 1e9, tz=CST)
    return d.strftime('%Y-%m-%d %H:%M:%S') + ('.%03d' % (d.microsecond // 1000) if ms else '')


def short(p):
    return p.replace(P, 'P') if isinstance(p, str) else p


def n(x):
    return format(x, ',') if isinstance(x, int) and not isinstance(x, bool) else ('—' if x is None else str(x))


def yes(b):
    return '过' if b is True else ('**不过**' if b is False else '—')


def code(obj, limit=None):
    text = json.dumps(obj, indent=1, ensure_ascii=False, sort_keys=True, default=str)
    if limit and len(text) > limit:
        text = text[:limit] + '\n…（截断，全文见证据文件）'
    assert '```' not in text
    return ['```json', text, '```']


def events(path):
    out = []
    if path and Path(path).is_file():
        for line in Path(path).read_text(encoding='utf-8', errors='replace').splitlines():
            if line.startswith('{'):
                try:
                    out.append(json.loads(line))
                except ValueError:
                    pass
    return out


def load(p):
    try:
        return json.loads(Path(p).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None


def batch_section(b, R, lines):
    token, bid = b['token'], b['batch_id']
    name = NAMES.get(bid, bid)
    tdir = SUP / token
    runs = sorted(p for p in tdir.glob('run-[0-9]*') if p.is_dir()) if tdir.is_dir() else []
    rec_path = SUP / ('SUPPLEMENT_%s.json' % token)
    rec = load(rec_path)
    lines += ['', '### %s（token `%s`）' % (name, token), '']
    if not runs:
        lines.append('未启动：控制目录中没有该 token 的 run 目录（原因见 §4）。')
        return None
    if len(runs) != 1:
        lines.append('**run 目录不止一个：%s**' % [r.name for r in runs])
    rd = runs[-1]
    rep = load(rd / 'SUPPLEMENT_RUN_REPORT.json') or {}
    es = load(rd / 'expected_set.json')
    rx = load(rd / 'supervisor_receipt_supp_expect.json')
    fields = '，'.join('`%s` = `%s`' % (k, rep[k]) for k in ('outcome', 'result', 'record_status') if rep.get(k) is not None)
    lines.append('run 目录 `C/supplement/%s/%s/`；run 报告 %s；步骤 `%s`。' % (token, rd.name, fields, ' → '.join(rep.get('steps') or [])))
    la = rep.get('layer_a') or {}
    lines += ['', '**(a) 文件层**：问题 %s；产物进程引用（B-0）%s。' % (la.get('problems') or '无', la.get('product_references')
                                                              if la.get('product_references') else '无（空列表）')]
    c = rep.get('checks') or {}
    if not c:
        return rec
    c1 = c.get('c1') or {}
    c4, c5, c6, c7 = c.get('c4') or {}, c.get('c5') or {}, c.get('c6') or {}, c.get('c7') or {}
    c2, c3 = c.get('c2') or {}, c.get('c3') or {}
    lines += ['', '| 检查 | 结果 | 要点 |', '|---|---|---|',
              '| (c1) 身份与顺序 | %s | 外壳 %s；EXPECT_INVALID %s；四时间点顺序 %s；S 绑定 12 项全真 %s |'
              % (yes(c1.get('ok')), json.dumps(c1.get('shell'), ensure_ascii=False), c1.get('expect_invalid') or '无',
                 yes((c1.get('order') or {}).get('ok')), yes(all((c1.get('s_binding') or {}).values()) if c1.get('s_binding') else None)),
              '| (c2) 成员一致 | %s | 重算 MEMBERSHIP_MISMATCH %s，报告值 %s |' % (yes(c2.get('ok')), n(c2.get('mismatch_count_recomputed')), n(c2.get('mismatch_count_reported'))),
              '| (c3) 数值 §3.4(ii) | %s | 超出规则 %s；比较 track %s |' % (yes(c3.get('ok')), n(c3.get('out_of_rule_count')), n(c3.get('tracks_compared'))),
              '| (c4) H 对 A | %s | H∖A %s，A∖H %s，重复 %s，未映射 %s；|A| %s，|H| %s；v3 checker_plan 的 A SHA `%s` = 配置 `%s` |'
              % (yes(c4.get('ok')), n(c4.get('H_minus_A')), n(c4.get('A_minus_H')), n(c4.get('duplicates')), n(c4.get('unmapped')),
                 n(c4.get('A_count')), n(c4.get('H_count')), (c4.get('v3_checker_plan_a_sha256') or '—')[:8] + '…', (c4.get('a_file_sha256') or '—')[:8] + '…'),
              '| (c5) H 对 S | %s（只登记） | 缺 S∖H %s，多 H∖S %s，重复 %s，未映射 %s；|S| %s；checker 返回码 %s，status %s |'
              % (yes(c5.get('ok')), n(c5.get('missing')), n(c5.get('extra')), n(c5.get('duplicates')), n(c5.get('unmapped')),
                 n(c5.get('S_count')), c5.get('checker_returncode'), c5.get('checker_status')),
              '| (c6) D = S △ A 归类 | 只登记 | %s；|S| %s，|A| %s |' % (json.dumps(c6.get('counts'), ensure_ascii=False), n(c6.get('S_count')), n(c6.get('A_count'))),
              '| (c7) 收尾身份 | %s | identity_after = identity_before，tree_state = 配置值 |' % yes(c7.get('ok'))]
    ib, ia = c7.get('identity_before') or {}, c7.get('identity_after') or {}
    lines += ['', '**identity_before / identity_after**', '',
              '| 项 | before | after |', '|---|---|---|',
              '| `0.h5` SHA-256 | `%s` | `%s` |' % (ib.get('h5_sha256'), ia.get('h5_sha256')),
              '| `provenance.jsonl` SHA-256 | `%s` | `%s` |' % (ib.get('provenance_sha256'), ia.get('provenance_sha256')),
              '| tree_state_sha256 | `%s` | `%s` |' % ((ib.get('tree_state') or {}).get('tree_state_sha256'), (ia.get('tree_state') or {}).get('tree_state_sha256')),
              '| 文件数 / 逻辑字节 / 占用字节 | %s / %s / %s | %s / %s / %s |' % tuple(n((x.get('tree_state') or {}).get(k)) for x in (ib, ia) for k in ('file_count', 'logical_file_bytes', 'actual_allocated_bytes'))]
    if es:
        recount = len([a for a in es.get('anchors') or [] if set(a['s_ids']) != set(a['erecalc_ids'])])
        erecalc = sum(len(a['erecalc_ids']) for a in es.get('anchors') or [])
        num = es.get('numeric') or {}
        lines += ['', '**计数**：S %s 个三元组（%s 个锚点）；E_recalc 三元组合计 %s（与 E_stored 不同的锚点 %s）；A %s；H %s；场景 manifest %s / 读取 %s / 失败 %s；预处理错误 stored %s、recalc %s；`stored_summary_untouched` %s。'
                  % (n((es.get('S') or {}).get('triples')), n((es.get('S') or {}).get('anchors')), n(erecalc), n(recount), n(c4.get('A_count')),
                     n(c4.get('H_count')), n((es.get('scenes') or {}).get('manifest')), n((es.get('scenes') or {}).get('read')),
                     len((es.get('scenes') or {}).get('failures') or []), len((es.get('preprocess_errors') or {}).get('stored') or []),
                     len((es.get('preprocess_errors') or {}).get('recalc') or []), (es.get('stored_summary_untouched') or {}).get('ok')),
                  '', '**§3.4(ii) 统计**：比较 track %s；各字段出现次数 %s；超出规则 %s；track 集合不一致 %s；容差内差异 %s；容差规则 `%s`。'
                  % (n(num.get('tracks_compared')), json.dumps(num.get('fields_seen'), ensure_ascii=False), n(num.get('out_of_rule_count')),
                     len(num.get('track_set_mismatches') or []), json.dumps(num.get('within_tolerance'), ensure_ascii=False),
                     (es.get('tolerance') or {}).get('rule'))]
        o, tm = es.get('order') or {}, es.get('timing') or {}
        lines += ['', '**四个时间点**（服务器时钟 CST）：S 扫描完成 %s；S 输入写定并绑定 %s；checker 启动 %s；checker 结束 %s。worker 自报：imports %s s，扫描 %s s，绑定 %s s，checker %s s，合计 %s s；`ru_maxrss` 自身 %s KiB，子进程 %s KiB。'
                  % (cst(o.get('s_scan_done_unix_ns')), cst(o.get('s_inputs_bound_unix_ns')), cst(o.get('checker_started_unix_ns')),
                     cst(o.get('checker_ended_unix_ns')), tm.get('imports_seconds'), tm.get('scan_seconds'), tm.get('bind_seconds'),
                     tm.get('checker_seconds'), tm.get('total_seconds'), n(tm.get('ru_maxrss_kib_self')), n(tm.get('ru_maxrss_kib_children')))]
        chk = es.get('checker') or {}
        lines += ['', '**checker（内部）**：返回码 %s，`stdout_json.status` %s。checker 的非成功返回只作为 (c5) 的登记值，不是顶层工具的执行状态（附言 §2 第 2 句）。'
                  % (chk.get('returncode'), ((chk.get('stdout_json') or {}).get('status')))]
    if rx:
        ru = rx.get('worker_rusage') or {}
        fin = rx.get('cgroup_final') or {}
        ev_ = dict(l.split() for l in str(fin.get('memory.events', '')).splitlines() if l)
        wall = (rx['worker_end_unix_ns'] - rx['worker_start_unix_ns']) / 1e9 if rx.get('worker_end_unix_ns') and rx.get('worker_start_unix_ns') else None
        shell = (rx['finished_unix_ns'] - rx['started_unix_ns']) / 1e9 if rx.get('finished_unix_ns') and rx.get('started_unix_ns') else None
        lines += ['', '**SUPP_EXPECT 外壳回执** `supervisor_receipt_supp_expect.json`：', '',
                  '| 项 | 值 |', '|---|---|',
                  '| status / worker_exit | `%s` / %s |' % (rx.get('status'), rx.get('worker_exit')),
                  '| worker 墙钟（外壳） | %.3f s（%.3f s） |' % (wall or 0, shell or 0),
                  '| worker `ru_maxrss` | %s KiB |' % n(ru.get('ru_maxrss_kib')),
                  '| worker 用户 / 系统 CPU | %s s / %s s |' % (ru.get('ru_utime_s'), ru.get('ru_stime_s')),
                  '| cgroup `memory.max` / `memory.peak` | %s / %s |' % ((rx.get('cgroup_limits') or {}).get('memory.max'), fin.get('memory.peak')),
                  '| 采样 `memory.current` 最大值 | %s（%s 次采样） |' % (n((rx.get('sampled') or {}).get('memory.current_max')), n((rx.get('sampled') or {}).get('samples'))),
                  '| `memory.events` | max %s，oom %s，oom_kill %s |' % (ev_.get('max'), ev_.get('oom'), ev_.get('oom_kill')),
                  '| swap current / peak / 采样最大 | %s / %s / %s |' % (fin.get('memory.swap.current'), fin.get('memory.swap.peak'), (rx.get('sampled') or {}).get('memory.swap.current_max')),
                  '| `pids.peak` | %s |' % fin.get('pids.peak'),
                  '| Landlock 可写规则 | %s |' % ', '.join('`%s`' % short(r['path']) for r in (rx.get('landlock') or {}).get('rules') or []),
                  '| worker stderr | %s B，`%s`（原文在回执 `worker_stderr.tail`） |' % (n((rx.get('worker_stderr') or {}).get('bytes')), (rx.get('worker_stderr') or {}).get('sha256'))]
        if str(fin.get('memory.peak')) == str((rx.get('cgroup_limits') or {}).get('memory.max')):
            lines += ['', '观察，只登记，不作推断：cgroup `memory.peak` 等于 `memory.max`，`memory.events` 的 `max` 计数 %s；oom 与 oom_kill 为 0，swap 为 0，回执判为 clean，worker 正常退出（与 B-3 的 ACCEPT_EXPECT 同型）。worker `ru_maxrss` 约 %s KiB，与 cgroup 峰值之差由什么构成，本次未测，**无法判断**。'
                      % (ev_.get('max'), n(ru.get('ru_maxrss_kib')))]
    if c6.get('details'):
        d = c6['details']
        lines += ['', '**D 归类明细计数**：%s。' % ', '.join('%s %d' % (k, len(v)) for k, v in sorted(d.items()) if isinstance(v, list))]
    if rec:
        smh = rec.get('S_minus_H') or []
        lines += ['', '**映射结果：`%s`**；理由 %s。' % (rec.get('result'), rec.get('result_reasons') or '无')]
        if smh:
            lines += ['', '**S ∖ H 逐条**（`s_moving_distance` 为 null：不是已核数值，见 §9 未决项 2）', '',
                      '| # | 锚点（recording_id, timestamp_us） | scenario_id | track_id | A 排除原因 | A 侧位移 m | S 侧 moving_distance |', '|---:|---|---|---|---|---:|---|']
            for i, x in enumerate(smh, 1):
                lines.append('| %d | `%s`, %s | `%s` | `%s` | %s | %s | %s |' % (i, x['recording_id'], x['actual_anchor_timestamp_us'], x['scenario_id'],
                                                                         x['track_id'], x.get('a_exclusion_reasons'), x.get('a_moving_distance_m'), x.get('s_moving_distance')))
        es_sha = sha_file(rd / 'expected_set.json') if (rd / 'expected_set.json').is_file() else None
        assert rec.get('expected_set_sha256') == es_sha and sha_file(rec_path) == rep.get('record_sha256')
        lines += ['', 'SUPPLEMENT 记录 `C/supplement/SUPPLEMENT_%s.json`：%s B，SHA-256 `%s`（= run 报告 `record_sha256`；记录内 `expected_set_sha256` = 收回的 `expected_set.json` `%s…`，生成脚本断言）。全文：'
                  % (token, n(rec_path.stat().st_size), sha_file(rec_path), es_sha[:8]), '']
        text = rec_path.read_text(encoding='utf-8')
        assert '```' not in text
        lines += ['```json', text.rstrip('\n'), '```']
    return rec


def timing_rows(R, payload, tool_events):
    """Per batch: run start (run tag), shell start / end, record mtime (server)."""
    files = {f['path']: f for f in (R.get('control_files') or {}).get('files') or []}
    sup = payload['control_dir'] + '/supplement'
    shells = {}
    for e in tool_events:
        if e.get('event') in ('shell_start', 'shell_end'):
            shells.setdefault(e['batch_id'], {})[e['event']] = e['t_ns']
    out = ['| 批 | run 开始（run 标签） | 外壳开始 | 外壳结束 | 记录写出（mtime） | 外壳前 | 外壳 | 外壳后 | 合计 |', '|---|---|---|---|---|---:|---:|---:|---:|']
    for b in payload['batches']:
        runs = sorted(int(Path(p).parent.name[4:]) for p in files if p.startswith('%s/%s/run-' % (sup, b['token'])) and Path(p).parent.name[4:].isdigit())
        rec = files.get('%s/SUPPLEMENT_%s.json' % (sup, b['token']))
        t0, s = (runs[0] if runs else None), shells.get(b['batch_id'], {})
        t3 = rec['mtime_ns'] if rec else None
        dur = lambda a, z: '%.0f s' % ((z - a) / 1e9) if isinstance(a, int) and isinstance(z, int) else '—'
        out.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (NAMES.get(b['batch_id'], b['batch_id']), cst(t0), cst(s.get('shell_start')),
                                                                cst(s.get('shell_end')), cst(t3), dur(t0, s.get('shell_start')),
                                                                dur(s.get('shell_start'), s.get('shell_end')), dur(s.get('shell_end'), t3), dur(t0, t3)))
    return out


def main():
    rows = events(EV / 'stdout.jsonl')
    R = {}
    for r in rows:
        R.setdefault(r['kind'], r)
    exit_ = load(EV / 'SSH_EXIT.json') or {}
    payload = load(EV / 'PAYLOAD.json') or {}
    local_rows = load(EV / 'LOCAL_CHECKS.json') or []
    pf = R.get('preflight') or {}
    info = pf.get('info') or {}
    dv = R.get('deploy_verified') or {}
    started, exited, ws, done = R.get('supplement_started') or {}, R.get('supplement_exited') or {}, R.get('write_scope') or {}, R.get('done') or {}
    launcher = Path(started['logdir'].replace(payload['control_dir'] + '/supplement', str(SUP))) if started.get('logdir') else None
    tool_events = events(launcher / 'tool.stdout.log') if launcher else []
    tool_stderr = (launcher / 'tool.stderr.log').read_text(encoding='utf-8', errors='replace') if launcher and (launcher / 'tool.stderr.log').is_file() else None
    for u in exit_.get('unpacked') or []:
        if u.get('local'):
            assert sha_file(u['local']) == u['sha256'], u
    rc = exited.get('returncode')
    stop_ev = next((e for e in tool_events if e.get('event') == 'supplement_stop'), None)
    end_ev = next((e for e in tool_events if e.get('event') == 'supplement_end'), None)
    if rc == 0:
        rc_class = '0：两批均映射完成（非 BLOCKED）'
    elif rc == 1 and stop_ev:
        rc_class = '1：工具内部 BLOCKED（`supplement_stop` 事件，results %s）' % json.dumps(stop_ev.get('results'), ensure_ascii=False)
    elif rc == 4:
        rc_class = '4：BLOCKED_PRODUCT_REFERENCED（B-0）'
    elif rc is None:
        rc_class = '无：工具未启动或未在等待时限内退出'
    else:
        rc_class = '%s：**执行错误**（无 `supplement_stop` / `supplement_end` 事件；未被既有接受路径覆盖）' % rc

    L = ['# CL v0.76.2 阶段 B 报告（B-0 版本 fa3c6266）：第 6 批 r2 → 第 7 批补证', '',
         '缩写：`P` = `%s`，`C` = `P/runtime/task_CL75_h5_serial`（控制目录），`T5` = `D:\\Codex\\2026-10-23\\task-5`。时间一律为**服务器时钟 CST（UTC+08:00）**，由服务器 `t_ns` 换算；本机时钟只作对照。' % P,
         '本文件由 `cl81_b0_supplement\\stage_b\\fill_stage_b_report.py` 从本地证据生成，数字不手抄。', '',
         '## 0. 结论', '']
    results = {}
    for b in payload.get('batches') or []:
        rec = load(SUP / ('SUPPLEMENT_%s.json' % b['token']))
        results[b['batch_id']] = rec.get('result') if rec else None
    L += ['- SSH：1 次（`attempt_%02d`，退出码 %s）；服务器开始 %s，结束 %s。' % (exit_.get('attempt', 0), exit_.get('exit_code'),
                                                                     cst((R.get('server_clock') or {}).get('time_ns'), False), cst((R.get('server_clock_end') or {}).get('time_ns'), False)),
          '- 部署前检查：%s。' % ('通过' if pf.get('ok') else '**未通过，停止**：%s' % pf.get('problems')),
          '- 部署：%s；部署后逐文件 `sha256sum` 核验：%s。' % ('完成 %d 个文件（16 文件 + 配置）' % len((R.get('deployed') or {}).get('files') or []) if R.get('deployed') else ('**失败**' if R.get('deploy_failed') else '未进行'),
                                                       '17/17 一致' if dv.get('ok') else ('**不符，停止**' if dv else '未进行')),
          '- 顶层工具退出码 %s。' % rc_class]
    for bid, res in results.items():
        L.append('- %s：%s。' % (NAMES.get(bid, bid), ('**%s**' % res) if res else '无 SUPPLEMENT 记录'))
    L += ['- 写入范围核对：%s。' % (yes(ws.get('ok')) if ws else '未进行'),
          '- CONSISTENT 表示补证一致；DIFFERENCES_REGISTERED 才表示差异已解释、待裁定。两者都**不**自动完成训练集冻结，本报告不含任何冻结裁定。', '']

    L += ['## 1. 提示、附言与实际部署文件的绑定关系', '',
          '| 文件 | 角色 | SHA-256（本机实算） | 期望 | 一致 |', '|---|---|---|---|---|']
    for r in local_rows[:3]:
        L.append('| `%s` | 提示 / 附言 | `%s` | `%s` | %s |' % (r['file'].replace(str(T5), 'T5'), r['sha256'], r['want'], r['ok']))
    L += ['', '- 批准附言含粘贴行「批准 CL v0.76.2 阶段 B（B-0 版本 fa3c6266）」（运行器断言）。附言中用户原文的三句执行解释在本次的落实：',
          '  1. 16 文件的比对值只取 `PAYLOAD_MANIFEST_B0.json`（`%s`）中的完整 SHA；`CL81_REPORT.md` §4.3 的缩写未作比对值（本机、远端两处比对均用全 SHA，见下表与 §3）。' % payload.get('manifest_sha256'),
          '  2. 内部 checker 的非成功返回与顶层工具／外壳的执行状态分开记录：checker 返回码只进 (c5)；顶层按 §4 的退出码语义判；未新增接受路径。',
          '  3. 部署阶段只写新代码目录（16 文件 + 配置）；执行阶段工具的写域为控制目录 `supplement/`（外壳写域仅 `supplement/<token>/run-*`）。', '',
          '**部署集**（服务器目录 `P/code/task_CL76_supplement_v1/`；配置放在同一目录，`P/code/task_CL76_supplement_v1/SUPPLEMENT_CONFIG_v1_B0.json`）', '',
          '| 文件 | 清单完整 SHA-256（比对依据） | 本机暂存件 | 远端 `sha256sum` | 远端 mode |', '|---|---|---|---|---|']
    dv_rows = {r['file']: r for r in dv.get('rows') or []}
    loc = {r['file'].split('deploy/task_CL76_supplement_v1/')[-1]: r for r in local_rows[3:]}
    for rel, digest in sorted((payload.get('files') or {}).items()):
        d = dv_rows.get(rel) or {}
        L.append('| `%s` | `%s` | %s | %s | %s |' % (rel, digest, '一致' if (loc.get(rel) or {}).get('ok') else '**?**',
                                                  ('一致' if d.get('sha256sum') == digest else '**`%s`**' % d.get('sha256sum')) if d else '—', d.get('mode', '—')))
    cfgd = dv_rows.get((payload.get('config') or {}).get('name')) or {}
    L += ['| `SUPPLEMENT_CONFIG_v1_B0.json`（配置） | `%s` | 一致 | %s | %s |' % (payload['config']['sha256'],
                                                                      ('一致' if cfgd.get('sha256sum') == payload['config']['sha256'] else '**`%s`**' % cfgd.get('sha256sum')) if cfgd else '—', cfgd.get('mode', '—')),
          '', '- 工具 `supplement_committed.py` = `fa3c6266…`（B-0，`TOOL_VERSION` `cl76-supplement-v1-b0`）；旧版 `f7b0efb9` / 配置 `81332d9c` 未部署。',
          '- v4 部署清单 `cl75_driver_v4\\stage_b\\evidence\\PAYLOAD_MANIFEST.json`（`2afe0f9f…`）中 15 个文件与本清单对应 15 项逐一相同（运行器断言），用于 §2 的 v4 代码目录不变核对。',
          '- 远端脚本经 stdin 送入（`python -B -I -S -`），stdin SHA-256 `%s`；`remote_stage_b_b0.py` `%s`；`run_stage_b_b0.py` `%s`。' % (exit_.get('stdin_sha256'), payload.get('remote_stage_b_b0_sha256'), payload.get('run_stage_b_b0_sha256')), '']

    L += ['## 2. 部署前检查（只读）', '',
          '`nvidia-smi` 先行（返回码 %s）；身份 `%s@%s`，解释器 `%s`；服务器时钟 `%s`。' % ((R.get('nvidia_smi') or {}).get('returncode'), (R.get('identity') or {}).get('user'),
                                                                     (R.get('identity') or {}).get('host'), short((R.get('identity') or {}).get('python')), (R.get('server_clock') or {}).get('date')), '',
          '| 判据 | 结果 |', '|---|---|',
          '| 远端 `P/code/task_CL76_supplement_v1/` 与 `C/supplement/` 不存在 | %s |' % ('均不存在' if not info.get('existing_targets') else '**已存在**：%s' % list(info.get('existing_targets'))),
          '| 无 serial_driver 进程、无本项目其他驱动/写入进程（命令行同时含 `P` 与绑定代码名） | %s |' % ('无' if not info.get('processes') else '**有**：%s' % info.get('processes')),
          '| 账本 RPC `status` ok、无 ACTIVE 预占 | ok=%s；非终态 %s |' % (info.get('ledger_ok'), [(r.get('token'), r.get('state'), r.get('actual_written_bytes')) for r in info.get('ledger_non_terminal') or []])]
    for bid, bi in (info.get('batches') or {}).items():
        row = bi.get('ledger_row') or {}
        ts = bi.get('product_tree_state') or {}
        L.append('| %s：账本 COMMITTED、task/output/actual 与配置一致；回执 SHA `%s…` status %s；产物 tree_state `%s…` = 回执 | 账本 %s，actual %s；产物文件数 %s |'
                 % (NAMES.get(bid, bid), (bi.get('receipt_sha256') or '')[:8], bi.get('receipt_status'), (ts.get('tree_state_sha256') or '')[:8],
                    row.get('state'), n(row.get('actual_written_bytes')), n(ts.get('file_count'))))
    L += ['| v4 代码目录 15 个文件 SHA 与 v4 清单一致 | %s（额外条目 %s） |' % ('一致' if not [p for p in pf.get('problems') or [] if 'v4 code' in p] else '**不一致**', info.get('v4_extra_entries')),
          '', '检查结论：%s。原文（`preflight` 事件的 `problems` 与非终态账本行）：' % ('全部满足' if pf.get('ok') else '**未满足**'), '']
    L += code({'ok': pf.get('ok'), 'problems': pf.get('problems'), 'existing_targets': info.get('existing_targets'),
               'processes': info.get('processes'), 'ledger_non_terminal': info.get('ledger_non_terminal'),
               'batch_rows': {k: v.get('ledger_row') for k, v in (info.get('batches') or {}).items()}})

    L += ['', '## 3. 部署与逐文件 SHA 核验', '']
    if R.get('deployed'):
        L.append('写入方式：每个文件写前核 payload SHA、`xb` 写入、fsync、重读核 SHA、chmod 0444（与 v0.75 阶段 B 相同）。部署后远端 `sha256sum` 逐文件与清单完整 SHA 比对：%s（逐行见 §1 表）；代码目录条目恰为 16 文件 + 配置 + `inputs/`：%s。'
                 % ('全部一致' if dv.get('ok') else '**不符**：%s' % dv.get('problems'), '是' if not [p for p in dv.get('problems') or [] if 'entries' in p or 'directories' in p] else '否'))
    elif R.get('deploy_failed'):
        L.append('**部署失败**：%s（未重传、未删除）。' % R['deploy_failed'].get('error'))
    else:
        L.append('未部署（部署前检查未通过）。')

    L += ['', '## 4. 执行与退出码', '']
    if started:
        L += ['- 启动：PID %s，自成会话 %s，`/proc` stat %s；命令 `%s`；日志 `C/supplement/%s/%s/`。'
              % (started.get('pid'), started.get('own_session'), started.get('stat'), ' '.join(short(a) for a in started.get('argv') or []),
                 payload['batches'][0]['token'], Path(started.get('logdir', '')).name),
              '- 退出：返回码 %s，等待 %s s（心跳 %s 行）；服务器 %s → %s。' % (rc, exited.get('elapsed_seconds'), exit_.get('heartbeats'), cst(started.get('t_ns'), False), cst(exited.get('t_ns'), False)),
              '- 退出码语义（附言 §1、批准附言第 2 句）：0 = 两批均完成映射；1 = BLOCKED（工具写 `supplement_stop`）；4 = BLOCKED_PRODUCT_REFERENCED；其他或无 `supplement_stop` 的 1 = 执行错误。本次：%s。' % rc_class,
              '- 工具事件（`tool.stdout.log`，去掉 supervisor 行）：']
        for e in tool_events:
            if e.get('event') in ('supervisor_line', 'supplement_written'):
                continue
            L.append('  - %s `%s` %s' % (cst(e.get('t_ns')), e.get('event'), json.dumps({k: v for k, v in e.items() if k not in ('t_ns', 'event')}, ensure_ascii=False, default=str)[:400]))
        L.append('- 工具 stderr：%s。' % ('空' if not tool_stderr else '%d 字节，尾部：`%s`' % (len(tool_stderr), tool_stderr[-600:].replace('`', "'").replace('\n', ' ⏎ '))))
        L += ['', '**耗时**（服务器时钟 CST；"外壳前" = layer (a)（含 identity_before 的两次哈希）与 B-0 检查，"外壳后" = 退出证明、(c1)–(c6)、identity_after、映射与写出）：', '']
        L += timing_rows(R, payload, tool_events)
        L += ['', '提示的估计是每批 SUPP_EXPECT 约 12–14 min（另计两次 0.h5 哈希）；实测外壳时长见上表，只登记，不解释差异来源。']
        loc_start = datetime.datetime.fromisoformat(exit_['local_clock_utc_start']).astimezone(CST) if exit_.get('local_clock_utc_start') else None
        if loc_start and (R.get('server_clock') or {}).get('time_ns'):
            L.append('本机对照：本机时钟在 SSH 发起时为 %s（换算为 UTC+08:00，≈），服务器首个时间点 %s；本机快 %.0f s。这是时钟差的下限（连接与 payload 传输时间未扣除），与 v0.73 登记的服务器慢 235.35–236.17 s 相符。'
                     % (loc_start.strftime('%H:%M:%S'), cst(R['server_clock']['time_ns'], False), (loc_start.timestamp() - R['server_clock']['time_ns'] / 1e9)))
    else:
        L.append('工具未启动。')

    L += ['', '## 5. 两批逐项结果']
    recs = {}
    for b in payload.get('batches') or []:
        recs[b['token']] = batch_section(b, R, L)

    L += ['', '## 6. 写入范围核对', '']
    if ws:
        L += ['| 项 | 结果 |', '|---|---|',
              '| 新增控制目录条目都在 `supplement/` 之内 | %s（新增 %d 条，范围外 %s） |' % (yes(not ws.get('outside_scope')), len(ws.get('new_control_entries') or []), ws.get('outside_scope') or '无'),
              '| 既有控制目录条目（含 `serial_config_v4.json`、`acceptance/` 的 SHA 与 mtime）不变 | %s %s |' % (yes(not ws.get('changed_preexisting_control_entries')), ws.get('changed_preexisting_control_entries') or ''),
              '| 新代码目录自部署后不变 | %s |' % yes(ws.get('code_dir_unchanged_since_deploy')),
              '| v4 代码目录清单（含 mtime、SHA）不变 | %s |' % yes(ws.get('v4_code_dir_unchanged'))]
        for bid, v in (ws.get('products') or {}).items():
            L.append('| %s 产物目录：tree_state 与列表不变 | %s / %s |' % (NAMES.get(bid, bid), yes(v.get('tree_state_unchanged')), yes(v.get('listing_unchanged'))))
        L += ['', '新增条目：', ''] + ['- `C/%s`' % e for e in ws.get('new_control_entries') or []]
    else:
        L.append('未进行（工具未运行）。')

    la = R.get('ledger_after') or {}
    L += ['', '## 7. 结束后 RPC `status`（只读）', '']
    if la:
        L += code({'ok': la.get('ok'), 'token_rows': la.get('token_rows'), 'non_terminal': la.get('non_terminal'), 'reservation_count': la.get('reservation_count'), 'error': la.get('error')})
    else:
        L.append('未读取。')

    L += ['', '## 8. 本机登记簿', '']
    reg = exit_.get('local_register') or {}
    for token, v in reg.items():
        L.append('- `%s`：%s' % (token, json.dumps(v, ensure_ascii=False)))
    if REGISTER.is_file():
        lines = REGISTER.read_text(encoding='utf-8').splitlines()
        for line in lines:
            rec = json.loads(line)
            server = load(SUP / ('SUPPLEMENT_%s.json' % rec['token']))
            assert server == rec, rec['token']
        L.append('- `T5\\cl74_contract_revision\\SUPPLEMENT_LEDGER.jsonl`：%d 行，%s B，SHA-256 `%s`；每行与服务器记录逐字段相同（生成脚本断言）。'
                 % (len(lines), n(REGISTER.stat().st_size), sha_file(REGISTER)))
    else:
        L.append('- 本机登记簿未创建（无可登记记录）。')

    L += ['', '## 9. 历史裁定引用（附言 §5；按阶段 A 报告 §6 的未决项编号）', '',
          '阶段 A 报告：`T5\\cl76_supplement_6_7\\STAGE_A_REPORT.md`。裁定时间：用户 2026-10-28 19:00（研究日志 §47.14）。下列原文取自附言 §5（`2ec8fe61…`）；研究日志本身在本机未找到，未另行核对。裁定对工具两版均适用，B-0 只增加进程引用检查。', '',
          '| 阶段 A 未决项 | 事项 | 裁定原文 | 本次落实 |', '|---|---|---|---|',
          '| 1 | 配置顶层 `status` 沿用 `BOUND_FOR_STAGE_B` | 「继承的 BOUND_FOR_STAGE_B 不代替阶段 B 授权」 | 配置原样部署（顶层 `status` 仍为 `BOUND_FOR_STAGE_B`）；阶段 B 的授权只来自附言的粘贴行与批准附言 `0fa58d81…`，运行器以附言 SHA 与粘贴行为前提 |',
          '| 2 | S 侧 `moving_distance` 留空 | 「S 侧距离以绑定场景 SHA / 锚点 / track 的只读补充证据补齐，null 不写成已核数值」 | %s |' % s_side_note(recs),
          '| 4 | 第 5–10 条差异是否接受 | 「命名、独立登记簿、无 --ruling 等差异合理」 | 按原样执行：role `SUPP_EXPECT`、记录 `supplement/SUPPLEMENT_<token>.json`、本机 `SUPPLEMENT_LEDGER.jsonl`、无 `--ruling`（记录 `ruling_id` = null） |',
          '| 5 | 真实 H5 小夹具 (iii) 未完成 | 「阶段 B 是本工具首次真实 H5 集成验证，失败即停」 | 见 §10：本次是该工具首次真实 H5 读取，未描述为重复确认；失败路径为停止，未重试 |',
          '| 3 | 外壳前进程引用检查 | 由 B-0 落实（`T5\\cl81_local_prep\\CL81_REPORT.md` §4.2） | 工具 `fa3c6266` 在 layer (a) 之后、外壳之前做 `_processes_referencing`；本次结果见 §5 各批 (a) 行 |', '',
          '据此，`CL81_REPORT.md` §5 待裁定 #17 所写"v0.76.2 阶段 A 的原待裁定 1、2、4、5 … 仍未决"已由上述 10/28 19:00 裁定取代（附言 §5）；本报告未改动 `CL81_REPORT.md`。', '']

    L += ['## 10. 证据边界', '',
          '- 本次是 `supplement_committed.py`（B-0）**第一次**真实 H5 读取与真实 checker 集成运行；阶段 A 的 (iii) 真实 H5 夹具未做，本地只有 h5py 替身测试。结果不描述为重复确认。',
          '- 产物映射结果只表示 §0 的三分映射；不改变训练集冻结的前提，不构成接受、放行或重写决定。',
          '- WSL 演练（`stage_b\\rehearse_stage_b_b0_wsl.py`，7 例）只覆盖远端脚本的检查、部署、启动、收集与写入范围逻辑，工具由替身代替；不覆盖 systemd scope、真实账本、真实产物。演练之后 `run_stage_b_b0.py` 只删去了一个 SSH 选项 `ServerAliveInterval`（与 B-3 的选项集一致），其余未改。',
          '- 进程扫描是命令行匹配加 `_processes_referencing`，是工程停止控制，不是文件系统意义上的绝对证明。', '']

    L += ['## 11. 证据文件', '', '| 文件 | 字节 | SHA-256 |', '|---|---:|---|']
    for p in sorted(EV.iterdir()):
        if p.is_file():
            L.append('| `stage_b\\evidence\\%s` | %s | `%s` |' % (p.name, n(p.stat().st_size), sha_file(p)))
    for p in sorted(SUP.rglob('*')) if SUP.is_dir() else []:
        if p.is_file():
            L.append('| `stage_b\\evidence\\files\\supplement\\%s` | %s | `%s` |' % (str(p.relative_to(SUP)).replace('/', '\\'), n(p.stat().st_size), sha_file(p)))
    for name in ('remote_stage_b_b0.py', 'run_stage_b_b0.py', 'rehearse_stage_b_b0_wsl.py', 'rehearse_stage_b_b0_wsl.out.json',
                 'rehearse_stage_b_b0_wsl.cases.json', 'run_stage_b_b0.console.txt', 'fill_stage_b_report.py'):
        p = HERE / name
        if p.is_file():
            L.append('| `stage_b\\%s` | %s | `%s` |' % (name, n(p.stat().st_size), sha_file(p)))

    L += ['', '## 12. 停止点', '', '本报告交付后停止。未做：训练集冻结裁定、S 侧距离的补充读取、任何重写、重试或现场改代码；v0.82 按批准附言在阶段 B 之后另行进行。', '']
    REPORT.write_text('\n'.join(L), encoding='utf-8')
    print(json.dumps({'report': str(REPORT), 'sha256': sha_file(REPORT), 'results': results, 'tool_rc': rc}, ensure_ascii=False))


def s_side_note(recs):
    smh = sum(len((r or {}).get('S_minus_H') or []) for r in recs.values())
    if not any(recs.values()):
        return '无记录，未涉及'
    if smh == 0:
        return '两批 S ∖ H 均为空，没有需要补齐的 S 侧距离'
    return ('S ∖ H 共 %d 条，记录中 `s_moving_distance` 为 null（附说明），本报告不把它写成已核数值；按场景 SHA / 锚点 / track 的只读补充读取不在本次授权内，未做，需另批' % smh)


if __name__ == '__main__':
    main()
