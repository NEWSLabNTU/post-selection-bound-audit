# 08 分段共卡启动与首个正式进度回执

Tier 2 - 08 已在登记 MIG 上与 07 共卡；本件确认启动与首分窗，不把它们当作全量或证书验收完成。[C01][C02]
Action: none

CL635 / reviewer-tools v5，research-core 以本轮保存副本为准。负责人已明确批准分段共卡并要求执行，授权记录与实际配置均已绑定。[C03][C04][C16]

## 实际启动与进度

08 父流程于台北时间 **2026-12-05 16:30:57.127** 启动，PID **2462399**；初始工作者 PID **2462509**。目标机启动回执绑定本次 execution release、三个新调用文件、原 r6/r7 清单、登记 MIG、08 末轮 checkpoint/终态/lineage 和实际资源读数。[C01]

**16:33:47.582** 的只读核对显示：08 正式账本已持久化 **5/2915 窗、7,549/2,563,170 动作**，最新提交时间 **16:33:46.182**。实际正式 GPU 子 PID **2466663**，formal.gpu.before 时间 **16:32:48.374**；父流程与初始工作者均仍在，尚无完整正式索引或最终终态。[C02]

同次读数中，原 07 证书父进程与 scope 父流程仍在，证书已到 **180 窗、268,911 动作**，最新提交 **16:33:12.902**。原八个 GPU 工作者仍在，同屏另有新的 08 正式进程。没有修改或重启原 07，也没有干预 GPU1 的原进程。[C02][C06][C07][N01]

08 model_check 于 **16:32:45.190** 按原规则记为 completed，实际完成 **1000 次批 1 前向**。T5 重复条件由原控制读取器核对；固定置换 hold 原样保留。原子命令 rc=1 和 GPU failed 也保留，原 r6 仅接受“唯一不过项为固定置换”的既有分支，没有把这些原始记录改成 pass。[C02][C13][C14]

## 实际显存准入与新谱系

本次初始步要求指定 MIG 至少 **30,064,771,072 字节（28 GiB）**可用。依据是完整 07 正式 reserved 峰值约 26 GiB，加 2 GiB CUDA context/库开销工程余量；预算不改变科学量。[C03][C04][N01]

实际 scope 启动、model_check 和 formal 的父层/GPU 层均核对指定 07 工作者与 NVML 可用量。formal 入场时实测 **36,075,667,456 字节（约 33.60 GiB）**可用，达到预算；实际列表含原 07 八个工作者。旧只读探针仍照实报告 GPU0 非空闲，新08调用层按登记共卡关系和显存判入，没有伪造空闲读数。[C01][C02][C07]

16:33:47 的进程读数为新08正式 **27,102 MiB**，原07证书八个进程各 **754 MiB**。这是实际共卡运行证据；不能由首五窗推断稳定吞吐或整条任务的净加速。[C02][N01]

原 r6/r7 科学文件没有改写。08 初始父层去掉原“必须完全空闲”的比较项，GPU 层保留原设备身份与进程解析，再按本次指定07工作者和显存预算准入。新GPU包装器在08自身进程内执行原科学入口；SHARED_EXECUTION 单独记录新包装器、策略、execution release 与原科学入口的摘要。旧数据头的科学身份须与这些新回执联合读取。[C02][C03][C06][C07][C08]

本次关键版本由 S08_SEGMENTED_RELEASE_v1.json 完整绑定；OWNER_AUTHORIZATION 和 WALK/EVIDENCE 均已 PASS，授权件的 access/superseded 检查均为 0 refusals。[C03][C04][C05]

## 后续顺序和交接

08 正式完整通过原 ledger_ref 后，服务器先写：

`/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/S08_FORMAL_READY.json`

此回执将绑定可用正式 INDEX、HEADER、COMPLETE、checkpoint 和正式 step；当前它尚不存在。[C02][C06]

正常初始结束后，08 父流程在 CPU 上等待 07 完整终态、四窗抽验与 settled/include 交付，然后调用原 08 certificate_route 和 delivery。08 证书、原串行回退、装批调查与 access_check 继续原规则，不与尚未收尾的07再启动两组证书。[C04][C05][C06][C13][N01]

若07提前进入交接，而08初始仍占GPU，08父流程按已绑定命令、启动ticks和独占进程组只停止自身初始组，并保存 S08_HANDOFF_STOP、原目录及持久窗口。该异常分支是停步保存，当前版本不会覆盖旧目录自动重提；后续沿已有新目录分窗恢复路线处理。该分支本轮未触发，不能把配置当成已做过的交接演练。[C02][C04][C05][C06][N01]

## 路径、证据和读取范围

