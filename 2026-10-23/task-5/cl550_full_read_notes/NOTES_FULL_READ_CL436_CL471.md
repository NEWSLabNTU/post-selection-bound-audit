# CL550 审查方补读记录（2026-11-23 02:03 起，用户命令）

边读边记，防止上下文压缩丢失。每条：文件:行 → 读到什么。

## CL471（原始输出，02:04 读）
- records\s16_counts_2.txt：OK 32 行，COUNT_REHEARSAL items=32 differences=0，WORLD_DRIVER_EXIT rc=0。
- records\s16_watch_drill_2.txt：OK 71 行，WATCH_DRILL items=71 differences=0。
- records\s16_chain_freeze_fails_2.txt：OK 25 行，CHAIN_REHEARSAL mode=freeze_fails items=25 differences=0，rc 0。
- records\s16_report_facts.txt:47-51：三个 after_check 文件 0 字节；PINS_NOW 9 个与 6 个文件 different=0。
- records\s16_scan_stdout.txt：51 次调用 58 处命中；TaskStop 1 次；Edit 1 次（s16_make_chain_v5_2.py，创建后 4 秒）。
- records\s16_local_processes_015036.txt：37236、33932 在；11576、10576 在。

## CL436 dev33 补读（womdr\）
- inputs.py 全文：Ledger.load 每次调用都重新 check_sha 分片（:94-95）；Cache.load 同（:54-55, 63-64）。读取之后种子进程里账本被完整重读至少三遍（seed_main:223、arms:92-97、item12:54-58），缓存两遍（seed_main:235、item12:140）。任何一次 I/O 错或文件变动都在访问之后。
- census.py 全文：native_cap（:102-103）与 empty_final_set（:104-105）是读后才知道的登记停止。
- scoring.py 全文：cv_ade（:68-73）调用 ES.RP.references；ref 不可用返回 None。
- scorer\reference_predictors.py:22-34（文件行 22-34，cv_state）：历史形状不是 (21,2)、第 20 帧无效或有效帧非有限时 raise ValueError（不是 Stop）。preflight.check_cache_superset（preflight.py:51-83）不检查这三项。→ 读后才会以 unexpected_ValueError 停下。条件完全无标签，真实缓存上跑一次即可排除。
- arms.py 全文：:113-115 chunk 取自 cfg、log 丢弃；:151 丢 rss_gb；ArmsHook.run 里导入 adapters、analysis_core、cl240/243/259/298_core、stand_in、cl162、features（:62-70），都在访问之后第一次导入。
- item12.py 全文：run 里导入 cl240_core、cl247_core、cl253_core（:46-48），访问之后第一次导入。
- noise.py 全文：Seal.__init__ 在访问前把十个分区的每个分片读一遍并核摘要（:165-166, 244）；NoiseHook.run 在访问后用 seal.load 再读一遍（:293-300, 344, 388）。score_rows 逐抽次累积成 Python 元组列表（:360-361），正式规模约 6 × 2,344,300 行，内存占用要看正式规模运行的峰值。
- hooks.py 全文：projection_sign 导入失败被吞（:28-32）。
- preflight.py 全文：见上。
- joint_main.py 全文：ordinary_pairs 阶段对三对都跑 CL176（:237-255），并列即停（wrappers:421-422）；step1a、item11、readings 的导入都在第一次写出之后（:274, 285, 289）。
- receipts.py 全文（第 478 行只看了前 165 字符）：每颗种子的回执阶段要它自己的 R、V、正幅封存、所在波次的代码钉住与身份图（:394-506）；第三颗种子依赖 CL308 第二波的封存。全是无标签、确定性的检查，但只在该种子自己的进程里做。
- readings.py 第 1-130 行全文，其后只看了 raise/open/import 所在行：Frozen（:22-68）按登记行号从补充说明正文取字面句，取不到即停（frozen_literal）；assemble 第 101 行才第一次打开补充说明。
- wrappers.py 全文（19-299、300-423、424-475）：CL168 对并列的最大值只计数（:80-81, 88-89），CL176 才停（:421-422）；cl168_reconciliation、cl176_reconciliation 两个 rc 3 停止（:281, 474）。
- step1a.py 全文：完整性不符是登记的“integrity stop”条目，不停 joint（:176-185）；compare_prefix 不符才停（:114-115）。
- s12\tests\m_config33.py 全文（32 行）：正式规模配置取自补充 11 的 cohort 目录再套 dev33 的绑定，cohort 是 standin\cohort.py 生成的合成数据。→ 现有正式规模运行不碰真实账本与缓存（已核）。
- items18.py、item11.py、draws.py、projection_sign.py、projection_sign_joint.py、projection_bindings.py、common.py：只看了 raise/open/import 所在行，没有逐行读。items18.py:174 有一个 raise ValueError（读后）。
- standin\harness*.py：只 grep 了 attempt_consumed、seed_order、relaunch、restart。结果：只有“已完成种子重启”（harness.py:375-378）与“乱序种子被拒”（:379-383）两个用例，没有“访问前被拒后再启动”的用例。其余没有读。

## 规格与补充说明（补读）
- 规格 v0.3 第 1-8、15-22、51-60、62-65、456-499、507-520 行（每行前 1000 字符）。要点：
  - :460 “Use one pre-freeze invocation of the production entry with a synthetic provider … Do not run the real provider as a test.”
  - :462 登记的替身演练用三套合成种子身份与合成布局。真实无标签输入加合成真值的整链演练不在登记的替身演练之内；我读到的条文没有禁止它（替身模式用的是合成提供者），但也没有授权。
  - :469 替身演练本身就要测 “CL176's positive-tie stop”。
  - :41 “Exercise the integer/ID and numeric invariants on stand-ins only.”
- 规格没有读：第 23、29-38、66-163 行（计算约定）、164-433 行（数量表，只看过 243 行与 grep 命中行的前 260 字符）、520-639 行。
- 补充说明 04 第 548-612 行（每行前 520 字符）：第 8 节“先后顺序”全部。:553 替身真值把入口从头到尾干跑一次然后冻结；:559、:574 已知；没有读到禁止在真实无标签输入上演练的条文。第 1-547、613-685 行没有读（只做过并列、CL176、tie 的 grep）。

## 对 01:53 意见文件的修正
1. 第 (1) 项整链演练：第三颗种子的访问前检查依赖 CL308 第二波封存，所以三颗种子的整链演练最早在第二波封存验收之后；种子 1、2 的可以先做。
2. 第 (1) 项的依据要改写：它不属于规格 :460-462 登记的替身演练，是额外的一次；需要用户明确许可，并写明用的是合成提供者。
3. NEW-3(b) 属实：CV 核在形状或第 20 帧不合时抛 ValueError，预检不查；条件无标签。
4. 读取之后账本被重读三遍、缓存两遍、噪声分片一遍：正式读取期间这些输入必须不变。它们在 /mnt/evo 上；别人写满盘不影响只读，但文件被移动或改写会在读后才发现。
5. 并列：CL168 计数、CL176 停止，两者都是登记的；种子进程写出的 WINNERS.jsonl 带 positive_ties，可在 joint 之前看到，但已是读真值之后。
