"""v3b (reasons: checks/s21_make_final_package_v2.reason.txt, _v3.reason.txt, _v3b.reason.txt; v3 was not run).  CL583 section 4: write FINAL_PACKAGE_CL471_<time>.md (exclusive create).  Every SHA-256 in it is computed here from the file; the
launch versions are compared with the 64-hex digests found in the CL583 ruling itself (read, not typed); the send command of each remote
script is its own header line, read from the file.  Nothing is sent, nothing is started.  Fixed before its run."""
import datetime
import hashlib
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
RULE = H.parent / 'cl583_cl471_r5_final' / 'RULING_CL471_R5_FINAL_NO_R6.md'


def sha(rel):
    p = (H / rel) if not str(rel).startswith('..') else (H / pathlib.PureWindowsPath(rel).as_posix()).resolve()
    return hashlib.sha256(p.read_bytes()).hexdigest()


def header_cmd(rel):
    m = re.search(r'^#\s+(python remote/ssh142\.py 10\.2\.15\.142 --script %s .*)$' % re.escape(rel), (H / rel).read_text(encoding='utf-8'), re.M)
    assert m, rel
    return m.group(1)


def usage(rel, start):
    lines = [x.strip() for x in (H / rel).read_text(encoding='utf-8').splitlines()]
    hit = [x for x in lines if x.startswith(start)]
    assert len(hit) >= 1, (rel, start)
    return hit[0]


ruling = RULE.read_text(encoding='utf-8')
ruling_hex = set(re.findall(r'[0-9a-f]{64}', ruling))
LAUNCH = [('解除 r5', 'remote/release_hold_r5.sh'), ('起动 r4', 'remote/start_v3_2_r4.sh'), ('探测 v5.3', 'remote/watch_probe_v5_3.py'),
          ('观察 v5.4', 'remote/watch_v5_4.py'), ('告警 v3.1', 'checks/s19_watch_alarm_v3_1.py'), ('切换前判定 v2', 'checks/s20_preswitch_judge_v2.py')]
rows = []
for name, rel in LAUNCH:
    h = sha(rel)
    rows.append((name, rel, h, h in ruling_hex))
assert all(r[3] for r in rows), [r for r in rows if not r[3]]
probe = sha('remote/watch_probe_v5_3.py')
SSH = 'python remote/ssh142.py 10.2.15.142 --script %s --timeout %d'


def cmd(rel, timeout=120):
    return SSH % (rel, timeout)


def f(rel):
    return '`%s`' % rel.replace('/', '\\')


