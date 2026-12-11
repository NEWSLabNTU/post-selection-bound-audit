"""Assemble the stop report from aggregate and audit evidence; no data scoring."""
import json,hashlib,datetime
from pathlib import Path
P=Path(__file__).resolve().parent;A=P/'aggregate_results';SEEDS=(20261007,20261008)
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
inp=load(A/'INPUT_SUMMARY.json');audit=load(A/'STOP03_AUDIT.json');storage=load(A/'STORAGE_POLICY.json')
bindings=load(P/'RUNTIME_BINDINGS_SUPP03_GPU0.json')
assert bindings==load(A/'RUNTIME_BINDINGS.json')==audit['runtime_hashes']
assert inp==load(P/'INPUT_SUMMARY_PRE_FORWARD.json')
assert sha(A/'INPUT_SUMMARY.json')==load(A/'DONE_inputs_shared')['summary_sha256']
assert sha(P/'REPORT_CL197_STOP_01.md')=='3e69fc611dc0deafc5c66a693300785d2f4c3caa83bdadca25df9f0521764dba'
assert sha(P/'REPORT_CL197_STOP_02.md')=='2133154763509a6ce300f5a82f66caadff2b90fdacbbc38f8bee05338d96a416'
for name in ['cl197_runtime.py','seed_worker.py','score_and_analyze.py','statistics_core.py']:
    assert sha(P/name)==bindings[name]
verified=[]
for marker in A.glob('DONE_*'):
    for name,want in load(marker).get('artifacts',{}).items():
        if (A/name).is_file():assert sha(A/name)==want;verified.append(name)
gates={s:load(A/('gate_%d.json'%s)) for s in SEEDS}
ledgers={s:load(A/('ledger_%d/SUMMARY.json'%s)) for s in SEEDS}
for s in SEEDS:
    assert gates[s]['windows']==ledgers[s]['windows']==5949
    assert gates[s]['max_trajectory_difference_m']==gates[s]['max_score_difference']==gates[s]['top1_mismatches']==0
    assert ledgers[s]['registered_actions']+ledgers[s]['order_actions']==inp['actions']['per_seed_total']
    assert audit['seeds'][str(s)]['ledger_complete_chunks']==5949
    assert audit['seeds'][str(s)]['score_complete_chunks']==0
assert not audit['controller']['is_this_controller'] and not any(x['is_this_worker'] for x in audit['processes'])
truth=load(A/'WOMD_TRUTH_ACCESS_20261007.jsonl')
assert truth['window_index']==0
assert datetime.datetime.fromisoformat(truth['time'])>datetime.datetime.fromisoformat(load(A/'DONE_all_ledger_shared')['time'])
validation=dict(runtime_hashes_match=True,local_pre_forward_summary_match=True,
    downloaded_done_artifacts_verified=verified,ledger_actions_match=True,all_task_processes_exited=True,
    truth_access_after_both_ledger_done=True,original_stop_report_hashes_unchanged=True)
with (P/'VALIDATION_STOP03.json').open('x',encoding='utf-8') as f:json.dump(validation,f,indent=2)

