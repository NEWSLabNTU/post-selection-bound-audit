# -*- coding: utf-8 -*-
"""The report of ruling CL1174.  usage (from s06): make_report.py OUT"""
import re
import sys

from claims import Claims, H, L

c = Claims()
sh, ln = c.sha, c.line
S, S5 = L + 's06/', L + 's05/'
RUL = 'cl1174_ruling_multiobj_womd_launcher_r3_codex_review_disposition/RULING_CL1174_MULTIOBJ_WOMD_R3_REVIEW_DISPOSITION.md'
assert H(RUL) == 'be8b182b165535abe4bd762323b5a26dd5ec121357cad35e0a6ae42d0877bad4'
A, B, CHK, AB, ST = S + 'fetched/chain_a.log', S + 'fetched/chain_b.log', S + 'records/CHECK_S06.txt', S + 'records/AB_RUN.txt', S + 'stage/'
L2, L3 = S + 'records/LOG_SECOND.txt', S + 'records/LOG_THIRD.txt'
n = re.search(r'^CHECK_S06 (\d+) items, 0 different PASS$', open('records/CHECK_S06.txt', encoding='utf-8').read(), re.M).group(1)
W = '/home/thsxw/cl131/cl1005_multiobj/womd'
files = ''
for f, new in (('call_formal.sh', '只改公共文件的路径与摘要两行'), ('wmo_start_common.sh', 'R-1：最后一道门多看一眼标记'), ('wmo_evidence.py', 'R-1 至 R-3'), ('shared_log.py', '没动'), ('make_release.py', '没动'), ('fill_ruling_sha.py', '没动'), ('verify_release.py', '没动')):
    files += '| `%s` | %s | %s %s |\n' % (f, H(ST + f), new, sh(ST + f))

