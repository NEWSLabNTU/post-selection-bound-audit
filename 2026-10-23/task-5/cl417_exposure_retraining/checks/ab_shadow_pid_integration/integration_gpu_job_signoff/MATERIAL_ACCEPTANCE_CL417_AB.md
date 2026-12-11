# CL417 纯合成材料接受记录

Tier 1 - 记录本次合成素材的真实授权及字节范围。
Action: none

2026-11-25 02:25:11.995（台北），本 Codex 会话的用户明确批准：“批准这 512 条纯合成成员及其绑定素材用于 CL417 GPU A/B 影子演练。”来源为本会话 `01a20d02-5a34-7ab1-ba28-11f7ed8c36ea` 当轮用户原文（本机 Codex rollout 第 3993 行）。本页将该批准绑定到影子身份 `cl417-ab-rehearsal-20261125-exit-r1` 的下列实件。[C01][C02][C03][C04][C05][C06]

| 用途 | 获准字节 |
|---|---|
| 512 条纯合成成员的完整顺序 | `frozen_h_manifest.jsonl`，91,648 字节。[C02] |
| 模型规格的纯合成样本 | `0.h5`，12,311,325 字节。[C03] |
| 源路径与影子臂路径 | 两个 `file_list.pkl`，分别绑定原 H5 和同一 H5 的影子别名。[C04][C05] |
| 合成记录键追溯 | `record_keys.json`。[C06] |

本次材料接受仅适用于该影子工程演练。实际 241 文件大小、mtime、别名目标、保护边界和部署摘要待现场取得。作业参数待负责人另签，实际 GPU 尝试按用户原文于现场身份和部署摘要绑定后单独批准。[C01][C02][C03][C04][C05][C06]

```claims
C01 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_repair_1/REPORT_CPU_REPAIR_1_AND_GPU_DECISION_2874.md | fd1204d3f15350ff39716f7180586ecf45435c252f279a03c61835c91e087c78
C02 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_repair_1/frozen_h_manifest.jsonl | fd5e630eaf7190d4296c9f8ca4822111422f7a61555945d6a39612a71a35088a
C03 | sha | cl417_exposure_retraining/checks/ab_241_gpu_decision/unsigned_model_fixture/0.h5 | 3ce473de1040f8c02c4465d31cef63b960ea44e5d1b238eacce2b1aa3428d985
C04 | sha | cl417_exposure_retraining/checks/ab_gpu_readiness_after_cpu_exit/prepared_non_authority/indexes/source/file_list.pkl | 56f1c11007bbce9ba4263281097aaa94bd8e42ab98c1640c2297fe6f5abae13f
C05 | sha | cl417_exposure_retraining/checks/ab_gpu_readiness_after_cpu_exit/prepared_non_authority/indexes/arm/file_list.pkl | 8203c10c54bd413836072b52d2a0df2c32dd282ea2a233eefe3632da357f401f
C06 | sha | cl417_exposure_retraining/checks/ab_241_gpu_decision/unsigned_model_fixture/record_keys.json | 034b0ad88252bc563688251c05fecf38584c45b53df6471cf360ead3943907c8
```
