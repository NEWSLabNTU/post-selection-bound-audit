# CL770 tight/wide 历史锚点来源核查

Tier 1 - 将缺失坐标视作无命中会改变普查及剔窗点值；找到有血缘的历史源后可用原切片重算。
Action: none

## 现场结论

台北时间 2026-12-05 12:49–12:53，通过原日志包装器只读核对 241 与 243。相邻 v5 `_2` 回执为 PASS，绑定本轮接续件。未定位到可直接复用的两档真实命中安全键或达到冻结 §4 覆盖要求的纯历史绝对位置表。普查与剔窗停在数据来源依赖，命中、剩余支持和四个对比点值均保留未计算。主分析、原追加决定和 P6 仍沿既有交付。[C01][C02][C03][C04][C05][C06][C07][C08][N01]

| 侧别 | 已核对的来源及覆盖 | 缺少的字段或证据 |
|---|---|---|
| 243，训练实际成员 | P1 样本溯源及 20 份原场景清单逐件 SHA 相符，69,149 个场景覆盖 564 条录制。原池 705,832 条实际样本；M_X 和 M_Y 两份保留清单逐件 SHA 相符，分别为 529,498 和 526,206 条。 | 成员溯源及保留清单只给实体身份。Task A 锚点清单和 C/D 转换旁件给时间、场景、原始锚 token，有些还给城市或地图版本，未给历史 ego 的绝对 x/y。 [C03][C05][C06][C09] |
| 241，冻结 dev | authority、roster、identity_fields 对上 2,915 个窗、146 条录制、40 个车日及 X/Y/其余分块。历史元数据含锚时、场景和 SDC 等字段。首对两臂逐窗切片的字节 SHA 与原 reconcile 回执相符。 | authority 和原场景清单只绑定锚身份与时间。原 #5240 投影为 403 条对照，九项输入未含 `center_objects_world`。既有缓存生产器描述的是以 ego 为原点的相对几何及速度、路径长度，不能据此恢复跨录制绝对 x/y。 [C04][C07][C10][C11] |
| 243，原 dev 与训练场景 | 原 dev 场景清单和 Task B 锚点清单各 2,915 行。按逐件绑定的路径查元数据，69,149 个训练场景与 2,915 个 dev 场景容器均为常规文件。 | 场景容器含未来信息。CL133 的已有生产关系在绑定场景中取同一 ego 的历史锚帧，当时的验收输出保存一致性标志，未保存整批绝对位置。现场未打开这些容器。 [C05][C06][C12][N01] |

## 确切来源

- 243 的训练成员索引为 `/mnt/disk1/thsxw/cl417_exposure/p1/SAMPLE_PROVENANCE_INDEX.tsv.gz`。原池清单为 `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/frozen_h_manifest.jsonl`。实际保留清单为 `/mnt/disk1/thsxw/cl417_exposure/mx/inputs/frozen/frozen_h_manifest.jsonl` 与 `/mnt/disk1/thsxw/cl417_exposure/my/inputs/frozen/frozen_h_manifest.jsonl`。训练场景的确切对象从 P1 的 `per_root[].scene_manifest` 逐行解析，#5779 原件保留 20 份实际路径和 SHA。[C03][C05][C09]
- 243 的 dev 场景清单为 `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json`，摘要由 #5781 原始命令绑定。C/D 原始产物根为 `/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/scenarios`，对象仍以该清单逐行限定。Task B 的 `dev_anchors.csv` 与 C-bound 提供锚 token 和绝对时间。241 的迁移见证保留为副本血缘，本次来源核查以已证实完整的 243 原件为准。[C05][C06][C07][C12]
- 241 首对后处理仍可直接接 `/home/thsxw/cl131/cl770_first_pair_20261007/formal_output/first_pair_index.json` 的两条 reconcile 引用，以及同项目 `compute_input/decision_inputs/analysis_inputs.json`。#5780 已核两份 `reconcile/slice/window_metrics.json` 的摘要，待命中键可用即可接现有剔窗逻辑。[C04][C08][C13]

