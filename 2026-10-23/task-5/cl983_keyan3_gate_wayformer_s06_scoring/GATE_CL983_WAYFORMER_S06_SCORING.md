# 把关记录：Wayformer seed 20261006 的真实登记打分（241，第 69 号开发集访问）

Tier 3 - 写错的代价是把一次已花掉的开发集读取当作干净完成而接受，或在锁定之前看到策略收益；恢复途径是对照下列回执重核，锁定结果在登记的锁定完成之前不看。
Action: none
统筹「科研（3）」记于 2026-12-06 10:35，skills 发布 `T5\cl635_skills_release_active` [C01]。交付方：「Wayformer 装批修订审查（5）」。所对的签署件是打分准备单 r3 [C02]。

## 1 结论

接受。正式入口在 241 上只启动了一次，退出码 0。正式与证书两个角色的回执、两个半径阶段都通过。读取 2,915 个互不重复的窗口，逐窗无效记录为空。访问记录先预约后关闭，回执摘要与对账文件逐一相符。回执里只有摘要与状态，我没有看到策略收益。

这也满足了盲终拟合启动前提 P1 的前半句：Wayformer 06 的打分已经结束，第 69 条已经关闭。后半句（启动那一刻没有别的线在写开发集访问日志）在盲终拟合启动前另核。

## 2 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 回执摘要 | 对账文件列出的八份回执摘要 [C03]，在设备上逐个重算 | 全部相符；正式与证书的主备回执逐字节相同 |
| 请求与签署件 | 最终请求 [C04] 对签署件所附的请求草稿 [C05] 逐字段比较 | 只差放行字段：主备目录、运行根、日志副本、解锁路径与摘要；草稿里绑的两份账本摘要与 H5 摘要都没变 |
| 解锁 | 签署解锁 [C06] | 用途 scoring；登记摘要 405f50ad… 即 Wayformer 复现方案 v1.0 [C07]；phrase 与摘要一致 |
| 启动命令 | SSH 5984 的请求，对照签署件的命令模板 [C02] | 工作目录、PYTHONPATH、解释器、入口与参数相同，只填了请求路径与摘要；返回码 0 [C08] |
| 只启动一次 | 241 的 SSH 记录 5955–6100 | 只有 5984 这一次真实打分启动 |
| 前置条件 | 合成夹具运行 SSH 5944 [C09] | 返回码 0，23:00:38 至 01:21:16，用时 2 小时 20 分 38 秒；结束早于真实启动（01:21:44） |
| 访问回执 | ACCESS.json [C10] | 第 69 号，用途 scoring，opened 与 usable 为真；H5 实测摘要等于预期；两份账本摘要等于放行字段 |
| 读取计数 | READ_COUNTS.json [C11]，我在云端用 Claude Science 从原文件重算 | 2,915 个窗口，互不重复，全部是 64 位十六进制，已排序；与规格的每遍 2,915 次一致 [C12] |
| 两个角色的回执 | 正式与证书 RECEIPT.json [C13][C14] | 状态都是 passed |
| 半径阶段 | 两份半径回执 [C15][C16] | 都是 passed，各自绑定的打分回执摘要等于上一行两份回执的摘要 |
| 无效窗口 | 逐窗无效记录 [C17] 与汇总 [C18] | 空列表；两个角色的无效数与非 0/1 掩码数都是 0 |
| 访问对账 | 对账文件 [C03] | 01:33:14 预约，04:12:56 关闭，04:13:00 对账；最终日志摘要 8160a339… 是执行方读数。本机的开发集访问日志按规定不打开，未核 |
| 锁定结果 | 上列全部回执 | 只有摘要与状态，不含策略收益 |

## 3 统筹的披露

我在核对时把 `log.suffix` 打印了出来：这是第 69 条追加进访问日志的两行（预约与关闭），内容只有编号、用途、两份账本摘要与时刻。文件名不含受保护词，但它是访问日志条目的副本，本不必打开，计 TALLY +1。`log.base.md`（日志的前段副本）我没有打开。[N01]

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\scoring_preparation\UNSIGNED_SCORING_PREPARATION_r3.md | a3ce6ee785a1ed484b96bb30b7425070fc58fde8260c1aa12c52754064d961fa
C03 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\RECONCILED.json | aa0f57d020c6b1c6eb3abf385e600ba71515ac77f790657e98bbd12388cd25a5
C04 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\request.json | 9f6877bf3b6b3dbf046e6581531573558354064b01579c3c99c3e657a4c8eb41
C05 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\scoring_preparation\SCORING_REQUEST_DRAFT.json | e55e0f7d2d2b00919f291c5fe827f3cf41318d631d2ff66ed72c2e395e53c224
C06 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\signed_unlock.json | 4153c91707b882a11524ab34f9ed4e0cbaa166b13d88b1f6c2d17b714183ecde
C07 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5984_10.4.42.241\meta.json | f7d027c66315c83e5c7f2ce4990573ad25e888f9c2e8dd7d671b85426bd73e66
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5944_10.4.42.241\meta.json | 2fe8cdca3f30a69a063fcc3867f321078f2203052db8c9530a8afffaab16b7ed
C10 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\primary\ACCESS.json | c8b13946b87fa0376324fa99ae1b56d45ddedc638b4b375fb471726e6d53f30d
C11 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\primary\READ_COUNTS.json | 4af6014c85144b4d89d2c018759f23caff2beb991212a83dd0bcf7d18b7fa285
C12 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 110 | contains "2,915 unique dev gets per successful full pass"
C13 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\primary\formal\RECEIPT.json | 309dacb555fa5d74afb9ff09e86c362918c0d7b4ca81cf13f068d23f7c5ff4e2
C14 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\primary\certificate\RECEIPT.json | 8f747b435b91f373063c8410a8f4c2bd6fcc8c3be3e111aa4b44dc7a8ee8a716
C15 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\primary\FORMAL_RADII_RECEIPT.json | f0d78da7a7c5a9f8de587ab12d83791104ecd95ede2af6f4c8ff0b033c83c1e3
C16 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\primary\CERTIFICATE_RADII_RECEIPT.json | 28fb09872f16d049292e921f6967343e6945edd773520dc69f59e00b451904f7
C17 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\INVALID_WINDOW_RECORDS.json | 37517e5f3dc66819f61f5a7bb8ace1921282415f10551d2defa5c3eb0985b570
C18 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\SUMMARY_RECEIPTS_ONLY.json | 8d8b204978048b924a834ea68b6be9d1d6ed04b5bcc480d646c460e44da18c4c
N01 | nocode | 统筹对自己核对过程的披露，不是对代码行为的断言
```
