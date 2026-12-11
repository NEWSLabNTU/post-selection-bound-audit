# 严格nested early-stopping执行状态

2026-10-09。用户已明确授权重建原outer folds3/4缺失的前端，并对early-stopping、固定100与固定1000使用同一修复cache比较；旧文件和报告不覆盖。

CPU-only。原三seeds/5outer folds/4inner folds及50/100/250/500/1000checkpoint grid锁定。每outer fold×backbone独立按80个inner-val scenes的3seed平均mean U选step；不跨outer folds选全局step。trimmed/worst-tail只报告，不改变规则。

首先训练30个40-scene subcrossfit donors，严格排除当前inner-val和被预测训练组；再修复folds3/4的8个60-scene、2个80-scene parent donors。VAE和latent stats冻结、motion架构/训练规则保持原声明版本。MP训练用1个CPU thread，selector用4threads；属于执行配置，不改optimizer/lr/loss。

原folds0/1/2的300份scene×fold未来特征记录已全量对照冻结donor重放；CPU/GPU float/tied-minimum差异记录在results/audit/verified_legacy_parent_sources.json，全部无heldout scene进入donor训练。

已完成全部40个生产motion donors、120条inner-selector连续训练轨迹、10个独立stopping times、30条80-scene scratch refits与三个matched variants。模型选择及重训锁定后才读取outer-test gain统一汇总。

完整审计通过：3600份特征来源、12000次inner-val决策、1800次outer-test决策。修复版inner stopping SF mean U=+15.520mm，WF=+8.565mm。WF的CI跨0，且其它99scene相对fixed100平均下降7.293mm；本轮未达成双模型稳定改善。完整结果见实验结果.md与results/tables。
