"""Prepare the truthful partial-delivery body from saved evidence; no server call."""
from pathlib import Path
import hashlib,json,re
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def link(p):return '['+p.name+']('+p.as_posix()+')'
v=json.loads((R/'STAGE2_FINAL_LOCAL_EVIDENCE.json').read_bytes());p12=v['P12_P9'];p13=v['P13']
formal=Path(v['formal_log']['path']);text=formal.read_text(encoding='utf-8-sig');numbers=list(re.finditer(r'^##\s*第\s*(\d+)\s*条.*$',text,re.M));tail=text[numbers[-1].end():];levels={}
for m in re.finditer(r'^(#+)\s+',tail,re.M):levels[len(m[1])]=levels.get(len(m[1]),0)+1
facts=dict(formal_sha256=sha(formal),last_number=int(numbers[-1][1]),all_heading_levels_after_last_number=levels,total_unnumbered_headings_after_last_number=sum(levels.values()),scope='headings after last numbered entry; no heading text or access contents returned')
with (R/'FORMAL_TAIL_HEADING_FACTS.json').open('x',encoding='utf-8') as f:json.dump(facts,f,indent=2)
table='| 种子 | 幅度序号 | 窗口 | 动作行 | 本组查询秒数 | 来源 |\n|---|---|---:|---:|---:|---|\n'
for i,row in enumerate(p12['P12']):table+='| '+row['seed']+' | '+str(row['amplitude_index'])+' | '+str(row['windows'])+' | '+str(row['actions'])+' | '+format(row['seconds'],'.3f')+' | '+('VPN 前保留' if i<5 else 'VPN 后补齐')+' |\n'
p9table='| p 表 | 侧 | 种子/文件 | 历史记录 SHA | 绑定 SHA | 相等 |\n|---|---|---|---|---|---|\n'
for group in p12['P9']:
    for row in group['comparisons']:p9table+='| '+row['pair']+' | '+row['side']+' | '+row['seed']+'/'+row['column']+' | `'+row['recorded_sha256']+'` | `'+row['bound_sha256']+'` | '+str(row['equal'])+' |\n'
latency='| 远端既有运行 | generation | request.at → started 秒（代理量） | 桌面观测上界秒 | 历史负载 |\n|---|---:|---:|---|---|\n'
for row in p13['launches']:
    upper=[r['conservative_upper_bound_seconds'] for r in row['desktop_observation_bounds']]
    latency+='| `'+row['run']+'` | '+str(row['generation'])+' | '+str(row['server_request_at_to_started_seconds'])+' | '+(str(upper) if upper else '未取得')+' | 所读 launch/request/controller 记录未记 |\n'
