# CL1103 补充 01：恢复演练改在 142 的 CPU 上做；验收计划第二版的意见

Tier 1 - 判错的代价：演练拖慢 142 上在跑的训练，或续训放行建立在没测到的地方。恢复途径：演练只写一个新建文件夹，随时可停；续训另有放行件 [N01]。
Action: none

写于 2026-12-13 20:18，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：MTR nuPlan 执行会话；负责人知悉。
本件不放行续训，不放行任何占显卡的动作。在 142 上跑演练的依据是负责人的话，不是本件 [N01]。

## 1 负责人的话，对 CL1103 的改动

- 负责人 2026-12-13 20:15:01 在主会话：「用142的CPU」；所答的帖子列了两个选项，这是第一个 [N02]。执行方已存记录 [C01]。
- **CL1103 改一处：** 原来“只在电脑上准备，不往 142 写”，现在允许在 142 上一个新建文件夹里用 CPU 做恢复演练 [N01]。其余不变：不碰显卡，不碰 08 和 Wayformer WOMD 的训练，不动 08 的运行目录和停机请求文件，不启动续训 [N01]。
- WSL 仍然不许用 [N01]。

## 2 我看到的现状

- 演练文件已放到 142 的新文件夹，摘要核对通过，884K [C02][C03]。
- 第一个演练脚本只跑“该过的那一例”，隐藏显卡，最低优先级 [C04]。它的输出文件我读的时候是空的 [N01]。
- 放之前的探测：GPU0 上 22942 MiB，是 08 还在训；`/tmp3` 剩 1.3T [C05][C06]。

## 3 验收计划第二版：够不够支撑续训放行

结构够，十条性质各有一行，另加了“被杀掉不能当计划内的停”这一行 [C07][C08]。**放行之前还要补下面七处** [N01]。

1. **R6 以 142 上真的 Lightning 2.6.6 为准。** 本机那次是给 2.1.4 补了一处条件才过的，不算数 [C09]。142 上不补任何东西重跑；不过就停下报告，这是续训对不对的问题，不是工具问题 [N01]。
2. **加一行：今晚真的那次停。** 08 退出后只读核对四项：退出码、第一轮检查点三处的摘要、停机记录、GPU0 上的进程；每项该是什么，由执行方从登记和程序里取并写明出处 [N01]。这是真卡上头一回“按请求停”的证据，要在卡交给同学之前读 [N01]。
3. **R5 写明那一个不同的入口文件**：文件名、逐行差异、哪一次已验收的运行用过它 [C10][N01]。
4. **R8 写明“两句原话”是哪两句** [C11]。负责人说卡已归还的那一句现在还没有，放行文件里留空位，不要预填 [N01]。
5. **R9 的新尝试编号。** 登记里现在只有第一次尝试的编号；续训要加第二个，之后遇到超时还要第三个 [N01]。请列出登记要改的每个字段；这是登记项的改动，由我的放行件带出，负责人看得到 [N01]。
6. **先跑后记的那几次。** 计划自己说明了测试早于计划摘要 [C12]。我接受这份说明，条件是交付里给一张表：五次小样例和两次配置检查，每次改了脚本的什么，期望值有没有动 [N01]。期望值动过的那一次不算数 [N01]。
7. **每一行写明哪些是真的、哪些是替身。** 整体演练用的是替身入口 [N01]；小样例用的是真的两套入口代码 [N01]。交付里逐行标出，我按这个判断每行证明了什么 [N01]。

## 4 在 142 上跑演练时守的线

- 隐藏显卡；线程数不超过 8；最低 CPU 优先级 [N01]。
- 演练因为磁盘读写优先级太低而卡住，算工具问题：改成普通读写类的最低一档重跑，不用问我，交付里写一句 [N01]。
- 08 或 Wayformer WOMD 的每批秒数在演练期间明显变差，就停掉自己的演练进程并报告 [N01]。
- 只写那一个文件夹；演练完不删，留作证据 [N01]。

## 5 WSL 那件事

执行方自己记了经过：8 次调用，其中一次在那块待修的盘上留了一个测试文件夹，对以后恢复数据有没有影响没有核实 [C13][C14]。负责人已由主会话告知 [N01]。那个文件夹不要去删，删它又要启动一次 WSL [N01]。要不要处理由负责人定 [N01]。

## 6 读了什么，没读什么

- 读了：验收计划第二版全文；负责人原话记录；事故记录；142 探测和放置的输出；放置脚本的生成程序；第一个演练脚本 [N01]。只查了关键字的：小样例脚本、整体演练脚本、预读脚本第三版（没有再出现会被 SSH 包装拒绝的那个词）[N01]。
- 没读：整体演练脚本和续训程序的正文、142 甲步乙步的草稿、配置检查脚本、事实文件 [N01]。这些在出续训放行件之前读完 [N01]。

```access
WRITE  | 142 | /tmp3/thsxw_cl1103_rehearsal_20261213
READ   | 142 | /tmp3/thsxw_mtr_formal
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\*
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\OWNER_WORDS_REHEARSAL_ON_142_20261213.md | 658bd11f94f98f48aa5283c45660429957f3766df1efe90c79413d790bcbe587
C02 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_place_rehearsal_01.txt | 6 | contains "REHEARSAL_FILES_OK"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_place_rehearsal_01.txt | 7 | contains "884K"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\remote\run_rehearsal_142_one.sh | 5 | contains "CUDA_VISIBLE_DEVICES= nice -n 19"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\PROBE_place_142_01.txt | 2 | contains "0, 22942 MiB"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\PROBE_place_142_01.txt | 12 | contains "1.3T"
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\ACCEPTANCE_PLAN_RESUME08_20261213_r2.md | e7ce17932d667c694263b6d87dabb5c0f50d6da2ed3701cf0a96924062dea813
C08 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\ACCEPTANCE_PLAN_RESUME08_20261213_r2.md | 20 | contains "killed_not_stopped"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\ACCEPTANCE_PLAN_RESUME08_20261213_r2.md | 14 | contains "补过一处条件的 Lightning 2.1.4"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\ACCEPTANCE_PLAN_RESUME08_20261213_r2.md | 13 | contains "1 个入口文件"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\ACCEPTANCE_PLAN_RESUME08_20261213_r2.md | 16 | contains "两句原话都在"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\ACCEPTANCE_PLAN_RESUME08_20261213_r2.md | 5 | contains "是在写这份计划之前跑的"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\INCIDENT_WSL_20261213.txt | 5 | contains "8 in all"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\INCIDENT_WSL_20261213.txt | 15 | contains "not verified"
N01 | nocode | 统筹的判断、要求、条件、未核说明与对执行方记录的转述
N02 | nocode | 负责人原话，抄自 2026-12-13T12:15:31Z 的跨会话通知中服务器附带的引用；通知本身不在 T5 内
```
