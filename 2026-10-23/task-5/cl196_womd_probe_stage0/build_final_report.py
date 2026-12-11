"""Generate the requested report only from verified aggregate outputs."""
import hashlib
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
DATA=HERE/'results_supp01'
def read(name): return json.loads((DATA/name).read_text(encoding='utf-8'))
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def frac(n,d): return f'{n:,}/{d:,} = {100*n/d:.4f}%'
def table(headers,rows):
    return '\n'.join(['| '+' | '.join(headers)+' |','|'+'|'.join(['---']*len(headers))+'|']+['| '+' | '.join(map(str,row))+' |' for row in rows])

assert sha(HERE/'REPORT_CL196.md')=='02ef7f3519da112ea577c82c2c9aabf3c24f84755a2c5c785959fa8b455c15a8'
assert sha(HERE/'PROMPT_CL196_SUPPLEMENT_01.md')=='3dd521560240243c7182c0072e2f923032193182ba9f827f16124650e47d58f4'
c=read('candidate_summary.json')
l=read('label_join_summary.json')
s=read('selected_truncation_summary.json')
cost=read('cost_and_exclusion_metadata.json')
t=read('tensor_crosscheck_summary.json')
details=read('remote_detail_hashes.json')
counts=s['counts']; join=l['join']; rows=cost['shards']
W=c['valid_windows']; A=join['annotated_valid_windows']
assert len(rows)==20 and sum(r['converted'] for r in rows)==W==5954
assert sum(r['failures'] for r in rows)==0 and sum(c['exclusions'].values())==0
assert c['crosscheck']['checked']==t['checked']==200 and c['crosscheck']['all_match'] and t['all_match'] and t['torch_cpu']
assert sum(l['labelers_per_record'].values())==l['records']==l['unique_scenario_ids']==43899
assert counts['included_windows']==A==5932 and counts['excluded_unannotated_windows']==W-A
assert join['uniquely_matched_ids']==join['union_id_denominator']==counts['b_all_matched_selected_objects']==30477
assert counts['b_selected_outside_objects']+counts['c_context_objects']-counts['c_unselected_context_objects']+counts['matched_selected_non_candidate_objects']==30477
for k in ['14','31']:
    dist={int(a):b for a,b in c['truncation'][k]['L_distribution'].items()}
    assert sum(dist.values())==W
    assert sum(v for n,v in dist.items() if n>0)==c['truncation'][k]['truncated_windows']
for category,total in [('context_unselected',counts['c_unselected_context_objects']),('outside_selected',counts['b_selected_outside_objects'])]:
    assert sum(r['counts'].get(category,0) for r in s['by_type'])==total
    assert sum(r['counts'].get(category,0) for r in s['by_rank'])==total
assert cost['raw_track_occurrences']==cost['history_all_invalid_track_occurrences']+cost['context_candidate_occurrences']+W

time_sum=sum(r['elapsed_seconds'] for r in rows)
bytes_sum=sum(r['directory_bytes_after_stats'] for r in rows)
pkl_sum=sum(r['scenario_pickle_bytes'] for r in rows)
raw_sum=sum(r['raw_bytes'] for r in rows)
main=table(['量','结果'],[
    ('有效窗口',f'{W:,}；转换失败 0，窗口资格排除 0'),
    ('有标注',frac(A,W)),
    ('ID 唯一对接',frac(join['uniquely_matched_ids'],join['union_id_denominator'])+'；涉及 5,932 个窗口'),
    ('K=14 截断率',frac(c['truncation']['14']['truncated_windows'],W)),
    ('K=14，L≥32',f"{c['truncation']['14']['L_ge_32_windows']:,} 个窗口"),
    ('S0-5(a)',frac(s['a']['numerator'],s['a']['denominator'])+'；窗口比例'),
    ('S0-5(b)',frac(s['b']['numerator'],s['b']['denominator'])+'；对象比例，分母来自 5,828 个有选中对象的窗口'),
    ('S0-5(c)',frac(s['c']['numerator'],s['c']['denominator'])+'；对象比例，涉及 5,932 个窗口'),
    ('换入 / 换出可用窗口',f"{counts['swap_in_available_windows']:,} / {counts['swap_out_available_windows']:,}")])

