# -*- coding: utf-8 -*-
"""The disposition of the Codex review 5a66790b, point by point.  usage (from s05d): make_disposition.py OUT"""
import sys

from claims import Claims, H, L, S

c = Claims()
sh, ln = c.sha, c.line
REV = S + 'codex_review/REVIEW_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3.md'
assert H(REV) == '5a66790b085f62fd1d9b89cad491fd56e3a8315e4f364cf8f4c7ece764cbb494'
DIS = 'cl1164_dispatch_multiobj_womd_launcher_r3_after_codex_revise/DISPATCH_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3_AFTER_REVIEW.md'
APP = 'cl1158_walk_r2_and_approval_multiobj_womd_launcher/APPROVAL_CL1158_MULTIOBJ_WOMD_LAUNCHER_BY_SHA.md'
D = L + 's05d/'
TRY, EVI, COM, LOGP = D + 'records/R1_TRY.txt', S + 'stage/wmo_evidence.py', S + 'stage/wmo_start_common.sh', S + 'stage/shared_log.py'
CHAIN, CLOSE = S + 'fetched/chain.log', S + 'records/P123_CLOSE.txt'
LAB = 'cl1005_multi_object_autobot_dev/womd_port/code/wmo_label.py'
t = lambda x: ln(TRY, x)  # noqa: E731

