# CL812 补充 08：真实访问前不读标签就能做完的四项生产准备

Tier 3 - 写错的代价是真实访问在打开 H5 之后才发现缺登记文件、组映射或日志编号而失败，耗掉这次访问；恢复途径是本补充四项都不打开真实 H5、不读任何标签，全部在访问之前核清。
Action: run [cl812_wayformer_s06_dev_scoring_prelaunch/exec/scoring_entries.py]
写于 2026-12-01 09:59，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：交付 `DELIVERY_CL812_S06_SCORING_ENTRIES_AND_SYNTHETIC_REHEARSAL_r2.md` 的执行会话 [C02]。依据：我对该交付的把关记录 [C03] 第 3 节第 4–7 项。

## 0 范围与不做的事

- 只做下面四项。入口代码不改，验收计划不改。
- 不打开、不列出、不复制真实开发 H5，不读任何标签，不签解锁，不向本机共用访问日志追加。
- 不碰 142 上的任何作业。
- 生产目录在 241 上新建，例如 `/home/thsxw/cl812_s06_production_01`，路径报给我。它不放在开发 H5 所在目录之下。
- 补充 06 第 1 节列的工程情形照旧自行处理；第 2 节的停止情形照旧。

## 1 四项

1. **登记文件。**
   - 把 Wayformer 计划 v1.0 [C04] 逐字节复制到生产目录下，在 241 上重算摘要，须等于 405f50ad…（由脚本从原件算出，不转抄）。
   - 过门函数会在打开前核这份文件 [C05]。
2. **生产 A1。**
   - 用入口的 `a1` 模式，在 241 上的 20261006 完整正式账本副本与真实缓存上跑一次，不涉及 H5。
   - 评估身份摘要须等于 CL149 A1 记录的值 [C06]，评估窗数须为 795 [C07]。
   - 产物另存为生产 A1 回执。
3. **组映射的来历。**
   - 说明演练所用来历文件 [C08] 的出处：路径、摘要、由谁生成、属于哪次 H5 构建。
   - 用不打开 H5 的带摘要记录（构建回执、构建日志、来历文件自身的记录），核实它属于真实 H5 b31ee1e9 的那次构建 [C09]。
   - 用它为正式账本 2,915 窗各生成一个组名：不缺、不重、无歧义。
   - 找不到能把来历文件绑到这次构建的记录，就停下报告，不要用打开 H5 的办法去核。
4. **生产访问日志的做法与试编号。** 入口在请求指定的日志里按 `第 N 条` 续编号 [C10]，共用日志在本机。做法定为：
   - 每次真实访问开始前，把本机共用访问日志（`T5\cl149_seed2_usability_gate\` 下，提交检查不读这个文件名）逐字节复制到生产目录，作为该次请求的日志，记下复制时本机原件的摘要；
   - 访问结束后，把入口新写的各行逐字追加回本机共用日志。追加前重算本机原件的摘要，须等于复制时记下的值；不等就停下报告，不合并；
   - **现在只做试编号：** 在 241 一次性根目录里，把共用日志的副本放成演练日志，用合成 H5 跑一次 `f3` 合成访问，报告入口给出的条目号和写入的行，并对照共用日志现有的最大编号；
   - 不向本机共用日志写任何东西。

## 2 验收（你写计划，我给属性）

1. 241 上登记文件的摘要等于本机原件；把副本改动一个字节后，过门函数在合成请求里拒绝。
2. 生产 A1 的身份摘要与窗数等于 CL149 A1；把 matched 名单换一个摘要不符的副本，A1 拒绝。
3. 组映射覆盖 2,915 窗，一窗一组；去掉一行时生成器拒绝。
4. 试编号的条目号由入口从副本内容算出，等于副本里最大编号加一；改掉副本里一个编号，结果随之变化。

## 3 交付

两到四页报告，含前提段；生产目录路径；登记文件、生产 A1 回执、组映射与来历记录的摘要；试编号输出；验收计划及其摘要。交付后停步。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\DELIVERY_CL812_S06_SCORING_ENTRIES_AND_SYNTHETIC_REHEARSAL_r2.md | c0d192bcd0f351962ecf9a96f97edba785c4652927312b4d82b9943f5c1a875b
C03 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\GATE_CL812_DELIVERY_S06.md | 87adfb5248a3fbcb3d2121db9c08cb1c2ddfac1aa2586c2f7679f183afd568fd
C04 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C05 | line | T5\cl131_post_seed2_tools\tools\cl131\common.py | 76 | contains "registration file missing or SHA differs"
C06 | output | T5\cl149_seed2_usability_gate\results\A1_REHEARSAL.json | regex "identities_sha256": ?"e20e418b8c7fc1f7db4e591f2ca5d852de01e8d8467d2a9fe45050bbf456fd35" | exactly 1
C07 | output | T5\cl149_seed2_usability_gate\results\A1_REHEARSAL.json | regex "eval_windows": ?795 | exactly 1
C08 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\rehearse.py | 69 | contains "'group mapping provenance differs'"
C09 | output | T5\cl788_wayformer_ledger_stage_b\records\rehearsal_r4_exec_01\build_log_full.json | regex "h5_sha256":"b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560" | exactly 1
C10 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\access_io.py | 76 | contains "number = max(map(int, table + heads), default=0) + 1"
C13 | exec | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\scoring_entries.py | 595839d1b46373b0f402af439befdbb0f1d8bb227ab4276b57304784fd8fbe5d
```
