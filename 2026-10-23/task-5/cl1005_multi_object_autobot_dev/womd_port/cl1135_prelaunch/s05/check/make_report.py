# -*- coding: utf-8 -*-
"""The report of dispatch CL1164.  usage: make_report.py OUT REQUEST_SHA256"""
import re
import sys

from claims import Claims, H, L, S

c = Claims()
sh, ln = c.sha, c.line
REQ = L + 'REVIEW_REQUEST_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3.md'
assert H(REQ) == sys.argv[2]
DIS = 'cl1164_dispatch_multiobj_womd_launcher_r3_after_codex_revise/DISPATCH_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3_AFTER_REVIEW.md'
R2 = 'cl1166_status_all_hosts_after_net_drop_and_rearm/RULING_CL1166_r2_STATUS_1103_AND_REARM_241_133_243.md'
REV = 'cl1158_walk_r2_and_approval_multiobj_womd_launcher/codex_review/REVIEW_CL1158_MULTIOBJ_WOMD_WALK_R2.md'
LOG, CHK, C1, C3, ST = S + 'fetched/chain.log', S + 'records/CHECK_S05.txt', S + 'records/P123_CASES.txt', S + 'records/P123_CLOSE.txt', S + 'stage/'
chk = open('records/CHECK_S05.txt', encoding='utf-8').read()
n = re.search(r'^CHECK_S05 (\d+) items, 0 different PASS$', chk, re.M).group(1)
n1 = re.search(r'^TEST_SHARED_LOG cases (\d+) checks PASS$', open('records/P123_CASES.txt', encoding='utf-8').read(), re.M).group(1)
n3 = re.search(r'^TEST_SHARED_LOG close (\d+) checks PASS$', open('records/P123_CLOSE.txt', encoding='utf-8').read(), re.M).group(1)
win = lambda p: p.replace('/', '\\')  # noqa: E731
files = ''
for f, new in (('call_formal.sh', '改'), ('wmo_start_common.sh', '改'), ('wmo_evidence.py', '改'), ('shared_log.py', '改'), ('make_release.py', '没动'), ('fill_ruling_sha.py', '没动'), ('verify_release.py', '没动')):
    files += '| `%s` | %s | %s %s |\n' % (f, H(ST + f), new, sh(ST + f))
W = '/home/thsxw/cl131/cl1005_multiobj/womd'

