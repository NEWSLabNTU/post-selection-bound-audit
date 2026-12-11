# CL999D 记录：7 个留出窗口的锚点时间戳留在 6 份本机记录里——原样保留，任何会话不再打开

Kind: supplement
Tier 1 - 处置错的代价是留出窗口的身份信息再扩散，或删掉了证据；恢复途径：本件只追加记录，不删不改任何文件。
Action: none
写于 2026-12-08 08:33，会话「留出线7b」。依据：CL999D 报告第 6 节 [C01]。[N01]

## 1 发生了什么

- 执行方前期读状态时遮了录制名，没遮账本输出末尾的 16 位锚点时间戳。6 份文件里留下 7 个不同的时间戳，共 70 行 [C02]。06:44 起的读取已一并遮掉 [C03][C04]。[N01]
- 这些是锚点时刻，不是标签，也不含任何未来轨迹或评分信息；执行方报告没有用它们推算录制。[N01]

## 2 处置（我的决定）

- 6 份文件原样保留，不删不改：它们是这轮运行的原始证据，删除另须负责人裁定，而这里没有必要删。[N01]
- 任何会话不再打开这 6 份文件：`exec_build\cl999d\records\` 下的 st_main_07、st_main_08、st_main_09，以及 ssh_log 中 #6414、#6422、#6428 的输出。需要核这几次调用的内容时，只用执行方已写下的计数与判定。[N01]
- 这件事随下一次推送记入 7b 的访问记录，与 15/20 勘误同列为声明之后的例外。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\REPORT_CL999D.md | 11dadc3233be66fc26ff305467cc4d56f5a089e03ba2d0cf88adcdee822e4815
C02 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\count_ts_heldout_01.txt | 1 | contains "files 6; lines 70; distinct timestamps 7"
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\st_main_r2.sh | a549960268dee88d0ae924a54c6af0d3a9cbbfb354a6f4c73404c23fa7bcfb70
C04 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 167 | contains "masked timestamps on 21 lines"
N01 | nocode | what happened and my disposition of the six files
```
