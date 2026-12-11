"""Write the note-02 adoption and audit record (new files only).  Digests and counts are computed from the files.

usage: make_status_note02.py WORKFLOW_RESULT
"""
import collections
import datetime
import hashlib
import json
import pathlib
import sys

W = pathlib.Path(__file__).resolve().parent.parent
R = W / 'records'
T5 = W.parent.parent


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def one(pattern):
    found = sorted(R.glob(pattern))
    if len(found) != 1:
        sys.exit('expected one file for %s, found %d' % (pattern, len(found)))
    return found[0]


src = pathlib.Path(sys.argv[1]).read_bytes()
text = src.decode('utf-8')
audit = json.JSONDecoder().raw_decode(text[text.index('{"done"'):])[0]
copy = R / 'AUDIT_NOTE02_WORKFLOW_RESULT.txt'
with open(copy, 'xb') as f:
    f.write(src)

GROUP = {'monitor': '监视', 'compliance': '纪律', 'completion': '收尾', 'critic': '补漏'}
HANDLED = {
    '新监视或新运行器已处理': 'monitor:W01,W02,W03,W04,W05,W06,W09,W11,W12,W13,W15,W19,W20 compliance:F01,F04 critic:C04,C07',
    '部分处理，余下见第四节': 'monitor:W10,W14 compliance:F02,F03,F08,F09',
    '本次核过': 'completion:N01,N02,N03,N04 critic:C02,C03',
    '问题 1': 'completion:N06 compliance:F11 critic:C01',
    '问题 2': 'monitor:W08 completion:P08',
    '问题 3': 'monitor:W07,W17 critic:C06',
    '问题 4': 'compliance:F05',
    '问题 5': 'completion:S01 compliance:F15',
    '问题 6': 'completion:F04',
    '本次披露或已由说明 01 解决': 'compliance:F06,F10,F19,F22 completion:F10',
    '被驳回或收窄，不采用原结论': 'monitor:W16 completion:S03,N09 critic:C09',
}
disp = {}
for label, spec in HANDLED.items():
    for part in spec.split():
        key, ids = part.split(':')
        for i in ids.split(','):
            disp['%s:%s' % (key, i)] = label
LATER = {'now': '列入其后的取数与核对', 'per_partition': '列入逐分区核对', 'before_seal_review': '列入封存与验收核对',
         'final_report': '列入总报告'}
VERD = {'confirmed': '成立', 'refuted': '驳回', 'unproven': '未证实', None: '未经反驳轮'}
rows, count = [], collections.Counter()
for key, found, check in [(d['key'], d['found'], d['check']) for d in audit['done']] + [('critic', audit['critic'], None)]:
    verdict = {x['id']: x['verdict'] for x in (check or {}).get('verdicts', [])}
    for f in found['findings']:
        v = VERD[verdict.get(f['id'])]
        count[v] += 1
        what = disp.pop('%s:%s' % (key, f['id']), None) or LATER[f['when']]
        rows.append('| %s | %s | %s | %s | %s |' % (GROUP[key], f['id'], f['severity'], v, what))
if disp:
    sys.exit('disposition without a finding: %s' % sorted(disp))

F = lambda p: '`%s`（`%s`）' % (p.name, sha(p))
P = {k: T5 / v for k, v in {
    'note': 'cl534_server_first_and_three_rulings/NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md',
    'supp': 'cl536_rulings_0025/NOTE_02_r2_SUPPLEMENT_01.md',
    'v3': 'cl527_check_discipline_v3/DISPATCH_CHECK_DISCIPLINE_v3.md',
    'n01': 'cl530_rule13_application/NOTE_RULE13_APPLICATION.md'}.items()}
S = W / 'resume01'

