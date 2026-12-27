# 给 MTR nuPlan 执行会话｜08 改在 142 GPU1 从头训：今晚备包，07 一结束自动接上
Tier 1 - 本件只让你在电脑端备包并只读核 142，写错的代价是包要重做一次；开训另凭按摘要的放行件。
Action: read-only

写于 2026-12-19 18:46，主线总表（Claude 接手）。收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\DELIVERY_CL1017_19_A_MTR0708_CHAINS_20261212.md` 的会话，即 MTR nuPlan 执行会话 [C01]。负责人若改由别的会话代办，以他的转发为准。

**负责人已定：08 不回 MIG 续训，等 07 结束后在 GPU1 从头训，现在就把自动接续挂好** [C02]。本件是这项决定的备包指令。开训本身不在本件内：你交包后，我读启动器和配置，按摘要出放行件，链见到放行件且条件齐才起。请今晚交包，07 预计明天上午结束，中间不要留空档。

## 1 为什么改

- 06 和 07 都在 142 GPU1 整卡训练。08 改到 GPU1 后三颗同一张卡。
- 08 停在第 1 轮之后没有续，是因为和 07 同盘并读会互相拖慢，负责人当时定了 07 单跑 [C03]。07 结束后盘和 GPU1 同时空出。
- 08 的配置与 06 相比，除种子绑定的字段外只多两处设备字段 [C04]。所以换卡只动这两处。

## 2 科学约束（不可改）

1. 新配置以 08 原候选配置为底 [C05]，只改两处设备字段，取值与 07 的候选配置相同 [C06]；另加新一次尝试自己的路径与身份字段。优化器、学习率计划、轮数、批长、累积、精度、确定性、输入、地图和模型设置一个键都不动。种子与数据顺序种子仍是 20261008。
2. 从头训：不装载上一次尝试的任何检查点，从第 0 轮第 0 步开始。上一次尝试的目录、第 1 轮检查点和记录只读保留，不删、不改、不评估、不拿来做任何比较。
3. 记为新的一次尝试，原因写“负责人决定换卡并从头训”，不写成基础设施中断。原来那一次让卡停机的裁定只管那一次停 [C07]。
4. 07 在跑完之前不受任何影响：不暂停、不改它的配置和看守，不在它结束前往它读的那块盘上加明显的读写。
5. 08 不再使用 GPU0 的 MIG，也不改 MIG 的划分。MIG 另有安排。
6. 自动续训、检查点和实验室盘副本的做法照 07 现在用的那一套，不另起新办法。

## 3 验收性质

脚本、期望值、该过和该不过的例子由你写进验收计划，先记摘要再跑。

| 性质 | 防什么 | 该不过的例子 |
|---|---|---|
| 新配置与 08 原候选逐键比，只有两处设备字段和新尝试的路径身份字段不同 [N01] | 换卡时改到训练设置 | 学习率或批长有一个键不同 [N01] |
| 两处设备字段与 07 候选配置逐字相同 [N01] | 绑错卡 | 仍是 MIG 的编号 [N01] |
| 启动器不带任何续训入口参数，首步是第 0 轮第 0 步 [N01] | 误接上一次的第 1 轮 | 给了上一次的检查点路径仍能起 [N01] |
| 链的起跑条件：07 写出 40 轮全部结束的记录、其末轮检查点与副本有回执、GPU1 上没有我们的进程、放行件在位 [N01] | 抢在 07 之前或与 07 并跑 | 07 进程还在时起跑 [N01] |
| 启动器至多调用一次 [N01] | 重复开训 | 第二次调用仍然执行 [N01] |

07 当初上 GPU1 的条件只有前一项训练结束和卡空，没有另做卡的验收 [C18]。08 上 GPU1 若照这一条办，请在交付里写明依据的行；若你那边的登记对 08 另有按颗的整卡验收要求，先报我，不要自己加或自己免。

## 4 第一步的只读核实（随交付一并报）

- 07 的最新轮数、批号、最近的速度，以及它的结束记录会写在哪里 [C19]。
- GPU1 的完整卡号和总线号，与 07 候选配置里的两处设备字段是否一致 [C20]。
- 上一次尝试（08 在 MIG）的目录和第 1 轮检查点是否原样在 [C21]。

## 5 交付

一份短 Markdown：新配置与新启动器的路径和摘要，逐键差异的原始输出，链的条件，验收计划与结果，登记里要加的那一句的草稿（新尝试、换卡、从头训、旧检查点留存未用）。附录里训练卡型的披露相应改为三颗同为 GPU1 整卡，这一句也请给草稿。交完就停，等放行件。

## 6 授权与防错

- 工程问题在上述约束内自己解决，事后列出。不碰别人的进程，不用 sudo，不删任何文件。
- 停下来报的：要动第 2 节任何一条；新配置与原候选的差异多于第 2 节第 1 条所列；07 的状态与上面说的不符；发现需要改登记正文才能起跑。
- 要防的做法：为了让差异核对通过去改核对脚本；把 07 的配置整份拿来改种子（要以 08 原候选为底）；把上一次尝试的目录当作新尝试的目录复用。看不懂的地方停下来问，不猜。
- commit_gate 对你自己未交付草稿的拒绝，只涉及标注的，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下。
- 检查纪律照 v4：`T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C22]。