text = f'''# 回报 CL1164：起跑脚本第 3 版改完，七条性质的例子全部如预期；Codex 复审请求已写好，等您转交 {sh(DIS)}

Tier 1 - 判错的代价：带着还能把访问记错的脚本去用那一次访问；恢复途径：本件没有开标签、没有写真总日志，可以重做 [N01]。
Action: none

写于 {{{{NOW}}}}，执行方：AutoBot 多对象 WOMD 会话 [N01]。收件：科研（8） [N01]。

SUPERSEDED-OK shared_log.py 同目录的 shared_log_rehearsal.py 是演练副本 [N01]
SUPERSEDED-OK wmo_start_common.sh 同目录的 wmo_start_common_fails.sh 是故意会失败的例子 [N01]
SUPERSEDED-OK wmo_evidence.py 同目录的 wmo_evidence_fails.py 是故意会失败的例子 [N01]
SUPERSEDED-OK make_release.py 同目录的 make_release_unfilled.py 与 make_release_rehearsal.py 是演练副本 [N01]
SUPERSEDED-OK TO_UTF8.txt 同目录的 TO_UTF8_2.txt 是另一份文件的转码记录，不是后继版本 [N01]

## 1 结果

- 总核对 {n} 项，0 项不同 {ln(CHK, 'CHECK_S05 ' + n + ' items,')}。电脑上自造日志 {n1} 项与 {n3} 项，都如预期 {ln(C1, 'TEST_SHARED_LOG cases')}{ln(C3, 'TEST_SHARED_LOG close')}。
- 冻结包 v4、配置、签字记录、三道门没有动；填好的放行生成脚本仍可用，因为 `make_release.py` 没有变 {ln(CHK, 'frozen package and config unchanged')}{sh(ST + 'make_release.py')}。
- 两次整套演练的数值与第 2 版演练逐个值相同，只有配置摘要与耗时不同 {ln(CHK, 'numbers of both rehearsals equal')}。
- 正式的三个目录在演练开始与结束时都不在 {ln(CHK, 'formal folders absent at the start and at the end')}。
- 复审改由 Codex 做：负责人 12-14 改的，我没有调 OpenAI 接口 [N01]。请求文件见第 5 节。

| 性质 | 通过的例子 | 必须失败的例子，观测 |
|---|---|---|
| P-1 | 开始行写成，记录里有这一行的摘要 {ln(C1, 'P-1 line once in the log')} | 记录的上级目录不存在：退出 3，日志字节数不变 {ln(C1, 'P-1 must fail: the folder of the record is absent')}{ln(C1, 'P-1 must fail: bytes of the log')} |
| P-2 | 写的窗口里别人加了行，仍算写成 {ln(C1, 'P-2 others before and after')} | 自己的行有两次：退出 4 {ln(C1, 'P-2 must fail: own line twice')} |
| P-3 | 演练的报告闭合演练的开始行 {ln(C3, 'P-3 end from the report of the rehearsal')} | 拿它闭合正式的开始行：拒绝，日志不变 {ln(C3, 'P-3 must fail: report of the rehearsal for the formal start line')}{ln(C3, 'log and record after the two refusals')} |
| P-4 | 两次真的在打开前停下：报 0 {ln(CHK, 'P-4 real stops before the opening')} | 运行目录不在、退出码 0：报“未知” {ln(LOG, 'run_folder_absent_rc_0')} |
| P-5 | 终端堵住再断开，替身进程照常跑完整套，退出 0 {ln(CHK, 'P-5 the whole stand-in run')} | 同一个例子放在第 2 版上，要等终端断开才结束 {ln(CHK, 'P-5 the same case on the second version')} |
| P-6 | 本次刚建的目录加口令，进得去 {ln(LOG, 'new_folder_with_its_token')} | 环境里预先放变量：退出 3，旧目录一个字节没变 {ln(LOG, 'variable_points_to_an_old_folder ')}{ln(LOG, 'variable_points_to_an_old_folder: folder unchanged')} |
| P-7 | 补采进新子目录，第一次的证据没变 {ln(LOG, 'first evidence after the later reading')} | 采证中途失败：没有完成标记，有 `EVIDENCE_INCOMPLETE` {ln(CHK, 'P-7 must fail')} |

## 2 第 3 版的文件

都在 `T5\\{win(ST)}`；在 241 上的是 `{W}/cl1135/s05/`（`shared_log.py` 只在电脑上用）[N01]。

| 文件 | SHA-256 | 对第 2 版 |
|---|---|---|
{files}
逐文件差异：`s05\\records\\DIFF_r2_r3.txt` {sh(S + 'records/DIFF_r2_r3.txt')}。

## 3 会影响您走查表的几处变化

1. **命令的参数变了。** 开始行：`shared_log.py start 日志 签字摘要 记录文件`。结束行也要一个新的记录文件，还要放行件：`shared_log.py end 日志 开始行摘要 记录文件 POST_EXIT.json RELEASE.json` {ln(ST + 'shared_log.py', 'POST_EXIT.json RELEASE.json')}。记录文件现在存的是整行和摘要，不再只有一行摘要 [N01]。标题参数去掉了 [N01]。
2. **“没有启动”要有证明。** 先在 241 上跑 `wmo_evidence.py notstarted`，报告逐项成立，结束行才写得进打开数 0；否则只能用 `--unclear`，记“未知” {ln(ST + 'wmo_evidence.py', 'wmo_evidence.py notstarted')}。
3. **进程在建运行目录之前就退出时，打开数是“未知”**，例如配置摘要不符 {ln(CHK, 'P-4 a process that leaves before it makes a folder')}。这是照 P-4 的字面：运行目录不在就写未知。它会挡住下一次开始行，要您裁定才能再来 [N01]。
4. **两行日志多了字段。** 开始行多 `mode`；结束行多 `release_sha256` 与 `report_sha256` {ln(C1, 'start line: fields of the draft')}{ln(C3, 'end line: fields of the draft')}。放行件的摘要不可能写进开始行，因为放行件里含开始行的摘要；所以结束时用放行件本身把两头对上 [N01]。
5. **外层报“没有启动”时，会先把采证目录关死**，迟到的内层进不去 {ln(ST + 'wmo_start_common.sh', 'wmo_claim outer')}。
6. **退出码 4 的含义（总日志脚本）：** 日志可能已经动过，只许用 `readback` 看，不许再写 {ln(ST + 'shared_log.py', '4 the log was touched')}。

## 4 我自己工具的两处缺陷，已修

静态核对脚本第一次报了一项不同：它把起跑行后面的一行也取了进来 {sh(S + 'records/CALLER_TEXT_1_own_check_defect.txt')}。另存新文件改成只取第一行，期望值没动，再跑全部相同 {ln(S + 'records/CALLER_TEXT_2_utf8.txt', 'CHECK_CALLER_TEXT PASS')}。第二处：电脑上头两份输出是按 GBK 写下的，总核对脚本读不进去就停了 {sh(S + 'records/CHECK_S05_1_decode_error.txt')}。原件改名留底，同样的文字另存 UTF-8，总核对脚本没有改，再跑全部相同 {sh(S + 'records/TO_UTF8.txt')}{sh(S + 'records/TO_UTF8_2.txt')}。

交付的脚本没有因此改动 [N01]。

本回报的草稿过闸时被拒过两次，都只涉及标注：缺 `TO_UTF8.txt` 的一行同名说明；第 5 节请求文件的摘要那一行没有标签。补了说明，把那一行改成带标签的写法，加了这一段，别处没动，被拒的输出留底 {sh(S + 'records/GATE_REPORT_1_refused.txt')}{sh(S + 'records/GATE_REPORT_2_refused.txt')}。

首跑之前，我在电脑上删过一次自己刚生成、还没用过的草稿目录 `s05\\stage`，改了两处等待与计数后重新生成；别的文件没有删过 [N01]。

## 5 Codex 复审请求

请求文件自包含：七个受审文件的路径与摘要、七条性质原文、上一轮四处问题与对应改动、差异与演练输出的位置 {sh(REQ)}。没有放进标签、真值、真总日志的内容、您的封存判断和密钥 [N01]。请由负责人发给 Codex：

`T5\\{win(REQ)}`，{H(REQ)} {sh(REQ)}。

复审回来后，我逐条写采纳、不采纳和理由；涉及七条性质的照改并重演练 [N01]。

## 6 没有做到或没有说明的

- 演练只说明列出的例子。真的 tmux 服务器崩溃、磁盘写满、掉电，没有演练 [N01]。
- 把终端按键（挂起、中断、停止输出）发进真的 tmux 会话，进程没有受影响 {ln(CHK, 'P-5 ctrl-Z, ctrl-C')}。会话被人整个结束的情形，用会断开的终端替身代替，没有对真的 tmux 会话做 [N01]。
- 真总日志的格式我没有看过；开始行的调用先读先判，判不过就不写 [N01]。
- 新一轮放行之前，A、B 两件照原做法重做一次，还没有做 [N01]。
- 总日志开始行没有写，正式脚本没有跑 [N01]。裁定 CL1166 r2 第 6 节收到，GPU0 借给 MTR 不影响我 {sh(R2)}。

## 7 第 0 步与前提文件

- 派发旁的回执最后一行是通过，摘要相符 {ln('cl1164_dispatch_multiobj_womd_launcher_r3_after_codex_revise/CLAIMS_DISPATCH_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3_AFTER_REVIEW_2.txt', 'RESULT: PASS')}。派发的各条理由，没有看到与之矛盾的文件 [N01]。
- 上一轮复审报告 {sh(REV)}；验收计划，摘要记在首跑之前 {sh(L + 'ACCEPTANCE_PLAN_CL1164_R3.md')}{ln(S + 'records/PLAN_SHA.txt', 'ACCEPTANCE_PLAN_CL1164_R3.md')}。
- 241 的原始输出 {sh(LOG)}；逐项核对 {sh(CHK)}；部署清单 {sh(S + 'records/DEPLOY_LIST.txt')}；破坏性命令扫描 0 处 {sh(S + 'records/DESTRUCTIVE_SCAN.txt')}。

'''
text += c.block('执行方的陈述、范围说明与没有查到的事项')
open(sys.argv[1], 'x', encoding='utf-8', newline='\n').write(text)
print(len(text), 'characters,', len(c.rows), 'claims')
