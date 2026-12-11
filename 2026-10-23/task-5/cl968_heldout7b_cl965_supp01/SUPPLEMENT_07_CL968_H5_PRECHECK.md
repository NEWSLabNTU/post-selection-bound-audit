# 补充 07（CL968 前提）：把 55 个重转场景拉到 241，用绑定写入器写一次 H5，与现行 dev H5 的对应记录逐键比较

Tier 1 - 只在 241 /home 下新建的目录里写，可重做；写错的代价是 7b 第 9 项的“写 H5 这一段”没有被演练过；恢复途径是按记录重跑。本件不放行任何留出输入。[N01]
Action: run
写于 2026-12-05 20:12，会话「留出线7b」。收件方：交付了 `T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP05.md` 的会话「留出H5前提」[C01]；补充 06 的交付经我把关通过之后才发本件。本件补充派发与补充 01 至 06 [C02][C03]，其余不变。[N01]

## 0 为什么做，时间上限

负责人 20:10 同意做这一步，条件是“小时级的工作量（尽量5小时内）”[C04]。目的是在 7b 前把真实链路的后半段走一遍：从 243 拉取场景到 241，在 241 的 /home 用绑定写入器写 H5，再逐键比较。机器与位置以第 9 项草稿为准 [C05]。如果你估计从开始到交付会超过 5 小时，开工前停下，报出估计和依据。[N01]

## 1 要做的

1. 输入场景：补充 06 的 `cl968_rehearsal/out_h0_a/`（55 个文件加 summary 与 mapping）。补充 06 的把关结论若改用别的目录，以把关记录为准。[N02]
2. 拉取：照 CL133 的方式，由 241 从 243 只读拉取（rsync，243 端 `nice -n 19 ionice -c2 -n7`）[C06]，拉到 `/home/thsxw/cl968_h5rehearsal/scenes/`，逐文件核对摘要。[N02]
3. 写 H5：用写入器 `base_dataset_provenance_cl133.py`（摘要 651d3030）[C07]，按 CL133 第 6 节在 241 上的运行方式（源码目录加导入路径，不改环境）[C08] 与 CL133 的构建脚本 [C09][C10]，只对这 55 个锚点建一份 H5，写到 `/home/thsxw/cl968_h5rehearsal/h5/`。锚点清单由 dev 清单 `dev2915.cbound.json` 取这 55 行 [C11]。运行前先读 241 的 CPU 负载、内存与 /home 可用空间；转换和写 H5 都不占卡。[N02]
4. 比较：拿新 H5 与现行 dev H5（`/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5`）[C12] 里对应的记录，照 CL133 的验收办法 [C13][C14] 逐键比较。报出以下几项：
   - 双向遗漏数、多余数与重复数；
   - provenance 身份与输入字段的差异数；
   - 其余字段差异，按 CL133 第一类、第二类允许差异 [C15] 归类后的计数；
   - 归不进这两类的差异，报字段路径与计数。[N02]

## 2 验收性质（写进验收计划，摘要在第一次运行前记下）

- P1 只建这 55 个锚点：新 H5 的 ego 记录键集合，等于由清单导出的 55 个键。应失败的情形：清单多放一行 [C16]。[N03]
- P2 写入器是绑定的那份：运行时导入的写入器文件摘要等于 651d3030。应失败的情形：导入另一份副本 [C17]。[N03]
- P3 比较能分出不同：对同一条记录判相同，对两条错配记录判不同，并报出字段路径。应失败的情形：比较一律判相同 [C18]。[N03]

## 3 约束

1. dev H5 里含 dev 的未来轨迹，也就是 dev 标签。比较只输出计数、字段路径与记录身份，不打印、不保存任何轨迹或误差数值，不算任何指标。[N04]
2. 241 上的写入只在 `/home/thsxw/cl968_h5rehearsal/` 之内；现行 dev H5 只读；不动其他线的进程、文件与 GPU；不用 sudo。[N04]
3. 243 上只读 `cl968_rehearsal/`；不解开任何压缩包成员，不打开切分清单，输出经录制名过滤 [C02]。[N04]
4. SSH 经包装器 [C19]，每次先执行 `nvidia-smi` 与 `free -g`。[N04]
5. 比较出现归不进两类允许差异的字段差异时，停下报告，不改参数重跑。[N04]

交付：报告带声明块并过提交检查，放 `exec_h5pre\`，交付后停下。工程问题在第 3 节约束内自行解决，记进报告。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同补充 05
```access
READ   | pc  | T5\cl968_heldout7b_cl965_supp01\*
READ   | pc  | T5\cl133_dev_to_241_and_783\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\*
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl968_rehearsal
READ   | 241 | /home/thsxw
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1
WRITE  | 241 | /home/thsxw/cl968_h5rehearsal
FORBID | 142 | *
FORBID | 118 | *
```
```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP05.md | 7bc402d7aad18181e405ece59a3c0a8e5b55366815c2d38d8298310e81657784
C02 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | eeca5674399e4ea62673f2c488cdad15b843d573044db61884bf293e56466b0a
C03 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_06_CL968_H5_PRECHECK.md | d3b062fbdd9f4caa982f512d5b4e902210940119b6711ae309655c61a1015079
C04 | line | T5\cl968_heldout7b_cl965_supp01\OWNER_MESSAGE_2026-12-05_2010.txt | 3 | contains "尽量5小时内"
C05 | sha | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING.md | 5888ed279b00914e42a66a34570bd41849557a140b67475e8075be4e1369f7ac
C06 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 199 | contains "nice -n 19 ionice -c2 -n7"
C07 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 341 | contains "651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7"
C08 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 191 | contains "241 上的写入器运行方式"
C09 | sha | T5\cl133_dev_to_241_and_783\tools\run_cl133_b1.py | 00180434764001f3ff3276c906fb19a6e44f01db6a77dc25bec3e82a4d7757d0
C10 | sha | T5\cl133_dev_to_241_and_783\deploy\stage_b_build.sh | c8e00e61d3b6a23d19a5dd8dfa805b720bde89ecee179f52b1ed972a45856dee
C11 | sha | T5\cl133_dev_to_241_and_783\deploy\inputs\dev2915.cbound.json | 7ac982fa92afaf9b44642db754195a5a588f55d3080c478a6ba029c729e24e9d
C12 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 9 | contains "/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5"
C13 | sha | T5\cl133_dev_to_241_and_783\tools\cl133_compare.py | 25cea6d8bf46a54ac9bd4d2983f52eaf7cea82cb91c809a108bfd2e2e74469f8
C14 | sha | T5\cl133_dev_to_241_and_783\tools\accept_cl133.py | a938822c611b738ad7a4a2b9693a730aefcd777fe6438b208e9aa2ebca6d7155
C15 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 142 | contains "第二类允许差异"
C16 | plan | CL968S07.P1
C17 | plan | CL968S07.P2
C18 | plan | CL968S07.P3
C19 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 本会话的安排、理由与交付要求；不是对代码行为的断言
N02 | nocode | 要做的步骤，由执行方写脚本
N03 | nocode | 验收性质，由执行方的验收计划落实
N04 | nocode | 约束
```
