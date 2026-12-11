# -*- coding: utf-8 -*-
import collections,hashlib,json,math,pathlib
P=pathlib.Path(__file__).resolve().parent
A=P/'aggregate_reads/0005_10.4.42.241'
def read(n): return json.loads((A/n).read_text(encoding='utf-8'))
r=read('pilot_result.json'); c=read('converted/00008/conversion_stats.json'); s=read('storage.json'); raw=read('raw_verification.json')
audit=read('config_audit.json'); final=json.loads((P/'final_audit.json').read_text(encoding='utf-8'))
assert r['status']=='PASS' and read('pipeline_exit.json')['exit_code']==0 and raw['status']=='PASS'
assert r['preprocess_skipped']/r['scenarios']<=.01
assert r['identity_membership_match'] and r['native_shuffle_order_match'] and r['writer_order_preserved']
assert len(audit['formal_values_differences'])==7 and len(audit['resolved_differences'])==5
assert final['task_pid_check']=='' and final['task_pid_ps_rc']==1
free=final['free_bytes']; reserve=100000000000; usable=free-reserve
pilot_product=s['converted_total_bytes']+s['cache_total_bytes']
total=100*pilot_product; temp=s['pilot_total_logical_bytes']; deficit=total+temp-usable
samples=100*r['samples']; steps=math.ceil(samples/128)
est=dict(pilot_scenarios=r['scenarios'],pilot_samples=r['samples'],samples_per_scene=r['samples_per_scene'],cache_bytes_per_sample=r['cache_bytes_per_sample'],projected_scenarios=100*r['scenarios'],projected_samples=samples,projected_cache_bytes=100*r['cache_bytes'],projected_converted_bytes=100*s['converted_total_bytes'],projected_total_bytes=total,measured_native_work_bytes=s['native_work_bytes'],measured_runtime_bytes=s['runtime_bytes'],conservative_temporary_allowance_bytes=temp,free_bytes=free,free_snapshot='2026-11-15T11:43:57+08:00',reserve_bytes=reserve,usable_after_reserve_bytes=usable,deficit_without_temporary_bytes=total-usable,deficit_with_conservative_temporary_bytes=deficit,fits=total+temp<=usable,steps_per_epoch=steps,epochs=100,seconds_per_step_assumed=.39,estimated_training_seconds_per_seed=steps*100*.39,estimated_processing_seconds=100*(r['conversion_seconds']+r['native_write_seconds']))
(P/'extrapolation.json').write_text(json.dumps(est,indent=2),encoding='utf-8')
bindings=json.loads((P/'local_bindings.json').read_text(encoding='utf-8'))
binding_table='\n'.join('| '+x['path'].split('/')[-1]+' | `'+x['actual']+'` | '+('一致' if x.get('match') else '未提供预期值，记录实测')+' |' for x in bindings)
exceptions=collections.Counter((x['type'],x['message'],x['location'][-1]['file'].split('/')[-1],x['location'][-1]['line']) for x in r['exception_details'])
exception_table='\n'.join('| %s | `%s` | `%s:%s` | %d |'%(k[0],k[1],k[2],k[3],v) for k,v in exceptions.items())
text=f'''# CL206 单训练分片实测报告

单分片 DATA pilot 完成，原始校验、原生缓存和 rev11 数据集核对通过；**100 分片按当前空间放不下**。全程 CPU，没有训练、优化器、训练步、评估数据读取或全量处理。任务于 2026-11-15 11:33:55 +08:00 结束，退出码 0；11:43:57 核对原始校验与 pilot 两个任务 PID 均已退出。

| 核心量 | 实测 / 外推 |
|---|---:|
| 原始 / 转换成功场景 | {r['scenarios']:,} / {r['converted']:,} |
| 转换失败 | 0 |
| 原生预处理跳过 | {r['preprocess_skipped']} / {r['scenarios']} = {100*r['preprocess_skipped']/r['scenarios']:.6f}% |
| 成功预处理场景 / 零目标成功场景 | {r['successful_scenes']} / {r['zero_target_scenes']} |
| 样本 | {r['samples']:,} |
| 每原始场景样本 | {r['samples_per_scene']:.9f} |
| 每成功预处理场景样本 | {r['samples']/r['successful_scenes']:.9f} |
| 每样本缓存字节（H5 + file_list） | {r['cache_bytes_per_sample']:,.6f} B |
| 100 分片转换数据 + 缓存，估计 | {total:,} B（{total/1e9:.6f} GB） |
| `/mnt/evo` 可用，11:43:57 快照 | {free:,} B（{free/1e9:.6f} GB） |
| 留出 100 GB 后可用于新增处理 | {usable:,} B |
| 加保守临时余量后的缺口 | {deficit:,} B（{deficit/1e9:.6f} GB） |

全部 GB 为十进制；缓存每样本字节包括 `0.h5` 与 `file_list.pkl`，不含转换场景。

## 1. 绑定和原始完整性

| 本地依据 | SHA-256 | 核对 |
|---|---|---|
{binding_table}

- 241 原始清单 SHA：`a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c`，与 brief 一致；先核清单 SHA，再执行 `sha256sum -c`，**100/100 OK**，文件名与固定清单一一对应，耗时 {raw['elapsed_seconds']:.6f} s。100 个原始分片合计 {raw['raw_total_bytes']:,} B，已在磁盘现有占用中，不重复加入新增空间预算。
- nuPlan 正式配置 `/home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008/configs/formal-s20261008-v1.json`：`27b0ff96ce106289c77d9bd3433bc6f5c7142ae6538a5293e74cecc1c73d8791`，一致。
- 同部署目录 `train_entry.py` rev11：`a93c60108867f9b2309cca907f1f9205826f9a92f055a42a175f978b16f71592`，与正式配置的 `entry_code_sha256`、CL117 rev11 本地源文件一致。运行前逐一核验该配置绑定的入口辅助文件和 UniTraj 源文件，全部通过。
- `base_dataset.py`：`c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3`；`common_utils.py`：`f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a`。
- CL76 `run_full_autobot_h5.py` 部署同字节副本 `/home/thsxw/cl133/code/run_full_autobot_h5.py`：`e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f`；其 `W.native_write` 所在 `/home/thsxw/cl133/E/run_dynamic_autobot_sample.py`：`74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c`。CL76 的 `load_writer` 逐个核验 E 包辅助文件 SHA。

证据：`local_bindings.json`、`phase_b/ssh_log/0001_10.4.42.241/`、`0003_10.4.42.241/`、`aggregate_reads/0005_10.4.42.241/`、`final_audit.json`。本地 aggregate 文件是格式化 JSON 回读；远端原字节 SHA 单独保存在 `remote_aggregate_sha256.json`，不将二者误称为同字节副本。

## 2. 转换和原生写出

只转换 `training.tfrecord-00008-of-01000`，原始大小 {c['raw_bytes']:,} B。使用 CL196 的 `/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python`；ScenarioNet 安装元数据提交为 `d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170`，转换调用仍为 `preprocess_waymo_scenarios([raw], 0)` 和 `convert_waymo_scenario(scenario, 'v1.1')`。

唯一转换语义差别在 `convert_training_pilot.py:72`：在 `.to_dict()` 和保存之前加 `SD.update_summaries(converted)`。这与该 ScenarioNet 标准 `converter/utils.py:228–241` 一致，生成 `object_summary` / `number_summary` 供冻结的 `trajectory_filter` 读取。输入输出路径、单分片范围、写域审计与停止控制的改动另见 `DIFF_CL196_to_CL206_converter.diff`；没有改变转换参数。

写出使用 CL76 原有 `load_writer`、`Quota`、`BoundedFile` 和 `W.native_write`（本地调用点 `write_native_pilot.py:59`），再按 CL76 相同写法持久化 `file_list.pkl`。写出函数和原生 `BaseDataset.process_data_chunk` 均未改写。`W.CONFIG` 作为输入，设为 rev11 正式配置解析后的 WOMD 数据路径版本；history/future、地图、车辆类型、目标过滤、最大 agents 等预处理参数逐项与冻结 CL76 参数一致。直接调用原生预处理和记录写出，没有执行 CL76 主驱动、supervisor、账本会话或守护进程。

窗口 `starting_frame=0`，历史 21、未来 60、间隔 1，目标为所有通过原生过滤的车辆，`only_train_on_ego=False`、`max_num_agents=15`。原始场景 91 帧，模型窗口使用第 0–80 帧；标准 summaries 按转换器定义生成。

单场景异常保持原生 try/except 跳过行为，用 `sys.settrace` 观察原生异常处理行和成功计数，不改变预处理结果。静态校验将观察位置绑定为 124/132/135 行；原始代码 SHA 不变。

| 异常 | 消息 | 最深位置 | 场景数 |
|---|---|---|---:|
{exception_table}

TypeError 调用链为 `process_data_chunk:129 → postprocess:465 → get_kalman_difficulty:349`；IndexError 为 `process_data_chunk:127 → process:415 → get_map_data:756 → find_true_segments:197`。4/472 = {100*4/472:.6f}% ≤ 1%，所以没有触发该停止条件。未修补或重跑这些场景。

## 3. 配置差异与读取核对

逐键递归值比较的完整 before/after 在 `aggregate_reads/0005_10.4.42.241/config_audit.json`。以下是全部 7 个顶层正式配置值差异，其余值（包括种子 20261008）相同；根列表中的路径、计数与产物绑定是训练数据根描述的一部分。

| 字段 | nuPlan → pilot | 登记稿允许类别 |
|---|---|---|
| `train_roots` | 20 个 nuPlan 根 → `training-00008` 一个 WOMD 根；`max_data_num` 10^9 ≥ 1801；`starting_frame` 为 0；完成后绑定本根样本数与 H5 SHA | 训练数据根、容量、starting_frame |
| `cache_path` | `/mnt/evo/thsxw/unitraj_av2_v1/data` → `/mnt/evo/thsxw/womd_train/pilot/cache` | 数据路径 |
| `h5_path_map` | nuPlan 的 disk1→evo 前缀映射 → `None` | 数据路径适配，详见下文 |
| `exp_name` | `cl125-formal-s20261008-v1` → `cl206-training-00008-pilot` | 运行身份 |
| `run_identity` | `formal-s20261008-v1` → `cl206-training-00008-pilot` | 运行身份 |
| `output_dir` | 原正式训练输出 → `pilot/output` | 输出目录 |
| `write_domain` | 原正式训练写域 → `/mnt/evo/thsxw/womd_train/pilot` | 输出目录 |

原生解析配置恰有 5 个差异：`exp_name`、`train_data_path`、`cache_path`、`max_data_num`、`starting_frame`（20 个 0 变为 1 个 0）。除上述数据路径 / 登记允许项外无参数变化。`use_cache=True` 保持正式配置原值；写出阶段直接调用原生 chunk 方法，不走构造器的缓存读取分支。

数据根实际位于 `/mnt/evo/thsxw/womd_train/pilot/cache/womd/training-00008/`。配置中的 train_data_path 尾部 `training-00008/womd` 按原生 `cache_path/dataset_name/phase` 规则定位此缓存，构造器只读 `file_list.pkl`，不读取该布局描述路径中的转换文件。

**路径映射明确处理：**新 H5 就在 241 的最终 pilot 根写出，`file_list.pkl` 中已经是该根的绝对路径，不存在 nuPlan 旧主机 `/mnt/disk1` 前缀。调用的仍是 rev11 原函数 `entry_samples.map_h5_paths`，传 `None` 使用它已有的“无需搬迁”分支；没有照搬只适用于 nuPlan 的前缀值，也没有改写 file_list 中的路径。这是数据根路径适配，不是修改 reader 逻辑。

调用 `train_entry.load_autobot_route` 返回的原生 `build_dataset(cfg, val=False)`，未实例化模型或优化器。核对结果：

- 数据集、file_list、H5 键集合均为 **1801**；逐项 H5 路径相同。
- 保留 rev11 的 `get_data_list` 原生洗牌（`base_dataset.py:528`），用相同 NumPy 状态对 file_list 项重现该洗牌，**1801 项顺序完全一致**。读取顺序不是 file_list 的插入顺序；没有把二者错误当成应当逐项相同。洗牌仅 1 次，长度 1801，trace 核验通过。
- H5 不按训练顺序重排；原 file_list 在读取前后 SHA 不变。
- 写出身份清单 SHA：`{r['writer_identity_manifest_sha256']}`；rev11 读取顺序身份清单 SHA：`{r['identity_manifest_sha256']}`。清单留在远端 pilot 内，交付仅带计数和 SHA。
- H5 SHA：`{r['h5_sha256']}`；file_list SHA：`{r['file_list_sha256']}`。

这些配置是数据 pilot 的核对记录，不是已冻结或获准开训的正式运行配置。

## 4. 实测体积和耗时

| 项 | 实测 |
|---|---:|
| `0.h5` | {r['h5_bytes']:,} B |
| `file_list.pkl` | {r['file_list_bytes']:,} B |
| 原生缓存合计 | {r['cache_bytes']:,} B |
| 转换场景 pickle 合计 | {c['scenario_pickle_bytes']:,} B |
| 完整转换目录（含 summaries、mapping、审计、stats） | {s['converted_total_bytes']:,} B |
| 转换目录 + 缓存 | {pilot_product:,} B |
| 原生 writer 临时 `tmp/0.pkl` | {s['native_work_bytes']:,} B |
| runtime 缓存目录 | {s['runtime_bytes']:,} B |
| pilot 其他文件合计（含代码、日志、配置、临时目录） | {s['other_pilot_bytes']:,} B |
| 原始 100 分片校验 | {raw['elapsed_seconds']:.6f} s |
| 单分片转换 | {r['conversion_seconds']:.6f} s |
| 单分片原生写出及 file_list 持久化 | {r['native_write_seconds']:.6f} s |
| 只读构建、身份顺序 / H5 键检查 | {r['reader_seconds']:.6f} s |
| writer 脚本整体（含导入、绑定与 H5 哈希） | {r['writer_total_seconds']:.6f} s |

转换脚本内部 `output_bytes` 为 {c['output_bytes']:,} B，在写 `conversion_stats.json` 之前统计；外推使用完成后目录实测 {s['converted_total_bytes']:,} B，包含该文件。读取核对只构建数据集、检查身份与键，没有扫描所有张量值，故其耗时不代表完整数据训练读取吞吐。

## 5. 100 分片外推及空间判断

均为**单个 pilot 直接乘 100 的估计**，未测分片间方差，不保证其余 99 分片也低于 1% 跳过上限。时间基于本次单进程 CPU 串行写出，未假设并行加速。

| 外推项 | 估计 |
|---|---:|
| 场景 / 样本 | {100*r['scenarios']:,} / {samples:,} |
| 缓存 | {100*r['cache_bytes']:,} B |
| 转换目录 | {100*s['converted_total_bytes']:,} B |
| 二者合计 | {total:,} B |
| 转换总时间 | {100*r['conversion_seconds']:.3f} s（{100*r['conversion_seconds']/60:.3f} min） |
| 写缓存总时间 | {100*r['native_write_seconds']:.3f} s（{100*r['native_write_seconds']/60:.3f} min） |
| 转换 + 写缓存 | {est['estimated_processing_seconds']:.3f} s（{est['estimated_processing_seconds']/3600:.3f} h） |
| 每 epoch，batch 128，drop_last=False | ceil({samples}/128) = {steps:,} 步 |
| 每颗种子，100 epochs，0.39 s/步 | {est['estimated_training_seconds_per_seed']:,.1f} s（{est['estimated_training_seconds_per_seed']/3600:.3f} h） |

0.39 s/步仅借用 CL129 的 nuPlan 实测参考，不是 WOMD 实测训练速度；未包含训练启动、checkpoint、epoch 切换，也未校正并行竞争与负载变化。

`df -B1 /mnt/evo`，2026-11-15 11:43:57 +08:00：

```text
Filesystem         1B-blocks          Used    Available Use% Mounted on
/dev/nvme1n1p1 1967846068224 1791632838656 156192477184  92% /mnt/evo
```

给他人留出 100,000,000,000 B 后，可用 {usable:,} B。原生 writer 直接写最终 H5，没有额外整文件副本；实测临时文件 {s['native_work_bytes']:,} B，runtime 缓存 {s['runtime_bytes']:,} B。为避免将极小的单次临时文件视为全量运行的确定上限，本报告另取**完整单 pilot 占用 {temp:,} B**作为保守临时余量（含一个额外分片的转换与缓存及杂项；这不是实测临时峰值）。

预算比较：{total:,} + {temp:,} = {total+temp:,} B > {usable:,} B，**放不下，缺口 {deficit:,} B**。即使临时占用计为 0，仍缺 {total-usable:,} B，结论不依赖临时余量的选取。剩余空间快照已扣掉保留的 pilot，本比较按 brief 将完整 100 分片估计与该剩余相比较，略为保守；现有原始分片不重复计入，亦未假设删除任何原始 / 转换 / nuPlan 数据。

## 6. 执行边界与交付

远端新写入仅在 `/mnt/evo/thsxw/womd_train/pilot/`。每次 SSH 第一条命令均为 `nvidia-smi`，密钥与 BatchMode；原始校验、pilot 通过 `setsid nohup nice -n 19` 脱离会话。首次进度轮询约 10 分钟，11:42 的读取发现已完成；后续为交付哈希、退出和依赖源码核对，没有训练轮询或全量任务。VPN 未重连，无 sudo、删除、其他进程干预。

全程 `CUDA_VISIBLE_DEVICES=''`；冻结 `remove_outliers=False`，`base_dataset.py:443` 的 CUDA 分支未执行。未用 GPU；`devices=[0]` 等训练参数原样保留但未构建 Trainer。临时目录和导入缓存均定向 pilot；沿用已审阅的 CL133 写域 / 网络审计钩子。转换和 reader 导入各记录一次被阻止的本地 IPv6 `socket.bind(::1,0)`，依赖自行捕获后继续；读取的 urllib3 `_has_ipv6` 源码（`ipv6_probe_source.json`）包含相应 bind 和捕获分支。无越域写拒绝、无网络连接成功记录，无需更改依赖或放宽审计。

交付含本报告、`extrapolation.json`、转换 / 配置 / writer / 启动 / 核验脚本、源文件只读回读、聚合证据和 `SHA256SUMS_CL206.txt`。没有取回场景 pickle、轨迹、坐标、逐对象明细、样本身份清单或 H5。远端产品保留，没有开始其余 99 分片的转换、缓存或任何训练。
'''
(P/'REPORT_CL206.md').write_text(text,encoding='utf-8')
print(json.dumps(est,indent=2))
print('REPORT_SHA256',hashlib.sha256((P/'REPORT_CL206.md').read_bytes()).hexdigest())
