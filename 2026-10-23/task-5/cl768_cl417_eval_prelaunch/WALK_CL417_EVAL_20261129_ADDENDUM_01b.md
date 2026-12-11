# 走查补充 01（01b；同名无 b 的文件两次提交都落成旧稿、未过门禁，作废）：真实 F3 里 `assemble` 打开 dev 场景，算不算真值访问、记不记日志、放在解锁前还是后

级别 3 - 写错的代价是两臂的 F3 在真值访问的口径上与三颗正式种子不一致，或在日志里漏记一次读到未来信息的操作；恢复途径是本补充在任何解锁之前写成，进 GPT 一侧终审。
Action: none
写于 2026-11-29 23:15，CL417 审查会话，skills 发布 `T5\cl635_skills_release_active`。补充（不取代）走查第一版 [C01] 第 5、6 步。负责人要求“对照 CL149 那时 11-13 的裁定写进走查”。

## 1 事实（逐条对照原件）

| # | 事实 | 出处 | 结果 |
|---|---|---|---|
| 1 | 11-13 的裁定管的是 51 帧时间戳：用甲（锚点加名义网格），并附两条要求——场景与窗口的对应只取自 cache_v2 所用、带登记摘要的映射；报告由场景算出的 30 帧评分掩码与 H5 `center_gt_trajs_mask` 逐窗相同的窗口数 | 裁定原文第 5–9 行 [C02] | 它没有对“场景读取是否算真值访问”作裁定 |
| 2 | 这条口径来自 CL149 的派发（负责人发出即批准）：真值只指新 dev H5 里 ego 组的两个字段；资格判定用的 51 帧场景列为输入；A1 标为“不读真值”，在真实 dev 上组装名单、历史、模型输出与资格判定；只有 A2 记访问日志 | CL149 派发第 25、27、42、49–53、58 行 [C03] | 场景读取被定为“不读真值”的 A1 步骤，不入日志 |
| 3 | A1 实际交给资格函数的只有 `metadata.sdc_id`、ego 的 `type` 与 `state.valid[0:51]`，不含位置值 | CL149 报告第 65 行 [C04]；`cl149_gate.py` 第 81–90 行 [C05] | 成立；但整个 pickle（含未来位置）在进程里被反序列化（第 133 行 [C05]） |
| 4 | `state.valid` 的第 21–50 帧是未来帧的有效位；CL149 实测由它算出的 30 帧评分掩码与 H5 的 `center_gt_trajs_mask` 在 795/795 个窗口相同 | CL149 报告第 55 行 [C04] | 它与登记为真值的掩码字段信息相同 |
| 5 | CL131 工具包自己的口径把 `center_gt_trajs_mask` 列为真值字段、把由未来导出的字段列为无标签步骤永不打开 | `common.py` 第 19–28 行 [C06] | 按这个口径，场景里的未来有效位属于由未来导出的信息 |
| 6 | 三颗正式种子的 F3 都按 A1 → A2 走，访问日志只记 H5 两个字段，读取路径写作 `cl149_gate.py gate → H5Truth` | 访问日志第 5、18 行等 [C07] | 场景读取从未入日志 |
| 7 | 场景读取得到的东西（资格、权威窗口）只取决于场景与窗口名单，与模型无关；两臂与三颗正式种子用同一份场景映射（31a32838…）、同一份 matched 名单 | CL149 报告第 64 行 [C04]；设计 P4 [C08] | 两臂的 A1 读到的，与 CL149 的 A1 已经读到的是同一批信息 |

## 2 我的判断

