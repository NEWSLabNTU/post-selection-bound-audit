# CL417 GPU 影子合成材料接受稿

Tier 1 - 材料用于合成影子检验，真实接受由负责人签认。
Action: none

**待签审阅稿。** 拟供 241 GPU1 的唯一影子身份 `cl417-ab-rehearsal-20261125-exit-r1` 使用。合成数据只用于确认 A/B 工程接线、同实例首批和首次前向采集，原科学判据继续适用。已有索引记录 512 个合成成员、batch 128、4 worker、60 步标签字段与模型数据形状。现阶段 CPU 现场验收未通过，材料签认和 GPU 启动各自保留独立绑定。[C01][C02][C03][C04][C05]

| 可复审合成字节 | 本地确认及用途 |
|---|---|
| `0.h5`、`record_keys.json`、`unsigned_membership.jsonl` | H5 为 12,311,325 字节，三件的来源和 SHA 已逐件与既有模型规格纯合成原件核对。键表和未签成员供追溯。[C02][C05][C06] |
| 纯合成 source / arm POSIX 索引 | 相应 `file_list.pkl` 随本地清单绑定实字节。arm 的 `0.h5` 计划指向同一 source H5，仍须取得服务器真实 link/目标、size、mtime、SHA 和根范围证据。[C02][C05] |
| `frozen_h_manifest.jsonl` 与 `frozen_roots.json` | 由后续实际合成来源及有效接受依据构建并复算。冻结根的 `acceptance.basis` 填真实文档位置和 SHA。合成成员侧车仅作依据，最终冻结的输入与 staged manifest 须双向一致。[C02][C03][C05][C07] |

供负责人确认的正文如下。[C03][C07]

> 经核此影子身份、拟用合成来源及实际空间和链接绑定，批准上述纯合成字节作为本次影子工程演练的材料。授权依据、实际负责人、签认时间、冻结根与成员 SHA 由负责人验明填写。材料接受独立于一次 GPU 启动许可。

真实签认后才生成 `frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md`，另据获审配置生成 `cl99-formal-run-application-v1` 且 `autobot_training` 恰有该影子运行。将这两个文件的实际 SHA 纳入正式 `control/deploy_inputs.json` 及实锁。真实 site lock 和独立启动凭证按原顺序签认，当前无生效签署。[C03][C05][C07]

```claims
C01 | sha | DISPATCH_CL417_241_CPU_STAGE_ONCE.md | 29d47a13da4cc9bbe9312e50df8f845d18c5ee70ab3aafc19ac787599d3d6b36
C02 | sha | cl417_exposure_retraining/checks/ab_gpu_readiness_after_cpu_exit/prepared_non_authority/PROPOSED_ASSET_INDEX.json | 70d351dba008e2742e28d8757aae1c13cc22841671ad42d396f4b023e618b3c8
C03 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/AUTHORIZATION_MATRIX_AND_UNSIGNED_DRAFT_R2.md | e9451dbc6aba64fde1212195f27c2cf2f09101d1b00887979c6df5d7053976e0
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2870_10.4.42.241/stdout.txt | b5f69c55f49ac30ba22f95778a98d7fe581662b9b1e743e83d2323d198a03a78
C05 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/DRAFT_DEPLOYMENT_INVENTORY.json | 34a115c755bf65a50d548e974adaf707708fa580eea6466015ff1bd7e5131cfd
C06 | sha | cl417_exposure_retraining/checks/ab_gpu_readiness_after_cpu_exit/WALK_EVIDENCE_CL417_GPU_AB_AFTER_CPU_EXIT.md | 888b4f35df255c6d235671bc1e418a54ffb9c4b35c083ed42542361906faeec9
C07 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/staged/verify_deploy.py | 901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c
```
