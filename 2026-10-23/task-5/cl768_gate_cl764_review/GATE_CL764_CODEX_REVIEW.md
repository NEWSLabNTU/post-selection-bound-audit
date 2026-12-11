# 把关记录：Codex CL764 冻结前最终差异审阅（REVISE）

级别 3 - 写错的代价是冻结一份在真实读取之后可能让恒等组失败的代码、或口径不全的条文；恢复途径是 r4 与 07 v0.16，冻结前改。
Action: none
写于 2026-11-29 10:09，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4。对象：审阅 [C01]；r3 入口 [C02] 与模块 [C03]；07 v0.15 [C04]；把关记录 CL739 补充 07 [C05]。

## 核对表与判断

| 项 | 来源 | 核对结果 | 处理 |
|---|---|---|---|
| 1 恒等组失败处置：延迟载入与写文件在 try 之外 | `run_planted.py` r3 第 405–421 行 [C06] | 成立：`from . import supp07` 在 try 之前，`open`/`json.dump` 在 try 之后；载入失败（部署缺件）或写出失败（配额、磁盘）都会越过处理，恒等组写不出完成记录与清单。而且这两种失败是确定性的，按工程失败重试也会再失败，05 的恒等读数随之拿不到 | 采纳，补充 08 改成 r4：任何一处失败都不得阻止恒等组完成；失败记录尽力写，写不出时完成记录里留标记 |
| 2 丢掉的录制、车日的分母 | `supp07.py` 第 224–232 行 [C07] | 成立：分母只取有派生表的相邻窗口对所在的录制，没有这种窗口对的录制与车日从分母消失 | 采纳：07 v0.16 第 3 节第 1 项写明分母为评估窗口所在的全部相邻窗口对、录制与车日；r4 照改 |
| 3 第 7 项等尺度恒等式要尺度为正 | 07 v0.15 第 3 节第 7 项；`supp07.py` 第 319 行 [C08] | 成立：尺度处处为 0 时比值是 0/0，代码已返回无定义 | 采纳：07 v0.16 写“相同且为正” |
| 4 (d) 支借用 (a) 的写法 | 07 v0.15 第 5 节第 7 项 | 成立：(a) 的“照 05 第 6 节第 4 条”对应的是范围之外的描述，(d) 的 U 在范围之内 | 采纳：07 v0.16 写明前半句内容与“在有效抽次之内”的写法；设计页 r11 同改 |
| 5 代码里嵌的是 v0.14 的摘要 | `supp07.py` 第 40 行 [C09] | 成立 | 采纳：r4 不手写摘要，从解锁所绑定的冻结 07 取；缺或不符时在读任何标签之前拒绝 |
| 6 走查与证据要绑定部署包与最终签字的协议、时间戳 | 走查与证据增量 | 成立 | 采纳：r4 交付后出两份增量的 r2 |
| 7 证据增量“差小于 1e-12”只对槽位成立 | 把关记录 [C05] 第 15 行 | 成立：动作对差约 1.9e-12；把关记录本身写的是“小于 2e-12” | 证据增量 r2 改 |
| 8 演练摘要 g = 3 与位置 4/1000 | 演练摘要 | 成立，是执行方已交付文件的措辞；不改原文件，本记录写明：g = 3 个参照不低于真实值，位置 (1 + g)/(M + 1) = 4/1000 | 只记录 |

- 第 1 项我原先判为“残余风险，不拦冻结”，判轻了：我只想到概率低，没有想到这两种失败是确定性的，重试救不回来。这是审查方的错。
- 否决的另一种：只在冻结记录里写明“载入与写出失败不受保护”、不改代码——这一步之后就是一次性的真实读取，改动只在恒等分支、代价小，没有理由留着。

```claims
C01 | sha | T5\cl764_final_diff_review\REVIEW_CL764_CODEX.md | 0eaf5403f046ae0d9afcd3a20642b77d8de5c670162d8445ef179a2fa012d17f
C02 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r3\code\cl162\run_planted.py | b330a086ec807632f392aa6005ccc6ec4ba987d473f6a9bf44c9098818c2693b
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r3\code\cl162\supp07.py | 954526070faebf0b8ec706847e0e6c18ef17606157d5c93fc2c45ce4ad408277
C04 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_15.md | b35d9ee7decf14fa56dac929271632339d8ba18f392a5de42fa4b94db9b74438
C05 | sha | T5\cl763_gate_supp07_delivery\GATE_CL739_SUPP07_DELIVERY.md | 6c9fb23488139de9a4d848d65672c087cb62d1dff72c0a0f09744cd61f9ded4a
C06 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r3\code\cl162\run_planted.py | 409 | contains "from . import supp07 as S7"
C07 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r3\code\cl162\supp07.py | 228 | contains "all_recs = {(int(st.day[w]), int(st.rec[w])) for w, _, _ in st.wpairs}"
C08 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r3\code\cl162\supp07.py | 319 | contains "out.append(num / den if den > 0 else math.nan)"
C09 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r3\code\cl162\supp07.py | 40 | contains "ADDENDUM07_SHA256 = 'c91eac73"
```