doc = f"""# CL477 第二波：纪律 v3 与适用说明 02 的采用，及监视工具的审计

写前读钟：{datetime.datetime.now():%Y-%m-%d %H:%M}（+08:00）。执行方。本记录不改任何已交付文件、不改部署的代码与启动器。

## 一、采用的文件

- 纪律 v3：{F(P['v3'])}；第 13 条的适用说明 01：{F(P['n01'])}。
- 适用说明 02（第 2 版）：{F(P['note'])}，00:19 收到；其补充 01：{F(P['supp'])}，00:32 收到。都不追溯。
- 用户在 00:19 的消息里准许本任务用子代理与多代理编排。这取代各派发里“不使用”一句，只对 CL308 第二波有效。

## 二、审计怎么做的，范围是什么

- 一个只读工作流，7 个代理：三路审计、各一路反驳、一路补漏。每个代理的提示里原样带第 13 条和点名文件表。
- 代理全部工具调用的范围扫描：{F(one('AUDIT_*_AGENT_SCAN_FINAL_OUTPUT.txt'))}。表外 0 次。
- 共 {len(rows)} 条：{'、'.join('%s %d' % kv for kv in sorted(count.items()))}。原样结果：{F(copy)}。
- “成立”是代理读代码所得，不等于在 241 上发生过。没有一条报告已发生的闸失败、真值读取或字节不符。
- 没查：正幅数值的科学正确性；代理没有连 241，也没有算摘要。

## 三、已经做的

1. **换监视。** 旧监视一次只等一个回执，守卫失败、卡住、链中途停、`/home` 监视失效时都叫不醒执行方。
   - 新文件：{F(S / 's84_w2b_watch.template.sh')}、{F(S / 'watch_w2b.py')}；取代 `ssh/s78_w2_watch.template.sh` 与 `ssh/watch_w2.py`（旧文件不动）。
   - 事件：回执、STOP 与 YIELD、链中止、链结束、启动器不在、守卫未查或日志过期、h5py 非 0、CL417 在 GPU 0、`/home` 低于下限、`chain_W2B.out` 非空、阶段超时（正幅 5 h、封存 4 h、验收 2 h）、监视行过期、任一探针失败。
   - 本机演练 30 例、不符 0：{F(one('WATCH_W2B_DRILL_*_OUTPUT.txt'))}。演练只用夹具目录和 shell 函数，241 上没有替身进程。
   - 241 上只读确认（说明 02 A.3）：{F(one('WATCH_W2B_CONFIRM_241_*_OUTPUT.txt'))}。其退出码 1 按脚本定义是“无事件”，不是失败。
   - 只叫醒执行方，不授权在 241 上做任何事。
2. **换运行器：** {F(S / 'run_check2.sh')}。旧运行器把被跑脚本的退出码吞掉。此前各次以其输出里的 `end rc` 行为准。
3. **封存与读取器将要绑定的字节，封存前先核一次：** {F(R / 'BINDING_NOW_CHECK_OUTPUT.txt')}。21 项、不符 0。比了 241 上 37 个文件的摘要（本波各回执、身份映射、偏离记录、`gates_wave1`、`code_wave1`），两波钉的跨波规则，偏离记录里两个 common 摘要，`PUSH58_DONE.md` 的摘要与时间。没比的见该输出末行。
4. **停用：** `s75_guard_coverage.sh`（它的 grep 命令行会被按名计数的 CL417 监视数进去）；`s77_w2_state.sh` 与 `state_now.py`（远端有 here-document，不能证明不写）；启动器的 `probe`、`drill` 两个模式不在 241 上用（`probe` 自称不写，未证明）。

## 四、仍在的限制

- 唤醒只靠本机进程。本机睡眠、断网或会话结束时，241 上只有启动器的两项守卫（CL417、h5py）和阶段自己的监视在管。
- H5GUARD 每个工人退出时才写一行，进行中的分区没有被这个计数实时看着；它也不能证明“没有打开任何 HDF5”，只数两种调用。
- SSH 包装器的编号可能与别的任务相撞、远端失败也退出 0。不改共享包装器；新的取数脚本自己判 rc 与结束标记。
- 规则 12 的旧扫描看不到代理调用与发出的脚本正文；本次补了两个扫描，仍不覆盖共享包装器内部。
- 启动器按说明 01 第 2 点披露所读之处：同账号进程与 GPU 0 进程的命令行。`admission.py` 另读 `/home/thsxw/womd_training/cl213/restart_v2/` 下 08 训练的检查点时间与 `terminal.json`，它的“训练 ok”只指那一个已结束的训练。

## 五、请审查方裁定（链照常在跑，未裁之前只报告）

1. **封存前怎样按住（N2 最后一个分区结束前需要，最早约 14:00）。** 链在分区之间、封存前都不停；`CANCEL` 在 START 之后无效。若分区核对不符，执行方现在只能报告，拦不住封存。**建议：** 准许一个先经你审 SHA 的脚本，用不覆盖方式写 `work/status/STOP_review_<阶段>`，由 `stage.sh` 第 9 行在下一阶段入口拦住；不发信号、不写 YIELD。
2. **链中途停了怎么续（任一阶段边界都可能发生）。** 准入 rc 8（GPU 0 空闲不足 8192 MiB）会让链和启动器一起结束。照原计划重跑会覆盖记录，也没有守卫。**建议：** 停下报告；由你审过的新计划只含剩余阶段，连同带守卫的启动器一起再启动。封存之后任何分区都不重跑。
3. **守卫的空档与带 STOP 的 rc 0。** 守卫每 30 s 查一次，阶段入口只看一瞬间；最后一段之后不再查；封存与验收期间出现 STOP 或 YIELD，链仍可能以 rc 0 结束；准入本身不查 CL417。**建议：** 本次接受这个窗口，另做三项独立读取；有 STOP、YIELD、未查的守卫或非 0 计数时，不报完成，交你裁定。
4. **连接失败能否重试。** 原派发准许“连续 3 次失败，试一次 `rasdial NEWSLAB442`”，v3 第 1 条说异常即停。**建议：** 只对连接失败沿用原规定，每次记下；拒绝与远端非 0 一律即停。未裁之前新监视第一次失败就返回、不重试。
5. **失败时取什么回本机。** 封存或验收失败的样本与报错里会带场景 id；已存的进程显示里有别人的命令行（每行截到 140 至 300 字符）。**建议：** 只取计数、摘要与报错类型，原文件留在 241；已存的显示不另登记，今后只记 pid、用户、显存、类别。
6. **读取器登记的检查点。** 独立核对第 497 行需要读 CL436 的 `womdr/release.py`，本任务没有点名它。**建议：** 点名这一个文件只读；否则报告里这一项写“未核”。

## 六、说明 02 B 节的一例

- `scan_agent_calls.py` 首次运行把 332 次 Read 全判在表外：{F(one('NOTE02S01_AGENT_SCAN_INTERIM_*_OUTPUT.txt'))}。
- 只印原始值的诊断：{F(one('NOTE02S01_AGENT_SCAN_DIAG_*_OUTPUT.txt'))}。原因：存下的提示每行缩进两个空格，文件表解析错，表尾也没截住。
- 新旧 diff：{F(one('NOTE02S01_AGENT_SCAN_DIFF_*_OUTPUT.txt'))}；只再跑一次：{F(one('NOTE02S01_AGENT_SCAN_RERUN_*_OUTPUT.txt'))}，表外 0。预期值未动，未向服务器发送。

## 七、逐条处理

| 来源 | 编号 | 级别 | 反驳轮 | 处理 |
|---|---|---|---|---|
{chr(10).join(rows)}

“列入”的各项尚未做；它们在相应的分区核对、封存与验收核对或总报告里做。

## 八、规则 12 的扫描

随本次交付：`COMMAND_SCAN_NOTE02_OUTPUT.txt`、`COMMAND_SCAN_NOTE02_BODIES_OUTPUT.txt`。摘要表：`SHA256SUMS_CL308_W2_NOTE02.txt`。
"""
out = R / 'STATUS_W2_NOTE02_ADOPTION_AND_AUDIT.md'
with open(out, 'xb') as f:
    f.write(doc.encode('utf-8'))
print(out.name, sha(out))
print('findings', len(rows), dict(count))