text='''# CL197 停止报告 03：评分包装器掩码接口

2026-11-15（Asia/Taipei）。状态：**已停止，第二阶段未完成**。两颗种子的四项不读标签核对和完整账本均完成；种子20261007的首个评分窗口在常速度评分调用处失败。完整评分块0，统计未启动。种子20261008评分未启动。

## 1. 停止位置与边界

- 工作进程于02:32:08.797457写入 `STOP_worker_20261007`，原因 `scoring mask: expected binary mask with exactly 30 frames`。
- 总控于02:32:13.078642写入 `STOP_controller_shared`，原因 `STOP: seed 20261007 stage score exited rc=1`。03:06:42只读核对时，本任务总控和全部工作进程均已退出。
- 原始错误栈位于 `aggregate_results/STOP03_SCORE_TRACEBACK.txt`。错误从包装器 `score_and_analyze.py:59` 的 `ES.ade(..., mask)` 进入原 `ego_scorer.py:96 → 89 → 61`。原生配置 future_len=60；包装器把原生未来掩码直接交给要求恰好30帧的底层函数。不是某窗口缺少评分帧的证据。
- 原 `SC.score_window` 与 `cl152_desc.window_row` 自行取前30帧；包装器的常速度调用遗漏了该接口适配。其下一行顺序对照的 `ES.multimodal_metrics(..., mask)` 也有同样遗漏，运行尚未到达该行。责任在本任务新增包装器；原评分器没有被修改。
- 首窗的普通动作分数及CL152描述量已经在工作进程内存中计算，随后在常速度评分处抛错，未写出该窗评分记录。不能表述为“任何预测误差均未计算”。本机会话未查看或导出这些数值，也未据其作选择。
- 按主派发第4节及补充01的失败即停规则，保留STOP标记、全部账本、代码、日志。未修补运行代码、未重跑前向、未续跑评分。

## 2. 输入与不读标签核对

最终窗口数 **5,954 − 5 = 5,949**；有标注 **5,927**，无标注22。原窗口序号保留，5个排除窗口不进入第二阶段分母、标注对照或重抽。

5个排除均属于补充03唯一允许的空掩码IndexError：绑定 `common_utils.py` 第197行的列表推导式，消息 `index 0 is out of bounds for axis 0 with size 0`，位于find_true_segments调用栈。5≤59，未触发排除上限。逐条序号、类型、消息、位置留在241的 `stage1/EXCLUDED_INPUT_WINDOWS.jsonl`，SHA-256 `30f566067d45a02d0356617d875b88dbc293177c71270de96421880cb6aee43d`；本机仅回收分组计数，没有逐窗数据产物。

绑定 `base_dataset.py`（SHA `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3`）的上游批量入口第124–129行在try内执行preprocess、process和postprocess，第131行原文 `except Exception as e:`，第135行原文 `if output is None: continue`。其对单场景失败跳过的行为与本次排除方向一致；本次只捕获补充03指定的窄异常，未沿用上游全部异常跳过。

| 核对 | 结果 |
|---|---:|
| S0与原生输出及collate张量逐位一致 | 5,949/5,949 |
| Track.id与槽位对应一致 | 5,949/5,949 |
| 删除后写回原槽位，逐位复原 | 78,996/78,996次 |
| 种子20261007重复前向 | 5,949窗口；xy最大差0 m；分数最大差0；Top-1不一致0 |
| 种子20261008重复前向 | 5,949窗口；xy最大差0 m；分数最大差0；Top-1不一致0 |

历史有效帧数三分位切点为20、21，在前向前固定。输入续跑于00:32:07开始，00:41:40完成，运行573.562017秒；保留原484个完成块，从原始零起始序号484继续。输入断点续跑1次；前向断点续跑0次。

## 3. 动作、用时与GPU

| 每颗种子的动作 | 数量 |
|---|---:|
| 原生 | 5,949 |
| 删除 | 78,996 |
| 替换 | 2,323,622 |
| 顺序对照 | 78,996 |
| 合计 | 2,487,563 |

两颗合计 **4,975,126** 个账本动作。重复前向门另执行23,796个S0样本，不计入上述账本动作数。前向前已在RUN_STATE及会话中报告总数与历史速度估算：每颗前向2232.282179秒、评分434.864947秒，非本次实测。

| 实测 | 20261007 | 20261008 |
|---|---:|---:|
'''
for label,vals in [
    ('重复前向门用时（秒）',[load(A/('DONE_gate_%d'%s))['elapsed_s'] for s in SEEDS]),
    ('账本窗口数',[ledgers[s]['windows'] for s in SEEDS]),
    ('账本前向与身份检查用时（秒）',[ledgers[s]['forward_and_identity_seconds'] for s in SEEDS]),
    ('账本阶段总用时（秒）',[ledgers[s]['elapsed_s'] for s in SEEDS]),
    ('跳过的已完成块',[ledgers[s]['skipped_completed_chunks'] for s in SEEDS])]:
    text+='| '+label+' | '+' | '.join('%.9f'%v if isinstance(v,float) else str(v) for v in vals)+' |\n'
