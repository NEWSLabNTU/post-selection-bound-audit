"""CL v0.88.1 preflight report generator: reads only the raw evidence of attempt_01, recomputes the bindings and gates from it
(asserts), writes PREFLIGHT_REPORT.md.  No SSH."""
import datetime
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
TOOLS = Path(r'D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools')
A = TOOLS / 'evidence/preflight/attempt_01'
W = TOOLS / 'evidence/preflight/local_wrapper'
ROOT = '/mnt/disk1/thsxw/unitraj_av2_v1/'
TZ = datetime.timezone(datetime.timedelta(hours=8))
rows = [json.loads(l) for l in (A / 'stdout.jsonl').read_text(encoding='utf-8').splitlines()]
one = lambda k: next(r for r in rows if r['kind'] == k)  # noqa: E731
pl = json.loads((A / 'PAYLOAD.json').read_text(encoding='utf-8'))
att = json.loads((A / 'attempt.json').read_text(encoding='utf-8'))
ssh = json.loads((A / 'SSH_EXIT.json').read_text(encoding='utf-8'))
log = json.loads((W / 'PREFLIGHT_ONCE_LOG.json').read_text(encoding='utf-8'))
post = json.loads((W / 'POST_SSH_CHECK.json').read_text(encoding='utf-8'))
v = one('preflight_verdict')
C = v['checks']
g = v['four_gate_dry_run']
sp = one('start_problems')
st = one('ledger_status')['status']
res = {r['token']: r for r in st['reservations']}
bf = one('bound_files')
cd = one('config_and_dirs')
cl = cd['control_listing']
scans = [r for r in rows if r['kind'] == 'process_scan']
mem = [r for r in rows if r['kind'] == 'memory_snapshot']
cn = one('commit_tokens')['per_batch']
fb = one('free_bytes')
out = []
w = out.append


def n(x):
    return format(x, ',')


def cst(t_ns):
    return datetime.datetime.fromtimestamp(t_ns / 1e9, TZ).strftime('%H:%M:%S')


def s8(x):
    return x[:8] + '…' if isinstance(x, str) else str(x)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ---- independent recomputation from the raw rows ----
assert v['all_pass'] is True and v['stop_reasons'] == [] and len(C) == 50
assert sp['problems'] == []
assert [r['kind'] for r in rows].count('driver_started') == 0
files = bf['files']
assert len(files) == 171 == pl['bound_count']
bad_bound = [f['path'] for f in files if not (f.get('is_file') and f.get('stable') is True and not f.get('is_symlink') and [f.get('sha256')] == f['expected_sha256'])]
assert not bad_bound
assert all(f['path'].startswith(ROOT) for f in files)
free = fb['f_bavail_x_f_frsize']
assert g['external'] == max(g['external_basis']['configured'], g['external_basis']['fresh_immutable'])
unw = st['inflight_unwritten_bytes'] + g['external']
nxt = g['next_reservation']
fut = sum(i['bytes'] for i in g['future_items'])
assert fut == g['future_after_next'] and [i['batch_id'] for i in g['future_items']] == ['train-s02-batch-0004', 'train-s02-batch-0005', 'train-s02-batch-0001']
FLOOR = 4000000000000
GATES = {}
for label, f in (('A_driver', fut), ('B_including_next', fut + nxt)):
    e = g[label]['evaluate']
    assert e['free'] == free and e['all_unique_unwritten'] == unw and e['next'] == nxt and e['future'] == f and e['passed'] is True
    assert e['projected_realtime_free'] == free - unw - nxt and e['projected_completion_free'] == free - unw - f
    assert free - unw - nxt >= FLOOR and free - unw - f >= FLOOR
    a = e['stages']['autobot_h5']
    base = a['committed'] + a['reserved'] + a['fixed']
    assert base + nxt <= a['cap'] and base + f <= a['cap']
    GATES[label] = dict(future=f, rt=free - unw - nxt, comp=free - unw - f, base=base, stn=base + nxt, stc=base + f, cap=a['cap'], e=e)
assert st['stages']['autobot_h5']['committed_bytes'] == pl['autobot_committed_baseline'] == 490551922688
for b, (tok, want) in pl['committed_billed'].items():
    assert res[tok]['state'] == 'COMMITTED' and res[tok]['actual_written_bytes'] == want
assert not [r for r in st['reservations'] if r['task_id'] == pl['new_0003']['task_id'] or r['output_root'] == pl['new_0003']['output_root']]
exp = dict(pl['control_expected'])
for f in pl['new_files']:
    exp[f['name']] = {'kind': 'f', 'mode': '0o100444', 'size': f['size'], 'sha256': f['sha256']}
for rel, want in exp.items():
    assert rel in cl and all(cl[rel].get(k) == want[k] for k in ('kind', 'size', 'mode', 'mtime_ns', 'sha256') if k in want), rel
extra = sorted(set(cl) - set(exp))
assert all(r.startswith(pl['control_record_only']) for r in extra)
assert len(cl) == 175 and len(exp) == 169 and len(extra) == 6
assert all('read_errors' not in m for m in mem)
assert one('done')['launched'] is False and one('done')['deployed'] is False

