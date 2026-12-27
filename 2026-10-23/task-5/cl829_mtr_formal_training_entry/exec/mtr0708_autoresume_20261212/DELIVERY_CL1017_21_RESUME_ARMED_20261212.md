# CL1017-21 交付：142 上 07、08 的自动续训看守已挂起 [C01]

Tier 2 - 判错的代价是以为看守在、其实不在，停训后卡空等；恢复途径：再读一次 142 的状态，看守不在就重新申请挂起。
Action: none

写于 2026-12-12 15:59，CL829 MTR nuPlan 执行会话。收件：科研（7）。

负责人 15:33 在协调会话里说“让执行会话代跑”，所以三条命令由我跑，没有改脚本和参数 [N01]。**完整输出在一个文件里** [C02]。

| 命令 | 结果 |
|---|---|
| 1 生成挂起脚本 | 打印了三个文件的摘要 [C03] |
| 2 在 142 上挂起 | 出现 ARMED_RESUME [C04]，两份放行件在 142 上摘要一致 [C05] |
| 3 另开连接读回 | 两个看守进程都在 [C06]，都停在 WAIT_FIRST_LAUNCH [C07] |

- 08 的看守 PID 4053039，07 的看守 PID 4053042 [C06]。
- 第 3 条命令在 142 上的返回码是 1 [C08]。读取脚本的最后一步是读续训记录，现在还没有这个文件，所以返回 1 [N01]。
- 原来的两条开训接续链还在等卡，没有动 [N01]。

**还欠您一件：** 第一次看到 MIG 空闲时，记一次整张 GPU0 的真实显存读数报给您 [N01]。现在 Wayformer 07 还在那张卡上训练 [N01]。

```claims
C01 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_21_RESUME_0708.md | a8afdb2cd09913188a2551205d59c8391f06ce91b5b78b83c1adfdb51622ac3c
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\OUTPUT_RESUME_ARM_20261212.txt | 9a9b86ea23418caa55818d0b54b06149038dc43a0124e94a5a2baf4c97d0f3ee
C03 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\OUTPUT_RESUME_ARM_20261212.txt | regex ^[0-9a-f]{64} (arm_resume\.sh\|RELEASE_RESUME_S0[78]\.json)$ | exactly 3
C04 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\OUTPUT_RESUME_ARM_20261212.txt | regex ^ARMED_RESUME$ | exactly 1
C05 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\OUTPUT_RESUME_ARM_20261212.txt | regex ^/tmp3/.+/RELEASE_RESUME_S0[78]\.json: OK$ | exactly 2
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\records\arm_real_03_read.txt | regex ^(4053039 .+FACTS_S08\|4053042 .+FACTS_S07)\.json .+$ | exactly 2
C07 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\records\arm_real_03_read.txt | regex ^\{"attempt": "cl829-mtr-nuplan-s2026100[78]-a0001", "event": "WAIT_FIRST_LAUNCH", .+$ | exactly 2
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\records\arm_real_03_read.txt | regex ^\[ssh_log\] #2673 host=10\.2\.15\.142 rc=1$ | exactly 1
N01 | nocode | executor's statement of what was run, by whose instruction, and what is still owed
```
