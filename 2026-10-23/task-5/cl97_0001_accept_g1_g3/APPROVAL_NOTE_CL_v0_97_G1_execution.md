# APPROVAL NOTE — CL v0.97 G1 配置部署（执行批准）

- 记录时间：2026-10-31 16:06（Asia/Shanghai），以下为用户消息原文，逐字保存。本附言优先于 G1_EXECUTION_REQUEST_DRAFT.md 与提示文本。
- 审查方在设备上核对了以下 SHA-256，均与原文一致：
  - G1_EXECUTION_REQUEST_DRAFT.md `8ea3807ad2118a3dfaebcdd940aa0472ecd548a3ac15c64a1cd36bcd82e9d7d1`
  - DELIVERY_MANIFEST.sha256 `9c99a7fc0bba23a99bef10ee187bae74fcd18d9e6c0758155b30cce682c871ba`（共 32 项，全部相符）
  - run_g1_deploy.py `0f1e8d17f6d191ae473ceb403bfc1783461e56c119f2b69388875095ca8ff168`
  - runner_common_cl97.py `f57be496935d271b536ecf389de470912cb40b9ff58fe51724b27f298fa9661b`
  - 最终 stdin `00ed65db45a1992256659b0deb85ebeb4d3cfb4736e2cc11e455d9985c2e850d`（FINAL_STDIN_AND_RUNNER_SHA.txt 第 1 行；G1 申请第 8 行）
  - 配置 `629c34730bef8e2bc186ffc88a54b88fee7f13ccd1be55d2b19dfd01e8daeea2`，109,657 B（G1 申请第 9 行）
- runner 的批准行常量：`APPROVAL_LINE = '批准 CL v0.97：G1 配置部署'`（run_g1_deploy.py 第 10 行）。

## 用户原文（逐字）

按这两份 v1 继续，当前不再追加要求，也不为文字整理再开审阅轮。两项后续事项按你安排的位置处理。
接下来只盯 CL97 完成 0001 收尾、CL94 rev1 推进训练入口。后续审阅以首训清单为边界：只有越权、改变数据定义或会错误放行的实质问题才要求修订；其余披露，不扩支线。v1 的落盘 SHA 目前依据你的核验记录，我没有另读副本。

这次先只审 G1 的固定写域、排他创建和加载核对，审完就决定是否部署，不让 G3 的未实测项拖住 G1。G3a／G3b 仍单独批准；第 9–20 批回执按你安排并入后续读取，不改 CL97。

批准 `CL v0.97`：G1 配置部署。
我已核交付清单 32/32 项，并审过 G1 的写前检查、排他写入、写后核对及 load_config 路径；未发现阻塞 G1 的实质问题。不要求本轮返工。
本次绑定：

* G1_EXECUTION_REQUEST_DRAFT.md：8ea3807ad2118a3dfaebcdd940aa0472ecd548a3ac15c64a1cd36bcd82e9d7d1
* DELIVERY_MANIFEST.sha256：9c99a7fc0bba23a99bef10ee187bae74fcd18d9e6c0758155b30cce682c871ba
* 清单中 run_g1_deploy.py：0f1e8d17f6d191ae473ceb403bfc1783461e56c119f2b69388875095ca8ff168
* runner_common_cl97.py：f57be496935d271b536ecf389de470912cb40b9ff58fe51724b27f298fa9661b
* 最终 stdin：00ed65db45a1992256659b0deb85ebeb4d3cfb4736e2cc11e455d9985c2e850d
* 配置：629c34730bef8e2bc186ffc88a54b88fee7f13ccd1be55d2b19dfd01e8daeea2，109,657 B。

唯一远端文件写入目标：
/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/serial_config_c2r_v4_1_accept_0001.json
按现有工具排他新建，以 0600 写入、fsync 后设为 0444，回读核 SHA、大小和权限，再按部署路径执行 load_config。不得覆盖已有文件、删除或现场修复。产物根和代码目录保持不动。
执行会话先核完整 SHA，不带 --confirmed 做本地列示。由用户本人看过结果，并确认其他会话、闲置终端和 VPN NEWSLAB442 状态后，才传入确认原文执行；本批准不代替现场确认。
只允许一次 SSH，等待上限 1,800 秒。检查失败、部分写入、load_config 失败、255、超时或结果不明，保存已发生动作及证据、报告后停，不重试、不清理。正常完成也先交 G1 报告后停。
本会话 sshd 仅按此前已批准的结构性条件独立判断，不能沿用旧 PID。除此之外不放宽未知或失败项。
本次只批 G1。 G3a、G3b、G4、验收和 CL94 D0 均不在本批准内。G3b 的 7,200 秒及其他证据文件每份 2 MiB，可保留为申请参数，执行授权等对应阶段再给。