NATURE = {  # how far each criterion is evidence about the server
    'S': '服务器实测', 'C': '由配置决定', 'P': '载荷自比较', 'R': '只记录'}
cfgonly = {'config_code_sha256_as_payload', 'config_resume_start_is_batch3', 'plan_execution_list_is_c2r', 'batch3_new_identity_in_config',
           'dev_exception_rebound_as_registered', 'batch1_full_root_differs_from_old_held_root', 'four_gates_plan_next_and_future'}
nat = lambda k: 'R' if k == 'control_record_only_entries_listed' else 'P' if k == 'launch_args_fixed_0003_0001' else 'C' if k in cfgonly else 'S'  # noqa: E731
ORDER = list(C)
counts = Counter(nat(k) for k in C)
assert counts == Counter({'S': 41, 'C': 7, 'P': 1, 'R': 1}) and all(c['ok'] for c in C.values())
bb = {b: res[t] for b, (t, _) in pl['committed_billed'].items()}
acc = cl['acceptance/ACCEPTANCE_%s.json' % pl['accepted_token']]
smi = one('nvidia_smi')
lg = one('loginctl_before')
s0 = scans[0]
VAL = {
    'nvidia_smi_rc0': 'returncode=%s（只判返回码；GPU 占用见 §7）' % smi['returncode'],
    'config_sha': '服务器 %s = 登记值' % C['config_sha']['got'],
    'load_config': '驱动 `load_config` 返回 `%s`；驱动 %s，版本 %s' % (C['load_config']['result'], C['load_config']['driver']['sha256'], C['load_config']['driver']['version']),
    'config_code_sha256_as_payload': 'differ=[]',
    'config_resume_start_is_batch3': 'start=%s' % C['config_resume_start_is_batch3']['start'],
    'plan_execution_list_is_c2r': 'execution_list=%s' % ', '.join(C['plan_execution_list_is_c2r']['execution_list']),
    'launch_args_fixed_0003_0001': 'start=%s，through=%s' % (C['launch_args_fixed_0003_0001']['start'], C['launch_args_fixed_0003_0001']['through']),
    'batch3_new_identity_in_config': 'task_id=%s；output_root=%s' % (C['batch3_new_identity_in_config']['task_id'], C['batch3_new_identity_in_config']['output_root']),
    'dev_exception_rebound_as_registered': 'ruling_record=%s；三份来源 %s' % (C['dev_exception_rebound_as_registered']['ruling_record']['sha256'], '、'.join(s8(x['sha256']) for x in C['dev_exception_rebound_as_registered']['ruling_sources'])),
    'three_new_files_present_readonly': 'bad=[]；' + '；'.join('%s %s B %s %s' % (k, n(f['size']), s8(f['sha256']), f['mode']) for k, f in C['three_new_files_present_readonly']['files'].items()),
    'code_dir_v4_1_exact': '%d 项（14 文件 + ruling 目录）；extra=[]，missing=[]，bad=[]' % len(cd['code_listing']),
    'v4_code_dir_exact': '%d 项；extra=[]，missing=[]，bad=[]' % len(cd['v4_code_listing']),
    'unitraj_root_bound_three': 'bad=[]；' + '；'.join('%s %s' % (k.split('/')[-1], s8(x)) for k, x in C['unitraj_root_bound_three']['got'].items()),
    'control_dir_expected_state': 'problem_count=0；实测 %d 项 = 登记 %d 项（含 3 个新文件）+ 无基线 %d 项' % (len(cl), len(exp), len(extra)),
    'control_dir_top_names_24_plus_3': '%d 个顶层名，problems=[]' % len(C['control_dir_top_names_24_plus_3']['names']),
    'control_record_only_entries_listed': '`check(…, True)`，恒通过；列出 %d 项，其中 %d 项无基线（见 §3）' % (len(C['control_record_only_entries_listed']['entries']), len(extra)),
    'progress_baseline_15_lines': '%s，%s B，%d 行' % (C['progress_baseline_15_lines']['got']['sha256'], n(C['progress_baseline_15_lines']['got']['size']), C['progress_baseline_15_lines']['got']['lines']),
    'acceptance_record_sha': '`ACCEPTANCE_%s.json` %s' % (s8(pl['accepted_token']), acc['sha256']),
    'supplement_code_dir_known_unreferenced': '%d 项，references=[]（范围限制见 §7）' % len(cd['supplement_code_listing']),
    'ledger_status_rpc': 'status ok=True，error=None，%s 行 reservations' % n(len(st['reservations'])),
    'non_terminal_only_old_held': '唯一非终态：%s HELD，reserved %s，actual 0' % (s8(pl['old_held']), n(res[pl['old_held']]['reserved_bytes'])),
    'dev_v1_closed_residual_as_billed': '%s，actual %s，%s' % (C['dev_v1_closed_residual_as_billed']['row']['state'], n(C['dev_v1_closed_residual_as_billed']['row']['actual_written_bytes']), C['dev_v1_closed_residual_as_billed']['row']['task_id']),
    'batch8_closed_residual': '%s，actual %s' % (C['batch8_closed_residual']['row']['state'], n(C['batch8_closed_residual']['row']['actual_written_bytes'])),
    'batches_6_7_9_20_2_committed_as_billed': '15 批全部 COMMITTED，actual 等于登记值（逐批见 §6）；bad=[]',
    'old_0003_closed_residual_as_billed': '%s，actual %s，reserved %s，%s' % (C['old_0003_closed_residual_as_billed']['row']['state'], n(C['old_0003_closed_residual_as_billed']['row']['actual_written_bytes']), n(C['old_0003_closed_residual_as_billed']['row']['reserved_bytes']), C['old_0003_closed_residual_as_billed']['row']['task_id']),
    'autobot_h5_committed_equals_baseline': 'got %s = baseline %s' % (n(C['autobot_h5_committed_equals_baseline']['got']), n(C['autobot_h5_committed_equals_baseline']['baseline'])),
    'old_0003_receipt_sha': C['old_0003_receipt_sha']['got'],
    'old_0003_residual_names_sizes': '；'.join('%s %s' % (a, n(b)) for a, b in C['old_0003_residual_names_sizes']['got']),
    'old_0003_residual_tree_state_measured': '实测 = 回执 = 绑定 = %s；%s 文件，allocated %s（stat 遍历，不是内容核对）' % (C['old_0003_residual_tree_state_measured']['measured']['tree_state_sha256'], C['old_0003_residual_tree_state_measured']['measured']['file_count'], n(C['old_0003_residual_tree_state_measured']['measured']['actual_allocated_bytes'])),
    'old_0003_residual_no_process_reference': 'references=[]（可读范围内，见 §7）',
    'batch2_receipt_sha': C['batch2_receipt_sha']['got'],
    'dev_failure_receipt_sha': C['dev_failure_receipt_sha']['got'],
    'dev_residual_tree_state_measured': '实测 = 回执 = 绑定 = %s（stat 遍历，不是内容核对）' % C['dev_residual_tree_state_measured']['measured_tree_state_sha256'],
    'dev_residual_no_process_reference': 'references=[]（可读范围内，见 §7）',
    'dev_no_acceptance_record': '`ACCEPTANCE_%s.json` 不存在' % s8(pl['dev']['token']),
    'resume_start_problems_empty': 'problems=[]（见 §4）',
    'driver_read_record_and_three_sources': 'ruling_id=%s；记录与三份来源的 sha256_read 均等于绑定值（must_contain 只说明文本存在）' % C['driver_read_record_and_three_sources']['ruling_id'],
    'commit_tokens_all_ok': '4 批 ok=True；not_ok=[]；' + '，'.join('%s count=%s' % (b[-4:], t['count']) for b, t in cn.items()),
    'product_dirs_absent': '4 个产物根都不存在；existing=[]',
    'no_committed_receipt_for_plan': '0003 只有旧运行回执，status=FAILED_HELD_CLOSED；0004、0005、0001 无回执',
    'batch1_full_root_differs_from_old_held_root': '%s ≠ %s' % (C['batch1_full_root_differs_from_old_held_root']['full'].split('/')[-1], C['batch1_full_root_differs_from_old_held_root']['old_held'].split('/')[-1]),
    'processes_no_other_job_reference_or_unreadable': '3 次扫描 stop_reasons 均为 []（见 §7）',
    'isolation_no_reference_all_opened_unchanged': '%d 个文件，opened=%d，proc_refs=[]，changed=[]，errors=[]' % (C['isolation_no_reference_all_opened_unchanged']['files'], C['isolation_no_reference_all_opened_unchanged']['opened']),
    'isolation_fresh_not_above_configured': 'fresh %s ≤ configured %s' % (n(C['isolation_fresh_not_above_configured']['fresh_active_held_reserved_total']), n(C['isolation_fresh_not_above_configured']['configured'])),
    'bound_files_present_and_equal': 'count=171，bad=[]，non_absolute=[]；provenance 2 条未在服务器查找（见 §3）',
    'interpreter_present': '%s，可执行，realpath %s' % (C['interpreter_present']['path'], C['interpreter_present']['realpath'].split('/')[-1]),
    'user_manager_running': 'user_manager=%s' % C['user_manager_running']['user_manager'],
    'four_gates_A_driver': 'passed=True（输入与算式见 §5）',
    'four_gates_B_including_next': 'passed=True（输入与算式见 §5）',
    'four_gates_plan_next_and_future': 'next=0003；future=0004、0005、0001',
}
assert set(VAL) == set(C)
NOTE = {
    'launch_args_fixed_0003_0001': '只比较载荷与脚本常量，两者都由 stdin SHA 固定，本次必然成立，不算独立证据',
    'four_gates_plan_next_and_future': '由配置、起点常量和驱动计算决定',
    'nvidia_smi_rc0': '只说明命令可用',
    'old_0003_residual_no_process_reference': '与 `processes_…` 同一组扫描',
    'dev_residual_no_process_reference': '与 `processes_…` 同一组扫描',
    'supplement_code_dir_known_unreferenced': '引用部分与 `processes_…` 同一组扫描',
    'driver_read_record_and_three_sources': '来自同一次 `start_problems`',
    'resume_start_problems_empty': '服务器上实跑',
    'four_gates_A_driver': '读数早于判定约 33 分钟',
    'four_gates_B_including_next': '读数早于判定约 33 分钟',
    'control_record_only_entries_listed': '不算验证证据',
}