text+='''
两颗均为RTX5090 GPU0，按阶段依次运行20261007、20261008；批大小上限128，不跨窗口；highest、确定性算法、CUBLAS_WORKSPACE_CONFIG=:4096:8。gate阶段与ledger阶段分别重载同一权重，不重算已完成阶段。用户允许按空闲情况安排；00:52时GPU1剩余约5GiB不足8GiB，因此选GPU0串行。

| 种子/阶段 | PID | 启动时间（+08:00） | 启动时空闲MiB | 同卡计算进程PID/占用MiB |
|---|---:|---|---:|---|
'''
for stage in ['gate','ledger']:
    for s in SEEDS:
        launch=load(A/('LAUNCH_%d_%s.json'%(s,stage)))
        peers='；'.join('/'.join(x.strip() for x in line.split(',')[1:]) for line in launch['same_gpu_processes'])
        text+=f"| {s}/{stage} | {launch['pid']} | {launch['time']} | {launch['free_mib']} | {peers} |\n"
text+='''
种子20261007账本DONE时间01:53:12.677771，20261008为02:31:58.868635；总控02:32:02.909974确认两份账本均完成，随后02:32:03.025578启动种子20261007评分PID3929778。未发生OOM。没有操作其他人的进程。

## 4. 磁盘与保存格式

补充03继续前，stage1占用370,839,552B，484窗口缓存占用370,663,424B，平均765,833.520661B/窗口，按5,954外推4,559,772,782.016529B。此前60,018,941,952B的空闲下降中，本任务当时全部占用仅370,839,552B；其余下降没有归因于本任务。完整预检见 `DISK_PREFLIGHT_SUPP03.json`。

实际前向启动前空闲274,097,516,544B；按最终动作数估算两份完整账本36,631,852,738B，另留10,000,000,000B评分/统计空间，预测余量227,465,663,806B。选择原full格式，保存6模态60帧5参数、模态分数与动作身份；未降为xy30，未删除缓存。

停止后03:06:42，stage1实际占用41,259,225,088B，/mnt/evo剩余278,989,881,344B。磁盘未触发50GB停止线。

## 5. 取用真值与产物状态

输入阶段含未来字段文件反序列化 **485 + 5,470 = 5,955次**；首次485次为事后补记，后续5,470次有按进程的启动与结束记录。均在反序列化后立即清除未来帧，按补充03不计为评分取用。

评分取用未来真值 **1次**（种子20261007，02:32:03.339948，原始窗口序号0）；种子20261008为0次。该次读取在两份账本完成之后，访问记录在读取前写入并fsync。累计含未来字段场景文件反序列化 **5,956次**（输入5,955，评分1）。原始记录已按字节抄入 `WOMD_TRUTH_ACCESS_LOG.md`，并另存于 `aggregate_results/`；停止报告02的原披露不变。

| 产物 | 20261007 | 20261008 |
|---|---:|---:|
| 完整账本窗口块 | 5,949 | 5,949 |
| 完整评分窗口块 | 0 | 0 |
| 评分真值访问记录 | 1 | 0 |
| 统计完成 | 否 | 否 |

域外诊断、E、H、H/E、Hdel、W、可加性R²、U1与D、换入/换出匹配主量及区间均 **未形成可报告聚合结果**。两颗种子都不能标为“通过”或“未通过”域外诊断；本次为评分实现停止，不是域外诊断不通过。

规则第4节的误差类判读线均待评分完成，当前不作落点。第一阶段原有事实未改变：K14截断率5,051/5,954=84.8337%，处于≥20%侧；场景/ID映射问题已在第一阶段解决。第二阶段实现问题当前未解决；不据此作训练投入或标注信号判断。

## 6. 待审接口补丁与停止状态

`PROPOSED_SCORE_MASK_FIX_STOP03.patch` **仅为未应用、未部署的待审补丁**：取得原生gt/mask后定义 `m30=np.asarray(mask)[:30]`，只把常速度ES.ade与顺序对照ES.multimodal_metrics两处直接调用改为传m30。对应原场景帧21–50；不改变原评分器、常速度预测器、任何数值定义或输入账本。

本机两项合成接口检查复现60帧掩码异常，并验证30帧掩码只评分前30帧；见 `TEST_SCORE_MASK_CONTRACT_STOP03.log`。这些检查没有打开WOMD数据、没有运行模型。原九项包装检查覆盖原SC.score_window的full/xy30评分一致性，未覆盖这两处包装器直接调用，因此未捕获本次缺陷。

当前运行代码的SHA仍与部署时完全一致。任何继续须另行明确授权：复用已完成账本，保留本次STOP及访问记录，只修正评分接口；首窗未落盘的部分评分若需重做，须明确包括在续跑范围内。当前未重做该窗、未移走STOP、未启动后续工作。

## 7. 审计与交付

运行包绑定 `RUNTIME_BINDINGS_SUPP03_GPU0.json` 与停止时远端10个源文件SHA全部一致；本机前向前输入摘要与回收摘要一致；本机回收的DONE所引用gate和ledger SUMMARY的SHA全部核对通过。两颗账本索引/HEADER的SHA保留在DONE标记中，逐动作块未外传，也未在停止后再读其数值。核对摘要见 `VALIDATION_STOP03.json`。

所有241操作经phase_b/ssh_log.py并先执行nvidia-smi。用户将查询频率更新为启动初期10分钟、稳定后1小时：00:53启动，01:03、02:03查询；03:04 SSH超时，按补充01仅作一次rasdial NEWSLAB442重连，成功后03:05完成同次查询并发现停止。服务器在此前02:32已自行停止；VPN未引发实验重启。随后只回收聚合/审计证据，未打开场景真值。

主派发、补充01–03、原停止报告01/02、代码、未应用补丁、测试日志、访问日志、聚合审计证据及本报告列入 `SHA256SUMS_CL197.txt`。未生成成功终报REPORT_CL197.md。
'''
with (P/'REPORT_CL197_STOP_03.md').open('x',encoding='utf-8',newline='\n') as f:f.write(text)

