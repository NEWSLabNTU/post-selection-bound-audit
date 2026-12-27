# CL1224 | CL1218 开发坐标与 WOMD 三字段核对 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-14 23:13 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

SUPERSEDED-OK REPORT_CL250.md Stage A input cross-check only. Phase B explicitly reuses Stage A at line 7. The later seed and waiting reports cover phase B [C15][C18][N01].

## 已核　两个数组处在同一坐标系

开发端 s0_ 和 cand_ 都以第 20 帧自车为原点，先平移，再按自车航向的负角旋转，单位米。第 0 行是自车。候选没有为每个对象重新选原点。以下均为本机对源码和既有回执的核对 [C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13]。

1. 指向实际版本。C02 第 12–14 行和 C03 前两行绑定缓存头 C04。实测头部 b3beef9b…，对应 CL133 写入器 651d3030… 和配置 c9986209…。按 C08 第 159–167 行以文件名、空字节和源码摘要重新计算本机 12 件工具包摘要，得 914a27ae…，与 C04 一致。不能只采用 C10 的旧默认写入器。C05 第 140、154–174 行确认替换和全量验收。C11 第 7–8 行绑定 C12、C13 [C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13]。
2. 对齐中心。C09 第 168–202、342–359 行以自车 ID 匹配原始中心记录，调用 C10 第 129–159 行。两种 centers 分支都按自车 ID 选出恰好一份中心记录，扩大槽数后从同一份记录取所有对象。C07 第 320、550–553、674、698–703 行确定锚点、中心和平移旋转。C13 第 144–157 行给出旋转矩阵 [C07][C09][C10][C13]。
3. 接回缓存。C09 第 141–159、207–243 行从同一套重建行复原槽位，对照通过才写入，已占槽位的对象从候选排除。s0_ 来自原有中心记录，cand_ 来自同一自车中心的剩余对象。C08 第 21–31 行的 T1 含轨迹和掩码。C05 第 173–174 行报告 2915 窗全部逐位通过。C02 第 53–65 行再核自车首位、身份唯一、数量、掩码和距离 [C02][C03][C05][C08][C09][C10]。

## 已核　分组前逐项比对

| 项目 | 开发端 | WOMD 普查端及核对结论 |
|---|---|---|
| object_type | C07 第 197 行取轨迹类别。C12 第 3–8 行将 VEHICLE 映射到 1。C07 第 558、578–580 行在六个数值列之后拼车辆指示位，故取列 6 [C07][C12] | C14 第 94–98 行取轨迹类型字符串。C03 报告种类为 VEHICLE、CYCLIST、PEDESTRIAN。仅 VEHICLE 对应开发指示位 1，与自车和目标身份无关 [C02][C03][C14] |
| current_valid | C06 第 34–39 行起始 0、历史 21、间隔 1、关闭离群剔除。C07 第 171、185–187、202、320、587–588 行以及 C13 第 177–185 行保留锚点本身的 valid。C02 第 61–65 行只计有效者 [C02][C06][C07][C13] | C14 第 77–85、95–97 行取 0 至 20 帧的 valid，最后一位即第 20 帧。历史任一有效只决定进入对象池，不能替代当前有效。无效对象距离为空。C17 第 15–32 行核结构 [C14][C17] |
| current_distance | C02 第 60–65 行将平面坐标转双精度，相对第 0 行取二范数。中心平移使自车坐标为零，不计高度 [C02][C07][C13] | C14 第 68–87、96–98 行在第 20 帧取自车位置和负航向，作同样平移和旋转，再以双精度取平面二范数。用 current_distance，排除无效对象的排序占位值。按同一米制规则取 ≤30，不取整、不加容差 [C01][C14] |
| 对象范围 | 合并槽位与候选，剔除空位、自车及无效对象，身份重复拒绝 [C02][C09] | C14 第 89–98、172–181 行排除自车，合并 context 与 outside。C02 第 19–35 行核全表唯一性、N、L、类型及距离有效性。C16 绑定的原文件摘要与 C03 相同，不把 5867 条超集直接当最终名单 [C02][C03][C14][C16][C17] |

**证据边界和停点**　同一几何定义及筛选规则已核。开发端在输出阶段把双精度数组转为单精度，普查端显式在平移前使用单精度。两者不保证任意临界输入的末位相同。C15 第 10 行记载既有 200 窗检查通过，C14 第 182–198 行核原生前 15 槽的排序、位置和掩码，位置容差为 1e−5。该检查没有证明全部候选在 30 米附近逐个分档相同，也没有证明跨集观测覆盖相同 [C07][C14][C15][N01]。

本次止于方法核对。未运行 WOMD 分组。若正式来源、对象覆盖、字段定义或阈值归属有不一致，停止并回报，不能以近似距离替代、改变切点或丢弃边界行。没有为此新开任何受保护读取 [C01][C02][C03][C14][C16][N01]。

```claims
C01 | sha | T5\cl1218_autobot_dev_scene_groups\LOCK_CL1218_DEV_GROUPS.md | cdafaf387d13dbe4e17263d9224170ab9e375937623de71e131726d23fbe45f4
C02 | sha | T5\cl1218_autobot_dev_scene_groups\inputs.sh | 7a73f5f258e7443a6d7c9457ef2985409e4197fc185b85a637d4dc7303bf5a99
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9008_10.4.42.241\stdout.txt | 81df57e03ddbc089b5c5a7cb581357d8a32fbe5034a39dabe7827d350b2a1852
C04 | sha | T5\cl135_seed2_formal_labelfree\results\s7\cache_v2\HEADER.json | b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002
C05 | sha | T5\cl135_seed2_formal_labelfree\REPORT_CL135.md | 0f5ac15aa2dfee736d65f3f20d948a76fdbc5445ab0cfb9ba13969dd08a5d974
C06 | sha | T5\cl133_dev_to_241_and_783\deploy\inputs\autobot_read_config.json | c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103
C07 | sha | T5\cl133_dev_to_241_and_783\deploy\code\base_dataset_provenance_cl133.py | 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7
C08 | sha | T5\cl131_post_seed2_tools\tools\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C09 | sha | T5\cl131_post_seed2_tools\tools\cl131\cache_build.py | b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3
C10 | sha | T5\cl131_post_seed2_tools\tools\cl131\native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C11 | sha | T5\cl131_post_seed2_tools\phase_b\bound_seed2.json | f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6
C12 | sha | T5\cl131_post_seed2_tools\tests\fixtures\unitraj_root\unitraj\datasets\types.py | ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850
C13 | sha | T5\cl131_post_seed2_tools\tests\fixtures\unitraj_root\unitraj\datasets\common_utils.py | f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a
C14 | sha | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 2332f1cc8f44ec627bdd6e6117bf0cff0e8c62622ac09c17471ce7d4c1eb809a
C15 | sha | T5\cl250_womd_eval_ledger_forward\REPORT_CL250.md | 0b81752d6188024d6f1c6be979a71d838eafa4c27ed35289b895a602a102cbbb
C16 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CONFIG.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
C17 | sha | T5\cl436_womd_reader_implementation\code\womdr\census.py | aaa31d297b64d1b306852f1ee4e8e5d8da7f06b5f561acc4759e66ccf75384e7
C18 | sha | T5\cl250_womd_eval_ledger_forward\REPORT_CL250_PHASE_B.md | 2f6c753a09625a085ff405bc6173f2cc6ed1142136ac9703791b1bf4d9d1f958
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
