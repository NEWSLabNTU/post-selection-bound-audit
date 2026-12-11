# CL807 06 显存准入恢复与新增提交回执

Tier 2 - 正式续跑仍在进行；本回执以实际新增提交确认恢复，不把启动或旧窗口计成新增，不宣布全量完成。[C01][C02]
Action: none

CL635 / reviewer-tools v5。按本轮负责人明确授权执行 GPU0 MIG 剩余显存准入。本轮已达到“同份超过原 524 窗”的交付点，结束聊天侧等待；服务器继续已启动的剩余 share/manifest 流程。[C02][C05][N01]

## 1 实际恢复结果

**台北时间 2026-12-04 15:42:56.116，N1b_a0_S 为 568/1915 个有候选窗口：旧 524 配对保留，新增 44 配对。**首个新增提交时间 15:39:02.143，含 2,666 行、4,102,037 字节；已读取该实际 JSON/NPZ 配对并核对分片摘要。具体文件路径和摘要在原始进度回执中。[C02]

15:26:55.159 提交独立恢复控制器 PID 3702357；实际子进程 PID 3702359。15:42 读数两者仍运行，当前 attempt 未生成退出记录。GPU0 上原占用 PID 1091219 仍在、用量 3,966 MiB，本 CL807 子进程为 27,102 MiB；没有等待或干预占用进程。原 GPU1 MTR PID 632320 同时在列。[C01][C02]

已有 9 份索引仍在，控制器未为这 9 份调用 share。原失败退出记录仍为 1，原 N1b_a0_S 失败守卫回执摘要与停步证据相同；它们是历史记录，没有覆盖或冒称恢复成功记录。新控制器从 N1b_a0_S 起串行调用剩余 11 份，再调用原 manifest。[C02][C05][C06]

## 2 显存实测与实际准入

一次现场通过 NVML 取得指定 MIG 句柄，并核其父 GPU 身份：可用 **38,244,122,624 字节（约 35.62 GiB）**。已有 06 实测进程参考 27,098 MiB，且既有生产、全量零幅及演练回执的最大 CUDA reserved 峰值低于它；因此采用 **28,414,312,448 字节（约 26.46 GiB）**预算，现场满足。[C03]

新实际子进程在 15:27:18.103 再经正常入口执行显存准入，记录同一可用数值与预算，真实进程列表照实包含原占用 PID。该回执在 attempt01/N1b_a0_S/MIG_MEMORY_ADMISSION.json。新规则实际替换原“存在 GPU0 计算进程就拒绝”的分支，原设备身份解析保留；后续份额也通过同一新调用层，不只是改现场预检文本。[C02][C04][C07]

原固定基线、同一 NAS 来源、预测根和科学计算继续沿用，MTR 的 10% 越线继续 record_only；没有增加测试、守护、测速或 MTR 停更根因调查。[C02][C03][C05][N01]

## 3 版本与谱系

| 本次新执行材料 | SHA-256 |
|---|---|
| code/run_cl807_resume_memory_v5.py | 951e6420381ad4543abee485a12e5db9d4ec3e1c76979375ee984ed4f93f81c1 [C04] |
| code/cl807_mig_memory_admission_v5.py | a860b81ad397c711f30708a230b48af37053edb770c8ca3c6692e97150a79449 [C07] |
| CONTINUATION_S06_MIG_MEMORY_v5.json | 232c09b5b4be26bda3c55224098b473e39154f1a0d74331dba3060c5613265be [C05] |
| LAUNCH_S06_MEMORY_CONTINUATION_v5.md | bb8ecd53ffce72a3211d130bf9ee0700693a3efaca29d69f5811c7ae76cf90ce [C08] |

原 r4 文件、release 和数据头未改写。数据头继续标识原科学预测身份；**本次完整执行身份须联合新 v5 continuation 和每份 EXECUTION_STARTED.json 读取**，其中明确记新调用层/显存模块摘要及原 r4 实际入口摘要。新调用层核旧文件字节后通过 runpy 执行原 share/manifest，显存准入安装在真实 GPU 上下文的调用路径。没有用旧摘要冒充新执行版本。[C02][C04][C05][C09][C10]

