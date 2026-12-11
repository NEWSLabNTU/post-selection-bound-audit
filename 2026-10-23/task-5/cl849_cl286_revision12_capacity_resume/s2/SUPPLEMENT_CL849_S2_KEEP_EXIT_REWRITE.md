# CL849 补充 S2：修订 11 的退出码写回照旧保留；S1 的“不得覆盖”只管修订 12 新增的代码
Tier 1 - 写错的代价是：修订 12 删掉已验证的跨代一致性，接续时日志层拒绝重建的回执，整轮停下；恢复途径是只在新候选目录改、在 241 上合成演练。
Action: run [与 CL849 r2 相同的演练驱动副本] [C03]
写于 2026-12-01 16:12，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]。

**收件：** 正在执行 CL849 r2 与 S1 的 Codex 会话“CL286修订12” [C02][C04]。

**审查方的错误：** S1 第 1 节写“修订 12 的任何代码都不得删除、改名或覆盖……actual”，没有核对修订 11 自己的行为：子进程以非零码退出、但回执核实为 completed 时，父进程把带退出码的回执原子写回 `actual.json`（`cl286_truth.py` 第 1027–1029 行）[N01]。这是 CL827 派发要的性质 2，已由 F3 演练证明 [C05]。你停下是对的。

**改为：**
1. 修订 11 的这一处写回原样保留：条件、内容、写法都不变，修订 11 的回归判据照旧。
2. S1 的禁止只约束修订 12 **新增或改动**的代码（容量处置、预留判定、终态、接续资格、停止报告等）：它们不得删除、改名或改写任何已有的开访证据（草稿、打开标记、actual、中断回执、续跑载荷与引用）。
3. 必须失败的情形加一条：在修订 12 的新代码路径里（例如容量拒绝之后、接续资格判定之中）若有对上述证据的写入、改名或删除，你的检查必须失败；对修订 11 那处写回的判例照原样通过。

其余照 r2 与 S1。

```access
READ   | pc | T5\cl286_noise_controls_execution\amendment04_revision11_candidate
READ   | pc | T5\cl286_noise_controls_execution\c827_go
READ   | pc | T5\cl849_cl286_revision12_capacity_resume
WRITE  | pc | T5\cl286_noise_controls_execution\amendment04_revision12_candidate
WRITE  | pc | T5\cl286_noise_controls_execution\c849
WRITE  | 241 | /home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01
RUN    | pc | T5\cl286_noise_controls_execution\c827_go\p14_small_native_cl562.py
FORBID | pc | T5\cl149_seed2_usability_gate
FORBID | 241 | /home/thsxw/cl131/cl286_noise_controls_execution/truth_run_01
NAMED-OK | pc | cl286_noise_controls_execution/c827_go/p14_small_payload_cl562/PLAN.json:9   # 源副本不运行；r2 要求副本改用合成基准日志 [C06]
NAMED-OK | 241 | cl286_noise_controls_execution/c827_go/p14_small_payload_cl562/candidate/config.json:3   # 用例根改写见 p14_prepare_remote.py:14 [C07]
NAMED-OK | 241 | cl286_noise_controls_execution/c827_go/p14_small_payload_cl562/production_config.json:3   # 同上 [C07]
```

```claims
N01 | nocode | 修订 11 cl286_truth.py 第 1027-1029 行：receipt 为 completed 且带 child_exitcode 时 atomic_record(actual, receipt, replace=True)；审查方 16:12 前在设备上打印过；文件名含受保护词，不能绑定
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl849_cl286_revision12_capacity_resume\DISPATCH_CL286_REVISION_12_CAPACITY_RESUME_r2.md | e43eca24d9f488cccf8ff0f5e0d2eda1f3c6d4c53eb990100f83209490834bd9
C03 | exec | T5\cl286_noise_controls_execution\c827_go\p14_small_native_cl562.py | 181bdd7404dcdc2af11e38e90a988732a468fc9c88312fc9014f7925c8dd549a
C04 | sha | T5\cl849_cl286_revision12_capacity_resume\s1\SUPPLEMENT_CL849_S1_FABLE_FINDINGS.md | a77fee4ebbc267329430b2abc366451f52dc678e005d435e85e2894425a8fa24
C05 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\REPORT_CL827_F3_REVISION11_r2.md | ff472f54734c4e1405db3d1ef11d854229c5d6cbe941a6028ec132fe357e4ca8
C06 | line | T5\cl286_noise_controls_execution\c827_go\p14_small_payload_cl562\PLAN.json | 9 | contains "formal_log"
C07 | line | T5\cl286_noise_controls_execution\c827_go\p14_small_payload_cl562\p14_prepare_remote.py | 14 | contains "cfg['paths']['run']=str(case/'truth_run_01')"
```
