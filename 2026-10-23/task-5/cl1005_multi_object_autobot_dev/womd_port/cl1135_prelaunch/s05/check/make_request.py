# -*- coding: utf-8 -*-
"""The review request for Codex (dispatch CL1164 section 3, changed by the owner on 12-14: Codex instead of the API).  usage: make_request.py OUT"""
import re
import sys

from claims import Claims, H, L, S

c = Claims()
sh, ln = c.sha, c.line
DIS = 'cl1164_dispatch_multiobj_womd_launcher_r3_after_codex_revise/DISPATCH_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3_AFTER_REVIEW.md'
REV = 'cl1158_walk_r2_and_approval_multiobj_womd_launcher/codex_review/REVIEW_CL1158_MULTIOBJ_WOMD_WALK_R2.md'
LOG, CHK = S + 'fetched/chain.log', S + 'records/CHECK_S05.txt'
ST = S + 'stage/'
# the seven properties, word for word from the dispatch, without its own tags
props = []
for x in open('../../../../' + DIS, encoding='utf-8').read().split('\n'):
    if re.match(r'\| P-\d \|', x):
        props.append(re.sub(r' ?\[[CN]\d\d\]', '', x))
assert len(props) == 7

rows = ''
for n, what in (('call_formal.sh', '正式起跑的调用脚本，没有运行过'), ('wmo_start_common.sh', '门、会话、采证目录、监视'), ('wmo_evidence.py', '退出后的报告、采证检查、补采、“没有启动”的报告'), ('shared_log.py', '总日志的开始行、读回、结束行；在电脑上跑'),
                ('make_release.py', '放行件生成，与第 2 版逐位相同'), ('fill_ruling_sha.py', '同上'), ('verify_release.py', '同上')):
    rows += '| `%s` | `T5\\%s` | %s | %s %s |\n' % (n, (ST + n).replace('/', '\\'), H(ST + n), what, sh(ST + n))
drows = ''
for n, what in (('call_rehearsal.sh', '演练的调用脚本，与正式那份差 4 行'), ('shared_log_rehearsal.py', '演练的日志脚本，与正式那份差 3 行'), ('chain_s05.sh', '241 上整条演练链'), ('t_p6.sh', 'P-6 的例子'), ('t_post.py', 'P-4 的例子'), ('t_notstarted.sh', '“没有启动”的例子'),
                ('t_evidence.sh', '采证检查的例子'), ('pty_host.py', '会堵住、会断开的终端替身'), ('noisy.py', '大量写错误输出的替身程序')):
    drows += '| `%s` | %s | %s %s |\n' % (n, H(ST + n), what, sh(ST + n))