with (P/'WOMD_TRUTH_ACCESS_LOG.md').open('ab') as f:
    f.write(('\n\n## 停止报告03的原始记录（2026-11-15）\n\n'
             '输入反序列化累计5,955次；评分取用1次，累计含未来字段场景反序列化5,956次。完整评分块0。以下服务器日志按原字节嵌入；历史披露不变。\n').encode('utf-8'))
    for name in ['INPUT_PROCESS_ACCESS.jsonl','WOMD_TRUTH_ACCESS_20261007.jsonl']:
        f.write(('\n### '+name+'\n\nSHA-256：`'+sha(A/name)+'`。\n\n```jsonl\n').encode('utf-8'))
        f.write((A/name).read_bytes());f.write(b'```\n')
with (P/'WRAPPER_BINDING.md').open('a',encoding='utf-8') as f:
    f.write('\n最终状态（停止报告03）：两颗gate与ledger均完成；首颗评分于02:32在CV直接调用的60帧掩码接口失败；order直接调用也遗漏30帧截取。当前运行源文件未改，待审补丁未应用。输入5955次反序列化、评分取用1次、完整评分块0。全部任务进程退出，详见REPORT_CL197_STOP_03.md与aggregate_results。\n')
print('Stop03 report and immutable-log appendix written; validation passed.')