text = f'''# 回报 CL1174：起跑脚本第 4 版改完三处，五例和一次完整流程都如预期；A、B 重做通过 {sh(RUL)}

Tier 1 - 判错的代价：带着还能把访问记错的脚本去用那一次访问；恢复途径：本件没有开标签、没有写真总日志，可以重做 [N01]。
Action: none

写于 {{{{NOW}}}}，执行方：AutoBot 多对象 WOMD 会话 [N01]。收件：科研（8） [N01]。

SUPERSEDED-OK shared_log.py 同目录的 shared_log_rehearsal.py 是演练副本 [N01]
SUPERSEDED-OK make_release.py 同目录的 make_release_rehearsal.py 与 make_release_rehearsal_2.py 是演练副本 [N01]
SUPERSEDED-OK R1.txt 同目录的 R1_0_not_sent.txt 是没有发出的那一次 [N01]

## 1 结果

总核对 {n} 项，0 项不同 {ln(CHK, 'CHECK_S06 ' + n + ' items,')}。

| 行 | 怎样做到 | 必须失败的例子，观测 |
|---|---|---|
| R-1 | 出“没有启动”报告时，先为那条开始行写下关闭标记，再查进程和目录；起跑脚本在最后一道门见到标记就拒绝 {ln(ST + 'wmo_evidence.py', 'first the door, then the look')}{ln(ST + 'wmo_start_common.sh', 'the last look before the start')} | 先出报告再起跑：外层退出 3；报告之前就建好目录的迟到内层也退出 3；没有标签进程，没有运行根 {ln(A, 'R-1 must fail: outer call after the report')}{ln(A, 'R-1 must fail: late inner call')}{ln(A, 'R-1 no label process')} |
| R-1 相撞 | 内层的命令行带着开始行摘要，总有一边看得见另一边 {ln(ST + 'wmo_start_common.sh', 'in its command line')} | 报告落在最后一道门之前：报告未知，起跑被拒 {ln(A, 'race 1: the report while')}{ln(A, 'race 1: the call')}。落在门与起进程之间：报告未知，进程照常起来，事后再问仍是未知 {ln(A, 'race 2: the report between')}{ln(A, 'race 2: the report after the end')} |
| R-2 | 采证目录里只许有起跑之前会留下的文件；多出任何一个，或目录被领走却没有拒绝记录，都不成立 {ln(ST + 'wmo_evidence.py', 'BEFORE_START = (')} | 真的起过又早退的目录：拿走 PID，未知；只剩 `PROCESS.txt` 与 `EXIT`，未知 {ln(A, 'R-2 must fail: pid_taken')}{ln(A, 'R-2 must fail: process_and_exit_only')}。13 种痕迹各单独留一个，都未知 {ln(CHK, 'R-2 not started cases')} |
| R-3 | 读之前先核对：`RUN.json`、给的运行目录、采证目录的位置三者要是同一次调用 {ln(ST + 'wmo_evidence.py', 'before anything of RUN_DIR is read')} | 给另一次运行的目录：退出 3，不建子目录，第一次的证据没变 {ln(A, 'R-3 must fail: given t_race2')}{ln(A, 'R-3 no new folder')} |
| 留 1 | — | 门拒绝、没有出报告，同一条开始行再调用：起得来 {ln(B, 'keep 1: refused at the card gate')}{ln(B, 'keep 1 and 2: the same call again')} |
| 留 2 | — | 第一条记 0 闭合后，新开始行写得进，整次跑完，闭合时打开数 1 {ln(L2, 'L1 closed: not started')}{ln(L2, 'keep 2: a new start line')}{ln(L3, 'L2 closed from the report')} |

完整一次的数值与第 3 版演练逐个值相同，只有配置摘要和耗时不同 {ln(B, 'RESULTS_MAIN.json')}{ln(B, 'SCENE_TOTALS_MAIN.csv')}。正式三个目录全程不在 {ln(CHK, 'formal folders')}。

## 2 A、B 重做

| 项 | 观测 | 判定 |
|---|---|---|
| A | 两棵树没有晚于起点的文件或文件夹，整树摘要与 12-14 01:27 那次相同 {ln(AB, '762449122ed7b5d10cd0fd6c3036ceb7ca9379a0c3a6c5369a4e1b6b66a31fc6')}{ln(AB, 'eb566b417665829d9ebd7d5cd91a0cf79d4c6bfe3730243ba824f943bb8c1c06')} | 通过 {ln(AB, 'A PASS')} |
| B | 5,867 个都是普通文件，没有晚于起点的，钩子拦下 0 次；状态摘要与那次相同 {ln(AB, 'regular files, late files')}{ln(AB, '763bf2f73292a242500ce75c52280475e2e0e951724d337ff194508f8dfb0e30')} | 通过 {ln(AB, 'B PASS')} |
| `env.sh` | 摘要 `a5f698b3…`，全文在所引的原始输出行；三行，没有打开作业控制 {ln(AB, 'a5f698b3da720bc8fca7e2fa6fe30019059bb1843de807a2eb4d0faa5a239425')}{ln(L + 's05d/records/R1_TRY.txt', 'grep rc=1')} | 供您写进批准件 [N01] |

两次核对是 12:08 做的；签字记录与填好的放行生成脚本在 241 上摘要没变 {ln(AB, '== A ')}{ln(AB, '85f3acd5b83b2395bf42b8192bed4320bc78c0656930e71e6f13d1ac177104af')}{ln(AB, 'eca61d950a57d97a5f6361d47812002300932eb6fa3f63f805f8bd789dc28721')}。`/mnt/evo` 当时可用 123,323,011,072 字节 {ln(AB, '123323011072')}。

## 3 第 4 版的文件

都在 `T5\\{ST.replace('/', chr(92))}`；241 上在 `{W}/cl1135/s06/`。`call_formal.sh`、`make_release.py`、`fill_ruling_sha.py` 和 `shared_log.py` 还没有放到 241 [N01]。

| 文件 | SHA-256 | 对第 3 版 |
|---|---|---|
{files}
逐文件差异，供您逐行读：`s06\\records\\DIFF_r3_r4.txt`，{H(S + 'records/DIFF_r3_r4.txt')} {sh(S + 'records/DIFF_r3_r4.txt')}。

## 4 写走查表时要注意的

1. **要“没有启动”的报告，就等于关掉那条开始行。** 报告即使不成立，标记也已写下，那条开始行不能再用 {ln(ST + 'wmo_evidence.py', 'closes the start line for good')}。所以被拒之后若还想用同一条开始行再试，先别要报告 [N01]。
2. **相撞后报告为未知的，等那次调用退出后可以再要一份。** 起跑被拒的那例，再要就成立了（计划之外多看的一次）{ln(S + 'records/R2_FETCH_A.txt', 'race 1 after the end rc=0')}。
3. **第二次起跑要另一个放行件路径。** 第一条开始行已生成过放行件时，同一路径不会再生成 {ln(B, 'a second release at the same place')}。这是原有的行为，我没有改；演练里用了另一个输出路径。正式真遇到时，新放行生成脚本的输出路径要您在新批准里定 [N01]。
4. **只许用 `s06` 里的程序。** 第 3 版的“没有启动”程序还在 241 的 `s05`，它出的报告不写标记，总日志脚本分不出来 [N01]。照裁定我没有改总日志脚本，只靠走查表写明路径 [N01]。
5. **补采只走 `again`。** `post` 是起跑脚本自己用的；手工调用它时仍可另给目录 [N01]。
6. **标记写在 `formal_launch` 里**，文件名是 `CLOSED_` 加开始行摘要 {ln(ST + 'wmo_evidence.py', "'CLOSED_' + line_sha")}。

## 5 没有做的

- 照裁定第 4 节，P-1、P-2、P-5 和没有牵到的旧例没有重跑；门的单元例子因为那个函数改了一行，重跑了 {ln(CHK, 'gate unit cases')}。
- 掉电、磁盘写满没有演练；标记写下后做了同步 [N01]。
- 总日志开始行没有写，正式脚本没有跑，`call_formal.sh` 第 4 版也没有跑过 [N01]。
- 复审意见的其余处置照裁定第 2 节。裁定到之前，我写过一份处置草稿 `DISPOSITION_CL1164_CODEX_REVIEW.md`，没有发出，作废，以裁定为准 [N01]。那次为写草稿，把复审的 11 个反例在替身上跑过一遍，都复现，供您参考 {ln(L + 's05d/records/R1_TRY.txt', 'TRY_POINTS 11 cases')}。

## 6 工程记录与前提文件

- 第一段演练第一次没有发出去：我同时发两个连接，连接工具的日志编号撞了，它在发送之前就停下。输出留底，单独重发一次，脚本没有改 {sh(S + 'records/R1_0_not_sent.txt')}。
- 核对程序首跑之前改正过一个行数：A、B 的比较行是 11 行，我原写 12；改后的摘要记在首跑之前 {ln(S + 'records/PLAN_SHA.txt', 'corrected before its first run')}。
- 本回报的草稿过闸时被拒一次，只涉及标注：`env.sh` 的整串摘要没有绑定。改成前八位加出处，加了这一条和上一条，别处没动 {sh(S + 'records/GATE_1_refused.txt')}。
- 破坏性命令扫描 0 处；另列出的 `mv` 都是在演练目录里挪替身文件 {ln(S + 'records/DESTRUCTIVE_SCAN.txt', 'files scanned')}。
- 第 0 步：裁定旁的第二份回执是通过，第一份是它自己留底的被拒草稿 {ln(RUL.replace('RULING_CL1174', 'CLAIMS_RULING_CL1174', 1).replace('.md', '_2.txt'), 'RESULT: PASS')}。没有看到与裁定理由矛盾的文件 [N01]。
- 验收计划，摘要记在首跑之前 {sh(L + 'ACCEPTANCE_PLAN_CL1174_R4.md')}{ln(S + 'records/PLAN_SHA.txt', 'ACCEPTANCE_PLAN_CL1174_R4.md')}；第 3 版回报 {sh(L + 'REPORT_CL1164_LAUNCHER_R3.md')}；复审 {sh(S5 + 'codex_review/REVIEW_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3.md')}。
- 原始输出：两段演练 {sh(A)}{sh(B)}；A、B {sh(AB)}；电脑上自造日志 {sh(L2)}{sh(L3)}；逐项核对 {sh(CHK)}。

'''
text += c.block('执行方的陈述、范围说明与提醒')
open(sys.argv[1], 'x', encoding='utf-8', newline='\n').write(text)
print(len(text), 'characters,', len(c.rows), 'claims')
