# CL807 06 显存准入恢复执行记录

Tier 2 - 恢复会占用 GPU 并补写正式预测；本轮负责人已授权显存足够即执行，保留原失败和已有预测。[C01][N01]
Action: launch [cl807_wayformer_noise_production/records/start_s06_resume_memory_v5_142.sh]

CL635 / v5。负责人本轮明确裁定登记 MIG 按剩余显存准入，不等待其它进程退出。本次一次现场读得空余 38,244,122,624 字节；既有 06 进程实测参考 27,098 MiB，高于已有 CUDA reserved 峰值，采用预算 28,414,312,448 字节，现场满足。MTR 已恢复、固定基线与原首份相同，9 份与 524 配对保留，原进程退出，原恢复回执位置未占用。[C01][C02]

执行版本是新的 run_cl807_resume_memory_v5.py 加 cl807_mig_memory_admission_v5.py，绑定新 continuation release。旧 r4 入口、release、数据头与源包不改写；新调用层在每个 share 执行前装入显存准入，原身份解析和真实进程列表保留，仅将“有 GPU0 进程即拒绝”替换为实际 MIG 可用显存与预算比较。每份实际准入记录仍在新目录保存；原 MTR 10% 记录策略和科学配置沿用。[C03][C04][C05][N01]

原预测头仍标识原 r4 科学输入/输出身份；本次新的组合执行身份由 v5 continuation 和每个操作的 EXECUTION_STARTED.json 明确记录，包括新调用层、显存模块、新 continuation 摘要与原实际 r4 入口摘要。这是显式执行层变化，不把新文件摘要改成旧摘要。原 r4 文件通过 runpy 执行，Share 原来的头/分片校验和 manifest 消费者继续使用。[C03][C05][C07][C08]

控制器依次调用剩余 11 个 share（从 N1b_a0_S 开始）和原 manifest，跳过已完成 9 份。初始 524 窗由原 Share 校验后复用；固定基线、NAS 和预测根不变。独立日志落 /tmp3/thsxw_wf/cl807/s06_resume_memory_v5/attempt01，旧退出与回执不覆盖。不运行原 parent 或首次提交脚本。[C03][C05][C06][N01]

本轮验收点是新执行启动回执与 N1b_a0_S 超过 524 窗的实际提交；随后由服务器同一恢复控制器继续，不在聊天中等全量。现场和既有科学/恢复证据复用，不新增测试、守护或根因调查；不干预占用进程或 MTR。[C02][N01]

前提闭合：本轮授权、一次显存与续跑现场、原逻辑预测身份和新组合执行源；工具为新版本生成/部署与调用脚本；未读标签或 MTR checkpoint。启动脚本在目标核确切字节后提交，实际结果以目标回执为准。[C01][C02][C03][C04][C05][C06][N01]

```access
READ | pc | T5\cl807_wayformer_noise_production
READ | pc | T5\cl471_wayformer_training
WRITE | pc | T5\cl807_wayformer_noise_production
WRITE | pc | T5\cl471_wayformer_training\remote\ssh142_log
READ | 142 | /tmp3/thsxw_wf/cl807
READ | 142 | /home/thsxw/cl464/venv310/bin/python
NOWRITE | 142 | /home/thsxw/cl464/venv310/bin/python
WRITE | 142 | /tmp3/thsxw_wf/cl807/s06_resume_memory_v5
WRITE | 142 | /tmp3/thsxw_wf/cl807/production_s20261006_r1
RUN | 142 | T5\cl807_wayformer_noise_production\records\start_s06_resume_memory_v5_142.sh
```

```claims
C01 | sha | cl807_wayformer_noise_production/records/INCOMING_S06_MEMORY_ADMISSION_AUTHORIZATION.txt | 4bf233f648d0b40872379061fc62cdc2308b5516fd36bb9029ef63921ba04b1b
C02 | output | cl807_wayformer_noise_production/records/CL807_S06_RESUME_MEMORY_PREFLIGHT_01_RAW.txt | regex CL807_S06_RESUME_MEMORY_PREFLIGHT_01 | exactly 1
C03 | exec | cl807_wayformer_noise_production/code/run_cl807_resume_memory_v5.py | 951e6420381ad4543abee485a12e5db9d4ec3e1c76979375ee984ed4f93f81c1
C04 | exec | cl807_wayformer_noise_production/code/cl807_mig_memory_admission_v5.py | a860b81ad397c711f30708a230b48af37053edb770c8ca3c6692e97150a79449
C05 | sha | cl807_wayformer_noise_production/CONTINUATION_S06_MIG_MEMORY_v5.json | 232c09b5b4be26bda3c55224098b473e39154f1a0d74331dba3060c5613265be
C06 | exec | cl807_wayformer_noise_production/records/start_s06_resume_memory_v5_142.sh | 0de7a55a141cad5e1e0704c905c7d14c185e5224e574973adad6cc89f7028511
C07 | line | cl807_wayformer_noise_production/code/run_cl807_resume_memory_v5.py | 55 | contains "with (operation/'EXECUTION_STARTED.json').open('xb')"
C08 | line | cl807_wayformer_noise_production/code/run_cl807_resume_memory_v5.py | 58 | contains "runpy.run_path(str(entry),run_name='__main__')"
N01 | nocode | 本轮已转达的负责人显存准入裁定、执行边界及超过524窗交付安排，不新增科学裁定或授权范围。
```
