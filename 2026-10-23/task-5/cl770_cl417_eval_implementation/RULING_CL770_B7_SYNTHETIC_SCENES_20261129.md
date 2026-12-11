# 裁定记录：CL770 B7 的 F3 改用独立合成场景（负责人 2026-11-29）

级别 1 - 写错的代价是演练接法与负责人批准的不一致，或把演练没走到的路径当成走过；恢复途径是本记录逐字照录负责人原话，演练未覆盖的部分在真实运行的走查里另行处理。
Action: none
写于 2026-11-29 23:14，CL417 审查会话，skills 发布 `T5\cl635_skills_release_active`。补充（不取代）CL770 补充 01 [C01]。

## 一 执行方的问题（照截图录入）

“B7 的原版 F3 `assemble` 会打开完整的 dev 场景 pickle，其中含未来轨迹。可否为 F3 单独生成合成场景和隔离的 cache 元数据副本，仅更新场景摘要，保留真实 `h5_group`、预测分片和原版 `assemble`、`run_gate`？”（场景读取处见 [C04]）

## 二 负责人原话（在 CL770 执行会话里直接回复，2026-11-29 23:12 之前；逐字）

> 选 1，批准用独立合成场景，条件如下：（一）合成场景与改过摘要的 cache 元数据副本只放在演练根里，真实 cache、场景清单与场景文件不改、路径不传入；（二）合成场景的键、类型、帧数与真实一致，自车编号取真实元数据，并包含未来帧不全有效、不合格、以及整日无共同窗的情形；（三）交付里写明“真实场景读取与校验路径本次未演练”。真实 h5_group、预测分片、原版 assemble 与 run_gate 照旧。

## 三 已裁定（逐条对应上面的原话）

1. B7 的 F3 演练用独立合成场景与改过场景摘要的 cache 元数据副本，二者只在演练根里；真实 cache、场景清单与场景文件不改，其路径不传入演练。
2. 合成场景的键、类型、帧数与真实一致；自车编号取真实元数据；须包含未来帧不全有效、不合格、整日无共同窗的情形。
3. 交付写明“真实场景读取与校验路径本次未演练”。
4. 真实 `h5_group`、预测分片、原版 `assemble` 与 `run_gate` 照旧。

## 四 审查方补充（待确认；未确认前不作为规则）

- 第 3 条留下的未演练路径，在真实运行里由已登记的 CL149 两阶段流程覆盖：每臂先以 `cl149_gate.py rehearse`（A1，不打开 H5）在真实场景与该臂真实台账上运行，再以 `gate`（A2）带 `--expect-identities-sha256` 读真值 [C05]。三颗正式种子都按这个顺序走过。分析见 `T5\cl768_cl417_eval_prelaunch\WALK_CL417_EVAL_20261129_ADDENDUM_01.md`（它绑定本文件的摘要，所以本文件不反向绑定它）。
- 合成元数据副本须保留真实 cache 元数据里的分片摘要（`npz_sha256`），因为 `assemble` 用它核对台账分片绑定的 cache 分片（`cl149_gate.py` 第 140–141 行 [C03]）；只改场景摘要与 `scenario_id` 相关两栏（第 127–128 行 [C03]）。

```claims
C01 | sha | T5\cl770_cl417_eval_implementation\SUPPLEMENT_01_CL770_B7_SYNTHETIC_COPY_AND_RESUME.md | 0de041a9eb69ad80d4b40326694a95ec66570b569ce19f33bd946d6e7df8a4cd
C03 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 140 | contains "if lrows[wid]['cache_npz_sha256'] != crow['npz_sha256']:"
C04 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 133 | contains "NR.unpickle_scene"
C05 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 260 | contains "evaluation identities differ from the A1 rehearsal"
```
