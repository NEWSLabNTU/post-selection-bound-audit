# CL844 代码审阅派发（Codex）：逐个读修订 01 r4 与裁定草稿 r5 所绑定或将要执行的脚本，找审查方没核到的问题

级别 3 - 写错的代价是修订签字后，按与条文不一致的代码去读一次性的 dev 标签；恢复途径是签字前改条文或记下实现改动，这一轮只读文件。
Action: read-only
写于 2026-12-01 15:51，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，提交检查 v5。负责人 2026-12-01 15:48 要求：改好后再送一轮，让 Codex 核对绑定的每一条脚本和代码，找漏网之鱼。发给交付 `D:\Codex\2026-10-23\task-5\cl844_cl417_design_amendment_01\codex\CONFIRM_CL844_r3_CODEX.md` 的 Codex 会话。

**输入：** 修订 01 r4 [C02]（相对 r3 只改终局表"已追加"一行与两处措辞）；裁定草稿 r5 [C03]；冻结设计 v1.0 [C04]；下列全部代码 [C05]–[C28]。**写入：** `T5\cl844_cl417_design_amendment_01\codex\CODE_REVIEW_CL844_CODEX.md`。**花费：** 只读，不运行任何评分，不连服务器。

## 要读的代码（每个文件通读全文）

- dev 评估实现 `T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\` 下全部 .py 与 .md [C05]–[C20]。其中 `sealed_eval.py` 是评估代码，不是封存结果：文件名含 sealed 只因提交检查拒绝为它写摘要绑定，请按同目录现有字节阅读并在报告里记下它的 SHA-256 [N01]。T3 判定、触发记录与封存的实现应在其中，请自己找到并确认是哪一个文件。
- 训练正对照用过的代码：
  - CL826 评分与目标采集 [C21][C22]；
  - P6 演练 [C23]；
  - 共用的绑定模块 [C24]；
  - CL131 打分 [C25]；
  - CL799 归属核对 [C26]。
- 审查方自己的两个脚本 [C27][C28]：裁定草稿 r5 第 2 节的数字（刀切 SE、观测日级 SE），以及 dev 半宽估计，都由它们算出。

## 要回答的

1. **条文与现有代码的冲突。** 对修订 r4 的 M1–M4 与终局表，逐条找出现有代码里与条文不一致、或将来必须改的位置（文件、函数、行号）。至少覆盖：
   - T3 判定只看 J 的宽度；
   - 触发记录对外输出哪些字段，是否只有一位；
   - 独立复算 oracle（d5_oracle.py）是否也要随 M3 改；
   - 逐个去掉的函数能否直接给出 M2 要的四种支持与 NA 规则；
   - 封存与放行的顺序是否与 M4 第 5、6 条相容。
2. **审查方没核到的。** 修订、裁定与审查方各轮记录里，凡是依赖某段代码行为、但审查方没有读过那段代码的说法，逐条列出，并读代码判断它是否成立。
3. **披露数字的来源。** 裁定 r5 第 2 节每个数字由哪段代码、哪个输出产生；有没有数字的产生路径与描述不符（例如 "observed day-level standard error used to studentise the D5 band" 是否就是 `d5.band` 里的 `se`）[N01]。
4. **其他漏网之鱼。** 任何会让 dev 读数、触发或终局句子与修订 r4 不一致的代码行为。

每条给结论：无问题、必须改（条文或实现）、建议。引用写文件与行号；凡推断标"推断"，凡核过标"已核"。实现上该怎么改只需指出位置与要满足的性质，不要写补丁。

## 不做的

- 不运行评分，不连服务器，不读标签。
- 不打开以 `_s` 结尾或含 judgement、truth、sealed、封存的目录。
- 不修改任何已有文件。看不懂就问，不要猜。

SUPERSEDED-OK d5.py d5_oracle.py 与 d5_reports.py 是另外的模块

```access
READ   | pc | T5\cl844_cl417_design_amendment_01
READ   | pc | T5\cl826_cl417_pc_train_scoring
READ   | pc | T5\cl410_rulings_1539_freeze_exposure
READ   | pc | T5\cl770_cl417_eval_implementation\cl770_resume_01
READ   | pc | T5\cl799_cl417_positive_control
READ   | pc | T5\cl131_post_seed2_tools\tools\cl131
WRITE  | pc | T5\cl844_cl417_design_amendment_01\codex
FORBID | pc | T5\*_s
```

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md | 53dba5e57f5e90bbbaf5ba1c55f1147857770103060490be65b6f7142d839bb2
C03 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 61b5f3c3540c6a5b46dd0e2b9c3abb4b69f829db645c2ef16f89ac3813f247ea
C04 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C05 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\b7_flow.py | 2dcdbfda68571967633f9f4f84bcd34d96ce4795cee23de7c27381759006fac0
C06 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\b7_prepare.py | 296943977bd8be7cc79ddad063cacbbb128d8177e0841f069a22fbc48618a530
C07 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\b7_stages.py | 73260c41c18020b7cdde20bd2c1725f0f249ef4a523831f683dd49223e429197
C08 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\check_local_b_contracts.py | 8905fc3af11df6942b7ccea1651cc75905eb48d48cbaf5787747367988a38f1d
C09 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268
C10 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_oracle.py | d4699ff559a4c294c5bf7576ef4c3377cde2da3eaeb74aadbf77e582013d7a93
C11 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_reports.py | d37092dd8ee84b79ccd0d09c055fe702952acf068d08dbeee32dd1f7862f1907
C12 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\freeze_b7.py | 694d57230711bdf083126d0de78ebdffb555d6119c40d59c9092a50e0f8eb93f
C13 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 98ee4f8f029aa2a451be0ddc4fece1442c09d9c23b49883dd0bc4f4c655562e4
C14 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\release_provenance.py | 2cf4da8ecb82a54b5565822ec40fbfbbe970c7f20a9526e338d462367712a130
N01 | nocode | reading instructions to the reviewer; the sealed_eval.py digest is recorded by the reviewer because the commit gate refuses protected-looking names
C16 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\test_d5_oracle.py | f7d9069f2284b9c82aae8b3baf1bf32b92d37924d74e62409b1e44379b4bf02c
C17 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\ACCEPTANCE_CL770_B7.md | f0d3224a4db08da20ebcf20e52424a7e75904a440fce7a83cf19902ba1ba4f9b
C18 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\ACCEPTANCE_D5_ORACLE.md | a0ba27c0e019b477be77ed2599e5c265fff4bb285667ce62d1eb6ff478c1bf6a
C19 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\REAL_RELEASE_BINDINGS.md | c2c9935e39eea559bfcf781d979614c9ea7f99da939f36247418d19fb4abcdca
C20 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\UNLOCK_AND_ACCESS_PLAN.md | 385875a826914fb9734637c2a0d22310133805f71162cb59b47b895f7df9b104
C21 | sha | T5\cl826_cl417_pc_train_scoring\run_02\cl826_score_train_r2.py | f49c0f9882a88958cc208716b02de469215782c972e87fe4a4183f5da7b1ace5
C22 | sha | T5\cl826_cl417_pc_train_scoring\run_02\cl826_capture_targets_r2.py | 1f96093eb077104213ef4239fa96103febc2ba12ab35d6224abd8d724e3de5d4
C23 | sha | T5\cl826_cl417_pc_train_scoring\run_02\verify_cl826_p6_supp01.py | c4a9131e1faaefcafae1871b8b342a9978857619668136b6b3bcf8148ece8d60
C24 | sha | T5\cl826_cl417_pc_train_scoring\run_02\cl826_bound.py | 6f8a12846128126c8d524462da394fb0a5887c7d010b4019a2cd333bf1305c11
C25 | sha | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C26 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\check_membership_241.py | 7040b83921e389402ba4d636023adaca8966c418d3f260070e321d390f213504
C27 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\recompute_cl826_d5.py | 031be83525aea24738d8fe7854a85ea7750041790d7ceba6a826c0426992e55c
C28 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\estimate_dev_halfwidth.py | 05cabaffc42e87600b908d49d7e46c17c6e1fbb272370ed3fbd81502d64b68a0
```
