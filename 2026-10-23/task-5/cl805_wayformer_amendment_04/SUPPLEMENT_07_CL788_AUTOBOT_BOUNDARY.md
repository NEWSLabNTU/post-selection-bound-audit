# CL788 补充 07：AutoBot 14 槽噪声输入的越界份额（无标签，只用 CPU），以及 AutoBot 已有槽序检查记录的查找

Tier 1 - 写错的代价是修订 04 里两个模型的越界披露不对等，签字前可重算；不读标签，不用 GPU，不改任何冻结文件。
Action: run [cl788_wayformer_ledger_stage_b/code/rank_rates_s06.py]
写于 2026-11-30 18:03，审查会话“Wayformer装批修订审查”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：交付 `REPORT_CL788_S20261006_FORMAL_20261130.md` 的 CL788 执行会话 [C02]。

## 0 为什么做

负责人 17:50 裁定 [C03]：Wayformer 噪声对照主读数改用“登记平移后在 31 槽内按原生距离重排”，越界不重选，两个模型对等披露；要求用同一脚本在 AutoBot 14 槽输入上无标签测越界份额。补充 06 只测了 Wayformer [C04]。

## 1 排期

不挡任何正在跑的工作：20261006 证书、20261007、20261008 照常推进。只用 CPU；不得让 142 训练中位步时升幅超过 10%，也不得拖慢 241 上的作业。

## 2 要测的量（性质；脚本与验收计划由你写）

1. **输入。** 用 AutoBot 噪声对照（CL286）实际扰动的那批 14 槽历史输入，以 CL286 冻结清单里绑定的缓存身份为准，列出路径与 SHA-256 [C05]。只用历史字段。三颗种子的输入若逐位相同，测一次并写明依据；不同则逐颗测。为取输入打开开发集 H5 时，按“构建，不是读取”记日志。
2. **随机流与平移。** 原样调用 CL286 冻结的生成函数（`cl286_forward.py`，SHA-256 见 [C06]），用 AutoBot 自己登记的常数（14 槽、每窗 14L 次、N1b 联合位移 √14 倍），不改函数体。实验号、幅度、窗序号规则与补充 06 相同。
3. **度量。** 与补充 06 同一脚本 [C07]，只把槽数参数化：
   - 越界定义同补充 06 第 39 行（向外；N2 另报向内、双侧、双侧新增）[C08]；
   - 槽内名次违反份额照算，只作描述（AutoBot 对槽内次序不敏感，不进任何读法）。
4. **回归。** 参数化后的脚本取 31 槽、在 Wayformer 缓存上重跑，汇总里的全部计数与份额字段必须与补充 06 已存的汇总逐字段相等（计时、主机等运行信息字段除外）[C09]；不等即停，不改检查让它通过。
5. **AutoBot 已有槽序检查的记录（只查文件，不重跑）。** 噪声补充 03 第 91 行提到 AutoBot 有过“槽序检查，干预下没有 Top-1 变化” [C10]。找出 AutoBot 的固定置换或槽序检查的原始记录，报告：文件与行号、检查的 checkpoint、输入范围、最大轨迹差、Top-1 变化数。找不到就报告找过哪些位置，不要补跑。

## 3 约束

- 不读标签与任何未来字段；不碰 truth、sealed、held-out、confirmation、access-log 路径。
- 不用 GPU；不改任何冻结的 CL286 文件与已交付文件，新代码写在你的任务目录。
- 工程问题（环境、路径、传输、提交检查拒收自己的文件）按 GATE_AND_RELEASE_02 的常设授权自修并事后记录 [C11]。
- 停下来问：输入身份核不上 CL286 的绑定；第 4 条回归不等；冻结函数不改代码就不能接受 AutoBot 的常数。

## 4 交付

`REPORT_CL788_SUPP07_AUTOBOT_BOUNDARY_<日期>.md`：AutoBot 的补充 06 同格式两张表（越界与名次违反，十组），第 5 条的查找结果；逐窗 CSV、脚本与 SHA-256 清单、验收计划及其原始输出，都过提交检查。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_S20261006_FORMAL_20261130.md | 9024b0c3388253388e8a10b5ae074bc83251380c04a5bd3c57380fb9f0ad3834
C03 | ruling | T5\cl805_wayformer_amendment_04\RULINGS_2026-11-30_1750_amendment04_noise.md | 9 | contains "用同一脚本在 AutoBot 14 槽输入上无标签测越界份额"
C04 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_SUPP06_RANK_RATES_20261130.md | 8f835be8d61f55032efe3697f142d06c7f5599b36d4f25446ef84da5fe8821e3
C05 | sha | T5\cl286_noise_controls_execution\CODE_FREEZE_CL286.md | c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f
C06 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2
C07 | exec | T5\cl788_wayformer_ledger_stage_b\code\rank_rates_s06.py | 00bb2dde60f5ace0667752af5a6b72b1af272510a06ff3b5f48ed92c15787af0
C08 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_SUPP06_RANK_RATES_20261130.md | 39 | contains "向外事件用扰动后槽内最大有效距离与原槽外最小有效距离比较"
C09 | sha | T5\cl788_wayformer_ledger_stage_b\records\s06_rank_rates_01\RANK_RATES_SUMMARY.json | 5100458985aecef7a669d2ff7148185c2effc01b78170c5ed0476d56882e553c
C10 | line | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | 91 | contains "The slot-order check observed no Top-1 changes under its own intervention"
C11 | sha | T5\cl788_wayformer_ledger_stage_b\GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
```