design=B/'DESIGN_CL286_REVISION_09_FULL_SEQUENCE_CL540.md';draft=B/'RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md';snapshot=C/'SOURCE_REVIEW_CANDIDATE_REV09_R1.json'
body='''# CL286 修订 09／CL540 第二批：部分完成，P2 工具重试停止

写前读钟：{STAMP}（UTC+08:00）。本报告不是全部补证通过、不是发行批准。

## 结论与待裁定

P14 设计已完成；P12 六组与 P9 十二项摘要比较已完成；P13 已提取既有记录并只读记录当前负载。P2 因我的测试工具连续两次出错而未完成；P3、P5、P6、P7 尚未运行。修订 09 r1 发行草稿已保存，P8 版本留存步骤写入草稿，未执行。

第一次 P2 错误是审计钩子对 Windows `nul` 调用 `Path.resolve()`，在 SSH 子进程创建前抛出 WinError 87。原始诊断证明 `os.open('nul', O_RDWR)` 可以打开该设备，但 `Path('nul').resolve()` 报错。按适用说明 02 第 2 版 B 节另存修正脚本，并计划在新目录只重试一次。

第二次仍是我的工具错误：新 `run_p2_r1.py` 漏改 `save('p2.before.json', ...)`（第 8 行；finally 的 `p2.after.json` 也仍是旧名）。独占创建 `open('x')` 因已有文件报 `FileExistsError`，退出码 1；尚未进入任何 SSH 命令，未覆盖旧记录。这不是候选行为不符，不能把 P2 写成通过。

停止依据：`cl534_server_first_and_three_rulings/NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md` C 节：“同一项修正后第二次仍不符。”不删除旧文件、不将第二次失败改称未发生、不再自行第三次运行。

**请审查方裁定是否允许再另存一版，仅修正重试记录命名及配套全新夹具根，再运行 P2。** 仍须保留两次原始输出，P2 的编号、逐字节复核、两个反例及所有科学预期不变；P12/P9/P13 不重跑。未获该裁定前，P3/P5/P6/P7 保持未运行。

用户在 VPN 断线后明确指示“不要停止，刚才是vpn重连了”；该指示已经用于恢复只读核对，未用于放宽本次不同原因的工具失败纪律。历史 `STOP_CL540_STAGE2.json` 是 VPN 当时的暂存记录，随后被用户继续指示取代；本报告的当前停止原因是 P2 工具重试的文件名冲突。

第一批 CL540 2.1/2.2 已交付，报告 SHA-256 `18ec3357a1fba0b98590072ee2e3840ff56811c0998654b4b4a82591a8218446`。本批没有修改其文件或候选。最后本机只读复核：新候选 18 个文件与第一批摘要清单逐项一致。

## P14：只交设计

'''
body+=link(design)+'；SHA-256 `'+sha(design)+'`。\n\n'
body+='''设计包括三个 A 角色全规模逐次收益写成；对每个切片重算 P、mean、worst、P32 并与约简结果逐窗相等，包含非空 P32；四种写入故障（ENOSPC、MemoryError、原子发布失败、容量不足）各一例；三颗种子的原账本表、三张 p 表、T1 与支持集合使用合成相容值；桌面真值分支使用正式日志逐字节副本。列明外部注入与不会经过的生产行。

计划分 N、F1、F2 三个完整合成序列，并合并部分 P2/P3 覆盖。由已保存全规模 h 实测拆项估算，总基线约 25.66 小时，规划窗口 36–60 小时；不由七窗夹具外推。磁盘按完整序列、原始收益公式与保留审计估计额外 20–50 GB。与 CL308/CL417 共用 CPU、RAM、/home 与 /evo I/O；一线程、nice 19、best-effort 7、串行、训练优先与 30 分钟规则不改。生产 1 TB／桌面 80 GB 容量线不改。

**未启动全规模演练。** P14 设计交付后停在设计，不能据本报告把三组必需全规模验证记作 3/3。

## P12 与 P9：已完成的范围

'''
body+=table+'\n'
body+='P12 总计 '+str(p12['action_rows'])+' 动作行、'+str(p12['window_rows'])+' 窗口行：动作四列 '+str(p12['action_key_fields'])+' 字段；窗口四个元数据列 '+str(p12['window_metadata_fields'])+' 字段，另核对窗口 ID 与顺序。比较窗口数、动作键序列、元数据、尾部无多余行；各组完成输出均 passed。\n\n'
body+='''动作列为 `(window_id,a_type,o_slot,i_id)`；窗口元数据为 `vehicle_day,recording_id,L_w,n_occ`。CSV 行经过语法解析，但未选取、数值化、散列或输出分数列；投影摘要不包含分数。预测 NPZ 只读取动作类型、槽位、候选索引及 side_json，不读轨迹、概率、top1 或真值。

采用实际 `score_ledger` 的 `sorted(_ledger_rows(...).items())` 顺序，而非臆定 LEDGER 文本顺序；六组实际 LEDGER 存储顺序也与此一致。缓存只读 WINDOW 索引与对应元数据。

P9 是历史 RUN_CHECKS 的输入摘要与现有绑定文件摘要比较，不是重新计算科学指标，也不是本次对整个 actions/windows 文件再作摘要。三张 p 表的两侧 actions/windows 共 12 项如下：

'''+p9table+'\n'
body+='原始汇总：'+link(R/'P12_P9_RESUMED_RESULT.json')+'；两个原始 stdout 及其 SHA 由汇总逐项引用。前五组沿用 VPN 前完成记录，第六组使用 VPN 后完整补查，未把不完整的 2,000 窗进度当作整组通过。\n\n'
body+='''## P12 工具路径修正与 VPN 接续

第一次只读查询因我漏写 `/ledger` 子目录，在任何动作／窗口比较前 FileNotFoundError。诊断只读取绑定 Roles.ledger_path 源码及两个精确路径的 stat：错误路径不存在，正确路径在 `.../0/ledger/LEDGER.jsonl`。按 B 节另存 r1，仅补路径，比较表达式不变，旧、新脚本、diff、诊断与原始输出全部保留。

r1 在 2026-11-23 02:12:30.521260+08:00 返回 SSH 255：`client_loop: send disconnect: Connection reset`。当时五组已完成；第六组本机最后收到 2,000 窗、1,450,187 行；无最终记录及 P9 结果。本机暂存停止记录，没有发信号或触动旧 a–j 运行。

用户随后明确要求继续。02:18:23 的只读 /proc 查询按本账号、原 Python -B - 精确命令行与原启动时段筛选，没有匹配进程；没有把这个结论扩大成其他进程均不存在。另存补查脚本只运行未完成的第六组，再做 P9；原来五组不再读取。第六组没有可接续的滚动摘要状态，因此从该组开头比较。全部比较表达式和门槛不变。`P12_VPN_RESUME_PLAN.json` 钉住前五组原始输出 SHA 和接续依据，`p12_vpn_resume.diff` 记录唯一跳过已完成组的代码差异。

## P13：启动时间证据与限制

'''+latency+'\n'
body+='服务器当前负载查询时间 '+p13['current_load']['at']+'；1/5/15 分钟负载 '+str(p13['current_load']['load_average'])+'。原始 `/proc/loadavg`：`'+p13['current_load']['proc_loadavg']+'`。\n\n'
body+='''共读取四个本任务远端根内的既有 launch/request/terminal/heartbeat 元数据，取得四个 launch 历史；本机四个 launch/continue 会话被检查。没有启动新进程来测 P13。两个可配对桌面记录的“会话记录 → 首次看到 launch 的成功 poll 结束”保守上界均为 3 秒（同一桌面时钟，计入 1 秒舍入）。另两个缺少该桌面观测证据。

服务器 request.at 到 started 的差值是秒级时间戳代理量；不等于精确“桌面发出到 launch 文件发布”时长。精确发送与发布时刻、对应历史负载在本次所读记录中未取得，照实留缺。当前负载不能代替历史负载，也不能保证未来启动一定小于 60 秒。60 秒代码期限没有修改。

原始记录、逐文件 SHA、配对路径与计算定义：`p13_raw.stdout.txt`、`P13_LOCAL_RECORDS.json`、`P13_RESULT.json`。准备时发现修订 06 的文件名为 STATUS 而不是 REPORT，在首次远端 P13 查询前另存 scope r1，补入已知的 root02；旧准备稿保留。

## P2：两次工具输出、比较范围与未完成项

第一次仅建立七窗／六可替换窗的合成输入，并在 Windows 控制端完成桌面检查和初始日志检查。正式日志副本字节相同、last_number=46。随后自己的审计钩子对 subprocess.DEVNULL 的 `nul` 解析失败。远端只读诊断六个精确路径：BUILT.json 存在；truth_run_01、launch.json、startup identity、角色 events 与 fixture observations 均不存在。没有远端角色启动的证据。

修正只允许 exact os.devnull 设备先返回，其他文件继续接受原 HDF5／正式日志写保护；另存新脚本、新记录名和新夹具根。P3 同类钩子在首次运行前另存修正稿；P7 的合成输入指针随新 P2 根另存。任何科学、编号、超时、计数或行为断言均未放宽。全部改动在 `P2_DEVNULL_RETRY_PLAN.json` 与逐脚本 diff。

第二次 `run_p2_r1.py` 在第 8 行创建旧记录名失败，尚未发出 SSH、未创建新的本机夹具根；被 `run_saved_local.py` 的独立前后摘要和原始 stderr 捕获。旧 `p2.before.json` 由独占创建保护保留。第一次 p2.after 与第二次 supervisor.after 均保存未改变脚本的证据；第二次自己的 p2.after 根本未进入，不能虚称已产生。

P2 要求的 47–61、成功报告追加、每轮逐字节复核、外来字节停止、锁冲突停止及零 ack **均未完成验证**。不得把“控制端进入了真值分支”替代这些结果，也没有候选缺陷结论。原始输出：p2_native.stderr.txt、p2_native.after.json、p2_diag_native.stdout.txt、p2_diag_remote.stdout.txt、p2_retry_check.supervisor.stderr.txt、stage2_after_p2_fix.STOP.json。

## P3／P5／P6／P7 与其余项

P3、P5、P6、P7 只有保存的脚本和预期，没有实际执行结果；顺序执行器在 P2 返回非零时结束。准备稿不是通过证明。

- P3 预定在 C1 后注入短 ACK 期限，再同一 run ID --continue；原 89 条成功断言的尾段经 AST 等同比较保留。尚未运行。
- P5 预定在 roles.cross 抛错并污染 sys.path，以原 RunSession 核对 failed、STOP_REPORT 和无后续 spawn。尚未运行。
- P6 预定只读既有表中的边界／切换、rho_D、st、ts 计数，列与门槛的距离；没有的照实缺失，不重算。尚未查询。
- P7 预定只把已保存的合成标量扩到 2,915／2,455 窗，执行原生产汇总尾段的 AST 等同副本，记录耗时和进程峰值 RSS；不运行整条角色序列，不冒充 P14，P32 仍空。尚未运行。
- P1 按 CL540 到此为止：历史打分当时的 numpy 版本查不到。
- P10 按 CL540 撤回。
- P11 被下列修订 09 草稿取代，未执行安装。

## P8 与修订 09 发行草稿

'''
body+=link(draft)+'；SHA-256 `'+sha(draft)+'`。\n\n'+link(snapshot)+'；SHA-256 `'+sha(snapshot)+'`。\n\n'
body+='''草稿把构建输出、提取核对、安装供应根断言、安装后核对统一到新候选目录的 reviewed_rev09／verify_rev09；保留原规范生产任务根。安装代码不再断言旧 `_01` 供应根。只做草稿路径一致性核对，没有构建发行、签署冻结、生成正式 v3、安装或部署。

新增启动前只读查询三版本与解释器绝对路径／时区时间，并保存 stdout、stderr、退出码、前后 SHA 到新的本机启动记录目录。`p8_startup_versions_query.py` 与 driver 都是待审草稿，未运行，不修改生产代码，不把旧版本查询冒充未来启动记录。

## 不变性、范围与工程说明

'''
body+='新候选按第一批清单重新读取 '+str(len(v['candidate_r1_files']))+' 项，匹配 '+str(sum(r['equal'] for r in v['candidate_r1_files']))+' 项。正式日志本次 P2 开始与最终只读摘要相同：`'+v['formal_log']['sha256']+'`；最后编号 '+str(facts['last_number'])+'；此后各级无编号标题共 '+str(facts['total_unnumbered_headings_after_last_number'])+' 个，级别计数 '+str(levels)+'。`STAGE2_FINAL_LOCAL_EVIDENCE.json` 的 level2 字段只数二级标题，不是所有标题数；完整定义见 FORMAL_TAIL_HEADING_FACTS.json。\n\n'
body+='''本轮没有启动 P14、正式预检或真值阶段，没有改变旧 a–j 运行。P2 的合成构造使用已批准小夹具原有 free_bytes=0、split=synthetic、7/6 人口；它不是生产容量验证。生产 config 的 1 TB、桌面 80 GB、分析、计数、门槛、15 次预算、每角色只开一次、训练在跑时 30 分钟规则没有修改。

已保存的工具稿在首次执行前发生过明确的静态修正：P13 launch:null 处理；P5 加原 RunSession 以取得 failed 终态；P3 加原断言收集器导入文件；P13 补 STATUS 命名的 root02；旧稿均保留，未根据目标结果改判据。53 个当时已保存脚本做过纯语法编译，具体名单及前后 SHA 在 prepared_compile 记录；此数量不包含后来新稿，不代表演练通过。

本机源文件导航曾尝试不存在的 `amendment04_revision08_checks/run_remote_checks.py` 与 `REPORT_CL286_AMENDMENT_04_REVISION_06.md`；前者 Get-Content 无结果，后者 rg 报 os error 2。后续在本任务范围内找到实际 STATUS 文件。它们不是目标断言，没有用来改期待值。所有原始工具调用见下附扫描。

检索限定本任务、已点名输入、自己的会话日志。目标程序按原设计读取绑定的 cl131/scorer/stat/description 代码并校验摘要；传输的 /proc 所有权读取属已绑定程序行为。VPN 接续探测仅输出符合本账号／原命令行／原启动时段的进程，没有发信号。未使用技能、子代理或多代理。

## 破坏性命令扫描

本批脚本和文稿采用新文件名／独占创建，已交付第一批不原地修改。实际远端写入只有 P2 初次小夹具的新目录、输入与源码副本；其依赖别名只建在新夹具内。第二次重试被旧记录名的独占创建挡住，没有覆盖。没有向任何旧任务或其他用户进程发信号，没有删除或移动旧交付物。保存的待运行脚本内包含生产临时文件发布／清理代码，不等于本轮执行过它们。

{SCAN_SUMMARY}

## 文件与脚本摘要索引

{INDEX}

## 工具调用扫描原文（宽匹配候选）

{SCAN_RAW}
'''
with (C/'STAGE2_REPORT_BODY.txt').open('x',encoding='utf-8',newline='\n') as f:f.write(body)
print(json.dumps(dict(body_sha256=sha(C/'STAGE2_REPORT_BODY.txt'),formal_heading_facts=facts),ensure_ascii=False))
