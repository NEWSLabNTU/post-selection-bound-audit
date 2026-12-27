# 派发 CL1020-30：Wayformer WOMD 的 P6、P7 准备，并在 12-13 07:00 前给 241 GPU1 布防 [C01]

Tier 1 - 判错的代价是 Wayformer nuPlan 拟合跑完后 241 GPU1 空着，或 P7 用错权重；恢复途径：本件只授权准备、演练和挂等待程序，P6、P7 的正式运行各要放行件 [N01]。
Action: run [C02]

写于 2026-12-12 15:27，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\DELIVERY_P5B_CL1014_05_20261211.md` 的会话（「Wayformer WOMD 缓存构建执行」）[C01]。

## 0 依据

- **负责人 12-12 15:19：** 在 12-13 07:00 前给 241 GPU1 布防好拟合结束后的下一项，P7 或盲终拟合，先就绪的先接 [C03]。
- **本线的服务器待办表：** P6、P7 的定义、前置与签字要求 [C04]。
- **P5 已完成：** 评估输入 5,858 窗，P3 读回通过 [C01]。
- **241 GPU1 现在跑的是 Wayformer nuPlan 第一轮拟合**，估计 18 到 38 小时 [C05]。

## 1 要你做的

1. **第 1 步（只读，一起报告）：**
   - 06、07 的训练终态，以及 P1 是否已做；
   - 08 的训练进度；
   - 241 GPU1 上拟合进程的状态，只读，不碰；
   - P7 生产程序现在在哪、是否存在。
2. **P6（06 先做，07 训完后接着做）：** 准备把终态检查点、配置与代码从 142 经本机送到 241，两端核摘要。交一份放行包，内容：脚本、摘要、要我写进放行件的条目。负责人按待办表要逐颗签 [C04]。
3. **P7（06 先做）：** 照登记模块第 3 项，把生产与正幅封存的程序找出来或建出来，在替身上演练，再交放行包。演练要覆盖：
   - 封存完整性；
   - 失败不重跑；
   - 卡被占用时只等待。
4. **241 GPU1 的等待程序：** 在 241 上用 tmux 或 setsid 挂一个等待程序，同时满足以下三条才起 06 的 P7，任一条不满足只等待：
   - Wayformer nuPlan 拟合的 EXIT.json 已出现；
   - GPU1 上没有进程；
   - 统筹的 P7 放行件已放到约定位置。
   等待程序本身不碰拟合进程。
5. **时间：** 第 2、3、4 项的交付目标是 12-13 04:00，留出我把关和负责人签字的时间。来不及就照实报告哪一项卡住、原因是什么。

## 2 不变

- 不读评估真值 [C04]。封存照登记 [N01]。
- 不碰 Wayformer nuPlan 的拟合进程、AutoBot 多对象在 241 GPU0 上的进程，以及别人的进程 [N01]。
- 删除照补充 25，要有负责人写明主机和路径的原话 [C06]。

SUPERSEDED-OK ssh_log.py 本线 241 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体，不是它的新版

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
```

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\DELIVERY_P5B_CL1014_05_20261211.md | 23a506a711e277f40c8bb3cc6bbacd5cf9c260b85edfed36230d18896fcab9db
C02 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | ruling | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1519_FOUR_RULINGS.md | 5 | contains "在 12-13 07:00 前给 241 GPU1 布防好拟合结束后的下一项"
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\TODO_SERVER_CL992_TO_1229.md | 101c8ce0309b367bc3bf789713245b9c4d816ef8b2add3e3fbfa5c230055c6b6
C05 | sha | T5\cl1019_wf31_fit_release\RELEASE_CL1019_WF31_FIT.md | 1c72b81becf1f97bd61b895df44f904ecb52125d08e7f5f60790926d208df267
C06 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_25_SERVER_DELETE_RULE.md | 9998a9f460b47f5cfc41ca4eb952062c3d807a6a52b35948ca4b326e9ab3b731
N01 | nocode | coordinator's dispatch for P6/P7 preparation and the 241 GPU1 waiter
```
