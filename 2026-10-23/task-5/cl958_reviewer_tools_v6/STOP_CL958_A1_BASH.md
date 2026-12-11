# CL958 停点：本机 Git Bash 沙箱启动拒绝

级别 1 - 误判会把未启动的自测计作验收；可在新工作副本运行原脚本恢复。
Action: none

## 第 0 步

1. 转发的补充 01 与填写后的 PASS 回执绑定同一摘要 [C01][C02]。这解除了已记录的 A1 合成目录读取冲突，允许完整复制该目录并在副本中跑原脚本。

## 首次拒绝与诊断

2. Git Bash 在 Windows 沙箱内查找 bash、cygpath、sed、grep 时，MSYS 创建内核命名对象得到 0xC0000022，进程退出 1 [C03]。该次命令只查运行环境。
3. 平台核准沙箱外运行同一条命令后，本机返回上述四个程序的路径，退出 0 [C04]。命令未运行自测。按核对纪律 v4 A6 停下 [C05]。
4. 申请在 PC 沙箱外执行 A1 的原版 Bash 自测和它调用的本机 Python，读取范围与写入目标按补充 01。其余验收可在沙箱内做。请裁定是否按此恢复。

## 验收计划

5. v6 实现与检查脚本已有工作稿。验收计划及逐项检查脚本摘要见 [C06]；当前状态是验收首跑前。A1 至 A7 的结果与终审交付均待办。

## 前提文件与调用范围

- 前提 1：补充 01 与第二份回执 [C01][C02]。
- 前提 2、3：原始工具响应 [C03][C04]，来自本 Codex 会话 JSONL。
- 前提 3：检查纪律的 A6 条文 [C05]。
- 前提 5：验收计划 [C06]、截至诊断完成的本会话工具调用底单 [C07]。扫描脚本在 selftest_v6/stop_scan.py。底单包括脚本创作的源文本；记录中出现文字不等同于该命令已经执行。后续制作本停报的操作未计入该快照。
- 背景：r2 及首轮第 0 步记录。工具：本任务工作稿、现行 v5 以及 Windows Git Bash。应有但仍待生成的是验收原始输出、代价测量、终审交付报告。本次没有子会话调用或服务器运行。

```claims
C01 | sha | T5\cl958_dispatch_reviewer_tools_v6\SUPPLEMENT_01_CL958_A1_SELFTEST_EXCEPTION.md | 31b52c49fed2d8a5392cad3684f3928c281d7e116a285ce098750d08aa5b2350
C02 | line | T5\cl958_dispatch_reviewer_tools_v6\CLAIMS_SUPPLEMENT_01_CL958_A1_SELFTEST_EXCEPTION_2.txt | 2 | contains "31b52c49fed2d8a5392cad3684f3928c281d7e116a285ce098750d08aa5b2350"
C03 | sha | T5\cl958_reviewer_tools_v6\records\bash_sandbox.json | 2f607ac84c8d66a484f949f6e8b991e11e14ab2d4492663b657d9a21a293b7f5
C04 | sha | T5\cl958_reviewer_tools_v6\records\bash_platform_approval.json | 78ef075153bf329015e17f29e6008df89e85e93dd473a83050cc059015d7f211
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | sha | T5\cl958_reviewer_tools_v6\ACCEPTANCE_PLAN.md | 5e0a971a18a28eda3ce1375986513cd234053db2bcb33ffac97f5b56cca67606
C07 | sha | T5\cl958_reviewer_tools_v6\records\stop_tool_calls.json | e621092cdfe830669d20c5519f2749d66920569e87717d141ef36161a6d40010
```

