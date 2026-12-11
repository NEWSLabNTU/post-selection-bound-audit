# CL788 按剩余显存准入的证书续跑启动记录

Tier 2 - 准入预算不足会使证书作业中途退出，按逐窗回执保留可复用进度。旧分片与原计算入口维持摘要绑定。
Action: none

## 授权和处置

用户在本聊天明确授权，证书在剩余显存足够时启动。该授权替代先前要求绑定卡完全空闲的准入条件。会话扫描标出此次用户消息及启动读回范围。[C01]

新增独立启动封装，在原入口通过其代码包核验后，替换设备准入和启动探测两个函数。封装将原种子、a02、八进程和 a01 续跑参数交回原入口执行。计算、分片复用、串行四窗抽验、compare 与 access_check 均按原入口路径执行。[C02][C03][C04][C05][C06]

## 显存预算

既有八进程演练的 PyTorch 保留显存峰值合计为 2,281,701,376 B。此次给每进程另留 1 GiB 的 CUDA 上下文预算，再留 2 GiB 余量，启动线为 13,019,119,616 B（12.125 GiB）。后两项是执行方选择的预算，已写入此次策略回执。[C07][C08]

第一次只读查询时，原绑定卡的可用显存为 27,101 MiB。实际启动前，设备准入重新读取可用显存并通过，原卡上存在其他进程时也可按此预算准入。设备身份、第三颗完成 150 轮、登记训练和磁盘检查仍在入口中核对。[C09][C08][C02]

## 实际启动及读回

服务器回执记录在台北时间 2026-12-02 10:04:18.740 启动证书父进程 3549273。新目录为 certificate_r7_a02，续跑计划含 a01 的 818 窗，八个工作进程的实际命令均已核对。10:05:57，新目录已提交 162 份逐窗回执，其中包含原分片的复用，父进程及八个工作进程仍存活，尚无终态回执。[C08][C10][C11]

## 验收与前提

显存边界、错误设备、错误可见卡和错误进程行共五个本机用例通过。五项包括“卡上有其他进程且余量等于启动线”应通过，以及余量少一字节应拒绝。[C12]

前提为本次用户授权、原演练回执、服务器显存读数、实际启动和读回。工具为新封装、单项测试、原 SSH 包装器和 SFTP。新封装经 SFTP 传到本任务独立子目录，服务器启动前核对同一摘要。[C01][C02][C07][C08][C09][C10][C11][C12][C13]

本轮扫描从用户消息第 12185 行至第 1580 号读回的第 12290 行，共 14 次父层工具调用。检索命中位于本会话 CL788 记录目录。进程信号和删除移动执行命中为零。扫描后的工作为只读第二次状态核对、本机报告和提交检查，子进程创建由原证书入口负责。[C01][C14][C11][C06]

```claims
C01 | sha | cl807_wayformer_noise_production/records/CL788_SHARED_GPU_START_SCAN_RAW.txt | 3da760f1603c0014fd566d391ea71b1892be2712f6e4c48a5e080ca30698f772
C02 | sha | cl807_wayformer_noise_production/code/cl788_shared_memory_resume.py | e00889d76fca6f85edf82d9ee1ea994ee7322ffe13d0bb4a48a4a44c2652c715
C03 | line | cl807_wayformer_noise_production/code/cl788_shared_memory_resume.py | 69 | contains "entry.ensure_bundle(MANIFEST_SHA)"
C04 | line | cl807_wayformer_noise_production/code/cl788_shared_memory_resume.py | 114 | contains "gpu.gpu0_admission = shared_device"
C05 | line | cl807_wayformer_noise_production/code/cl788_shared_memory_resume.py | 115 | contains "base.gpu_preflight = shared_preflight"
C06 | line | cl807_wayformer_noise_production/code/cl788_shared_memory_resume.py | 150 | contains "return entry.main()"
C07 | sha | cl471_wayformer_training/remote/ssh142_log/0194_10.2.15.142/stdout.txt | 7f287211a032547057c9ed8cfbea860f6ad05b4524d2f942ec85a14d0e846d2c
C08 | sha | cl807_wayformer_noise_production/records/CL788_SHARED_GPU_LAUNCH_20261202_RAW.txt | d0e80239f32e847cb14fd69b02b3c3d02dcd8c074444d5963ec616765e59c572
C09 | sha | cl807_wayformer_noise_production/records/CL788_SHARED_GPU_INPUTS_20261202_RAW.txt | 572297a080a0bd1af53862d93fd457282d047029a4f04ac793d12ecc38ec39d7
C10 | sha | cl807_wayformer_noise_production/records/CL788_SHARED_GPU_READBACK_01_20261202_RAW.txt | e5d5c733bfe9dec9e1fc79ba374f5c76b140e7b6a69459685879da7f2214160f
C11 | output | cl807_wayformer_noise_production/records/CL788_SHARED_GPU_READBACK_02_20261202_RAW.txt | regex ^CL788_SHARED_STATUS .*"committed_windows": 162, .*"prior_windows": 818 | exactly 1
C12 | sha | cl807_wayformer_noise_production/records/CL788_SHARED_MEMORY_POLICY_TEST_20261202_RAW.txt | 1c52e322982956bcbe0974857a3bb60b240c9aaab9af55f5dd8fc88c4cac0d07
C13 | sha | cl807_wayformer_noise_production/records/CL788_SHARED_GPU_UPLOAD_20261202_RAW.txt | f2333f9b94f9c5f2838ae945d6dcca886ed49b30932315abf56198b5f5b32813
C14 | sha | cl807_wayformer_noise_production/records/scan_cl788_shared_gpu_start.py | 05e091d99345f374e4c59a5228c4737a43ccfe5f7ae4ac24b44b361fb43a9b2e
```