1. **不算一次新的真值访问。** 理由见上表 7 号事实 [C04][C08]：两臂 A1 从场景得到的只有资格与权威窗口，与模型无关，和 CL149 的 A1 在同一批 40 条录制上已经得到的完全相同，不会产生任何能左右暴露分析的新信息。另一个理由是一致性：两臂的 F3 用与三颗正式种子相同的工具、相同的两阶段流程（上表 6 号事实 [C07]），改变口径会让两臂的 F3 在程序上与正式种子不同。
2. **但要如实记账（审查方补充，待负责人确认）。** 上表 4、5 号事实 [C04][C06] 说明场景里的未来有效位与登记的真值掩码信息相同，pickle 里还有未来位置。把它写成“不读真值”而不留一笔，是 CL149 当时的口径留下的不严谨。做法：每臂 F3 的访问日志条目（A2）里加一行——“A1 在 matched 40 条录制上读了 dev 场景，只取 sdc_id、ego type 与 state.valid[0:51]；其信息与 CL149 A1 相同，不另计访问。”这是披露，不改变访问次数。
3. **放在解锁之前，但与 A2 同一次放行。** `check_split` 守的是 H5（`scoring.py` 第 58–61 行 [C09]），场景读取本来就不在它后面。A1 产生的评估身份摘要要由 A2 的 `--expect-identities-sha256` 绑定（`cl149_gate.py` 第 259–260 行 [C05]），所以真实运行的顺序是：解锁登记文件定稿 → A1（真实场景、该臂真实台账，不开 H5）→ A2（读真值）。两步写进同一份放行，A1 不单独提前跑。
4. **对 B7 的含义。** 负责人批准的合成场景演练（裁定记录 [C10]）不读任何 dev 场景，比 CL149 口径更严，与 CL770 第 3 节一致。它留下的“真实场景读取与校验路径未演练”，在真实运行里由第 3 条的 A1 覆盖：A1 就是用生产命令行、在真实场景上走 `assemble` 的那一步，三颗正式种子用同一份脚本（32331495…）走过（上表 6 号事实 [C05][C07]）。所以这一缺口不阻塞放行，但两臂的 A1 必须先于 A2 跑通，任何 A1 停止都在读真值之前。

## 3 对走查第一版的修订

- 第 5 步（F3）之前插入“5a：A1，`cl149_gate.py rehearse`，真实场景与该臂真实台账，不开 H5；输出评估身份摘要；任何停止在花费之前”。演练情况：同一脚本在三颗正式种子上跑过；两臂未跑。
- 第 4 步（解锁记录与访问日志）加上第 2 节第 2 条的披露行（待确认）。

```claims
C01 | sha | T5\cl768_cl417_eval_prelaunch\WALK_CL417_EVAL_20261129.md | db9e53f61acbd52b5ff8f6152e756f3fb1fb129ef9b61fd2bc330b08402472b8
C02 | sha | T5\cl149_seed2_usability_gate\RULINGS_2026-11-13_1137_authority_timestamps.md | 358af7b194bd6f0d8559cb55f187ec37688810e58664c7841f2bfc83fa167ab1
C03 | sha | T5\cl149_seed2_usability_gate\PROMPT_CL149_seed2_usability_gate.md | d0117138a8d4869b49797b4bbda49aaf5fce154d096c5a323815a858f1277202
C04 | sha | T5\cl149_seed2_usability_gate\REPORT_CL149.md | 64de5d732b754d70a4fa7900e7940aed835167f33509d0e32ae34044cbf9b639
C05 | sha | T5\cl149_seed2_usability_gate\cl149_gate.py | 3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8
C06 | line | T5\cl131_post_seed2_tools\tools\cl131\common.py | 28 | contains "H5_TRUTH_FIELDS = frozenset(('center_gt_trajs', 'center_gt_trajs_mask'))"
C07 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 14 | contains "Development truth access log"
C08 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 252 | contains "场景映射（31a32838…）"
C09 | line | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 59 | contains "self.gate = check_split(split, purpose, unlock)"
C10 | sha | T5\cl770_cl417_eval_implementation\RULING_CL770_B7_SYNTHETIC_SCENES_20261129.md | 988d2ed576ad70705ecb448ceeee7db0a7bd01fd0faf754b38bf03044228bc1e
```