## 所缺输入及最小授权范围

需要一份有生产者和摘要的纯历史锚点表，覆盖上述 69,149 个训练场景的去重锚帧与 2,915 个 dev 窗。字段限于安全键、录制与场景身份、SDC／实际锚帧和有效性标识、存储精度的绝对 x/y、统一绝对时间及单位、认证城市和坐标系标识。现有训练名单、锚时、窗口身份和分块沿已核清单绑定。地图版本仅用于追溯，认证须有生产参考系、单位和时钟来源证据。[C01][C03][C04][C06][C09][C12][N01]

如果没有可交付的纯历史表，最小额外授权是一次在 243 就地只读投影上面两个逐件清单指明的容器，仅提取 SDC 在登记锚帧的上述字段。CL133 验收确认 dev 的历史锚位于第 20 帧（零基），但旧入口整体反序列化场景，不能拿其原用途回执当作本次授权。训练帧按各批转换绑定与实际时间逐锚核对。访问前沿既有 `check_split` 和日志绑定用途，场景、未来字段及原始坐标留在 243，交付只回取安全键和汇总。此范围无需 H5、重新 F3、重新评分或留出数据。[C01][C05][C06][C12][N01]

## 原始记录

| 原件 | 核查内容 |
|---|---|
| SSH #5778 / #5779，243 | 首次把五列索引误读成带表头，按原无表头格式重读后全量映射成功。 [C03][C14] |
| SSH #5780 / #5783，241 | 冻结 dev 投影、首对切片 SHA、缓存索引及场景迁移绑定。 [C04][C07] |
| SSH #5781 / #5782，243 | 两臂实际清单、Task A/B 与 C/D 元数据字段、逐件场景文件存在性。 [C05][C06] |

**阅读边界。** 已核冻结条款、生产者代码、清单和谱系、现场元数据及首对切片摘要。未打开原场景、训练／评分 H5、原始数据库或留出文件；未启动普查计算和剔窗聚合。[N01]

```claims
C01 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C02 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\CONTINUE_CL770_TIGHT_WIDE.md | 058014a34f4b3e3f01b489c081265233f8ce55fd1428143ca84c0cd7c95f32ec
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5779_10.4.42.243\stdout.txt | 69d51a787267f80ff08852fdeebe392fd32b688c13efbc784d04433fdcd587fd
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5780_10.4.42.241\stdout.txt | 6a0432a6764f98c6ebdba3833b3d992cbb880f1ceaa059b12569e9886ab687c3
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5781_10.4.42.243\stdout.txt | c2d85b14ae939cc7c05b3af639c8accfbc3fd4cb770098e1e1defef819ab0afc
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5782_10.4.42.243\stdout.txt | 3085c4bac46fd74f6268b990cbd15089578f5c66457a100a76f3ddf03072cf8b
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5783_10.4.42.241\stdout.txt | eca583131c7d680b3a090fc8ce53a12fca8c7494d5feee5136c6306e861a21d4
C08 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\TERMINAL_DELIVERY.json | aae08f57de6d93ea0c9c64f0ed77874efe80b806128ddaed2e28faa7cb8c9776
C09 | sha | T5\cl417_exposure_retraining\lists\P1_P2_RESULT.json | 3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5240_10.4.42.241\stdout.txt | 4 | contains "dataset_fields"
C11 | sha | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\upstream\cl131_post_seed2_tools\tools\cl131\cache_build.py | b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3
C12 | sha | T5\cl133_dev_to_241_and_783\tools\accept_cl133.py | a938822c611b738ad7a4a2b9693a730aefcd777fe6438b208e9aa2ebca6d7155
C13 | sha | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\amendment01\reporting.py | 79998131a54b01ba8f60f234014c0777baf4b633da324a0450c283756dca5f25
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5778_10.4.42.243\stdout.txt | 24b3e1058610697405cdad732ae2756312d428809fb3fc9922ff1879bdbebd63
N01 | nocode | 本轮查源结论、读界和未执行处置；额外投影范围仅说明数据依赖，尚无授权。
```
