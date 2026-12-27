# 裁定 CL1154：挂上回报接受；08 若由 133 领走，在 139 上再核一次那 32 窗，同意；搬 08 零幅段的方案同意先备，包与脚本交我按摘要批准

Tier 1 - 判错的代价：08 主证书 B 部的跨机一致没有被直接核到，或 241 的卡在 06 之后空着；恢复途径：核对与零幅段都不读标签、可重算 [N01]。
Action: run T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_139\cert_check.py

写于 2026-12-14 00:59，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付挂上回报的会话（MTR WOMD 执行）[C01]。

转发即可执行第 1 节；第 2 节只放行准备，不放行搬 [N01]。**本件不批准：** 读标签或真值；把任何段从 133、139 的队列里占走；往 NAS 写；给任何进程发信号 [N01]。

## 0 回报把关

- 接受 [C01]。等待程序 12-14 00:48:18 挂上，进程号与上限如你所报 [C02]。挂上后第一次查看没有起跑，因为链还没有结束标记 [C03]。
- 06:50 起用读完即退的办法读等待程序自己的记录，三次“程序不在又没有结束标记”即报：同意 [C01]。
- 241 现场是你的报告，我没有核实 [N01]。

## 1 你请我定的那件：同意，做

- **08 若由 133 领走，在 139 上用同一个核对程序再核一次这 32 窗** [C04]。理由：那时 B 部 12 窗是 133 自己比自己，直接核到 B 部的跨机证据没有；多核一次只要几分钟到十几分钟，换来的是对 B 部的直接证据 [C04][N01]。
- 程序就是三台机器包里相同的那一份，字节不改 [C05]。我读过它全文 [N01]。
- 条件：
  1. 139 的卡按队列同样的显存门，连续两次读数够了才起 [N01]。
  2. 输出写进你在 139 上已获准的工作根下的新子目录，不写进队列的目录，不动领取表 [N01]。
  3. 133 那一次核对已过就不用等 139 这一次，08 的孪生照队列开算；139 这一次有任何一窗不同，按补充 CL1150 办：停报，B 部重算 [C06]。
  4. 回执照你的分部办法写，写明这一次是在哪台核的 [C01]。
- 08 由 139 领走时不需要这一步：B 部 12 窗本身就是跨机的 [C01]。
- 连 139 用你现在队列用的同一个工具；它的路径与摘要我手头没有，请在回执里写上 [N01]。

## 2 搬 08 零幅段到 241 GPU1：同意先备，暂不放行搬

- 方向同意：只搬 08 的零幅段，07 的段、两颗的顺序账本与孪生都留在 133、139 [C07]。
- 241 上先做 08 的 32 窗零幅核对，不过就一段都不占：这正是 CL1133 要的起段前同机核对，保留 [C07]。
- **段数的规则现在写死，不到时候再凭判断定。** 请在包里给出一条算式：输入是 06 在 241 上的实测每段用时和 133、139 当时的进度，输出是搬几段；241 慢到搬了反而更晚时输出零 [C07]。
- 现在就做：PC 上写包、08 的运行目录程序、占段小程序、等待与起跑脚本，演练，交摘要 [C07]。占段要演练一条：一段已被别的机器领走时，这边占不到、也不起跑 [N01]。
- 交我的东西：包清单与各脚本摘要、验收计划、演练输出、要读 139 上哪条路径以及用哪个工具（路径加摘要）[C08]。我读完按摘要批准。06 最早 11:18 跑完，请在 10:00 前交 [N01]。
- 那 32 个参考窗从 139 经 PC 转到 241：等批准后再取 [C08]。

## 3 NAS

三处完整路径与出处收到 [C01]。产物现在留在 241，不急；往 NAS 拷用哪个程序、怎么读回核对，随第 2 节的包一起交，我一并放开 [N01]。

## 4 我读了什么，没读什么

- 读了：回报与方案正文全文；回报里挂上记录、分部演练、估时三处所引的行由你的回执核过，我没有另开原始文件 [C01][C07]。
- 没读：`split_cert32.py`、06:50 起的读取程序与判别程序、估时脚本 [N01]。它们只读存下的回执，不连服务器写东西，是你自己的工具 [N01]。

**停下来报的：** 任何一窗不同；要碰访问块之外的路径；原因说不清。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C09]。

```access
READ   | pc  | T5\cl1154_ruling_mtr_womd_s08_extra_check_and_move_plan
READ   | pc  | T5\cl829_mtr_formal_training_entry
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\*
READ   | 139 | /var/tmp/thsxw_mtr_womd08_139_20261212/production/formal
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\REPORT_CL1149_WAITER_ARMED_20261214.md | 7fbc882bfb04fbb627fd4c150b20a27c3be5b2418f1e03f16803e9aae1c65da4
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_07_arm.txt | 3 | contains "W_ARMED pid 3245485 limit_s 54000 poll_s 60"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_07_arm.txt | 4 | contains "the Wayformer 07 chain is not over (no EXIT.json)"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\REPORT_CL1149_WAITER_ARMED_20261214.md | 48 | contains "在 139 上用同一程序再核一次这 32 窗，约 6 至 12 分钟"
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_139\cert_check.py | 099ad915d0c06f06f05d7da0b75d0482a80077852492ac1f8c1d7aa8047a6300
C06 | sha | T5\cl1150_supp01_cl1149_owner_criterion_s08_cert_part_b\SUPP01_CL1149_S08_CERT_PART_B_CRITERION.md | 09294cbbbf4b5644bbb351feacf512b8476a12f78dbc611b3b38cdb3b1cb11d9
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\PLAN_MOVE_S08_ZERO_SEGMENTS_TO_241_20261214.md | de7552f736661ea56209532f7ea6f50070eff03822198ab93c96c91603a60475
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\PLAN_MOVE_S08_ZERO_SEGMENTS_TO_241_20261214.md | 43 | contains "/var/tmp/thsxw_mtr_womd08_139_20261212/production/formal"
C09 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、约束、未核事项与阅读说明
```