text=f'''# CL196 最终报告：WOMD 探路第一阶段

执行日期：2026-11-14，Asia/Taipei（UTC+08:00）。范围：绑定规则第 1 节及 S0-1 至 S0-6。采用补充 01 的**方案二**，第一阶段已完成。未加载模型权重、未做模型前向、未计算预测误差。原 `REPORT_CL196.md` 保留不改。

{main}

## 绑定与环境

| 绑定 | SHA-256 |
|---|---|
| 原派发 | `9eb365bfcdefcacae9ce2b954ad62bf1b922eca4627b4a2817ab7959675fb7cb` |
| 补充 01 | `3dd521560240243c7182c0072e2f923032193182ba9f827f16124650e47d58f4` |
| 原停止报告（未改） | `02ef7f3519da112ea577c82c2c9aabf3c24f84755a2c5c785959fa8b455c15a8` |
| WOMD_PROBE_RULES_v1_0.md | `dd82985c4d6b8d0b0dd2333028eec9b09fd196e51b2c6f3ace4c0988ce005fb8` |
| PROBE_SHARDS_v1.txt | `3654dad48f63246c222a0f5397c0147191d1162998c7f574954484a6df1d839d` |
| REPORT_CL193.md | `d4d2047623dfe9257104686952b55d466676baa2cec9902abe3eed3cf25b023b` |

本机原始文件 **21/21** SHA 一致；续传剩余 15 个验证分片及标注后，241 重新读取落盘文件计算 SHA，**21/21** 一致，共 **5,290,842,269 B**。证据为 `local_hash_verification.json`、`remote_raw_hash_verification_supp01.json` 与 SSH #36。文件名保留浏览器前缀，没有改名。

方案一只尝试一次：在原任务新环境中由 pip 将 protobuf 解为 **3.19.6**，安装 TensorFlow **2.11.0** 与固定提交 ScenarioNet；`pip check` 通过，但导入 `scenario_pb2.py` 时发生：

```text
ImportError: cannot import name 'builder' from 'google.protobuf.internal'
```

该错误符合补充 01 的方案二启用条件。方案一环境 `/mnt/evo/thsxw/womd_probe/env_stage0_py39` 保留。方案二只尝试一次，环境为 `/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2`：

| 项 | 实际版本 / 绑定 |
|---|---|
| Python | 3.9.23 |
| TensorFlow CPU | 2.12.0（安装包 `tensorflow-cpu`） |
| protobuf | 4.25.9，pip 自行求解，未固定为预期值 3.20.3 |
| NumPy | 1.23.5 |
| ScenarioNet | 0.0.1；提交 `d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170`，安装元数据 commit_id 已核对 |
| MetaDrive（转换环境） | 0.4.3 |
| grpcio-tools | 1.62.3，pip 与 TensorFlow 约束共同求解 |

方案二通过转换模块及自带 Scenario proto 导入；从最小编号分片 00004 解析首条记录，得到 **60 个对象、91 个时间戳**，GPU 列表为空。CausalAgents proto 采用 CL193 已保存的固定提交 `737b438211e44167fbc2eac1484e8a68da50e1be` 原文，SHA 为 `fa6db8b6ee34a6394d1f9746bec7c1585838e986be05b59db3a31d7425382053`；与 CL193 校验清单一致。由方案二的 `grpc_tools.protoc` 编译，生成文件 SHA 为 `fd2617b038c98cc35efff070d9aaae746831758e7f92d2d58947ddc05a7ac843`，可导入 `waymo.causal_agents.CausalLabels`。

没有使用 `--no-deps`，没有手改包文件或手写 protobuf 解析器。最终 `pip freeze --all` 为 `environment_supp01/pip_freeze_supp01_final.txt`，SHA-256 `{sha(HERE/'environment_supp01/pip_freeze_supp01_final.txt')}`。两个方案的安装、验收与完整报错均在 `environment_supp01/`；SSH #13、#40、#47、#50 留有原始记录。

## S0-1：转换、窗口及排除

- 转换 **20/20** 个分片，读到 **5,954** 个场景，成功 **5,954**，失败 **0**，失败率 **0/5,954 = 0.0000%**。首分片 00004 为 303 个场景、0 失败，通过字段及回读检查后才执行其余分片。逐分片成本见 S0-6。
- 场景 ID 重复 **0**；原始场景内 Track.id 重复 **0**；自车身份不一致 **0**。从 `sdc_track_index` 指向的原始 Track 读取 **Track.id**，再核对 ScenarioNet `sdc_id` 与轨迹键，未将数组下标当作对象 ID。
- 每个场景一个窗口，历史帧 0–20，当前帧 20；自车当前帧有效、评分帧 21–50 全部有效。
- 有效窗口 **5,954**。排除：当前帧无效 **0**；评分帧缺失或无效 **0**；自车元数据 / 类型不合格 **0**；转换失败 **0**；窗口实现失败 **0**。全部为 91 帧场景。历史其他帧不要求全有效；上下文对象没有未来有效性要求。
- 原始对象出现次数 **{cost['raw_track_occurrences']:,}**，其中自车 **{W:,}**；非自车历史至少一帧有效候选 **{cost['context_candidate_occurrences']:,}**；历史 0–20 全无效而不入候选的对象出现次数 **{cost['history_all_invalid_track_occurrences']:,}**。这里按场景内对象计次，不跨场景合并 Track.id。

转换使用固定提交的 `preprocess_waymo_scenarios` 与 `convert_waymo_scenario`，逐场景写 pickle、核对字段并回读。保留转换格式中的原始字段，但不调用 `SD.update_summaries`，避免生成整条未来轨迹的派生统计。没有分析未来坐标；窗口资格只读自车有效位。

## S0-2：标注覆盖与记录数

`causal_labels.tfrecord` 按编译生成的 **CausalLabels** 解析，未按 `tf.train.Example` 解析。记录 **43,899**，唯一 scenario_id **43,899**，重复场景记录 **0**。

每条记录的 `labeler_results` 数分布：

{table(['每条记录的标注者结果数','记录数'],[(n,f'{v:,}') for n,v in sorted(l['labelers_per_record'].items(),key=lambda x:int(x[0]))])}

探路场景 / 有效窗口有标注 **{frac(A,W)}**；无标注 **22/5,954**。这 22 个窗口保留在 S0-1、S0-4 和成本统计中，从 S0-5 排除。并集使用实际存在的全部标注者结果；没有从多于五个的记录中另选五人，也没有补出缺少的结果。

## S0-3：场景映射与对象 ID 对接

探路中 5,932 条标注记录的 `scenario_id` 与原始 **91 帧、约 9 秒短场景**的 `Scenario.scenario_id` 完全相等，直接按完整字符串关联；不使用前缀、子串、数组下标或推断的长段父 ID。该映射已实测确认，证据 `results_supp01/scenario_mapping_gate.json`。这里确认的是本次探路交集中的发布键；没有声称识别了探路之外每条标注的时间长度，也没有重建原始 20 秒父段。

CL193 Q2 所述 **20 秒内任意时刻**是标注判断的时间范围，不改写为“专门针对本次 3 秒评分窗”。

| 对接量（场景内并集） | 数字 |
|---|---:|
| 有标注窗口数 | 5,932 |
| 并集对象 ID 分母 | 30,477 |
| 唯一对上原始 Track.id | 30,477 |
| 不存在于同场景 tracks | 0 |
| 对应多个 Track 的歧义 ID | 0 |
| 探路中不可解析的并集 ID | 0 |
| 存在任何上述对接问题的窗口 | 0 |

对接率 **{frac(30477,30477)}**，涉及 **5,932** 个有标注窗口；对接问题排除对象 **0**、排除窗口 **0**。数字字符串去首尾空白、按非负整数规范化，再按场景取并集。

全标注文件原始正标签字符串出现 **797,121** 次；同一标注者列表内重复字符串的额外出现 **8,134** 次；不可解析字符串出现 **0** 次。重复正标签经并集去重，不重复计入 30,477 的分母。不同标注者选中同一对象按并集计一次。上述 8,134 是全文件范围，场景内 Track.id 歧义重复为 0。

## S0-4：候选、截断及 200 窗口核对

候选定义为非自车、历史 0–20 至少一帧有效的对象。按 UniTraj 当前帧中心坐标的平面距离和 `np.argsort` 排序；当前帧无效者保留候选资格，排序距离为 `1e10`。不按对象类型、对象半径或未来可见性删候选。N 不含自车，K=14 时上下文占用为 min(N,14)，L=max(N−14,0)。无效当前帧的物理距离记为 null，同时保存实际排序距离 `1e10`。

| K | 存在截断外候选的窗口 / 全部有效窗口 | 比例 |
|---|---|---|
| 14 | 5,051 / 5,954 | {100*5051/W:.4f}% |
| 31 | 3,243 / 5,954 | {100*3243/W:.4f}% |

K=14 的 **L≥32 为 2,061 个窗口**。两种 K 的完整 L 频数分布见附表 A；各列均合计 5,954 个窗口。

**核对：200/200 一致。** 用 `np.random.RandomState(20261114)` 在固定顺序的有效窗口中无放回抽取 200 个；实际调用绑定 UniTraj 的 `AutoBotDataset` / `BaseDataset.preprocess`、`process` 及 `collate_fn`。中心通过配置 **`only_train_on_ego=True`** 设置，不需要改中心选择代码；`max_num_agents=15`、`past_len=21`、`future_len=60`、起始帧 0、`remove_outliers=False`。目标均在第 0 槽。

实际排序索引对应的 Track.id 逐槽一致；历史位置（含当前帧）在绝对容差 `1e-5`、相对容差 0 下逐槽一致，有效性掩码完全相等。原生 `collate_fn` 生成 CPU PyTorch 张量，形状 **[1,15,21,39]**，同一批 200 窗口全部通过。

包装器跳过全数据缓存加载，截获实际排序索引，并禁止 `postprocess`，因此没有运行 Kalman 难度或未来轨迹类型计算。调用数据集类前，将未来轨迹字段置零，动态信号仅保留历史；原始未来有效位已单独用于资格判定。没有调用模型。相关脚本为 `window_candidates_stage0_v2.py` 与 `verify_native_tensors_stage0.py`。

首次包装器导入时缺少 MetaDrive 路径，未生成窗口、未进行槽位核对。按 CL133 的已记录做法，在本任务进程中加载只读 MetaDrive 源码 `/home/thsxw/cl133/src/MetaDrive`，并通过包级导入加载已验收的固定提交 ScenarioNet；没有把 Python 3.9 的整个 site-packages 加入原环境，也没有修改原环境。实际核对仍使用 **Python 3.10.22、NumPy 2.2.6、torch 2.11.0+cu128（仅 CPU）**。`base_dataset.py` 实测 SHA 仍为 `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3`。源码路径及 SHA 见 `candidate_summary.json` 的 `runtime.import_bindings`。

## S0-5：被截断的已选中对象

分析窗口 **5,932**；排除无标注窗口 **22**，排除对接失败窗口 **0**。其中 **104** 个有标注窗口没有选中对象，保留在 (a)、(c) 的窗口集合中；(b) 的正对象分母来自 **5,828** 个窗口。

| 量 | 分子 / 分母 | 比例 | 窗口数 |
|---|---|---|---|
| (a) 至少一个已选中对象在截断外 | 2,512 / 5,932 窗口 | {100*s['a']['ratio']:.4f}% | 分子 2,512，分母 5,932 |
| (b) 全部已选中对象中在截断外 | 5,722 / 30,477 对象 | {100*s['b']['ratio']:.4f}% | 分子来自 2,512；分母来自 5,828；分析集合 5,932 |
| (c) 上下文中未被选中 | 56,965 / 78,780 对象 | {100*s['c']['ratio']:.4f}% | 分母来自 5,932；分析集合 5,932 |

(b) 的分母按“全部被选中对象”计，包括 **2,940** 个虽成功对接、但历史全无效而没有候选资格的对象；它们不当作截断外合法候选。30,477 = 上下文选中 **21,815** + 截断外选中 **5,722** + 非候选选中 **2,940**。被选中的自车 ID 为 **0**。

(c) 的分母为实际占用的上下文对象，不把 padding 当作未选中对象。(a) 为窗口比例；(b)(c) 按规则中的对象分子 / 分母汇总，不把对象数当成窗口数。

- 换入侧可用（截断外同时有两类对象）：**2,508 个窗口**。
- 换出侧可用（上下文同时有两类对象）：**5,707 个窗口**。

以下类型表及附表 B 仅统计有资格的上下文 / 截断外候选。2,940 个非候选没有该距离名次，不进这两张分布表；它们仍在 (b) 的全部已选中对象分母内。

'''
type_rows=[]
for row in s['by_type']:
    for side,label in [('context','上下文'),('outside','截断外')]:
        keys=[side+'_selected',side+'_unselected']
        type_rows.append([row['object_type'],label]+[f"{row['counts'].get(k,0):,}" for k in keys]+[f"{row['windows'].get(k,0):,}" for k in keys])