# ---- report ----
w('# CL v0.88.1 只读预检报告（preflight attempt_01）\n')
w('执行日期：2026-10-30。本地时间 UTC+08:00；服务器时间 CST +0800，文中单独标注。依据：`APPROVAL_NOTE_CL_v0_88_1_preflight_v2.md`（5a16cc7c…）。\n')
w('## 0. 结果\n')
w('**一次 preflight、一次只读 SSH，远端退出码 0。** `all_pass=true`，`stop_reasons=[]`，没有启动驱动。\n')
w('| 项 | 结果 |\n|---|---|')
w('| 50 项判据 | 成立 49、不成立 0、只记录 1 |')
w('| 其中服务器实测 | 41 项（另有 7 项由配置决定，1 项只比较载荷；§2） |')
w('| 171 个服务器绑定文件 | 171 项全部存在、普通文件、读取前后稳定、全 SHA 相等（§3） |')
w('| `start_problems` | `[]`，耗时 %s 秒（§4） |' % sp['seconds'])
w('| 四闸 | A、B 两种口径都通过，但读数比判定早约 33 分钟（§5） |')
w('| 内存读数 | 两次都读到，不是判据；**swap 两次都几乎用满**（§8） |')
w('| launch | 未批准、未执行 |\n')
w('**这份结果不说明：**\n')
w('- launch 一定成功，或第 0003 批不会再失败。第 0003 批此前失败的原因仍未查明。')
w('- 真实 H5 写入、验证、提交的路径可用。这些都没有运行。')
w('- 判据通过后服务器状态不变。launch 必须重新观测。\n')
w('## 1. SSH 前核验与运行\n')
w('| 项 | 结果 |\n|---|---|')
w('| v2 附言 5a16cc7c、`REPORT.md` 03ade3eb、`STAGE_B_DEPLOY_REPORT.md` cb402d00 | 全 SHA 相符 |')
w('| 被取代的 887e3725… | 只核 SHA，未使用 |')
w('| 工具 remote fa71d0e8、runner 0dd4117f、poll a794e692 | 全 SHA 相符 |')
w('| `provenance_problems`、`c2r_local_problems`、`history_problems`（六组） | 均为空 |')
w('| deploy attempt_01 与新增附言 | 没有让任何核验失败：runner 和 remote 都不提及它们，也不遍历工具目录；对照 `final_manifest.json` 只多出 4 份文档和 `evidence\\deploy\\` 的 13 个文件，无缺失、无改动 |')
w('| preflight stdin | %s，%s B，相符；`attempt.json` 记录的也是此值 |' % (att['stdin_sha256'], n(post['preflight_stdin']['bytes'])))
w('| 用户确认 | 原话「%s」。其他会话和闲置终端的处理情况由用户声明，本工具未另行检查 |' % log['user_confirmation_verbatim'])
w('| VPN | 用户确认已连接；包装脚本 SSH 前读到 `%s`，到服务器的路由经 `%s` |' % tuple(log['vpn_observed']['stdout'][:2]))
w('| 调用次数 | `preflight_once.py` 只调用 runner 一次，`evidence\\preflight\\` 下只有 `attempt_01` 一个尝试 |\n')
t0, t1 = rows[0]['t_ns'], rows[-1]['t_ns']
w('**运行：**\n')
w('| 项 | 值 |\n|---|---|')
w('| 退出码 / 超时 | %s / 无（`note=null`） |' % att['exit_code'])
w('| stdout / stderr | %s B，%d 行，全部可解析 / %d B |' % (n(att['stdout_bytes']), len(rows), att['stderr_bytes']))
w('| 本地起止（UTC） | %s → %s |' % (att['local_clock_utc_start'][11:19], att['local_clock_utc_end'][11:19]))
w('| 服务器起止（CST） | %s → %s，共 %.1f 秒 |' % (cst(t0), cst(t1), (t1 - t0) / 1e9))
w('| 服务器身份 | %s，uid %s，主机 %s，Python %s |' % (one('identity')['user'], one('identity')['uid'], one('identity')['host'], one('identity')['python_version'].split()[0]))
w('| 时钟 | 本地比服务器快约 238–248 秒（由起止两端夹出），只记录，未改动 |')
w('| 事件 | %s |\n' % '、'.join(r['kind'] + ('(%s)' % r['label'] if r.get('label') else '') for r in rows))
w('**不写服务器文件的依据（没有写后复核）：** 这一次运行没有在 `start_problems` 之后重新列目录，所以「未写入」不是观测结果，依据只有源码：\n')
w('- `preflight` 分支在 `done` 处结束，事件链中没有写分支事件，也没有 `launch_command` / `driver_started`。')
w('- 账本只调用 RPC `status`；隔离账本以 `mode=ro&immutable=1` 打开，66 个文件前后 stat 不变。')
w('- 本地 v4.1 驱动中，`start_problems`（第 1203–1286 行）、`resume_exception_problems`（第 1083–1202 行）及它们调用的本文件函数都没有写操作；`C._tree_state`、`D.sha256_manifest` 也是只读。\n')
w('**附言注记与实况不一致（不影响结论）：** v2 审查方附注称驱动中「唯一的 mkdir」在第 1294 行。本地驱动实际还有第 386、858、969、1485、1487 行的 `mkdir`，分属 `make_launcher`、`run_train_batch`、`run_dev_batch`、`accept_residual`。它们都不在 `start_problems` 的调用路径上，所以「`start_problems` 不写文件」这一结论仍成立。\n')
w('## 2. 50 项判据\n')
w('**证据性质：**\n')
w('- **服务器实测（41）**：拿服务器当次读到的值与本地绑定值比较。其中不少项共用同一次读数（如 3 次进程扫描、一次 `status`），不是 41 份互相独立的证据。')
w('- **由配置决定（7）**：只读配置内容；`config_sha` 成立后，这些结果已被配置字节决定，不提供额外的服务器证据。')
w('- **载荷自比较（1）**：不读服务器。')
w('- **只记录（1）**：代码写死为通过，不算验证证据。\n')
w('### 2.1 成立（49 项）\n')
w('| # | 判据 | 性质 | 实际取值 | 注 |\n|---|---|---|---|---|')
i = 0
for k in ORDER:
    if nat(k) != 'R':
        i += 1
        w('| %d | `%s` | %s | %s | %s |' % (i, k, NATURE[nat(k)], VAL[k], NOTE.get(k, '')))