原 Share 对旧窗口重建输入摘要并校验后复用；到首个新增提交前的时间包含加载及既有恢复核验，不能把这段当作新增模型吞吐。当前 568 个窗口中，仍有 524 个旧配对的修改时间早于本次提交；新增 44 个晚于本次提交。本回执不单独推测这些阶段的耗时分解。[C02][C11]

## 4 当前路径与下次读取

新执行/日志目录：/tmp3/thsxw_wf/cl807/s06_resume_memory_v5/attempt01，启动回执为 launch.json，当前退出记录应读该目录的 exit.txt。实际预测仍在 /tmp3/thsxw_wf/cl807/production_s20261006_r1。[C01][C02]

原 s06_production_r4/production_exec_01/exit.txt=1 保留作历史失败，不能用来判断新 attempt 当前退出。下次状态读取应结合新 attempt 的退出、原预测根的已完成索引和最终预测清单；本轮不在聊天中等到全量，不重新提交。[C02][N01]

前提闭合：本轮授权、一次显存/恢复现场、新组合执行源码、目标启动及新增提交；工具为保存的生成、部署、提交与进度 reader；科学/原恢复证据复用。目标动作是一次现场、一次启动及读取到新增提交即止；无新测试或守护。未读标签或 MTR checkpoint 载荷，未更改 MTR 或其它占用进程。[C01][C02][C03][C04][C06][N01]

```claims
C01 | output | cl807_wayformer_noise_production/records/CL807_S06_RESUME_MEMORY_V5_LAUNCH_RAW.txt | regex CL807_S06_MEMORY_RESUME_SUBMITTED | exactly 1
C02 | output | cl807_wayformer_noise_production/records/CL807_S06_MEMORY_RESUME_PROGRESS_04_RAW.txt | regex CL807_S06_MEMORY_RESUME_PROGRESS | exactly 1
C03 | output | cl807_wayformer_noise_production/records/CL807_S06_RESUME_MEMORY_PREFLIGHT_01_RAW.txt | regex CL807_S06_RESUME_MEMORY_PREFLIGHT_01 | exactly 1
C04 | exec | cl807_wayformer_noise_production/code/run_cl807_resume_memory_v5.py | 951e6420381ad4543abee485a12e5db9d4ec3e1c76979375ee984ed4f93f81c1
C05 | sha | cl807_wayformer_noise_production/CONTINUATION_S06_MIG_MEMORY_v5.json | 232c09b5b4be26bda3c55224098b473e39154f1a0d74331dba3060c5613265be
C06 | exec | cl807_wayformer_noise_production/records/start_s06_resume_memory_v5_142.sh | 0de7a55a141cad5e1e0704c905c7d14c185e5224e574973adad6cc89f7028511
C07 | exec | cl807_wayformer_noise_production/code/cl807_mig_memory_admission_v5.py | a860b81ad397c711f30708a230b48af37053edb770c8ca3c6692e97150a79449
C08 | sha | cl807_wayformer_noise_production/LAUNCH_S06_MEMORY_CONTINUATION_v5.md | bb8ecd53ffce72a3211d130bf9ee0700693a3efaca29d69f5811c7ae76cf90ce
C09 | line | cl807_wayformer_noise_production/code/run_cl807_resume_memory_v5.py | 48 | contains "admission.install(gpu,cfg['minimum_free_bytes']"
C10 | line | cl807_wayformer_noise_production/code/run_cl807_resume_memory_v5.py | 58 | contains "runpy.run_path(str(entry),run_name='__main__')"
C11 | line | cl807_wayformer_noise_production/code/cl807_artifacts.py | 168 | contains "return record, True"
N01 | nocode | 本轮已授权的显存准入恢复边界、已有证据复用与新增提交后结束聊天等待，不表示全量已完成或新的科学裁定。
```
