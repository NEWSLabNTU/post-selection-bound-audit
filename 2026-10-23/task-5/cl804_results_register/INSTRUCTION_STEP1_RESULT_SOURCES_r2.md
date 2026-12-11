# CL804 第 1 步（r2，取代被提交检查退回、未发出的无 _r2 一份）：各审查会话列出本线的结果源文件（结果登记表 v1：AutoBot、nuPlan、开发集）

级别 1 - 写错的代价是登记表指向过期或错误的数，之后写论文、做组会表格时引用错；恢复途径是登记表全部由脚本从源文件重建，任何一行都可随时重核、改正后重跑。
Action: read-only
写于 2026-11-30 15:07，旧主审查会话，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，提交检查 v5 [C02]。依据：负责人 2026-11-30 15:04 同意建结果登记表，第一版只覆盖 AutoBot、nuPlan、开发集。

**收件：** 每一个审查会话，包括旧主审查会话自己。只为你负责过、把关过的线列；你没有负责过范围内的任何结果，就交一个只写一行“本会话无范围内结果”的 `NOTES.md` [N01]。

**写入目标：** `T5\cl804_results_register\sources\<你的会话名>\`，只写这一个目录。会话名用负责人给你的名字，中文照写即可。

## 0 为什么做

我们做过的实验结果分散在几十份报告、把关记录、台账和写作备忘里。T5 索引 [C03] 能按路径或摘要找到文件，但回答不了三件事：一个数在哪份文件的哪一处；它后来有没有被修正或取代；它是探索性的还是预登记的确认性结果。以后写论文、回审稿意见、做组会表格，每次都要重新翻。

这一步由各线负责的会话来做，因为只有你知道本线哪份文件才是当前有效的。第 2 步由 Codex 用脚本按你给的位置读数、建表，数值不经任何人手抄。

## 1 范围（第一版）

- 列入：AutoBot、nuPlan、开发集上已经算出并在报告或把关记录里出现过的结果，包括探索性结果、预登记结果、描述性统计、对照（安慰剂、噪声对照、正对照）和稳健性检查。
- 不列：还没算出的；留出集；WOMD；Wayformer；MTR。这些放后续版本。
- 可能涉及的线，举例如下，不完整，归属以你自己的记录为准：开发集打分与台账，第一轮与第二轮策略，种子 3 事后复算，标签转换，安慰剂真值，投影符号分析，单样本装批检查，nuPlan 噪声对照（若已有真实读数）。

## 2 交付两个文件

**(a) `RESULT_SOURCES.csv`**，UTF-8，逗号分隔，第一行是下面这行表头，原样照抄：

```text
row_id,line,quantity_plain_zh,quantity_plain_en,quantity_symbol,unit,model,dataset,split,seed,nature,registration_ref,source_path,source_sha256,locator_kind,locator,status,superseded_by,reason,gate_ref
```

各列的意思：

- `row_id`：你的会话名缩写加序号，在本文件内不重复，例如 `OLDMAIN-001`。
- `line`：产出这个数的线，例如 `CL490`。
- `quantity_plain_zh`、`quantity_plain_en`：用白话说这个数是什么，组会听众要能看懂，不用内部记号。
- `quantity_symbol`：内部记号，例如 `L`、`H`、`U`；没有就写 `-` [N01]。
- `unit`：`mm`、`share`、`count`、`ratio` 等。
- `model`、`dataset`、`split`：这一版固定是 `AutoBot`、`nuPlan`、`dev`。
- `seed`：种子号；源文件给的是汇总值时写 `pooled` 或 `3seed_mean`，照源文件的口径。
- `nature`：`exploratory`、`confirmatory`、`descriptive`、`control`、`check` 之一。
- `registration_ref`：登记条款的路径与行号，写法是路径、冒号、行号；探索性结果写 `none` [N01]。
- `source_path`：数值所在的文件。优先写生成脚本的原始输出（CSV、JSON、文本），不写转述它的报告；只能从报告读到时才写报告，并在 `reason` 里说明。路径写成 `T5\...` 的形式 [N01]。
- `source_sha256`：该文件完整的 64 位摘要，用脚本算，不手抄。
- `locator_kind` 与 `locator`，四种写法任选其一：
  - `csv_cell`：`column=<列名>; where=<列名>==<值>`，可以用 `;` 连接多个 `where` 条件；
  - `json_key`：点分路径，数组下标写成数字，例如 `seeds.0.L`；
  - `text_line_regex`：`line=<行号>; regex=<正则>`，正则里含一个捕获组；
  - `report_line`：写法同 `text_line_regex`，用于只能从报告读的情形。
- `status`：`current`、`superseded`、`corrected` 之一。
- `superseded_by`：`superseded` 或 `corrected` 时必填，写取代它的那一行的 `row_id` 或文件路径；`current` 时写 `-`。
- `reason`：取代或修正的原因，一句话；没有就写 `-` [N01]。
- `gate_ref`：接受这个结果的把关记录的路径。

**(b) `NOTES.md`**：写明你列了哪些线、没列哪些线及原因、拿不准的条目（拿不准的不进 CSV，写在这里，说明拿不准什么）。文末附 claims 块，至少一条 `sha` 指向你的 `RESULT_SOURCES.csv`，并过提交检查 v5。

## 3 规则

1. CSV 里不写数值，数由第 2 步的脚本按 `locator` 去读。
2. 每一行，你都要亲自在 `source_path` 的 `locator` 处看到那个数，并打开生成它的脚本，确认它算的就是 `quantity_plain_zh` 说的那个量，才写进去 [N01]。用途不许按文件名或报告的描述推断。
3. 一个数后来被修正过（例如发现一部分是恒等式，或换了分母），两行都列：旧的标 `corrected`，写明原因并指向新行；新的标 `current`。
4. 受保护的路径不打开：路径含 truth、真值、sealed、封存、DEV_TRUTH、confirmation 的，顶层目录以 `_s` 结尾的，顶层目录名含 judgement 的。不读任何新标签，只用电脑上已有的文件，不连服务器。
5. 同一个量、同一模型、同一数据集、同一划分、同一种子，只能有一行 `current`。
6. 交付后在回复里写：列了几行、涉及哪些线，以及 `NOTES.md` 的路径与摘要。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl801_reviewer_tools_v5\README.md | 92b2693054e6823affb0fd824e70008e26af18062da651e3359dce37ae7400c7
C03 | sha | T5\cl750_t5_index\out\README_HOW_TO_FIND.md | 54600b6f29ea7d7620df4f3c275e4a0743d8ebdf48b3c69a58847ca81fe6b0d4
N01 | nocode | these lines define the CSV format and instructions for the receiving session; they state nothing about what any code does
```