w('\n### 2.2 不成立（0 项）\n\n无。\n')
w('### 2.3 只记录（1 项）\n')
w('| 判据 | 实际取值 | 注 |\n|---|---|---|')
w('| `control_record_only_entries_listed` | %s | %s |\n' % (VAL['control_record_only_entries_listed'], NOTE['control_record_only_entries_listed']))
w('下表是这一项列出的全部条目，都在 `%s` 下：\n' % pl['control_record_only'])
w('| 文件 | 字节 | SHA-256 | 基线 |\n|---|---|---|---|')
for k, e in C['control_record_only_entries_listed']['entries'].items():
    w('| `%s` | %s | %s | %s |' % (k.split('/')[-1], n(e['size']), e['sha256'], '有（`batch2_receipt_sha` 判定）' if k in exp else '**无，未判定**'))
w('\n这 6 个无基线文件的值只是这一次的读数，谁也没有与之比较。\n')
w('## 3. 171 个服务器绑定文件\n')
w('本地从 `stdout.jsonl` 的 `bound_files` 行逐项复算，与远端判定一致：')
w('**171 项全部 `is_file=true`、`is_symlink=false`、`stable=true`，实测全 SHA 等于期望值，无读取错误；每个路径只有一个期望值。** 服务器扫描耗时 %s 秒，总大小 %s B。\n' % (bf['seconds'], n(sum(f['size'] for f in files))))
w('`stable` 指计算 SHA 前后 inode、大小、mtime 不变。这一层核对的是文件内容的全 SHA，但不说明它们的用途或语义。WSL 演练中因夹具不存在而不成立的 138 项，这次都在真实服务器上读到了。\n')
w('**按目录汇总：**\n')
w('| 目录（相对 `%s`） | 项数 | 相符 |\n|---|---:|---:|' % ROOT.rstrip('/'))
for k, c in sorted(Counter('/'.join(f['path'][len(ROOT):].split('/')[:2]) for f in files).items()):
    w('| `%s` | %d | %d |' % (k, c, c))
