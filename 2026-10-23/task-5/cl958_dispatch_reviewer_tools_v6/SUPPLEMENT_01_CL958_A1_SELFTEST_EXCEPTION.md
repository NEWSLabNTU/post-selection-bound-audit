# 补充 01（派发 CL958 r2）：A1 自测目录的限定例外

级别 1 - 写错的代价是执行方越过受保护名字的规矩去读与本任务无关的东西，或 A1 少测 v5 的受保护路径拒绝；恢复途径是例外只限一个合成自测目录，所有动作由脚本完成并留记录。
Action: run commit_gate.py [C07]
写于 2026-12-05 11:45，会话「防错架构」。接收会话：交付 `T5\cl958_reviewer_tools_v6\records\a1_scope.txt` 的那个 Codex 会话。

## 0 审查方的错

派发 r2 的 A1 要求在 v6 副本里原样跑 v5 全部自测 [C02]，第 3 节第 3 条却只给 P8 一个例外 [C03]；v5 自测脚本的用例表里有一个名字含受保护词的用例 [C04]，脚本会复制并运行它 [C05]。我写 A1 时没有核自测目录里的名字。执行方停得对 [C06]。另外，自测用的合成根目录 tree 里还有一个名字命中受保护词的文件夹 [C08]，整份复制时会一并带上，执行方的停报没有提到，本件一起处理。[N01]

## 1 发送条件

转发本件即构成负责人对下述例外的批准。没有转发，A1 不做，执行方等候。[N01]

## 2 例外的范围（只此一处，不扩到别的路径）

1. 范围只是 `T5\cl801_reviewer_tools_v5\selftest` 这一个目录。它是 v4、v5 两版提交检查为自测写的合成目录：自测把 T5 根指向它里面的 tree [C05]，提交检查遇到受保护样式的路径在打开之前就拒绝 [C09]。“合成”一句是审查方据这两行与目录用途作的推断，名字命中的那几项审查方没有打开。[N01]
2. 执行方可以用一条复制命令把整个 selftest 目录（含 g02 用例这一组的 6 个名字 [C10]，以及 tree 里那个文件夹 [C08]）复制进 v6 的工作副本，在副本里按原脚本运行全部用例。[N01]
3. 读这些名字命中项的只有被测的提交检查本身。执行方不手工打开、列出或打印它们的内容（不 cat、不 ls 进入、不 grep）；可以读的只有自测脚本打印的结果行与退出码，以及提交检查为这些用例写出的回执与输出文件，因为它们是被测工具的产物、A1 要比的就是它们。[N01]
4. 第 3 节第 3 条的其余部分不变：两个访问日志、名字命中的其他文件与文件夹、v5 原目录的写入，仍然禁止。[N01]

## 3 不变的

A1 至 A7 的性质与判据不变；第 7 节停下问的情形不变。若副本里的自测在 v5 上就不能原样复现（例如原始输出与 v5 目录里存的结果不同），停下报告，不改用例。[N01]

```access
READ   | pc | T5\cl801_reviewer_tools_v5\selftest
WRITE  | pc | T5\cl958_reviewer_tools_v6
RUN    | pc | T5\cl801_reviewer_tools_v5\commit_gate.py
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
```

```claims
C01 | sha | T5\cl958_dispatch_reviewer_tools_v6\DISPATCH_CL958_REVIEWER_TOOLS_V6_r2.md | 8d5c3bfaede6c09f2399c3e1a9b8b6f014d81a31bb1e54cfe669730e230b343d
C02 | line | T5\cl958_dispatch_reviewer_tools_v6\DISPATCH_CL958_REVIEWER_TOOLS_V6_r2.md | 60 | contains "A1（不伤 v5）"
C03 | line | T5\cl958_dispatch_reviewer_tools_v6\DISPATCH_CL958_REVIEWER_TOOLS_V6_r2.md | 31 | contains "例外只有一处"
C04 | line | T5\cl801_reviewer_tools_v5\selftest\run_selftest.sh | 4 | contains "[g02_no_truth_readonly.md]=0"
C05 | line | T5\cl801_reviewer_tools_v5\selftest\run_selftest.sh | 7 | contains "T5_ROOT="$PWD/tree" python3 ../commit_gate.py"
C06 | line | T5\cl958_reviewer_tools_v6\records\a1_scope.txt | 7 | contains "case names conflicting with unconditional no-open rule"
C07 | exec | T5\cl801_reviewer_tools_v5\commit_gate.py | 755a908666bc260db8b5b671214490df46deae168bb4dd71fc0b791985360489
C08 | output | T5\cl958_dispatch_reviewer_tools_v6\SELFTEST_PROTECTED_NAME_COUNT.txt | regex ^tree protected-name directories \(counted, not entered\): 1$ | exactly 1
C09 | line | T5\cl801_reviewer_tools_v5\commit_gate.py | 47 | contains "if PROTECTED.search(os.path.relpath(rp, T5)):"
C10 | output | T5\cl958_dispatch_reviewer_tools_v6\SELFTEST_PROTECTED_NAME_COUNT.txt | regex ^selftest top-level protected-name hits: 6$ | exactly 1
N01 | nocode | 例外范围、发送条件与审查方之错的说明，不是对代码行为的断言
```