text = f'''# 处置 CL1164：Codex 对起跑脚本第 3 版的复审，必修 2 条、可缓 3 条、不采纳 8 条，请裁定 {sh(REV)}

Tier 1 - 判错的代价：漏掉该修的，总日志可能把用掉的一次访问记成没用；恢复途径：本件只写处置，没有改脚本，没有写开始行，可以重做 [N01]。
Action: none

写于 {{{{NOW}}}}，执行方：AutoBot 多对象 WOMD 会话 [N01]。收件：科研（8） [N01]。

SUPERSEDED-OK shared_log.py 同目录的 shared_log_rehearsal.py 是演练副本 [N01]
SUPERSEDED-OK wmo_start_common.sh 同目录的 wmo_start_common_fails.sh 是故意会失败的例子 [N01]
SUPERSEDED-OK wmo_evidence.py 同目录的 wmo_evidence_fails.py 是故意会失败的例子 [N01]

## 1 结论

- 我同意 REVISE [N01]。复审的事实没有说错：它推演的几条，我在 241 的替身目录上逐一跑了，11 个观测都与它说的相同 {t('TRY_POINTS 11 cases')}。
- 但各条轻重差得多 [N01]。我按两问分类：照正式次序走，会不会走到；走到了，会不会把账记错 [N01]。
- 最重的一条是我的疏漏：反例就在我自己的演练输出里，我当成“该通过的例子”写进了计划，没有看出它同时证明了总日志会记错 {ln(CLOSE, 'not started, shown by the server')}。
- 受审脚本没有动，开始行没有写 [N01]。

| 编号 | 复审位置 | 意见 | 处置 |
|---|---|---|---|
| A | 1.1 | 旧的“未启动”报告能把用过的开始行记成 0 | **必修** [N01] |
| B | 1.2 | 给 A 补采时可以读到 B 的目录 | **必修**，改动很小 [N01] |
| C | 1.3 第一行 | 接收端只看“全部为真”，不看项目齐不齐 | 可缓，建议随 A 一起改 [N01] |
| D | 1.5 | 别用途的行在备注里提到本用途，会误报 | 可缓，建议随 A 一起改 [N01] |
| E | 1.4 | 服务器日志的副本截断，检查看不出 | 可缓，建议随 B 一起改 [N01] |
| F | 1.3 第二行 | 事件阶段的顺序不可能 | 不采纳 [N01] |
| G | 1.3 第三行 | 只剩 `attempt` 的残缺记录报成 1 | 不采纳 [N01] |
| H | 1.4 | `SUPPLEMENT_COMPLETE` 的含义有限 | 不采纳 [N01] |
| I | 1.6 | 外层失联后，迟到的内层仍可进入 | 不单独改，危害由 A 消除 [N01] |
| J | 第 2 问 | `setsid` 可能另外派生进程 | 不采纳，事实已补上 [N01] |
| K | 第 2 问 | 采卡卡住时两种标记都没有 | 不采纳 [N01] |
| L | 第 2 问 | 服务器日志在场但为空，标成不完整 | 不采纳 [N01] |
| M | 第 2 问 | 演练放行件的 `mode` 与报告不同 | 不改，复审也说不宜改 [N01] |

P-1、P-5 复审没有找到反例，不用处置 [N01]。

## 2 必修

### A 旧的“未启动”报告（P-4）

**核实。** 两种走法都成立：

1. 起跑前取的报告，起跑并用过之后仍能把开始行记成 0，下一条开始行也写得进 {ln(CLOSE, 'a new start after an unused one')}。
2. 进程已经起来又早退，只丢了 PID 文件：`PROCESS.txt` 与 `EXIT` 都还在，报告仍说“未启动” {t('1b process number lost')}。PID 文件在时，同一例报未知 {t('1b control')}。

**为什么必修。** 把用过的记成没用，是这一组性质要防的头一件事 {sh(DIS)}。“未启动”的报告只是某一刻的快照，写出之后没有东西拦住起跑 {ln(EVI, 'def notstarted(')}。

**实际危害有多大。** 照已有的正式次序，这份报告只在被拒之后才取，走法 1 不会自然出现 {sh(APP)}。即使记错，第二次真的起跑还有两道独立的门：运行根已在就拒绝，放行件已在就不再生成 {ln(CHAIN, 'second start rc=3')}{ln(CHAIN, 'second release rc=3')}。走法 2 里运行根没建成，标签不可能打开过，0 碰巧是对的，但依据不对 {ln(LAB, 'os.makedirs(os.path.join(a.root')}。所以它会记错账，不会直接造成重读 [N01]。

**拟改，三处：**

- “未启动”改成一个终局动作 [N01]。程序先为这条开始行独占建一个关闭标记，再查进程和目录；起跑脚本在起进程前的最后一道门见到标记就拒绝 [N01]。先关门、后查看，迟到的起跑要么被拒，要么被查见 [N01]。
- 每个采证目录都要有 `REFUSED.txt`，并且没有 PID、`PROCESS.txt`、`EXIT`、`POST_EXIT.json`，才算没有启动 [N01]。现在只看有没有 PID {ln(EVI, "'PID' not in x for x in inside")}。
- 总日志脚本按名字核对“未启动”报告的项目，缺了关闭标记那一项就拒绝 [N01]。原因是第 3 版的程序还留在 241，误用它会生成不带标记的旧式报告 [N01]。

**必须失败的例子：** 先取“未启动”报告，再起跑：起跑被拒。只丢 PID 的例子：报未知。旧式报告：总日志脚本拒绝 [N01]。

**复审建议里不做的一半：** 在报告里另外绑放行件摘要。标记按开始行建，放行件本身含开始行摘要，再绑一次没有新的保护 [N01]。

### B 补采读到别的目录（P-3）

**核实。** 给 A 补采时传 B 的目录，报告给未知并记下分歧，但 B 的结果摘要和“完成”状态写进了 A 的结束行 {t('2 later reading of A in the folder of B')}{t('2 end line of A from that report')}。下一条开始行仍被挡住 {t('2 a next start line after it')}。

**为什么必修。** 要有人输错参数才会发生，而且不会错记成没用 [N01]。但“结束行不记成别次运行的结果”正是 P-3 的原文，改法又只是去掉一个多余的参数 {sh(DIS)}{ln(EVI, 'def again(ev, run_dir):')}。

**拟改：** 补采只从该采证目录自己的 `RUN.json` 取运行目录，不再接受参数；`RUN.json` 残缺就拒绝，什么都不读 [N01]。必须失败的例子：多给一个目录参数，拒绝，不建新子目录 [N01]。

**复审建议里不做的一半：** 让身份冲突的报告不带成果字段。首次采证的目录由起跑脚本自己传入，补采改后也不会冲突，这条路就没有了 {ln(COM, 'post ')}。

## 3 可缓：不挡开始行，建议趁文件打开一起改

这三条都能在 P 表的字面上找到位置，每条改动不超过三行，A、B 本来就要开这两个文件、重跑整链 [N01]。您若想让差异最小，也可以不改 [N01]。

| 编号 | 核实 | 为什么不必修 | 拟改 |
|---|---|---|---|
| C | 证明缩成一项仍写成 0 {t('3a exit report with one made-up item')} | 我们的程序总是写全八项；要有人手改报告才会发生 {ln(EVI, 'proof = {')} | 核对八项的名字齐全 [N01] |
| D | 写后退出 4，读回却成功 {t('5 remark naming this purpose')} | 要在写入的瞬间撞上；行已写对，读回就能澄清，只是虚惊 [N01] | 改为按行里的 `purpose` 字段判断，与读回一致；解析不了又含本用途的行仍算异常 {ln(LOGP, 'of this purpose among them')} |
| E | 副本截断后检查仍通过；原件在，报告里有原件的摘要 {t('4 copy of the server log cut in line 2')}{t('4 the report still holds the digest')} | 写副本出错会抛异常，已经会标不完整；原件没有丢 [N01] | 检查时比对副本与报告里的摘要 [N01] |

## 4 不采纳

| 编号 | 理由 |
|---|---|
| F | 反例成立 {t('3b stage child renamed labels_closed')}。但要把文件中间一个阶段名恰好改成另一个合法的阶段名，而首尾、停止记录、服务器日志和访问记录全都不变 [N01]。只追加的文件不会这样坏；访问记录不在也是 0 的单独一项条件 {ln(EVI, "'no access record in the run folder'")}。 |
| G | 1 与未知都挡住下一条开始行，复审自己也说风险低于错写 0 {ln(LOGP, "e['label_openings'] != 0")}。报告同时写了“访问记录残缺”这条分歧，没有藏起来 {ln(EVI, 'access record incomplete')}。 |
| H | 第一次采证的标记没有变，P-7 守住了 {ln(CHAIN, 'marks of the first evidence now')}。它举的错目录例子由 B 消除 [N01]。走查表里写一句“补采标记不代替首次标记”就够 [N01]。 |
| I | 迟到的内层是同一次已批准的起跑，目录和一次性口令都对，P-6 的字面守住了 {sh(DIS)}。唯一的危害是它与“未启动”报告错开，A 的关闭标记正好管这件事 [N01]。再加外层存活检查，反而会让终端断线误杀正常起跑 [N01]。 |
| J | 复审缺的事实我补上了：`env.sh` 只有三行，没有打开作业控制，摘要与演练后取回的相同 {t('a5f698b3da720bc8fca7e2fa6fe30019059bb1843de807a2eb4d0faa5a239425')}{ln(S + 'fetched/V4_SHA256.txt', 'env.sh')}。演练里进程号、会话号与 shell 记下的是同一个 {ln(S + 'records/CHECK_S05.txt', 'P-5 ctrl-Z, ctrl-C')}。建议把 `env.sh` 的摘要加进起跑前的核对表 [N01]。 |
| K | 没有完成标记就是不完整，方向安全；退出报告在采卡之前已经落盘 {ln(COM, 'before the card is read')}。 |
| L | 反例成立，打开数仍正确报 0，只是标成不完整，方向安全 {t('6 empty server log')}。正式目录起跑前不存在，空日志只可能来自建文件与写入之间的瞬间 [N01]。 |
| M | 三处模式无条件相等会误拒演练；正式入口另有校验 {sh('cl1005_multi_object_autobot_dev/womd_port/code/wmo_gate.py')}。 |

## 5 裁定之后我怎么做

改动限于四个文件：`wmo_evidence.py`、`wmo_start_common.sh`、`shared_log.py`，以及 `call_formal.sh` 里公共文件的摘要和路径 [N01]。新目录放新版，第 3 版不改；先写计划，再把整链和全部旧例子重跑一遍，约 25 分钟 [N01]。冻结包、配置、签字记录、三道门、`make_release.py` 都不动 [N01]。

**请您定四件：**

1. A、B 必修，是否同意 [N01]。
2. C、D、E 是否随同这一轮改。我建议改 [N01]。
3. 不采纳的八条，是否同意 [N01]。
4. 改完后要不要再送 Codex。派发写的是只复审一次 {sh(DIS)}。我建议只送这次的差异、只问 A 与 B 有没有堵住，不再开放全面复审 [N01]。

**仍留着的一处：** 进程在建运行根之前就退出，打开数仍是未知，要您裁定才能再来；这次没有改变它 {t('1b control')}。

## 6 核实用的材料

- 计划与试验程序的摘要记在首跑之前 {sh(L + 'PLAN_CL1164_REVIEW_POINTS.md')}{sh(D + 'src/try_points.py')}{ln(D + 'records/PLAN_SHA.txt', 'PLAN_CL1164_REVIEW_POINTS.md')}。
- 原始输出 {sh(TRY)}。用的是第 3 版演练的合成材料的副本，放在 241 的 `/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s05d/`；受审的两个文件前后摘要相同，正式的三个目录不存在 {t('names that begin with formal: []')}。
- 复审旁的回执末行是通过 {ln(S + 'codex_review/CLAIMS_REVIEW_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3.txt', 'RESULT: PASS')}。

'''
text += c.block('执行方的判断、提议、范围说明')
open(sys.argv[1], 'x', encoding='utf-8', newline='\n').write(text)
print(len(text), 'characters,', len(c.rows), 'claims')
