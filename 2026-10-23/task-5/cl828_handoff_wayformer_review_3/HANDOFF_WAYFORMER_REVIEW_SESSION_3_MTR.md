# 交接：新会话“Wayformer 装批修订审查（3）”接手 MTR 线（第三模型）

Tier 1 - 写错的代价是新会话按过期或残缺的事实写 MTR 正式训练入口派发，多一轮或在训练上出错；恢复途径是新会话先按第 3 节读原件再动手，本交接不放行任何运行。
Action: none
写于 2026-12-01 11:09，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，提交检查 v5）。

**新会话的名称：`Wayformer 装批修订审查（3）`。** 负责人按这个名字称呼它。

## 1 分工

- **新会话管：** MTR 线全部。包括 nuPlan 与 WOMD 两个数据集的输入、搬运、正式训练入口、确定性验收、训练、评估装批，以及 CL722 执行会话的把关。
- **本会话（2）继续管：** Wayformer 的打分线，即 CL812 入口与 20261006 的 F3、登记打分，CL807 噪声对照，CL788 证书。
- **交界：** 142 的 MIG 实例现在被 CL788 证书与 CL807 的 GPU 段占用（两者都绑在同一张 MIG 卡上，入口互斥 [C02]）。MTR 在 142 上用哪张卡，排训练时要与本会话核一次（见第 4 节第 3 条）。

## 2 负责人已定的（原话在所引记录里）

- **地图方案乙：** 768 折线，微批 64、梯度累积 4 步 [C03]。设计页已签字 [C04]。
- **确定性偏离与三项条件：** 正式训练用原核，确定反向只作验收工具；启动前指定被评分的运行；检查点发布时存逐张量摘要并两机各存一份；未经裁定不给重跑打分；不得依据训练曲线决定重启 [C05][C06]。10-30 的裁定原文见 [C07]。
- **主机：** WOMD 三颗种子在 118 的 4090 上训练，一次一颗；nuPlan 三颗留在 142；不采用“第三颗回 142”[C08][C09]。WOMD 的评估输入不离开 241 [C10]。
- **审查方决定（负责人交本会话定的两件事）：**
  - 确定性验收按卡型做，卡型指型号加分区；
  - 同一数据集三颗种子同卡型、同软件栈；两个数据集可以不同；
  - 论文按“模型 × 数据集”披露硬件 [C11]。

## 3 先读（新会话第一步）

1. 假设与推理台账（Google Doc `10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU`）从 12-01 10:09 起的条目，以及研究日志的末尾几节。
2. 设计页 r10_r7 全文 [C04]，尤其第 6、7、10、11 节。
3. 偏离草稿 r2 与补充 01 [C05][C06]。
4. CL824 r2 决定与日程 [C11]。
5. CL722 线的最新几份：
   - 补充 07 读回（已接受）[C12]；
   - 补充 08 [C13]：nuPlan 续传到 142，WOMD 上传 lab drive；
   - 补充 09 [C14]：更正补充 08 第 2 节，WOMD 写入负责人在 241 上手动挂的 lab drive，不用钥匙。
   补充 08、09 已交负责人转发；执行会话的交付还没到。

## 4 待办（按先后）

1. **把关 CL722 对补充 08、09 的交付**（可能分两次来）。
   - nuPlan：0009–0020 批续传到 142，逐批整文件核对，受第三颗 Wayformer 训练的 +10% 护栏约束。
   - WOMD：100 个分片约 207.77 GB 上传到 `/home/thsxw/labdrive_home/mtr_womd_lzf_v1/`（241 上负责人的密码挂载），逐文件核对摘要，写落地证书。
2. **写 MTR 正式训练入口的派发。** 还没有派发过 [C15]。发出前按“执行方所需清单”逐行列明输入、主机与包装器、数据性质、可预见失败的归类：
   - 各数据集的意图点重聚类：设计页第 6.1 节，单独登记的种子，同一输入跑两次产物逐项相同 [C05]；
   - 微批 64 × 累积 4，方案乙；
   - 运行身份在启动前登记；
   - 从检查点续跑，这是硬要求。理由：118 读 lab drive 用的是密码挂载，断线不会自动重连；
   - 挂载检查：挂载掉了就暂停训练并通知负责人，不读坏数据、不崩；
   - 检查点逐张量摘要，两机各存一份；
   - 确定性验收工具：S1 参考反向与双精度对照，以原核误差为标尺；验收配置上两次独立启动；S3 恢复测试；S2 归因；样本身份、次序与初始状态；S5 描述；S6 断言注意力 v2 [C05][C11]。
