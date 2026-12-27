# 补充 CL1017-23：241 GPU1 改给 Wayformer nuPlan 拟合，补充 22 里 241 GPU1 接 06 噪声那一条作废 [C01]

Tier 1 - 判错的代价是两条线在 241 GPU1 上抢卡；恢复途径：噪声段可补，不读标签 [N01]。
Action: none

写于 2026-12-12 13:27，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP17_TRIGGERS_RECORD_20261212.md` 的会话（「MTR WOMD（241）」）[C01]。

- **统筹的错：** 补充 22 把 241 GPU1 排给 06 噪声，排错了。主线的 Wayformer nuPlan 第一轮拟合已经放行，08 训完后 241 GPU1 归它 [C02]。
- **作废：** 补充 22 第 2 节的 "241 GPU1" 一段。如果 241 上的触发已经挂好，就撤掉；如果已经起了噪声段，就让这一段跑完，不再起新段，跑完后报告 [N01]。
- **其余照旧：** 补充 22 的其余部分照做，包括 a0004 换配置、139 的盘，以及 06、08 的噪声在 133、139 的空档里领段 [C03]。
- 08 训完后，在 241 上把训练进程退出的时刻和 GPU1 已空的 nvidia-smi 读数记下来，一并回报 [N01]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP17_TRIGGERS_RECORD_20261212.md | b85feabf3febe12c386699161df90f1d4db0f33858c207e1e9508eac2d37ead9
C02 | sha | T5\cl1019_wf31_fit_release\RELEASE_CL1019_WF31_FIT.md | 1c72b81becf1f97bd61b895df44f904ecb52125d08e7f5f60790926d208df267
C03 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_22_241GPU1_AND_06_NOISE.md | 58bad7096146ed57754e60b1ff149b5c8cf16e18939d07deac2f3ba9cdb8b4b8
N01 | nocode | coordinator's reassignment of 241 GPU1
```
