# 训练数据冻结候选 v1 —— 未签字

- 状态：**CANDIDATE — UNSIGNED**。不是冻结记录；签字由用户本人进行。范围为训练数据冻结，与 dev 评估产物待闭合分列（R1020 第 20 行）。
- 依据：RULINGS_2026-11-02_1511_registration_freeze_candidate.md。本地生成，未连接服务器，未生成或执行 T8 启动载荷。
- 生成：`build_freeze_candidate.py`（29e61885…），从 `freeze_candidate` 目录运行；输入逐个核 SHA（绑定值见 JSON 的 bound_inputs），输出排他新建。
- 输出：`LOCAL_RESULT_REGISTRATION_CSHA_v1.json`（246d26cd9eaed5438163b51ac43fd6e0edc799836da0b2d43f972e357e4b74a6）；`TRAINING_DATA_FREEZE_CANDIDATE_v1.json`（8669193a0a239eb6bc0654e90560aaf7a73549bbb258177736a90a284513c733）。

## 核对结果
- 机械核对 153 项，失败 0 项；无冲突，finalization_blocked＝false。
- N＝ΣS＝705,832（H＝S，v0.74）；batch 128 下 5,515 步，尾批 40。
- 20 个采纳根互异；0003、0006 为 -r2；CSHA 52 个目标在候选中各用且仅用一次。
- 16 批（0002–0005、0009–0020）的 0.h5/provenance 内容 SHA 为**本次当前读取的登记值**，字节数与登记大小一致；0001、0006、0007、0008 的 0.h5/provenance 为**既有值**（验收／补充台账），台账 output_root、S、token 与采纳身份一致；0008 另核对实际 PASS 记录一致。
- 20 个 file_list.pkl 均为本次当前读取的登记值；0007、0008 与历史读数相同（0007 本地独立出处为 tpack_t8r1/T8_ROOTS_PENDING.json；0008 的 v0.72 早先读数为执行方报告所列，本地未另定位独立出处）。其余 file_list 没有早先内容 SHA，本次值不构成历史未变证明。
- 未用树状态或回执 SHA 代替任何内容 SHA。

## 逐根摘要

| 批 | 采纳根 | S=H | A | 类I | 0.h5 | provenance | file_list |
|---|---|---|---|---|---|---|---|
| 0001 | …-batch-0001-autobot-full | 15772 | 15772 | 0 | 既有 0f6540fe243d… | 既有 7d70c5130e75… | 现读 29deab0ecae6… |
| 0002 | …-batch-0002-autobot-full | 37292 | 37291 | 1 | 现读 38ed09cc00e7… | 现读 b4a8b70dd3a9… | 现读 330bfde26dee… |
| 0003 | …tch-0003-autobot-full-r2 | 37194 | 37193 | 1 | 现读 60718cd2d574… | 现读 98d8165bb364… | 现读 76bf0bea0156… |
| 0004 | …-batch-0004-autobot-full | 33900 | 33900 | 0 | 现读 19e8ae355554… | 现读 f8380d9a51be… | 现读 74c39920fbc1… |
| 0005 | …-batch-0005-autobot-full | 34287 | 34286 | 1 | 现读 12e6bf9a6784… | 现读 d4a1f8d335e6… | 现读 0177b7dccd12… |
| 0006 | …tch-0006-autobot-full-r2 | 41600 | 41600 | 0 | 既有 6949ea9a724f… | 既有 f385d5e23c34… | 现读 3c817b6f746e… |
| 0007 | …-batch-0007-autobot-full | 38063 | 38063 | 0 | 既有 5d446292ce0b… | 既有 381b8502285e… | 现读 49e20b586daa… |
| 0008 | …-batch-0008-autobot-full | 33590 | 33589 | 1 | 既有 1ed3a7641578… | 既有 d56943a1a20d… | 现读 8fd43d5523e9… |
| 0009 | …-batch-0009-autobot-full | 35485 | 35485 | 0 | 现读 2dcb76cd108c… | 现读 c4a26d476234… | 现读 6e573e21e984… |
| 0010 | …-batch-0010-autobot-full | 35179 | 35179 | 0 | 现读 1a20998144a0… | 现读 11f29abbc11b… | 现读 30ea4b5258cf… |
| 0011 | …-batch-0011-autobot-full | 34902 | 34902 | 0 | 现读 9355374a45d4… | 现读 8faa710fff67… | 现读 ddac7e43fb82… |
| 0012 | …-batch-0012-autobot-full | 35005 | 35005 | 0 | 现读 a3a46426b2e6… | 现读 9bf50cb73e18… | 现读 33e36b57facf… |
| 0013 | …-batch-0013-autobot-full | 33947 | 33946 | 1 | 现读 fec0a79cb911… | 现读 fd2d78b55b6b… | 现读 c36c94281245… |
| 0014 | …-batch-0014-autobot-full | 35426 | 35426 | 0 | 现读 45c39bd1c8f0… | 现读 62b134639b72… | 现读 0e615704cd1c… |
| 0015 | …-batch-0015-autobot-full | 43764 | 43764 | 0 | 现读 d38b6bbf30b4… | 现读 41d370a166be… | 现读 b9485ff81d82… |
| 0016 | …-batch-0016-autobot-full | 31464 | 31464 | 0 | 现读 2a1ab746d405… | 现读 e46b992eb2f3… | 现读 3e9a3d41df87… |
| 0017 | …-batch-0017-autobot-full | 42567 | 42567 | 0 | 现读 28bcd6ca6453… | 现读 eed6476bc981… | 现读 e2b60303b9d5… |
| 0018 | …-batch-0018-autobot-full | 37754 | 37754 | 0 | 现读 94e1e48cf90c… | 现读 9143e8153023… | 现读 cd1b1f96b6b2… |
| 0019 | …-batch-0019-autobot-full | 37185 | 37184 | 1 | 现读 fbc77d8e5537… | 现读 5a3761b844ee… | 现读 c73c499aef53… |
| 0020 | …-batch-0020-autobot-full | 31456 | 31456 | 0 | 现读 7d5f4be27154… | 现读 79bb1eb1b328… | 现读 9f6414405cb9… |

完整 64 位 SHA、来源路径与来源 SHA 见 JSON。

## 披露（按 15:11 改准）
- CSHA 实测平均读速约 186 MB/s，可供 T8 估量读取开销，不作耗时保证；此前「磁盘基本空闲」一语无观测依据，删去。
- 作业在 SSH 断开后完成，只证明本次存活，不证明以后无 linger 时也一定不受影响。

## 签字后才做的事
- 冻结签字后：生成 T8 最终根表（build_t8_roots.py）与启动 stdin，再进入 T8 执行批准。本候选不包含这些步骤。