text+=table(['对象类型','集合','选中对象数','未选中对象数','含选中对象的窗口数','含未选中对象的窗口数'],type_rows)
text+=f'''

## S0-6：实测成本及训练外推

20 个验证分片原始体积 **{raw_sum:,} B**；转换耗时合计 **{time_sum:.6f} s**；每场景 pickle 合计 **{pkl_sum:,} B**；转换目录全部文件合计 **{bytes_sum:,} B**（含 summary、mapping、原始 ID 元数据、失败日志和分片统计）。平均每分片 **{W/20:.2f} 场景、{time_sum/20:.6f} s、{bytes_sum/20:.2f} B**。

耗时从单分片解析开始计至场景转换、字段检查、写盘、回读和 summary/mapping 写盘完成；不含安装、下载、传输、模型或后续候选分析。体积为文件逻辑字节数，不是文件系统 block 分配量。每个分片单进程 CPU、nice 19。

'''
text+=table(['分片','场景数','成功','失败','耗时 s','场景 pickle B','全部落盘 B'],[
    [f"{r['shard']:05d}",r['scenarios'],r['converted'],r['failures'],f"{r['elapsed_seconds']:.6f}",f"{r['scenario_pickle_bytes']:,}",f"{r['directory_bytes_after_stats']:,}"] for r in rows])
