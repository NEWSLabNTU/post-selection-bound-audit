# 放行 CL1017-21-P06：MTR nuPlan 06 的正式账本与证书账本，在 118 GPU1 上跑 [C01]

Tier 2 - 判错的代价是 118 GPU1 约 13 小时的卡时（执行方估计），或者用错的作业跑出两份账本。恢复途径：账本不读标签，改了作业或卡再跑一遍即可 [N01]。
Action: release [C02]

写于 2026-12-12 16:06，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\DELIVERY_CL1017_21_S06_LEDGER_RELEASE_REQUEST_20261212.md` 的 CL829 MTR nuPlan 执行会话 [C03]。同时回复它的超线原因报告 [C04]、补充 20 的交付 [C05] 和作废回报 [C06]。

## 1 放行的依据

负责人 12-12 15:19 裁定：双精度判别 F1–F5 全部通过、放行件到位、卡空，才自动起 06 生产 [C07]。三个条件逐条核对如下。

1. **F1–F5 全部通过。** 统筹用审查工具重核了你两份文件的全部 claims，都是 PASS [N01]。四组判别输出如下：
   - 判据 PASS 共 20 行，即 4 组 × 5 条 [C08]；
   - 自检 5/5 出现 4 次 [C09]；
   - FAIL 行 0 条 [C10]；
   - "原因查明"的结论 4 条 [C11]。
   - 判据事先写定：双精度下两种打包差不超过 0.001 mm，且折线选择不变；单精度时两种打包各与存档账本逐位相同；单精度与双精度之差的中位数不超过 0.1 mm，用来证明双精度副本算的是同一个函数 [C12]。
2. **放行件到位：** 就是本件。
3. **卡空：** 启动脚本在卡上有任何进程时退出，什么也不启动 [C13]。

## 2 放行的作业（启动工具要求本件写出每份作业的文件摘要）

- `prod_formal_s06`：`5b5df7aa1ac101d9fccd70902bf6077ca9667d07002c58bf151417bdb75e8f06` [C14]
- `prod_certificate_s06`：`357fd910a195f742b03536760add5edfcdb741e07edb708bf57c0925d76423ed` [C15]
- 顺序照 `ORDER.txt`：先正式，后证书，都在同一张卡 GPU1 上 [C16]。
- 统筹已逐字段比对，这两份与核对作业相比只差名称、用途、窗口范围（32 窗改为全部）、输出、控制、spool 和放行文件的路径，以及状态间隔。批、worker 数、检查点、配置、卡、严格开关都不变 [C17][C18]。
- 走查和会消失的证据清单分别见 C19 与 C20。

## 3 处置（照负责人 15:19 第 1 条）

- **正式装批不改，仍是批 128；判据不放宽；证书账本不升为登记账本** [C07][C21]。
- 超线的原因已查明：单精度舍入，被折线选择放大。按设计第 298 行，两份账本都出来后，全量的正式对证书比较可以进科学读数；四组失败的比较照样保留 [C21][C11]。
- 原因检验只在 06 的 32 窗，以及 K7 的 2,915 窗各一个动作上做过 [C04]。07、08 进生产前，仍各自跑 K5 到 K8 [C22]；它们若出现新的超线，照同样的办法另查。
- 附录照你第 4 节写披露，用词限于"在 32 个固定窗口里，首选和保留的六条没有变" [C03]。

## 4 你要做的

1. 用本件旁边 v6 回执里最新一份 RESULT: PASS 的回执，按你的工具生成启动脚本。命令如下（SHA 用 handover 打印的、填好时间后的本件摘要）：
   `python -B tools\make_prod_start_r2.py prod_s06_gpu1 <本件路径> <本件摘要> <回执路径> start\START_PROD_S06_GPU1.sh` [C02]
2. 用你核对时用的那支 118 包装程序执行这个脚本。卡不空，脚本会自行退出：那就报告我，不要换卡，也不要改作业 [C13]。
3. 汇报以下几点：启动、正式账本跑完、证书账本跑完，以及链停下时的退出码和日志末尾 [N01]。

## 5 另外三件

- **118 GPU0 排队改一处：** 补充 31 第 2 条原来是"K4 通过时，06 的证书移到 GPU0"[C23]。现在 06 证书留在 GPU1，跟在正式账本后面跑。GPU0 在 K4 之后直接接补充 31 的第 3 项，即 06 的 0.1 m 噪声。那一项要用正式账本，正式账本约 2.2 小时就会跑完（执行方估计）[N01]。
- **L 分档用 19 / 44，确认。** 理由有两条：
  - 计划写的是"用 MTR 自己的正 L 三分位" [C24]。31 槽的开发集上算出来就是 19 和 44 [C25]，与策略流程的常数相同 [C26]。
  - 施加和策略必须用同一组切点。照搬 AutoBot 写死的 26 / 52 [C27]，两边分档就对不上。
  - 统筹查到的这份计划文件是"签名候选 v2"，文件里写着未签。这对上面的结论没有影响 [N01]。
- **作废回报收到。** 两个文件系统各建了一个作废目录，所以挪动都是同一文件系统内的改名，没有"复制后删除"。不需要另做处理 [C06]。

SUPERSEDED-OK make_prod_start.py r2 取代 r1，本件绑定 r2
SUPERSEDED-OK ledger_4090.py 生产用 r2，r1 不再使用

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212
READ   | pc  | T5\cl1020_mtr_resume_release
RUN    | pc  | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\make_prod_start_r2.py
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\start\*
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\*
WRITE  | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1
WRITE  | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
READ   | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212
READ   | 118 | /home/thsxw/mtr_eval_118_20261212
```

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_21_MTR_NUPLAN_4090_EVAL_AND_RESUME.md | aa6112f5b565a8c8ab63d6ec0cdf54217ead4e07ca3742673ca9a53d6e98c2f4
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\make_prod_start_r2.py | 07ee5b6bdc2297330e41478d132ff8b1495be5821241298b76416160de3c1986
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\DELIVERY_CL1017_21_S06_LEDGER_RELEASE_REQUEST_20261212.md | 440ec3a1e4fbf5127d9706ae3fe1fbf12cdb9a270dea4d0fee948cd6b7475cf8
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_21_PACKING_CAUSE_20261212.md | 58fb42acc5df6f1a496ce5d83901cbd7b41c647b29e4102f92b6105e9ce9c0e4
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\DELIVERY_CL1017_20_PREP_ITEMS_20261212.md | 7ce26b03cc9641a4982c095361f9afa9be586be174fc69975183ff003a3b286f
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_26_VOID_GPU0S_20261212.md | 5aedf380bff6325f61a405f72102f52fdc1ff3280d5cab6fd3e724380e328e64
C07 | ruling | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1519_FOUR_RULINGS.md | 4 | contains "双精度判别 F1–F5 全部通过、放行件到位、卡空才自动起 06 生产"
C08 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^PASS F[1-5] .+$ | exactly 20
C09 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^SELFTEST 5/5$ | exactly 4
C10 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FAIL | exactly 0
C11 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^VERDICT cause established: single-precision rounding, amplified by map selection$ | exactly 4
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\PLAN_DIAG_FLOAT64_r2.md | 6309b7c3a3ebd52d8e98ef45e5d81af36149dad0921faf5fbc8e098987b73541
C13 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\make_prod_start_r2.py | 40 | contains "--query-compute-apps=pid"
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\jobs\prod_s06_gpu1\prod_formal_s06.json | 5b5df7aa1ac101d9fccd70902bf6077ca9667d07002c58bf151417bdb75e8f06
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\jobs\prod_s06_gpu1\prod_certificate_s06.json | 357fd910a195f742b03536760add5edfcdb741e07edb708bf57c0925d76423ed
C16 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\jobs\prod_s06_gpu1\ORDER.txt | regex ^prod_(formal\|certificate)_s06 [0-9a-f]{64} [0-9a-f]{64}$ | exactly 2
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\jobs\checks_gpu1\gpu1_formal_off_s06.json | 6afb364c52d696c947d2de861ff480d2497177dc2149ee734184c61a09660f70
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\jobs\checks_gpu1\gpu1_cert_off_s06.json | caceea624ada5202ac048efac40a7f6bab20d540462d265af012f635a471cdd8
C19 | sha | T5\cl1020_mtr_resume_release\WALK_CL1020_MTR_S06_PROD_20261212.md | 7446551b6d041a03c7844a7c07dabee88787b0d75d1fd3d70f29f0790f352985
C20 | sha | T5\cl1020_mtr_resume_release\EVIDENCE_CL1020_MTR_S06_PROD_20261212.md | c68d1eddb7b470b3b15933a29942c68488c0ecd40acf6d1d2cb6dd429faed10d
C21 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 298 | contains "the comparison does not enter scientific reading until the cause is found"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md | 20 | contains "07、08 进生产前各自再跑 K5 到 K8"
C23 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_31_118GPU0_AFTER_K4.md | 12 | contains "06 的证书账本移到 GPU0 上跑"
C24 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 105 | contains "label-free MTR positive-L type-7 terciles"
C25 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6997_10.4.42.241\stdout.txt | regex ^CUTS terciles of positive L \[19\.0, 44\.0\].+$ | exactly 1
C26 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_policy31_20261212\r1\runtime\policy31\cl1012_r1\l_contract.py | 2 | contains "CUTS=(19, 44)"
C27 | line | T5\cl965_heldout7b_apply_entry\exec\actions.py | 91 | contains "np.searchsorted([26, 52], excess"
N01 | nocode | coordinator's release text, re-checks and instructions
```