3. **142 上 nuPlan 训练用哪种卡。** CL824 r2 写的“MIG 分区”是照 11-29 的日程放的位置，不是规则。规则是三颗种子同卡型。第三颗 Wayformer 训练结束后整张 A100（GPU 1）会空出来，而 MIG 被证书与 CL807 占用。排训练时重新定卡型，验收跟着卡型走，并与本会话核对 MIG 的占用。
4. **WOMD 在 118 上：** 先做 118 的确定性验收（用 WOMD 真实分片），再依次训练三颗。挂载改了之后，读速按 CL820 的办法复测。
5. **评估：** 评估装批按设计页第 10 节，绑定 Wayformer 修订 03 r10 [C04]。WOMD 的评估前向在 241 上做。

## 5 负责人那边还在进行的事

- **lab drive 钥匙：** NAS 不接受 `thsxw` 的公钥，家目录权限从外面改不了，需要实验室 NAS 管理员处理。已建议的办法：管理员运行 `chmod 755 /var/services/homes/thsxw`，或在群晖后台允许公钥登录 SFTP。钥匙不通时，118 训练用密码挂载，靠续跑与挂载检查兜底。
- **lab drive 上的 `cl815_readtest/`：** 负责人同意删除，由他自己删，可能已删。`cl820_sample1024/` 暂留，供入口在 118 上走通用。

## 6 规矩

- 每一轮先调用 research-core。
- 取文件夹编号前先列一遍现有的 `cl8xx_*`。
- 摘要只抄已返回的工具结果，算摘要与用摘要不在同一批调用里。
- 文件名不用 `truth`、`DEV_TRUTH`、`sealed`、`confirmation` 等受保护字样。
- 工程情形可按 CL812 补充 06 第 1 节的写法，预先在派发里归入纪律 E [C16]。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | line | T5\cl807_wayformer_noise_production\code\cl807_gpu_admission.py | 102 | contains "CL788 certificate occupies the same bound card"
C03 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 306 | contains "微批 64、梯度累积 4 步"
C04 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C05 | sha | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 817b12b48eae0f3a8e67216b0c354189c57f58da7bd71abbe4f2624f77630de4
C06 | sha | T5\cl676_supplement_01_to_deviation_draft_r2\SUPPLEMENT_01_TO_DEVIATION_DRAFT_r2.md | f303b76e33f695aa9ba76ea797eef8adbed84989bf7b9bcb649eefdcf786b2da
C07 | sha | T5\cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md | d516e78159d0d75a4ed412b8e44a1f90f27c49e838e44c30ed5bf49a784e16ca
C08 | sha | T5\cl823_118_mtr_short_test\RULINGS_2026-12-01_0957_118_close.md | 0d88b3d04f8f5c7d12d0c5ca1fd8f6437236f03fdd9d91463316158edbf5c5f8
C09 | sha | T5\cl823_118_mtr_short_test\RULINGS_2026-12-01_1002_118_one_seed.md | 67b2d9c9df1095f63eb8941dfb38cba36d7f0e6e836db7eeab60b784491daaa3
C10 | sha | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2152_wayformer_cert_supp04_r2.md | 29d616fc13afca0128b5999c707782bd0c5e1c371d4613ba2e411951ff1f51c5
C11 | sha | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 499bdc0515d07922206719ae98b7fc9ddd2a4acf32831b0d3f3b5c01f2071d46
C12 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_07_STATUS_READBACK_20261201_r2.md | e830a6a273663cdc4e162f8faaa4f50d69ddd383896b067facad14af64d4dab0
C13 | sha | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_08_CL722_RELAY_RESUME_AND_WOMD_TO_LABDRIVE.md | a897290b63bb8bd45f73c404bcf084ca24bc905ccb4fa913c4ca94b87f83476d
C14 | sha | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_09_CL722_WOMD_VIA_OWNER_MOUNT.md | 775947007c28f607e49cfc5b9f4d78dd59a7a60aa2425d8b38b79ddf1a417e42
C15 | line | T5\cl808_handoff_wayformer_review_2\HANDOFF_WAYFORMER_REVIEW_SESSION_2_r2.md | 42 | contains "MTR 正式训练派发"
C16 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\SUPPLEMENT_06_CL812_RESUME_AND_STANDING_ENGINEERING_CLASSES.md | 9b7abe5ef158e7d5ebee934ff6389af5367e9c409d4d0393cacdc479fb16d50b
```