text+='''

全部分片失败原因均为空（失败数 0）。WOMD **v1.1** 训练集分片数与平均原始分片体积没有本任务的已绑定证据，均记为 **未知**；未登录、未列出训练集，未将 v1.2 的分片信息代入。

| 训练比例 | 分片数 / 平均原始体积 | 转换时间外推 | 转换落盘外推 |
|---|---|---|---|
| 10% | 未知 | 未知 | 未知 |
| 20% | 未知 | 未知 | 未知 |
| 全量 | 未知 | 未知 | 未知 |

## 判读线：只记在线哪一侧

| 线 | 实测值 | 所在侧 |
|---|---|---|
| 转换失败率 >5% | 0/5,954 = 0.0000% | ≤5% 一侧 |
| ID 对接率 95% / 80% | 30,477/30,477 = 100.0000% | ≥95% 一侧；不在 80%–95% 或 <80% 区间 |
| K=14 截断率 20% | 5,051/5,954 = 84.8337% | ≥20% 一侧 |
| 换入侧可用窗口 150 | 2,508 | ≥150 一侧 |

不作投入评价，不执行第二阶段。

## 远端明细、执行边界与交付

逐窗明细留在 241，未取回明细内容。主要文件：

'''
text+=table(['241 路径','字节数','SHA-256'],[[f"`{r['path']}`",f"{r['bytes']:,}",f"`{r['sha256']}`"] for r in details if '/stage0/' in r['path']])
text+='''

各分片 `raw_identity.jsonl` 与空失败日志的路径、大小、SHA 另见 `results_supp01/remote_detail_hashes.json`。`windows.jsonl` 对每个窗口保留 N、上下文占用、L，以及每个上下文 / 截断外对象的原始 Track.id、类型、当前距离 / 排序距离、当前有效标志与历史有效帧数。

- 单代理；只连接 241，不连接 243。没有读或列 nuPlan confirmation/sealed，没有访问种子 1 文件。
- 所有服务器调用通过本任务内 `phase_b/ssh_log.py`，密钥认证、`BatchMode=yes`；每次服务器调用先 `nvidia-smi`，后续工作置空 `CUDA_VISIBLE_DEVICES` 并使用 `nice -n 19`。未修改其他进程，没有 sudo，没有删除已有文件。
- 原有 `unitraj_cu128`、`convert_nuplan` 环境未修改；两套 CL196 环境都保留。没有模型权重、前向、预测误差或与未来真值比较的误差量。
- 原始数据仅在本机与 241 间传输；GitHub / PyPI 访问仅获取公开软件。数据、转换产物和明细位于 `/mnt/evo/thsxw/womd_probe/`；代码、小日志在 `/home/thsxw/cl131/cl196_womd_stage0/`。最终空间检查可用 312,540,553,216 B，高于 50 GB。
- 本机新文件均位于本任务目录。交付报告与汇总结果不含轨迹或逐对象坐标。所有脚本、环境日志、完整 freeze、SSH 请求 / 输出 / rc / SHA 与汇总 JSON 随附；初次导入失败的脚本也保留，实际成功窗口脚本为 v2。
- `SHA256SUMS_CL196.txt` 覆盖最终交付文件，排除清单自身；旧报告的 SHA 再次核对未变。

## 附表 A：完整 L 分布

每个单元格是窗口数；未列出的 L 两种 K 均为 0。各列分母均为 5,954；本表不另计算 K=31 的其他指标。

'''
d14={int(k):v for k,v in c['truncation']['14']['L_distribution'].items()}
d31={int(k):v for k,v in c['truncation']['31']['L_distribution'].items()}
text+=table(['L','K=14 窗口数','K=31 窗口数'],[[n,d14.get(n,0),d31.get(n,0)] for n in sorted(set(d14)|set(d31))])
text+='''

## 附表 B：按当前距离名次的选中分布

名次不含自车；1–14 为上下文，15 起为截断外。当前无效候选采用原生排序距离 `1e10`，并列顺序按实际 NumPy 2.2.6 排序。每个窗口每个名次至多一个对象，所以此表的对象数同时也是相应窗口数；没有该名次的窗口不计入该行。

'''
rank_rows=[]
for row in s['by_rank']:
    side='context' if row['distance_rank']<=14 else 'outside'
    rank_rows.append([row['distance_rank'],'上下文' if side=='context' else '截断外',row['counts'].get(side+'_selected',0),row['counts'].get(side+'_unselected',0)])
text+=table(['距离名次','集合','选中对象 / 窗口数','未选中对象 / 窗口数'],rank_rows)+'\n'
(HERE/'REPORT_CL196_FINAL.md').write_bytes(text.encode('utf-8'))
print('REPORT_CL196_FINAL.md',sha(HERE/'REPORT_CL196_FINAL.md'))
print('Aggregate consistency checks passed.')