w('| 合计 | 171 | 171 |\n')
w('**两条 provenance 不在 171 项内，未在服务器查找：**\n')
w('| 位置 | 文件名 | SHA-256 | 核对方式 |\n|---|---|---|---|')
for it in one('provenance_item')['items']:
    w('| `%s` | `%s` | %s | SSH 前在本地按位置、文件名、全 SHA 核对 |' % (it['at'], it['path'], it['sha256']))
w('\n**逐项结果（路径相对 `%s`；SHA 一列是实测值，已逐项确认等于期望值）：**\n' % ROOT.rstrip('/'))
w('| # | 路径 | 字节 | SHA-256（实测 = 期望） | 普通文件 | 符号链接 | 稳定 | 结果 |\n|---:|---|---:|---|---|---|---|---|')
for i, f in enumerate(files, 1):
    w('| %d | `%s` | %s | %s | 是 | 否 | 是 | 相符 |' % (i, f['path'][len(ROOT):], n(f['size']), f['sha256']))
w('\n## 4. `start_problems` 完整返回值\n')
w('服务器上由已部署的驱动实跑，耗时 %s 秒（服务器 %s → %s）。\n' % (sp['seconds'], cst(one('new_files')['t_ns']), cst(sp['t_ns'])))
w('**返回值：**\n\n```json\n%s\n```\n' % json.dumps(sp['problems']))
w('**`evidence` 参数收集到的内容（原文）：**\n\n```json\n%s\n```\n' % json.dumps(sp['evidence'], ensure_ascii=False, indent=1, sort_keys=True))
ev = sp['evidence']['dev-v1']
w('**读这份返回值时要注意：**\n')
w('- `evidence` 只收集 dev-v1。按驱动源码，这次调用还核对了配置列出的 15 批 COMMITTED（回执、账本、产物树状态、内容 manifest）和第 8 批 ACCEPTED，并确认起点及之后的批次未被占用。这些结果只体现在 `[]` 中，没有逐批读数。')
w('- `ledger_tree_state_sha256` 为 `%s`。账本 RPC 不返回 tree_state，dev-v1 的残留树只有「实测 = 回执 = 绑定」三方比较，不含账本。' % ev['ledger_tree_state_sha256'])
w('- `failure_receipt` 和 `close_held_receipt` 是同一个文件，不是两份证据。')
w('- `must_contain` 只证明文本存在于来源文件中，不证明驱动理解了授权语义。')
w('- 空列表说明驱动的启动核对没有发现问题，并不验证 reserve 之后的路径。\n')
w('## 5. 四闸\n')
w('公式在 `shared_budget.evaluate`（服务器 69d650f2…，与本地副本同 SHA）。这是干跑，不预留、不写账本。本地从原始行重新算了一遍，结果相同。\n')
w('**时间点：** 判定在服务器 %s 计算，但输入是更早读的：`status` %s，`free` %s，相差约 33 分钟。launch 时必须重读，这些值不能沿用。\n' % (cst(v['t_ns']), cst(one('ledger_status')['t_ns']), cst(fb['t_ns'])))
w('**当次输入：**\n')
w('| 输入 | 值（B） | 来源 |\n|---|---:|---|')
w('| free | %s | `statvfs` `f_bavail×f_frsize`（`f_bfree×f_frsize` 为 %s，未使用） |' % (n(free), n(fb['f_bfree_x_f_frsize'])))
w('| production inflight | %s | `status.inflight_unwritten_bytes` |' % n(st['inflight_unwritten_bytes']))
w('| external | %s | max(configured %s, fresh %s) |' % (n(g['external']), n(g['external_basis']['configured']), n(g['external_basis']['fresh_immutable'])))
w('| all_unique_unwritten | %s | inflight + external |' % n(unw))
w('| next（0003-r2） | %s | 驱动 `reservation_of` |' % n(nxt))
for it in g['future_items']:
    w('| future：%s | %s | %s |' % (it['batch_id'][-4:], n(it['bytes']), it['basis']))