实际工作根为 `/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008`。当前退出应读 S08_SCOPE.terminal.json 和 initial.terminal.json；正式分片在 formal。两步各自的 SHARED_PREFLIGHT、SHARED_GPU_ADMISSION、SHARED_EXECUTION 和原生 step/GPU 记录都在此根下。[C01][C02]

本次实际提交为 SSH **#2135**，远端 rc=0；首次共卡准入读回为 **#2136**，正式首分窗及07继续进度为 **#2137**。前提闭合：本轮授权、明确执行版本、原放行与科学门、08同种子最终checkpoint/输入绑定、实际07 cohort、两层资源准入和真实分窗。工具：已保存并预先核摘要的部署/读取请求和既有142包装器。背景：原WALK/EVIDENCE及此前同机容量证据按未变范围复用。未读标签、真值或评分，没有新增基准，没有修改07原入口或把旧摘要冒称完整新执行版本。[C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C15][N01]

本轮达到实际启动与正式首分窗交付点，结束聊天侧持续等待；服务器继续上述已授权流程。后续完成须核对本次08的实际正式/证书索引、比较与最终交付，当前不宣布全量完成。[C02][C06][C16][N01]

```claims
C01 | output | cl788_wayformer_ledger_stage_b/records/S08_SEGMENTED_DEPLOY_LAUNCH_20261205_01_RAW.txt | regex S08_SCOPE_LAUNCH | exactly 1
C02 | output | cl788_wayformer_ledger_stage_b/records/S08_SEGMENTED_PROGRESS_20261205_02_RAW.txt | regex CL788_S08_SEGMENTED_PROGRESS | exactly 1
C03 | sha | cl788_wayformer_ledger_stage_b/S08_SEGMENTED_RELEASE_v1.json | 88b1d8cd65f3ebd72bd7f92d5aa7182e65ed3e5ba1c0f6352e20362d43a66aa5
C04 | sha | cl788_wayformer_ledger_stage_b/OWNER_AUTHORIZATION_S08_SEGMENTED_20261205.md | b5fa346794a6f330c88b0350bd59f53cb683fd5007315160dd769b73027d8c1b
C05 | sha | cl788_wayformer_ledger_stage_b/WALK_AND_EVIDENCE_S08_SEGMENTED_20261205.md | 649872e3283861a78c54b05f54006e636190ec7aad80d59923fec72551758e56
C06 | exec | cl788_wayformer_ledger_stage_b/records/run_s08_segmented_20261205.py | 15f4d85590909a1cf6a4131f313e6ec72152c3ec8e09c884860987c754fd5e73
C07 | exec | cl788_wayformer_ledger_stage_b/records/cl788_s08_shared_admission_v1.py | 1b00416b7ffa2a2cbb0883c94d42f830965351c6b3e8ed36564241e34e619d07
C08 | exec | cl788_wayformer_ledger_stage_b/records/run_s08_stage_shared_v1.py | 8ad367c403a5776b93fd2ecebc9162cd56ca518411fe6dd1bdc59401d7085e22
C09 | exec | cl788_wayformer_ledger_stage_b/records/deploy_launch_s08_segmented_20261205_01_142.sh | 5d002239cb178190b577377ca4baaabace66b154d191726f7534540725a8f952
C10 | exec | cl788_wayformer_ledger_stage_b/records/read_s08_segmented_progress_20261205_01_142.sh | 544f910c43b3f513bc5982f87398a2c292ae25c91e99ad6d50f46019208c5290
C11 | sha | cl788_wayformer_ledger_stage_b/records/S08_SEGMENTED_PROGRESS_20261205_02_RAW.txt | 2b83f42eda1de505266ecdc1f24c02bd1648b8dad3f0f2d09a2971420a6be3fc
C12 | sha | cl788_wayformer_ledger_stage_b/records/S08_SEGMENTED_DEPLOY_LAUNCH_20261205_01_RAW.txt | 7fcbea8fcf418aca856becc9ba8d4e6b0f23df9c0fed08143ad549ed818e0fee
C13 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
C14 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_SUPPLEMENT_03_CL788_PERMUTATION_HOLD.md | cf6226c8dbcd112d4a0c9dcf442a9791c33d807f0f19ace1b2a028dddcc98abd
C15 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/PAIR_INPUT_BINDINGS.json | c0d18ea83d2421f579cf30f270bf1137475fe74cdc74a61592b22d7d6170bdcb
C16 | sha | cl788_wayformer_ledger_stage_b/records/research_core_sharing_20261205_SKILL.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
N01 | nocode | 本件记录已授权执行与实际首进度，未扩展科学量或把未来完成冒充事实；异常交接保留现场，后续仍按原规则接回。
```