text = f'''# 复审请求 CL1164：AutoBot 多对象 WOMD 起跑脚本第 3 版，请找七条性质里还能被破坏的地方

Tier 1 - 判错的代价：访问用掉之后，日志或报告仍可能把它记成没用，或总日志留下配不上的行；恢复途径：本件只读、只看本机文件，不开标签，可以重做 [N01]。
Action: read-only

写于 {{{{NOW}}}}，执行方：AutoBot 多对象 WOMD 会话（Claude 家族）。收件：Codex（GPT 家族），由负责人转交 [N01]。`T5` 是 `D:\\Codex\\2026-10-23\\task-5` [N01]。

SUPERSEDED-OK shared_log.py 同目录的 shared_log_rehearsal.py 是演练用的副本，不是后继版本 {sh(ST + 'shared_log.py')}
SUPERSEDED-OK wmo_start_common.sh 同目录的 wmo_start_common_fails.sh 只用在 P-7 的失败例子里 {sh(ST + 'wmo_start_common.sh')}
SUPERSEDED-OK wmo_evidence.py 同目录的 wmo_evidence_fails.py 是故意会失败的副本 {sh(ST + 'wmo_evidence.py')}
SUPERSEDED-OK make_release.py 同目录的 make_release_unfilled.py 与 make_release_rehearsal.py 是演练副本 {sh(ST + 'make_release.py')}

## 0 背景，只讲事实

- 这项分析要打开 WOMD 评估标签一次。标签进程在开始扫描时独占新建一份访问记录；记录一旦建成，不管后面成败，这一次就算用掉，不能重读 [N01]。
- 次序是：电脑上写总日志开始行并读回，241 上生成放行件，调用一次 `call_formal.sh`，进程退出后取回报告，电脑上写结束行 [N01]。
- 上一轮复审（Codex，结论 REVISE）看的是第 2 版 {sh(REV)}。统筹核过代码，认定其中几处属实，写成七条性质让我改 {sh(DIS)}。改法由我定 [N01]。
- 正式的调用脚本、放行生成脚本、日志脚本都没有对正式目录或真总日志运行过。演练用合成标签、演练目录和自造日志 [N01]。
- 冻结的分析程序、它的配置、签字记录和三道起跑门这次都没有动 [N01]。

## 1 上一轮指出的四处问题，和第 3 版对应的改动

| 上一轮的问题（我的概括，原文见报告第 1、2、3、5 问） | 第 3 版怎样做 | 性质 |
|---|---|---|
| 总日志先追加、后建回执：回执建不成时，行已经在日志里；写的窗口里别人追加一行就误报 | 先把整行和它的摘要写进本机记录并同步，再碰日志；写后看自己的行是否恰好一次、原有字节是否没变 {ln(ST + 'shared_log.py', 'keep(record, ')}{ln(ST + 'shared_log.py', 'made_before_the_log_was_touched')} | P-1、P-2 |
| 结束行不核对报告是不是同一次运行的 | 报告带上运行身份；结束行要求模式、运行根、配置、放行件摘要、开始行摘要都与未闭合的开始行和放行件一致 {ln(ST + 'shared_log.py', 'def same_run(')} | P-3 |
| 证据缺失时打开数可能写成 0 | 0 要八项正面证据全部成立；记录完整且属于本次运行才写 1；其余写“未知”。“没有启动”也要服务器一侧的报告证明 {ln(ST + 'wmo_evidence.py', 'proof = {')}{ln(ST + 'wmo_evidence.py', 'def notstarted(')} | P-4 |
| 起跑与采证的外壳会伤到进程或误报：错误输出经 `tee` 回终端；环境变量能进内层；完成标记无条件写，补采撞旧文件 | 标签进程自成会话，三个标准流都不接终端；内层只认本次外层刚建的目录加一次性口令，外层可以把目录关死；完成标记要两步都成功，补采进新子目录 {ln(ST + 'call_formal.sh', 'setsid ionice')}{ln(ST + 'wmo_start_common.sh', 'wmo_inside() {')}{ln(ST + 'wmo_start_common.sh', 'EVIDENCE_INCOMPLETE')} | P-5、P-6、P-7 |

## 2 要核的七条性质（派发 CL1164 第 1 节原文）

| 编号 | 性质 | 护的是什么 | 必须失败的情形 |
|---|---|---|---|
{chr(10).join(props)}

出处：{sh(DIS)}

统筹写明不采纳、这一轮不用再提的三处：与别的写者建共同互斥；把放行前对 5,867 个评估文件的状态核对扩成预读；为真日志的编码与换行另做探查 {sh(DIS)}。

## 3 请回答

1. 七条性质里，哪一条在第 3 版里仍然能被破坏？请给出代码路径：文件、行、触发条件、后果 [N01]。
2. 从第 2 版到第 3 版的差异，有没有弄坏原来成立的东西？重点是起跑那一行加的 `setsid`、输出改向、外层关目录的次序，以及正常路径会不会误拒 [N01]。
3. 你回答上面两问时还缺哪些事实？请列出来 [N01]。

每条意见请写明它会造成什么后果；不涉及后果的措辞意见不用写 [N01]。请给总的结论：CLEAN 或 REVISE [N01]。

## 4 受审文件（路径与 SHA-256）

| 文件 | 路径 | SHA-256 | 说明 |
|---|---|---|---|
{rows}
逐文件差异（七个文件，第 2 版对第 3 版，两版摘要都在各段开头）：`T5\\{(S + 'records/DIFF_r2_r3.txt').replace('/', chr(92))}`，{H(S + 'records/DIFF_r2_r3.txt')} {sh(S + 'records/DIFF_r2_r3.txt')}。
第 2 版的文件在 `T5\\{(L + 's01/stage_r2').replace('/', chr(92))}` [N01]。

## 5 演练与核对

| 文件（都在 `s05\\stage`） | SHA-256 | 用途 |
|---|---|---|
{drows}
- 验收计划，首跑之前写定：`ACCEPTANCE_PLAN_CL1164_R3.md`，{H(L + 'ACCEPTANCE_PLAN_CL1164_R3.md')} {sh(L + 'ACCEPTANCE_PLAN_CL1164_R3.md')}
- 241 整条演练链的原始输出：`s05\\fetched\\chain.log`，{H(LOG)} {sh(LOG)}
- 逐项核对，观测值与写定的值并排：`s05\\records\\CHECK_S05.txt`，{H(CHK)} {sh(CHK)}
- 电脑上自造日志的输出：`s05\\records` 里的 `P123_CASES.txt`、`P123_REHEARSE.txt`、`P123_CLOSE.txt` {sh(S + 'records/P123_CASES.txt')}{sh(S + 'records/P123_REHEARSE.txt')}{sh(S + 'records/P123_CLOSE.txt')}
- 各演练副本与正式文件的逐行差异：`s05\\records` 里名字以 `DIFF_` 开头的文件 [N01]。

演练能说明的只是这些例子；其他路径要靠读代码 [N01]。

## 6 你可以读的，和不要碰的

可以读：下面访问块列出的目录 [N01]。冻结的分析程序在 `T5\\cl1005_multi_object_autobot_dev\\womd_port\\code`，标签进程是其中的 `wmo_label.py`，访问记录与服务器日志的写法在 `wmo_gate.py` 与 `wmo_common.py` {sh('cl1005_multi_object_autobot_dev/womd_port/code/wmo_label.py')}{sh('cl1005_multi_object_autobot_dev/womd_port/code/wmo_gate.py')}{sh('cl1005_multi_object_autobot_dev/womd_port/code/wmo_common.py')}。

不要读、不要列：任何真值、封存、确认集的目录；真总日志所在的 `T5\\cl250_womd_eval_ledger_forward`；名字以 `cl` 加数字加 `s_` 开头的目录 [N01]。不连服务器，不运行起跑、放行、日志脚本，不改受审文件 [N01]。

## 7 交回

写一份 `REVIEW_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3.md` 到访问块里的写入目录，先写结论，再逐问作答，末尾附 claims 块并通过 commit_gate [N01]。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪些地方。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 {sh('cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md')}。

```access
READ   | pc  | T5\\cl1005_multi_object_autobot_dev
WRITE  | pc  | T5\\{(S + 'codex_review').replace('/', chr(92))}\\*
READ   | pc  | T5\\cl1164_dispatch_multiobj_womd_launcher_r3_after_codex_revise
READ   | pc  | T5\\cl1158_walk_r2_and_approval_multiobj_womd_launcher
READ   | pc  | T5\\cl635_skills_release_active
FORBID | pc  | T5\\cl250_womd_eval_ledger_forward
FORBID | 241 | *
FORBID | 142 | *
FORBID | 118 | *
FORBID | 243 | *
```

'''
text += c.block('执行方的请求、概括、范围、约束与说明')
open(sys.argv[1], 'x', encoding='utf-8', newline='\n').write(text)
print(len(text), 'characters,', len(c.rows), 'claims')