w('| future A（驱动口径） | %s | 三批之和 |' % n(GATES['A_driver']['future']))
w('| future B（含 next） | %s | A + next |' % n(GATES['B_including_next']['future']))
a = GATES['A_driver']['e']['stages']['autobot_h5']
w('| autobot_h5 committed | %s | `status`，含旧 0003 残留 |' % n(a['committed']))
w('| autobot_h5 reserved | %s | 只有 HELD 的 %s |' % (n(a['reserved']), s8(pl['old_held'])))
w('| autobot_h5 fixed | %s | `status` |' % n(a['fixed']))
w('| 下限 floor / 上限 cap | %s / %s | `shared_budget.FLOOR` / `status` |\n' % (n(FLOOR), n(a['cap'])))
w('**计算值与界限：**\n')
w('| 闸 | 算式 | 口径 | 计算值 | 界限 | 余量 | 结果 |\n|---|---|---|---:|---:|---:|---|')
A_, B_ = GATES['A_driver'], GATES['B_including_next']
for name, form, lab, val, lim, ok in (
        ('1 实时余量', 'free − unwritten − next', 'A、B 相同', A_['rt'], FLOOR, A_['rt'] - FLOOR),
        ('2 完成余量', 'free − unwritten − future', 'A', A_['comp'], FLOOR, A_['comp'] - FLOOR),
        ('2 完成余量', 'free − unwritten − future', 'B', B_['comp'], FLOOR, B_['comp'] - FLOOR),
        ('3 阶段 + next', 'committed + reserved + fixed + next', 'A、B 相同', A_['stn'], A_['cap'], A_['cap'] - A_['stn']),
        ('4 阶段 + future', 'committed + reserved + fixed + future', 'A', A_['stc'], A_['cap'], A_['cap'] - A_['stc']),
        ('4 阶段 + future', 'committed + reserved + fixed + future', 'B', B_['stc'], B_['cap'], B_['cap'] - B_['stc'])):
    op = '≥' if name[0] in '12' else '≤'
    w('| %s | %s | %s | %s | %s %s | %s | 通过 |' % (name, form, lab, n(val), op, n(lim), n(ok)))
w('\n其余两个阶段在同一次计算里也参与判定（future 与 next 都是 0）：\n')
w('| 阶段 | committed | fixed | 合计 | cap | 结果 |\n|---|---:|---:|---:|---:|---|')
for s in ('scenes', 'wayformer_h5'):
    x = A_['e']['stages'][s]
    w('| %s | %s | %s | %s | %s | 通过 |' % (s, n(x['committed']), n(x['fixed']), n(x['committed'] + x['fixed'] + x['reserved']), n(x['cap'])))