```access
READ | pc | T5\cl_mainline_mtr_nuplan08_gpu1_20261219
READ | pc | T5\cl829_mtr_formal_training_entry\exec
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\*
READ | pc | T5\cl1017_ndp08_243_and_118_reuse
READ | pc | T5\cl1250_mtr142_mig_io_readiness
READ | pc | T5\cl635_skills_release_active
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\DELIVERY_CL1017_19_A_MTR0708_CHAINS_20261212.md | 53c234cce10ed2be9aa240b7d24a27f6e81830597633defff7c0fd8b07ec058b
C02 | ruling | T5\cl_mainline_mtr_nuplan08_gpu1_20261219\OWNER_MTR08_GPU1_AND_WF_MIG_20261219.txt | 2 | contains "那就MTR nuPlan 08 在 07 结束后改到 GPU1 从头训，现在就让执行会话挂好自动接续"
C03 | ruling | T5\cl1250_mtr142_mig_io_readiness\OWNER_CL1250_PAUSE08.txt | 1 | contains "同意暂缓MTR nuPlan 08，07单跑"
C04 | line | T5\cl1017_ndp08_243_and_118_reuse\CONFIG_DIFF_MTR_NUPLAN_06_07_08_20261212.txt | 8 | contains "Additional differing keys, 06 vs 08: fields.gpu_bus_id.value"
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261008_CANDIDATE.json | 775b300480e25fe77e0e990cf0f9ed8a8594534fb48ec2185d3da9af4c33c4dc
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4
C07 | sha | T5\cl1104_ruling_mtr08_restart_basis_lab_card\RULING_CL1104_MTR08_RESTART_BASIS_LAB_CARD.md | 847c810bee5cd1fc94c4f5ece0171a6dfa5364f1ce44623357b64bef116f9ca4
C18 | line | T5\cl1017_ndp08_243_and_118_reuse\RELEASE_CL1017_20_MTR0708_TRAINING.md | 24 | contains "07：WF WOMD 08 写出 150/150 的结束记录、GPU1 空出"
C19 | server | latest epoch, batch index and pace of seed 07 on 142, and where its end record is written | executor verifies in step 1
C20 | server | full UUID and bus id of 142 GPU1 against the two device fields of the 07 candidate config | executor verifies in step 1
C21 | server | the earlier 08 attempt's directory and epoch-1 checkpoint on 142 are in place unchanged | executor verifies in step 1
C22 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 验收性质，脚本与期望值由执行会话写进验收计划
```
