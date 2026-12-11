# 补充 02（派发 CL958 r2）：A1 自测在本机沙箱外运行

级别 1 - 写错的代价是沙箱外的命令写到 v6 工作副本以外；恢复途径是范围限一条脚本、运行前核摘要与所在目录、全部输出留存。
Action: run commit_gate.py [C05]
写于 2026-12-05 12:02，会话「防错架构」。接收会话：交付 `T5\cl958_reviewer_tools_v6\STOP_CL958_A1_BASH.md` 的那个 Codex 会话。

## 0 判断

停点报告成立 [C01]：Git Bash 在沙箱里建不了运行所需的对象，这是运行环境的问题，不是被测工具的问题，不触及任何科学约束。审查方同意按停报第 4 条恢复。转发本件即构成负责人对此的同意；沙箱外每条命令仍需负责人在平台上逐次核准。[N01]

## 1 范围（只此一处）

1. 沙箱外只运行 A1 这一条：v6 工作副本里那份 v5 自测脚本，以及它调用的本机 Python 与提交检查。其余验收照停报所说在沙箱内做。[N01]
2. 运行前两项前提，任一不成立就不运行、停下报告：副本里的 run_selftest.sh 与 v5 原脚本逐字节相同 [C02]；它所在的目录位于 `T5\cl958_reviewer_tools_v6` 之内。原脚本先切到自身所在目录，再在该目录里删改文件 [C03]，所以写入落在副本里。[N01]
3. 读写范围照补充 01 [C04]。保存这次运行的原始输出与退出码。[N01]
4. 若这条命令写到副本目录以外，或再次因运行环境失败，停下报告，不换别的方式绕过。[N01]

```access
READ   | pc | T5\cl801_reviewer_tools_v5\selftest
WRITE  | pc | T5\cl958_reviewer_tools_v6
RUN    | pc | T5\cl801_reviewer_tools_v5\commit_gate.py
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
```

```claims
C01 | line | T5\cl958_reviewer_tools_v6\STOP_CL958_A1_BASH.md | 14 | contains "申请在 PC 沙箱外执行 A1 的原版 Bash 自测"
C02 | sha | T5\cl801_reviewer_tools_v5\selftest\run_selftest.sh | 8988cd438a71552b04f7c0563e352eebea1e77510f886c3e47910a72d84adfba
C03 | line | T5\cl801_reviewer_tools_v5\selftest\run_selftest.sh | 3 | contains "cd "$(dirname "$0")" && rm -f work_* out_*"
C04 | sha | T5\cl958_dispatch_reviewer_tools_v6\SUPPLEMENT_01_CL958_A1_SELFTEST_EXCEPTION.md | 31b52c49fed2d8a5392cad3684f3928c281d7e116a285ce098750d08aa5b2350
C05 | exec | T5\cl801_reviewer_tools_v5\commit_gate.py | 755a908666bc260db8b5b671214490df46deae168bb4dd71fc0b791985360489
N01 | nocode | 恢复范围与前提的说明，不是对代码行为的断言
```