steps = [
    ('Q1', '切换之前的只读核对（紧挨 Q2 之前，判定须在 15 分钟内）', [
        ('checks/s19_preswitch_look_142_v1.sh', cmd('checks/s19_preswitch_look_142_v1.sh') + ' > records/<新文件名>.txt', '发往 142（只读）'),
        ('checks/s20_preswitch_judge_v2.py', usage('checks/s20_preswitch_judge_v2.py', 'usage: ')[len('usage: '):].replace('RECORD', 'records/<同一文件>.txt'), '本机判定')]),
    ('Q2', '迁移 r2', [('remote/migrate_v3_2_r2.sh', header_cmd('remote/migrate_v3_2_r2.sh'), '发往 142')]),
    ('Q3', '停止 r2（对 v3.1 发一次 TERM）', [('remote/stop_v3_1_r2.sh', header_cmd('remote/stop_v3_1_r2.sh'), '发往 142')]),
    ('Q4', '起动 r4（只起守护 v3.2，拦截仍在）', [('remote/start_v3_2_r4.sh', header_cmd('remote/start_v3_2_r4.sh'), '发往 142')]),
    ('S14 起动后', '只读核对守护环境里的 TMPDIR（步骤表 S14）', [
        ('checks/s18_env_tmpdir_142_v1.sh', cmd('checks/s18_env_tmpdir_142_v1.sh') + ' > records/<新文件名>.txt', '发往 142（只读）'),
        ('checks/s18_env_tmpdir_judge_v1.py', usage('checks/s18_env_tmpdir_judge_v1.py', 'usage: ')[len('usage: '):].replace('RECORD daemon|training', 'records/<同一文件>.txt daemon'), '本机判定')]),
    ('W0', '起动观察 v5.4、对它的日志布防告警 v3.1（都作为本会话的后台任务），看到 ARMED 与第一轮', [
        ('remote/watch_v5_4.py', re.sub(r'\s*\[[^\]]*\]', '', usage('remote/watch_v5_4.py', 'python -B -u remote/watch_v5_4.py')).replace('<approved sha256>', probe),
         '本机起动（后台任务）；用法行里方括号的可选参数开训时都不用，尤其不用 --once'),
        ('remote/watch_probe_v5_3.py', '无（由观察发送）', '观察每轮核对摘要后把它送进 142 的 python 标准输入（只读）'),
        ('checks/s19_watch_alarm_v3_1.py', re.sub(r'\s*\[[^\]]*\]', '', usage('checks/s19_watch_alarm_v3_1.py', 'usage: ')[len('usage: '):]),
         '本机起动（后台任务）；--log 与观察的相同；方括号的可选参数开训时不用（--after 用默认 0）'),
        ('checks/s18_local_processes_v3.py', usage('checks/s18_local_processes_v3.py', 'usage: ')[len('usage: '):], '本机，每次状态回报')]),
    ('S0', '第一轮读数（就是 W0 的第一轮）', []),
    ('S0R', '放行前只读：对全部 20 批各一次', [
        ('checks/s13_prefreeze_142_v1.sh', cmd('checks/s13_prefreeze_142_v1.sh', 900) + ' > records/<新文件名 A>.txt', '发往 142（只读）'),
        ('checks/s17_uncertain_142_v1.sh', cmd('checks/s17_uncertain_142_v1.sh', 300) + ' > records/<新文件名 B>.txt', '发往 142（只读）'),
        ('checks/s18_prerelease_judge_v1.py', usage('checks/s18_prerelease_judge_v1.py', 'usage: ')[len('usage: '):].rstrip('"').replace('UNCERTAIN_RECORD', 'records/<新文件名 B>.txt').replace('PREFREEZE_RECORD', 'records/<新文件名 A>.txt'), '本机判定')]),
    ('S1', '发送解除 r5（读法：以最后一个词为准，不以 CHECKS_OK 为准）', [('remote/release_hold_r5.sh', header_cmd('remote/release_hold_r5.sh'), '发往 142（不可收回）')]),
    ('S2–S13', '打包守护写汇总、v3.2 冻结、闲卡检查、写配置、前提检查、起动入口、第一训练步、一颗完成、第三颗在空出的卡上起动', []),
    ('S14 开训后', '只读核对训练进程环境里的 TMPDIR（步骤表 S14）', [
        ('checks/s18_env_tmpdir_142_v1.sh', cmd('checks/s18_env_tmpdir_142_v1.sh') + ' > records/<新文件名>.txt', '发往 142（只读）'),
        ('checks/s18_env_tmpdir_judge_v1.py', usage('checks/s18_env_tmpdir_judge_v1.py', 'usage: ')[len('usage: '):].replace('RECORD daemon|training', 'records/<同一文件>.txt training'), '本机判定')]),
]
others = [('remote/switch_check_v3_2_r2.sh', header_cmd('remote/switch_check_v3_2_r2.sh'), '只读，切换各组条件的报告'),
          ('checks/s11_acceptance_compare_142_v3.sh', cmd('checks/s11_acceptance_compare_142_v3.sh'), '只读，冻结后比对 0001 的 acceptance'),
          ('remote/stop_pilot2_monitor_v2.sh', header_cmd('remote/stop_pilot2_monitor_v2.sh'), '停遗留的试跑监视（发信号，须另行裁定）'),
          ('checks/s11_hold_look_142_v1.sh', cmd('checks/s11_hold_look_142_v1.sh'), '只读，只用于切换之前（守护模式写死 v3_1）')]
tools = ['remote/ssh142.py', 'remote/known_hosts_142']
docs = [('步骤表（S1 读法已加，CL583）', 'records/s21_step_table_final.md'), ('计数表', 'records/s20_count_table_final.md'),
        ('前提', 'records/s20_prereqs_final.md'), ('已知缺陷之一：步骤表第 5 节 K1–K12 与第 5.2 节', 'records/s21_step_table_final.md'),
        ('已知缺陷之二：上一份停止报告第 7 节', 'REPORT_CL471_CL580_RELEASE_R5_STOP_20261123.md'),
        ('已知缺陷之三：再上一份停止报告第 7 节', 'REPORT_CL471_CL565_PACKAGE_STOP_20261123.md'),
        ('已知缺陷之四：CL555 停止报告第 7 节', 'REPORT_CL471_CL555_PACKAGE_STOP_20261123.md')]

