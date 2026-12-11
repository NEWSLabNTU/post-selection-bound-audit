# CL460 — 复核派发：CL436 读取器终审 20 条必改的落实（候选 dev19）

写于 2026-11-21 15:53（UTC+08:00）。发给写出 `cl452_final_reviews\REVIEW_FINAL_DIFF_CL436.md` 的会话。

## 约束

- 不用 workflow skill，不开子代理，不做多代理编排。
- 只读本机文件，不连服务器，不运行读取器的 real 模式。不读、不列任何评估真值、标注内容、确认集或封存集。
- 不改任何代码或文件；只写一份复核记录。
- 根目录 `D:\Codex\2026-10-23\task-5\`。

## 绑定文件（先核 SHA-256，不符即停并报告）

```
cl452_final_reviews\REVIEW_FINAL_DIFF_CL436.md            831757cddf5d2bd8d05bcc1b958380733878f45cbe4978be084cea9a892572d4
cl453_reviews_gate_and_rulings\PROMPT_CL436_SUPPLEMENT_02.md  77b17b854c396f7daea96c1d4a87cec6b217fe2c5c3e7048cc6f1ea3f589317a
cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md       6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
cl436_womd_reader_implementation\exec\stage\dev19.tar     af8ee6186b806db1f77ff2caf3f438e1ad667fa62f57bcda506753a96ed0a600
cl436_womd_reader_implementation\exec\stage\dev15.tar     e2dc3987215af34f6739d974cd69e391b2021038f205a4652939312779af2d81
cl436_womd_reader_implementation\REPORT_CL436_SUPPLEMENT_02.md  37839bd69c65b36938f6dfe61ee0fb4323fc34e0bb1cb856b2eae9fde3bf0ad2
cl436_womd_reader_implementation\FREEZE_CANDIDATE_CL436.md      1b0f2b71a8d60fd7850b3387c2f7461cb5d5fad157e737c4c9e5701bc9aa202c
cl436_womd_reader_implementation\CODE_SHA256SUMS.txt            c6bd423ad1b718e7a3b8f194dbdd893a2778013a67f09aa3d1fe55be5d49b5b6
cl436_womd_reader_implementation\SUPP02_NOTES.md                96c6e93eb800bbab458f219769eb526b483f3a9623163cb2a225cc72b70f1157
cl436_womd_reader_implementation\exec\STANDIN_EVIDENCE_19.json  24642f1cdf47f7493c6cc7050b2660a9581451e570e96734fb4143082d4810f2
```

被审的代码是 `dev19.tar` 的成员（本机 `cl436_womd_reader_implementation\code\womdr\`、`code\standin\` 与包内逐字节相同，审查方已核）。CL308 生产者代码与 CL250、CL429 写入器按你上次审阅用的同一批本机路径读。

## 要做的事

**一、逐条复核 20 条。** 对你自己提的每一条，打开 dev19 的代码，判断：已解决 / 部分解决 / 未解决 / 引入了新问题。每条给出你看的文件:行。报告里"落实位置"一列只是线索，不是证据。

**二、只看科学约束，工程外围不展开。** 科学约束指：
- 每颗种子的真值只能被访问一次，访问前的检查全部先完成；
- 写出的数值、口径、判读句与规格和冻结文本一致；
- 小格抑制和停止记录不泄露逐场景信息；
- 替身检查能真正发现错误（独立参照，不抄生产的结果）。

与这四点无关的代码风格、可选加固、额外测试，不提。

**三、执行方自己列的 7 个判断，逐个表态**（报告"需要审阅者注意的判断"一节）。其中三个要给明确结论：

1. 前缀序列比对用 1e−9 绝对容差（`womdr/step1a.py:26,99–116`）。规格第 62 行要求逐元素对账并含 NA 状态；第 61 行的容差指向 W:78–83。请对照 W:78–83 说明 1e−9 是否符合登记的容差；若登记的是别的数，写出原文。
2. 重复启动同一颗种子时只返回 rc 4，不写停止记录、不改状态（`womdr/seed_main.py` 最外层 `attempt_consumed` 分支）。请判断这与规格的"一次读取、不重跑"及停止记录规则是否一致。
3. 第三颗种子的 CL308 回执要求（判断 1、2）：读取器要求 K 与伪真值回执覆盖 20261008、身份图 `formal_shards` 含 20261008、三颗种子同一 `CODE_PIN`、ROSTER/P/T/U 的摘要列在 `CODE_PIN.json` 的 `gate_receipts` 里。请对照 CL308 生产者代码与 CL308 规格里第二波的写法回答：按登记的第二波流程产出的文件，能否在**不改动第一波已封存文件**的前提下满足这些要求？若不能，指出是读取器的要求过严，还是第二波流程需要补一步，并给出两侧的文件:行。这一条决定第二波派发怎么写，请务必给出明确结论。

**四、替身的真实形态。** 报告"替身新增的真实形态"一节列了 CL250、CL308、CL429 三类。请对照三个真实写入器的代码，指出是否还有写入器会产出、而替身没有覆盖的取值形态（上一轮的教训：null 距离）。只列确实会在真实数据上出现的。

**五、真实提供者**（`womdr/provider.py`、`womdr/release.py`）从未执行，只能逐行审。请逐行读这两个文件，专看一件事：在真实数据上第一次运行时，有没有会在**访问记录写下之后**才暴露的崩溃或停止（那会白白用掉这颗种子唯一的一次读取）。

## 结论格式

写 `cl460_resolution_check_cl436\RESOLUTION_CHECK_CL436_DEV19.md`：

- 第一行：`可以冻结 dev19` 或 `不要冻结 dev19`。
- 20 行的表：条号、结论、你看的文件:行、一句话理由。
- 第三、四、五项各一节。
- 仍需修改的条目单列为"必改"，写明最小改法。没有就写"无"。
- 你没有核的内容，单列一节。

完成后回报文件路径和 SHA-256。
