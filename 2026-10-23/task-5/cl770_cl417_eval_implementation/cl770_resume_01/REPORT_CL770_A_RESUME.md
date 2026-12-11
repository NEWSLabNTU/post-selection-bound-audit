# CL770 第一阶段续跑记录

Tier 2
Action: read-only
Written 2026-11-29 23:25

本次沿用 CL770 派发及补充 01 的已核摘要和 `PASS` 回执。用户在本轮允许 GPU1 在显存足够时与其他账户共卡。待恢复的请求按原登记的 8 GiB 显存下限执行，固定 GPU1 BDF `00000000:04:00.0` 和 UUID `GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581`。

| 项目 | 状态与依据 |
|---|---|
| A0 | 241 #3132 实核正式 seed 20261007 的末轮件、正式缓存及台账的头与索引、CL131 部署工具包、窗口名单、场景表和写入器等绑定。已核 CL237 本机 staging 与指定私库克隆的七件及其字节数、克隆提交，以及 243 原始 #0288/#0291/#0292/#0293 回执。基线 `A0_CL237_BASELINE.json` SHA-256 `433b1018291beaf862e60cc26438c049b78ddb786ced40f917f929e221b59040`，列明三颗各 100 个中间件及原回执。243 和私库远端证据为 CL237 历史凭证。#3142 确认 241 新根不存在，#3143 补核 241 路径、代码和两臂身份，按 canonical 路径独占创建工作根。dev H5 只对过大小、mtime 与已登记缓存头中的容器摘要，未重算容器字节摘要。[C04][C06][C08] |
| A1 | 沿用 `REPORT_CL770_STEP0_AND_B7_STOP.md` 的历史调用表和逐项出处。冻结 batch 128、highest、确定性、CUBLAS `:4096:8`、CL135 cache 与窗口集。新请求按双臂末轮身份运行，缓存及输出路径均显式绑定。 |
| A2/A3 | 新根 `/home/thsxw/cl417_exposure/cl770_eval_20261129_01`，顺序先两臂台账再两臂自检。冻结请求 SHA-256 `e8bc457ddbe63995f8bbcd507014cbb2d3063ce19938b4b7d560f6595452bb8c`，见对应验收计划和合成边界反例。#3137 的 SSH 从 19:40:24 到 19:41:28（台北），`rc=255`，未收到远端输出。#3138 与 #3141 只读核对亦为 `rc=255`。21:30:06 的 #3142 `rc=0` 确认没有落位，GPU1 空闲 29,979 MiB。重发同字节 #3143 `rc=0`，worker PID `793094`，21:30:29 启动 M_X ledger，起始显存 29,977 MiB。[C05][C08][C09] |
| A4 | 241 #3133 `rc=0`。按实际绑定的 NumPy 2.2.6、种子、分根输入列表及加载器行为独立复算预期顺序。两臂均 100 轮，批次、样本索引与 manifest 逐项一致。M_X 核 413,700 批、52,949,800 次样本暴露，台北 19:28:34 完成。M_Y 核 411,100 批、52,620,600 次样本暴露，台北 19:28:52 完成。逐臂原始摘要在回执中。[C07][C09] |

封存记录采用原 `ssh_log.py` 输出。#3132 与 #3133 的 stdout SHA-256 分别为 `05a78108537bdbcbb72bcea7549c415aed80c58dd240bcb6131cc9842c98268c` 和 `ec907a9526a4913e37901f5135a65ea221ff1228876b4bf3b3be79a7f2cc5411`。#3137 与 #3138 的空 stdout 和超时 stderr 均已保留。#3143 的 stdout SHA-256 为 `cd330dbddd1a307d06363d1f6b8a60b3bfd96ecc43259dc51e7e7c1a460cf025`。落位的 `worker.sh` 与 `verify_stage.py` 摘要见 #3143 原文，进度读回绑定同一根与工作入口。[C06][C07][C08]

21:31:38 的 #3146 `rc=0` 回证同一 worker 活着，两个已部署脚本摘要均保持一致，M_X 台账已有 36 条完整窗口记录，GPU1 空闲 25,567 MiB。该采样属于作业进展，验收结论以阶段终态为准。

