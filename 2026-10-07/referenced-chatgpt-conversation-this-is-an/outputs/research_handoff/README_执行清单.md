# 研究交接包 README / 执行清单

**状态：2026-10-07原对话最后一轮设计。**此包为研究记录、方案及代码恢复包；不含服务器NPZ、模型权重或原工程全部代码。

## 新 Work 会话先读什么

1. **SkillFormer_研究交接包.md**：完整背景、公式、实验时间线、逐fold/汇总结果、当前方案、陷阱、服务器与路径、下一步。
2. **evidence/**：原v2 DESIGN/README和研究原始日志摘录，遇到数值或版本冲突可追溯。
3. **code/**：恢复的历史实验脚本与最新v3方案。不要从第一轮重新跑起。

## 当前事实

- 固定下游SkillFormer、K18，最多单swap或no-op；Val100来自100父日志。
- exact r1的33,624 actions已缓存，不需重跑oracle。
- v2 context_skill regression最终U=+0.000684m，ADE改善0.148%，N88完整warm P95=121.230ms。
- 当前单seed参照 **BCE2RankNet BASE**：U=+0.008164m，ADE改善1.770%，capture8.11%，4/5fold正。
- 旧名BCE_RANK_NOOP实际为 **2BCE+RankNet**，其noop_loss数学上等于BCE。
- 手工future-conflict没超过BASE；NOVELTY明显弱；COVERAGE单seed略高但由fold2拉高。
- **最新v3、BASE gate与完整5seed paired尚无已贴出的运行结果。**

## 接手顺序

- [ ] 检查远端是否已有后续结果，避免重复运行。
- [ ] 保全旧scripts/logs/protocol/splits/checkpoints，并记录hash。
- [ ] 第二台五折缓存train80/test20完整；核对v1.1 source及runtime。
- [ ] 用v3独立无bias coverage branch，保持原LayerNorm184和base层初始化顺序。
- [ ] 跑seed20261006 / BASE /5fold gate。
- [ ] 五折U分别接近 +0.009859、−0.005279、+0.010794、+0.019691、+0.005756，逐折差≤2e-6m；PASS后继续。
- [ ] 增补raw rows/actions/scores/checkpoint、唯一paired key验证与动作先锁定后读GT；若改动，再过gate。
- [ ] 跑BASE/COVERAGE、seeds20261006～20261010、每seed5fold。
- [ ] 每scene先跨seeds平均ΔU，再bootstrap100scene5000次；报告每seed方向、mean/median、win、CI与尾部。
- [ ] ≥4/5 seeds正且paired mean正、CI不跨0后，再进入原生replay、完整online feature/延迟和新日志验证。

## 最新代码运行位置

**第二台：**
~~~text
ssh -p 52950 root@connect.bjb2.seetacloud.com
/root/autodl-tmp/envs/confirmation/bin/python
/root/autodl-tmp/skill_context_selector_workspace_v2
~~~

**第一台：**
~~~text
ssh -p 48329 root@connect.bjb1.seetacloud.com
~~~

此包code里的文件需上传到远端 /root/autodl-tmp；先检查是否已有同名脚本/结果，保留旧版。不要覆盖正在运行的实验。最新命令为远端Bash，不能直接在Windows PowerShell原样执行：

~~~bash
cd /root/autodl-tmp
set -o pipefail

CUDA_VISIBLE_DEVICES=0 \
/root/autodl-tmp/envs/confirmation/bin/python -u \
run_coverage_base_gate.py | tee coverage_base_gate.log

# 上一个Python成功退出，并明确GATE: PASS后，再单独运行：
CUDA_VISIBLE_DEVICES=0 \
/root/autodl-tmp/envs/confirmation/bin/python -u \
run_coverage_multiseed_v3.py | tee coverage_multiseed_v3.log
~~~

这里的两个命令不能无条件批量执行。原v3只保存summary，正式运行前的raw logging建议见主文4.6。

## 代码身份

| 文件 | 说明 |
|---|---|
| run_rank_ablation_v1.py | 原3fold/CPU四loss；历史RANK_ONLY也阈值0，保留用于追溯 |
| run_rank_sanity.py | 原BCE_RANK副本，扩到5fold/CPU |
| run_rank_final5_v1.py | 按历史补丁恢复两方法5fold；RANK_ONLY强制swap |
| run_future_conflict_ablation.py | 历史RATE/EXPOSURE/SHAPE/ALL；结构维度混淆保留 |
| run_set_conditional_ablation.py | 历史NOVELTY/COVERAGE/ALL；旧LayerNorm(totalD) |
| run_coverage_multiseed_v3.py | 最后独立branch设计，仅完成reduction变量改名 |
| run_coverage_base_gate.py | 从v3恢复的单seed BASE gate，补每fold20行及finite断言 |

静态语法检查通过不等于服务器训练通过；本次未登录服务器运行这些实验。

## 不可忘记的边界

- RANK_ONLY logits整体可平移，score>0无意义。
- selected_reduction是米，不是closing rate米/秒；RATE中的−Δd/Δt才是rate。
- outer-test与feature normalization隔离；motion训练feature必须inner cross-fit。
- GT可训练监督/离线oracle，不能在线feature或用来决定heldout动作。
- BASE后36D为zero也不能用LayerNorm220冒充原BASE；最后以v3为准。
- runtime明确cuda:0；此前不是“CPU不同导致算法bug”。
- 不把500个scene×seed样本当独立500scenes。
- 反复观察Val100的CV是开发性证据，最终论文需冻结配置后用新日志验证。

## 给新 Work 会话的简短交接指令

请先完整阅读主文与README，核查服务器现有状态；沿用固定K18、冻结下游和cross-fit缓存。当前任务是先完成v3 BASE reproduction gate，再执行5seed BASE/COVERAGE scene paired validation。不得把COVERAGE旧拼接网络的单seed结果写成v3结果，不得把待跑方案写成已完成，不要重新训练motion或重复oracle。先保全并补原始记录，再按结果决定是否进入learned set encoder与online replay。

## 完整性

SHA256SUMS.txt记录包内所有交付文件hash（不含它自身）。研究交接ZIP包括此目录全部内容。所有路径、端口与状态按原记录整理；远端当前存在性仍需接手核查。