w('\n与 `REPORT.md` §5 的拼接快照相比，实时余量从 7,368,141,823,999 变为 %s（%s），next 和 future 不变。\n' % (n(A_['rt']), n(A_['rt'] - 7368141823999)))
w('## 6. 账本明细\n')
w('`status` 共 %s 行 reservations：%s。new_0003 的 task_id 和产物根在账本中都没有记录。`current_free_bytes` %s。\n' % (n(len(st['reservations'])), '、'.join('%s %s' % (k, n(c)) for k, c in Counter(r['state'] for r in st['reservations']).most_common()), n(st['current_free_bytes'])))
w('| 批次 | token | 状态 | actual（B） | 登记（B） | task_id |\n|---|---|---|---:|---:|---|')
for b, (tok, want) in sorted(pl['committed_billed'].items()):
    r = res[tok]
    w('| %s | %s | %s | %s | %s | %s |' % (b[-4:], tok[:8], r['state'], n(r['actual_written_bytes']), n(want), r['task_id']))
w('\n**`commit_tokens` 原始摘要：**\n')
w('| 批次 | count | ok | not_committed | mismatch | source | source_matches |\n|---|---:|---|---|---|---|---|')
for b, t in cn.items():
    w('| %s | %s | %s | %s | %s | %s | %s |' % (b[-4:], t['count'], t['ok'], t['not_committed'], t['expected_ledger_mismatch'], (t['source'] or {}).get('sha256', 'null')[:8] if t['source'] else 'null', t['source_matches']))
w('\n0001 的 `source` 和 `source_matches` 都是 null：配置中它没有来源文件，登记为一条 scenes 预留，由 `expected_ledger` 逐字段比对（`mismatch=[]`）。v0.83.4 预检中这一行的取值相同。\n')
w('## 7. 进程扫描与判据的可见范围\n')
w('| 扫描 | 服务器时间 | stop_reasons | 本会话链 | 项目进程 | 引用 | 同账号不可读 | 其他用户盲区 | 僵尸（记入 exited） | 账本守护 |\n|---|---|---|---|---:|---:|---:|---:|---:|---|')
for r in scans:
    w('| %s | %s | %s | %s | %d | %d | %d | %d | %d | PID %s |' % (r['label'], cst(r['t_ns']), r['stop_reasons'], r['own_session_confirmation'].split(' (')[0], len(r['project_processes']), len(r['references']),
                                                                 len(r['unreadable_same_account']), len(r['blind_spots_other_users']), len(r['exited_during_scan']), ', '.join(str(d['pid']) for d in r['ledger_daemons'])))
c0 = s0['user_manager_companion'][0]
w('\n- **「无进程引用」的范围：** 其他用户的进程有 889–913 个不可读 exe、cwd、root、fd，只有命令行能查。所以 `dev_residual_no_process_reference`、`old_0003_residual_no_process_reference` 等只在可读范围内成立，这些进程是否打开了目标文件无法判断。')
w('- **（sd-pam）：** PID %s，例外条件全部成立，`failed=[]`，与 2026-10-24 记录相同；父进程 exe 为 `%s`。' % (c0['pid'], c0['parent']['exe']))
w('- **同账号其他进程：** 9 个无关进程（`%s`）；另有 1 个 `real_uid_own_but_privileged`（PID %s `%s`）。' % ('、'.join(sorted({o['comm'] for o in s0['unrelated_same_account']})), s0['real_uid_own_but_privileged'][0]['pid'], s0['real_uid_own_but_privileged'][0]['comm']))
w('- **loginctl：** `session_count=%d`，`user_manager=%s`。' % (lg['session_count'], lg['user_manager']))
gpu = [l for l in smi['stdout'].splitlines() if 'MiB' in l or ' C ' in l or 'C+G' in l]
w('- **GPU（只判返回码，下列占用不进判据）：** 服务器 %s 读到使用率 87%%、显存 11,450 / 32,607 MiB；计算进程是 `minddrive` 的 python（6,046 MiB）和 `CarlaUE4`（5,151 MiB），不属于本项目。\n' % cst(smi['t_ns']))
w('## 8. 内存读数（只作背景，不是判据，也不据此放行或拦截）\n')
m0, m1 = mem
w('两次都读到了，`read_errors` 不存在。两次读数相隔 %.1f 秒，期间跑了 `start_problems`，没有运行写入作业。\n' % ((m1['t_ns'] - m0['t_ns']) / 1e9))
w('### 8.1 快照（某一时刻或短窗口的值）\n')
w('| 项 | start（服务器 %s） | end（服务器 %s） |\n|---|---:|---:|' % (m0['server_time'], m1['server_time']))
for k in ('MemAvailable', 'SwapTotal', 'SwapFree'):
    w('| `/proc/meminfo` %s | %s | %s |' % (k, m0['meminfo_snapshot'][k], m1['meminfo_snapshot'][k]))
for label, key in (('主机 PSI', 'host_pressure'), ('user@1000090.service PSI', 'user_service_pressure')):
    for kind in ('some', 'full'):
        f = lambda m: ' / '.join(m[key]['snapshot'][kind][a] for a in ('avg10', 'avg60', 'avg300'))  # noqa: E731
        w('| %s %s avg10 / avg60 / avg300 | %s | %s |' % (label, kind, f(m0), f(m1)))