21:55:22 的 #3156 原始回执确认同一 worker `793094` 和 GPU1 上的 CUDA 子进程 `793103`。当时 M_X 台账已完成 1,189 个窗口及 1,013,303 个动作。22:17:07 的 #3170 证实 M_X 及其全部分片通过完整性核对，共 2,915 窗与 1,688,922 动作。M_Y 于 22:15:01 接续，GPU1 CUDA 子进程 `3236535`。另用合成的完整产物形态验证原落位检查器，观察到正常通过，且按预期拒绝分片字节变化、在线外的 T5 值和不一致的 T3 重复对照。[C10][C11][C12][C13]

**A2/A3 终态通过。** M_Y 台账在 22:52:41 通过逐分片校验，两臂各 2,915 窗、1,688,922 动作。A3 的两臂在冻结的 100 窗上通过 T1/T2/T4、T5、置换与批次翻转。原 T3 窗口报告的适用数为 0，另外按登记执行的 T3 补充中，A、B 组同输入重复对照均逐位一致。22:54:40 worker 正常退出。22:55:51 的 #3187 独立核对了退出、两臂末轮模型身份、计数、各原始产物路径及摘要。[C14]

本机 `verify_a0_baseline.py` 首次碰到 Python 版本缺少 `hashlib.file_digest`，原始失败留在 `verify_a0_baseline_first.txt`。改用同一 SHA-256 的分块接口后完成，核对对象和判据相同。A4 的合成批次检查覆盖正常末批、行内顺序、位置和缺行反例。A2/A3 的合成检查覆盖头绑定、模型摘要、批大小、轨迹／概率阈值和 Top-1。A3 的真实检查仍待运行。

A 阶段未生成真实解锁、打开任何 dev 标签或执行打分。B1–B7 与正对照覆盖计数在本阶段终态后另记。

```claims
C01 | sha | cl770_cl417_eval_implementation/DISPATCH_CL770_CL417_EVAL_IMPLEMENTATION.md | e399490e1ffe884b16f50d84cb9357eb0cdd7f8105c796a8391d1665acc82427
C02 | sha | cl770_cl417_eval_implementation/SUPPLEMENT_01_CL770_B7_SYNTHETIC_COPY_AND_RESUME.md | 0de041a9eb69ad80d4b40326694a95ec66570b569ce19f33bd946d6e7df8a4cd
C03 | sha | cl770_cl417_eval_implementation/REPORT_CL770_STEP0_AND_B7_STOP.md | fcfb2cc0ed72ada24a69fc94fadc3793196bf61a98f39cc1471d57bfcb7c1564
C04 | sha | cl770_cl417_eval_implementation/cl770_resume_01/A0_CL237_BASELINE.json | 433b1018291beaf862e60cc26438c049b78ddb786ced40f917f929e221b59040
C05 | sha | cl770_cl417_eval_implementation/cl770_resume_01/launch_241_a2_a3_once.sh | e8bc457ddbe63995f8bbcd507014cbb2d3063ce19938b4b7d560f6595452bb8c
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3132_10.4.42.241/stdout.txt | 05a78108537bdbcbb72bcea7549c415aed80c58dd240bcb6131cc9842c98268c
C07 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3133_10.4.42.241/stdout.txt | ec907a9526a4913e37901f5135a65ea221ff1228876b4bf3b3be79a7f2cc5411
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3143_10.4.42.241/stdout.txt | cd330dbddd1a307d06363d1f6b8a60b3bfd96ecc43259dc51e7e7c1a460cf025
C09 | sha | cl770_cl417_eval_implementation/cl770_resume_01/verify_a0_a4_receipts.txt | e764b5c29a7c79addc3177b57c714a52f793cc2cc1a68ef05913d8a0a5a62210
C10 | sha | cl770_cl417_eval_implementation/cl770_resume_01/check_a2_a3_outputs_synthetic.txt | ee2f1c0a1e903a237985c9a4c23ed947d0a3d998c7328dd5500873da0712e7ca
C11 | output | cl131_post_seed2_tools/phase_b/ssh_log/3156_10.4.42.241/stdout.txt | regex "actions": 1013303 | exactly 1
C12 | output | cl131_post_seed2_tools/phase_b/ssh_log/3156_10.4.42.241/stdout.txt | regex "windows": 1189 | exactly 1
C13 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3170_10.4.42.241/stdout.txt | 3bd77c65b08d34709ef88242dec444dcc9bd2b3953895f6c6c885ec6a1b51059
C14 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3187_10.4.42.241/stdout.txt | dc06e2ed4803c756652f6246cac356f23c5053c871110db2b5d1e18a26aabdba
```