now = datetime.datetime.now().astimezone()
name = 'FINAL_PACKAGE_CL471_%s.md' % now.strftime('%Y%m%dT%H%M%S')
out = ['# CL471 开训整包清单（CL583 第 4 节）', '',
       '生成于 %s，由 `checks\\%s` 生成。本文件里的每个 SHA-256 都由该脚本从文件算出；开训版本的六个摘要与 CL583 裁定文件里出现的摘要逐一比对。'
       '没有发送任何东西，没有起动任何东西，没有用代理，没有重跑演练。' % (now.isoformat(timespec='seconds'), pathlib.Path(__file__).name), '',
       '本文件取代 `FINAL_PACKAGE_CL471_20261123T1433.md` 与 `FINAL_PACKAGE_CL471_20261123T143357.md`（生成器 v1、v2 的输出：v1 的 W0 两条命令照抄了用法行里方括号的可选参数，含 --once；v2 的文件头仍写由 v1 生成）；生成器 v3 没有运行（格式化写错，运行之前发现）。原因：`checks\\s21_make_final_package_v2.reason.txt`、`checks\\s21_make_final_package_v3.reason.txt`、`checks\\s21_make_final_package_v3b.reason.txt`。', '',
       '依据：`..\\cl583_cl471_r5_final\\RULING_CL471_R5_FINAL_NO_R6.md`（`%s`）。' % hashlib.sha256(RULE.read_bytes()).hexdigest(), '',
       '**用处：** Wayformer 三颗种子是论文第二个模型的复现依据；这份清单按步骤表的顺序列出放行前走查要逐行对照的每一个文件、摘要与命令。', '',
       '## 0 开训时用的版本（与 CL583 第 4 节比对）', '', '| 名称 | 文件 | SHA-256 | 在 CL583 里 |', '|---|---|---|---|']
out += ['| %s | %s | `%s` | %s |' % (n, f(r), h, '相符' if ok else '**不符**') for n, r, h, ok in rows]
out += ['', '## 1 发送与起动的顺序（按 `records\\s21_step_table_final.md`）', '',
        '命令都在任务目录 `D:\\Codex\\2026-10-23\\task-5\\cl471_wayformer_training` 下执行；`<新文件名>` 每次用一个没用过的名字（不覆盖）。'
        'ssh142.py 不论远端返回码都以 0 退出，回执看它印出的 `[ssh_log] … rc=` 与脚本最后一个词。', '',
        '| 步骤 | 做什么 | 文件 | SHA-256 | 命令原文 | 去向 |', '|---|---|---|---|---|---|']
for label, what, items in steps:
    if not items:
        out.append('| %s | %s | 无 | 无 | 无：不由人发送或起动，见步骤表同名行 | 无 |' % (label, what))
    for i, (rel, c, where) in enumerate(items):
        out.append('| %s | %s | %s | `%s` | `%s` | %s |' % (label if i == 0 else '', what if i == 0 else '', f(rel), sha(rel), c, where))
out += ['', '## 2 发送工具', '', '| 文件 | SHA-256 |', '|---|---|']
out += ['| %s | `%s` |' % (f(r), sha(r)) for r in tools]
out += ['', '## 3 包里不在步骤表上的文件（已演练；发送前同样要按摘要批）', '', '| 文件 | SHA-256 | 命令原文 | 用途 |', '|---|---|---|---|']
out += ['| %s | `%s` | `%s` | %s |' % (f(r), sha(r), c, u) for r, c, u in others]
out += ['', '## 4 表格与已知缺陷', '', '| 内容 | 文件 | SHA-256 |', '|---|---|---|']
out += ['| %s | %s | `%s` |' % (n, f(r), sha(r)) for n, r in docs]
out += ['', '## 5 本清单没有做的', '',
        '- 没有向 142 发送任何东西；拦截、守护与打包守护都没动。',
        '- 没有起动观察 v5.4 与告警 v3.1；本机现在跑的仍是观察 v4.1、两个告警与旧实例（按 CL548）。',
        '- 遗留试跑监视的停止脚本发信号，不在 CL583 批准的范围内，列在第 3 节只供走查。', '']
text = '\n'.join(out)
with open(H / name, 'x', encoding='utf-8', newline='\n') as fh:
    fh.write(text)
print('WROTE %s sha256=%s rows=%d launch_matches=%d/6' % (name, hashlib.sha256(text.encode('utf-8')).hexdigest(), len(out), sum(r[3] for r in rows)))