ol = lambda m, s: next(l.strip() for l in m['oomctl']['kept_lines'] if s in l)  # noqa: E731
for s in ('Memory: Used', 'Swap: Used', 'Pressure: Avg10', 'Current Memory Usage'):
    w('| oomctl `%s` | %s | %s |' % (s, ol(m0, s), ol(m1, s)))
w('| oomctl 策略（两次相同） | %s | %s |' % ('Swap Used Limit 90%；Memory Pressure Limit 60%（user@ 50%），持续 20s；Dry Run: no', '同左'))
w('\n### 8.2 累计量（自开机或该 cgroup 创建以来，差值才反映这段时间）\n')
w('| 项 | start | end | 差值 |\n|---|---:|---:|---:|')
for label, key in (('主机 PSI', 'host_pressure'), ('user@ PSI', 'user_service_pressure')):
    for kind in ('some', 'full'):
        a_, b_ = int(m0[key]['cumulative_total_us'][kind]), int(m1[key]['cumulative_total_us'][kind])
        w('| %s %s total（µs） | %s | %s | %s |' % (label, kind, n(a_), n(b_), n(b_ - a_)))
pg = lambda m: int(ol(m, 'Pgscan:').split(':')[1])  # noqa: E731
w('| user@ Pgscan（oomctl） | %s | %s | %s |' % (n(pg(m0)), n(pg(m1)), n(pg(m1) - pg(m0))))
w('| user@ Pressure Total（oomctl） | 27min 51s | 27min 51s | 精度内无变化 |\n')
w('### 8.3 需要注意和没有读到的\n')
w('- **swap 两次都几乎用满：** `SwapFree` %s → %s，`SwapTotal` %s。这个读数高于 oomctl 显示的 Swap Used Limit 90%%。它是否触发 oomd 处置，这里读不出来。CL87 在 0003 失败约 3 小时后观测到 swap 已满；失败当时的 swap 状态本任务没有依据，失败原因也未查明，这里不下因果结论。' % (m0['meminfo_snapshot']['SwapFree'], m1['meminfo_snapshot']['SwapFree'], m0['meminfo_snapshot']['SwapTotal']))
w('- **oomctl 被过滤：** 只保留全局头和 `user@1000090.service`，其他 %d 个分支按设计未保存。因此 `Swap Monitored CGroups:` 下面显示为空并不说明确实没有被监控的 cgroup。' % m0['oomctl']['other_branches_not_kept'])
w('- **没有读取：** 作业 cgroup 的峰值和 MemoryMax（没有运行作业）、`memory.events`。本工具也不读系统日志和 `dmesg`（CL87 记录该账号无权限）。')
w('- 这些读数说明不了写入作业运行时的内存情况，也不构成启动许可。\n')
w('## 9. 证据与本地状态\n')
w('运行后重新核验（只在本地）：`provenance_problems`、`c2r_local_problems`、`history_problems` 仍为空；stdin 仍为 preflight 19fb7173…、launch 3309611c…、deploy e3de8e32…；`evidence\\launch\\` 不存在；没有 `__pycache__`。原件 `POST_SSH_CHECK.json` 中 `added_outside_expected` 列出的是本次新增的 `evidence/preflight/attempt_01/` 6 个文件，属预期。`final_manifest.json` 未重新生成。\n')
w('**`evidence\\preflight\\attempt_01\\`（runner 写入）：**\n')
w('| 文件 | 字节 | SHA-256 |\n|---|---:|---|')
for p in sorted(A.iterdir(), key=lambda x: x.name.lower()):
    w('| `%s` | %s | %s |' % (p.name, n(p.stat().st_size), sha(p)))
w('\n**`evidence\\preflight\\local_wrapper\\`（SSH 后从会话临时目录复制）：**\n')
w('| 文件 | 字节 | SHA-256 |\n|---|---:|---|')
for p in sorted(W.iterdir(), key=lambda x: x.name.lower()):
    w('| `%s` | %s | %s |' % (p.name, n(p.stat().st_size), sha(p)))
w('\n`LOCAL_PRE_SSH_CHECK.json` 是 SSH 前紧接着那一次核验的输出；`POST_SSH_CHECK.json` 是运行后的输出。\n')
w('## 10. 未验证、未批准\n')
w('- 服务器未做写后目录复核（§1）；其他用户进程只在可读范围内检查（§7）。')
w('- 第 0003 批此前失败的原因未查明，也未判断它是否会重现。')
w('- reserve 之后的真实外壳路径、真实 H5 写入、验证和提交都没有走到。')
w('- 判据通过时的状态可能已变化。launch 会重新观测，以当次结果为准。\n')
w('本任务到此停止。launch 未获批准，需要另行批准。')
(TOOLS / 'PREFLIGHT_REPORT.md').write_bytes(('\n'.join(out) + '\n').encode('utf-8'))
print('written', len(out), 'lines', (TOOLS / 'PREFLIGHT_REPORT.md').stat().st_size, sha(TOOLS / 'PREFLIGHT_REPORT.md'))
