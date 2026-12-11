"""Assemble the requested report from existing evidence only; no statistical computations.
Run through code/reg.sh, with PYTHONDONTWRITEBYTECODE=1. Frozen files are never written.
"""
import sys, json, hashlib, re, time
from pathlib import Path

R = Path('/root/autodl-tmp/h_run_v1')
def read(p): return (R / p).read_text(encoding='utf-8')
def obj(p): return json.loads(read(p))
def sha(p): return hashlib.sha256((R / p).read_bytes()).hexdigest()
def jsonblock(x): return '```json\n' + json.dumps(x, ensure_ascii=False, indent=2) + '\n```\n'
def ref(p): return '[%s](%s)' % (p, p)
def hashrow(p): return '|%s|`%s`|' % (ref(p), sha(p))
def check(v, msg):
    if not v: raise RuntimeError('REPORT EVIDENCE CHECK FAILED: ' + msg)

def main():
    check(sys.dont_write_bytecode, 'PYTHONDONTWRITEBYTECODE')
    check(not (R/'report.md').exists(), 'report already exists')
    E=obj('env/env_check.json'); S=obj('step1_summary.json'); F=obj('analysis_code/FREEZE.json')
    V=obj('VERIFY_SUMMARY.json'); T=obj('tables/TABLES_SHA256.json'); L=obj('ledger.json')
    ST={m:obj('structure/structure_%s.json'%m) for m in ('SF','WF')}
    C={m:obj('formal/COMPLETE_%s.json'%m) for m in ('SF','WF')}
    NF=obj('analysis_code_r2/FREEZE.json'); P=obj('repair/PARITY.json')
    A={m:obj('analysis_r2/results_%s.json'%m) for m in ('SF','WF')}
    check(E['passed'] and V['passed'], 'prior checks did not pass')
    check(L['final_book']['equals_registered'] and L['difference']['fully_explained'], 'ledger')
    check('STAGE formal DONE' in read('logs/stage_status.txt') and 'STAGE formal STOPPED' not in read('logs/stage_status.txt'), 'stage')
    check(re.search(r'TOTAL_DIFFERING_LINES(?:\\t|\s+)0\s*$', read('snapshots/compare.txt')), 'snapshot difference')
    for p,h in F['files_sha256'].items(): check(sha('analysis_code/'+p)==h, 'frozen hash '+p)
    for p,h in NF['files_sha256'].items(): check(sha('analysis_code_r2/'+p)==h, 'r2 frozen hash '+p)
    check(P['passed'] and P['files']==19 and P['old_mm_rendering_unchanged'] and P['all_statistical_cells_unchanged'], 'repair parity')
    check(P['bootstrap_bytes_and_sha256_identical'] and P['same_shift_windows_and_denominators_across_deltas'], 'paired repair checks')
    for p,x in T['files'].items(): check(sha(str(Path(p).relative_to(R)))==x['sha256'], 'sampling hash '+p)
    for m,n,ncells in [('SF',153586,217),('WF',148860,428)]:
        check(C[m]['complete'] and C[m]['all_finite'] and C[m]['rows']==n and C[m]['forwards_total']==n and C[m]['registered']==n, 'formal '+m)
        check(sha('formal/records_%s.csv'%m)==C[m]['sha256'], 'records hash '+m)
        check(C[m]['code_version']==V['code_version'], 'verification/formal version '+m)
        check(A[m]['meta']['checks']['records']==n and len(A[m]['cells'])==ncells, 'analysis completeness '+m)
        check(sha('analysis_r2/bootstrap_table_%s.npz'%m)==A[m]['meta']['bootstrap_table_sha256'], 'bootstrap hash '+m)
    H=read('HANDOFF.md'); tail=H.split('## 10. 报告里要写的事项（还没写进报告）',1)[1]
    manual,deviations=tail.split('偏离与披露：',1)
    manual=manual.strip().replace('需要人工知悉或处理：','')
    initial=obj('transfer/initial_copy_verification.json')
    check(initial['all_match'] and initial['checked_files']==161, 'initial copy')
    final_payload=obj('transfer/pre_report_copy_verification.json')
    check(final_payload['all_match'], 'repaired payload copy')
    lines=['# H：小扰动输入敏感性对照与删除对照（SF/WF）执行报告','',
           'SF/WF 的正式运行、注册分析与收尾最终完成。正式运行阶段于 UTC 2026-10-14T04:37:08Z 结束，正式前向没有异常；曾因名次描述表缺相对值而按提示词停止并报告。其后获准在副本中修复，全部人工测试与新旧输出严格比对通过。完整结果仅列于第 12 节。',
           '报告生成时间：UTC '+time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())+'。所有实验起止时间以下均用 UTC。', '',
           '本轮只执行 SF/WF，没有执行 AutoBot；未重做核验或正式运行，前向代码与抽样表不变。旧冻结代码和旧分析输出原样保留，修复仅在 analysis_code_r2/，SF/WF 各用新冻结代码重跑分析一次。', '',
           '**需要人工知悉或处理的事项**（承接交接记录；完成实验不消除这些披露）：','',manual,'',
           '本次仅复核指定的 C7 GPU 证据文件，其完整 SHA256 为 `b05d4db9feb29f26fb4a92c6b6a281fc059f7020827a572b39593e9e9b34d94b`，返回码 0、1 MiB、无计算进程；副本见 '+ref('source/C7_GPU_AS_RECEIVED.json')+'。未读取该实验其他文件以认证文件名与 C7 的对应关系。','',
           '本机完整副本位于 `C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/h_run_v1/`；服务器目录为 `/root/autodl-tmp/h_run_v1/`。旧本机交接目录保留。','',
           '## 1. 前置检查','',
           '前置检查沿用已完成的第 0 步。交接记录记载最初检查 UTC 02:50:39Z、GPU 1 MiB、无计算进程，数据盘可用 4.5 GB（高于 2 GB 门槛）；本目录保存的第二次 GPU 捕获为 UTC 02:52:35Z。C7 指定证据与本次记录一并归档引用，见上面的人工知悉事项。',
           '运行后的 GPU 记录见 '+ref('logs/nvidia_smi_after.txt')+'（UTC 04:46:45Z 前后采集），1 MiB、无计算进程；阶段驱动在每个模型退出后也即时保存了各自的 GPU 记录。总收尾捕获晚于正式阶段结束，实际时点以该日志为准。','',
           '环境检查通过：Python '+E['python'].splitlines()[0]+'；环境入口 `'+E['executable']+'`，实际入口 `'+E['real_executable']+'`；torch '+E['torch']+'、CUDA runtime '+E['torch_cuda']+'、'+E['GPU']+'。与标签生成记录中的 torch、GPU、TF32 与 CUDA 可用性逐项一致。',
           '确定性设置：`torch.use_deterministic_algorithms(True)`、`CUBLAS_WORKSPACE_CONFIG=:4096:8`、matmul/cudnn TF32=False、cudnn.benchmark=False；源码出处 `data.py:3,37`。FP32、eval、批大小 1，线程数 2；SF/WF 分进程串行运行。`sys.dont_write_bytecode=True`，检查命令输出 True。',
           '环境路径的证据范围及先前一次 `python -B` 的偏离见人工知悉事项和第 10 节。没有安装、升级或卸载包，没有改变驱动或 CUDA。','',
           '|存档|SHA256|','|---|---|']
    for p in ['env/env_check.json','env/pip_freeze.txt','env/conda_list.txt','logs/step0_dont_write_bytecode.txt','logs/nvidia_smi_before.txt','logs/nvidia_smi_after.txt']: lines.append(hashrow(p))
    lines += ['', '## 2. 输入清单、存盘基线与 A 部分输入','',
              '冻结注册原件 SHA256：`'+sha('source/REGISTER_AS_RECEIVED.md')+'`；执行提示词原件 SHA256：`'+sha('source/PROMPT_AS_RECEIVED.txt')+'`。适用冻结注册第十二、十三节补充；核验次数使用第十三节更正后的值。',
              '完整输入清单 '+ref('inputs_manifest.json')+'（'+str(S['files'])+' 个文件，SHA256 `'+sha('inputs_manifest.json')+'`）逐项给出绝对路径、文件大小、SHA256 与用途。'+ref('step1_summary.json')+' 为定位和核对汇总；逐个 gain 矩阵的哈希见清单，不用聚合哈希代替逐文件证据。',
              '开发组 80 个；封存组 ID 20 个只用于排除。前向与分析 Reader 同时采用 allow-list、deny-list 并断言；没有访问封存组窗口、质量集或原始 DB。','',
              '|输入用途|文件数|','|---|---:|']
    for role,n in S['files_by_role'].items(): lines.append('|%s|%d|'%(role,n))
    lines += ['', '|模型|checkpoint 路径|SHA256|gain 矩阵聚合 SHA256|','|---|---|---|---|']
    for m in ('SF','WF'):
        cp=S['models'][m]['checkpoint']; w=S['windows'][m]
        lines.append('|%s|`%s`|`%s`|`%s`|'%(m,cp['path'],cp['sha256'],w['gain_matrix_aggregate_sha256']))
    lines += ['', 'SF 使用 skillformer_seed_20261003 的第 70 轮，WF 使用标签生成时的 last.ckpt。两个 checkpoint 的哈希均与 teacher_manifest 和既有计数记录相符。聚合定义：窗口标识升序的 `scene_id:sha256(gains.npz)` 以换行连接后做 SHA256。',
              '存盘 S0 基线：`data/{SF,WF}/{scene_id}/complete.json:J0` 为 Top-1 ADE；WF minADE@6 为同文件 `baseline_metrics.minADE`。基线由单元素批前向产生。swap 后值为 `gains.npz:J1`（WF 另为 `minADE`），连续动作下标每 8 个一批、末批可短，二者字段不混用。',
              '来源：SF `data_size_learning_curve_v1/source_history/data.py:94,96,100–104,114,133`，WF 当前 `data.py:94,96,100–104,117,137`。基线取自 `gains_J`，WF minADE 来自同一次前向的 `metrics(y0[0],labels)`；复用函数在两个源码版本一致。','',
              'A 部分主要单元为 64 组、p=5%。top-m 规则沿用 `swap_gap_diagnostic_v1/run.py:47–48`，从已存的重建分数导出，没有身份记录；相关交叉核对记为不适用并说明。','',
              '|模型|单元总窗口–seed 行|有 swap 窗口–seed|有 swap 窗口|m=1 窗口|m≥2 窗口|分数文件|','|---|---:|---:|---:|---:|---:|---:|']
    for m in ('SF','WF'):
        p=S['part_A']['models'][m]
        lines.append('|%s|%d|%d|%d|%d|%d|%d|'%(m,p['window_seed_rows_64_p5'],p['swap_window_seed'],p['swap_windows'],p['m1_windows'],p['m_gt1_windows'],p['score_files']))
    lines += ['', '每个模型 3 个 seed；m 与 Top-1 逐个窗口–seed 同 `lc_supplement_v1/window_seed_rows.csv` 相同，计数与补充报告一致。导出的 top-m 文件与哈希如下：','', '|文件|SHA256|','|---|---|']
    for m in ('SF','WF'): lines.append(hashrow('a_part/topm_64_p5_%s.npz'%m))
    lines += ['', 'A 部分原始输入的路径与 SHA256（其余全部输入见完整输入清单）：','', '|用途|绝对路径|SHA256|','|---|---|---|']
    for e in obj('inputs_manifest.json')['entries']:
        if e['role'].startswith('Part A:'): lines.append('|%s|`%s`|`%s`|'%(e['role'],e['path'],e['sha256']))
    lines += ['', '## 3. 结构与 20 帧有效性','', '|模型|窗口|recordings|K=k_w|合法 swap 总数|ΣM_w|n_w 最小/最大|完整配对|无效 S0 窗口/agent|','|---|---:|---:|---:|---:|---:|---|---|---|']
    for m,x in ST.items(): lines.append('|%s|%d|%d|%d|%d|%d|%d / %d|全部|%d / %d|'%(m,x['windows'],x['recordings'],x['K'],x['total_swaps'],x['M_sum'],x['min_n_w'],x['max_n_w'],x['history_validity']['S0_windows_with_invalid_frames'],x['history_validity']['S0_agents_with_invalid_frames']))
    lines += ['', '全部窗口满足 n_w≥k_w、k_w=K、n_w=K·c_w，重复动作 0；与第二次计数一致。M_w=min(64,n_w)。逐窗口证据见 '+ref('structure/structure_SF.json')+'、'+ref('structure/structure_WF.json')+'。S0 全部非 ego agent 的 20 帧有效，平移仍按有效帧规则执行。',
              '缺失帧用全 1 的 9 列行初始化；有效性判定依据 `cross_backbone/legacy_core.py:68–70`：第 5:8 列为合法 one-hot 且和为 1，全 1 行的和为 3，判为无效。另核对第 8 列时间戳在 20 帧中严格递增。','']
    for m,x in ST.items():
        lines += ['**'+m+' 缺失表示出处**：']+['- `'+s+'`' for s in x['history_validity']['missing_frame_representation']]+['']
    lines += ['## 4. 动作映射与交叉核对','',
              '从写出 gains.npz 的枚举循环恢复：动作行 r → `(o,i)=divmod(r,N−K)`；换出者为原生名次 o，换入者为原生名次 K+i（均从 0 起）。按名次排序的组装公式仅构造输入，不充当映射来源。gains.npz 不存 agent ID；feature_index 只有 N、K、动作计数，未把它当作随标签动作身份索引。','']
    for m,x in ST.items():
        a=x['action_map']; lines += ['### '+m,'', '来源行号：'+jsonblock(a['source_lines']), '身份字段：`'+a['token_field']+'`。', '原生名次来源：']
        lines += ['- `'+s+'`' for s in a['rank_definition_sources']]
        lines += ['', '逐窗口检查全部通过：动作数等于 gain 行数、(o,i) 唯一、换出在 Top-K、换入在截断外、token 唯一且次序一致、原生 Top-K 等于 pool 前缀、候选序号遵循名次顺序。',
                  '交叉核对：features0 第 0、1 列最大绝对差分别为 %.17g、%.17g（判据 1e-6）；覆盖 %d 个窗口。`vendor_copies/swap_repro.py:37` 的 divmod 映射相同；原批重放 25 行逐位相同只是旁证。A 输入无身份记录，身份交叉核对不适用。'%(a['cross_checks']['features0_col0_max_abs_diff'],a['cross_checks']['features0_col1_max_abs_diff'],a['cross_checks']['features0_windows']),
                  '映射文件 '+ref('structure/action_map_%s.npz'%m)+'，SHA256 `'+a['sha256']+'`。之后各步使用该份映射。','']
    lines += ['## 5. 抽样表','',
              '生成时间 UTC '+T['generated_utc']+'。每个模型各自从 `numpy.random.SeedSequence(20261013).spawn(3)` 开始，Generator(PCG64)；窗口标识为 `data/{SF,WF}/` 下目录名（scene_id），按字符串升序。第 1 个流逐窗口先 integers(0,k_w,size=M_w)，再 uniform(0,2π,size=M_w)；5 个 δ 共用对象和角度。第 2 个流逐窗口 permutation(K)。两张表在核验前冻结，核验和正式运行只读，没有重新生成。','', '|文件|SHA256|','|---|---|']
    for p,x in T['files'].items(): lines.append('|%s|`%s`|'%(ref(str(Path(p).relative_to(R))),x['sha256']))
    lines += ['', '第 3 个流在分析开始时生成 B=10,000 的 recording 自助抽样表，每次有放回抽样；同一个模型的全部格子及 WF 两个指标共用同一表。重复 recording 保留重复次数。','', '|模型|B × recordings|SHA256|','|---|---|---|']
    for m,a in A.items(): lines.append('|%s|%d × %d|`%s`|'%(m,a['meta']['B'],a['meta']['recordings'],a['meta']['bootstrap_table_sha256']))
    lines += ['', '## 6. 分析代码冻结、人工数据测试与区间','',
              '原冻结时间 UTC '+F['frozen_utc']+'；之前 H 前向数 0。原版本 SF/WF 各分析一次，分析前五项哈希全部通过。原文件和旧输出保留不动。修复副本于 UTC '+NF['frozen_utc']+' 重新冻结，六项文件哈希在重跑前全部通过；新版本两模型各分析一次，没有模型前向。',
              '百分位取法：`numpy.quantile(replicates,[0.025,0.975],method="linear")`；B=10,000、recording 整群配对自助法，点估计按窗口等权；出现空自助格或零分母就记次数，该格不给区间，不删除任何样本。','', '|冻结文件|SHA256|','|---|---|']
    for p,h in F['files_sha256'].items(): lines.append('|%s|`%s`|'%(ref('analysis_code/'+p),h))
    lines += ['', '获准修复版冻结文件：','', '|冻结文件|SHA256|','|---|---|']
    for p,h in NF['files_sha256'].items(): lines.append('|%s|`%s`|'%(ref('analysis_code_r2/'+p),h))
    lines += ['', '原人工测试 10 项与新增 4 项全部通过。新增测试覆盖格内事件权重不变而分母窗口等权、WF 两指标使用独立基线、同一名次各 δ 配对、mm/相对值/分母/窗口数字段和渲染，以及空格、零分母、零分子规则。原人工测试结果见 '+ref('analysis_code/test_output.txt')+'；修复版合并输出如下：','', '```text',read('analysis_code_r2/test_output.txt').strip(),'```','',read('report_sections/07_verify.md').strip(),'',
              '第 7 节原稿在正式运行前生成，原文保留；其 `03:2x` 是原稿占位时点。核验汇总最终写入 UTC '+V['written_utc']+'，实际起止见 VERIFY_SUMMARY.json、ledger.json 和 pids.tsv。','',
              '## 8. 正式运行','',
              '原驱动使用 nohup，未用 setsid；父进程为 1、无控制终端、stdin=/dev/null、忽略 SIGHUP。SF 与 WF 串行运行，只正式运行一次，沿用全部通过核验的代码版本 `'+V['code_version']+'`。每个窗口 1 次基线 + 5·M_w 次平移 + k_w 次删除；每个平移与删除张量都做注册断言。没有异常、中断、重做或重启。','',
              '|模型|启动登记 UTC|首段运行 UTC|结束 UTC|PID|基线|平移|删除|合计|有限值|','|---|---|---|---|---:|---:|---:|---:|---:|---|']
    for m,c in C.items():
        a=next(e for e in L['final_book']['entries'] if e['model']==m and e['phase']=='formal')
        lines.append('|%s|%s|%s|%s|%d|%d|%d|%d|%d|全部|'%(m,a['start_utc'],c['started_utc'],c['finished_utc'],c['pid'],c['forwards']['base'],c['forwards']['shift'],c['forwards']['delete'],c['forwards_total']))
    lines += ['', '启动登记时间包含进程初始化；COMPLETE 中 started_utc 是进入运行主体的时点。驱动分别于 UTC 04:02:31Z、04:37:08Z 记录 rc=0，阶段最终为 `STAGE formal DONE`。',
              '两份完成标记 complete=true、all_finite=true；records 行数与注册逐项一致，正式记录 SHA256 已独立核对。', '', '|正式记录|SHA256|','|---|---|']
    for m in C: lines.append(hashrow('formal/records_%s.csv'%m))
    lines += ['', '收尾检查见 '+ref('logs/registered_pids_after.txt')+'：已登记进程在该时点全部退出；报告生成等后续 CPU 辅助进程仍逐次由 reg.sh 登记并等待其退出。正式记录、完成标记、阶段日志和逐次尝试记录完整保留。','',
              '## 9. 前向计数两本账','', '|模型/阶段|注册|最终账|累计账|','|---|---:|---:|---:|']
    for m in ('SF','WF'):
        for ph in ('verify','formal'):
            key=m+'_'+ph; final=L['final_book']['by_model_phase'][key]
            cum=sum(x['forwards'] for x in L['cumulative_book']['entries'] if x['model']==m and x['phase']==ph)
            lines.append('|%s|%d|%d|%d|'%(key,L['registered'][m][ph],final,cum))
    lines += ['|总计|%d|%d|%d|'%(L['registered_total'],L['final_book']['total'],L['cumulative_book']['total']),'',
              '最终账 equals_registered=true；累计账共 4 次前向尝试，全部通过；累计−最终=0，explained_total=0，fully_explained=true。失败 0、中断 0、重做 0；分析、报告与清单检查均不执行模型前向，不增加这两本前向账。逐次尝试的版本、原因、起止 UTC、分类计数和 PID 见 '+ref('ledger.json')+' 及 `ledger_attempts/*.json`。','',
              '## 10. 偏离、披露与工程失败记录','',deviations.strip(),'',
              '本次接续新增记录：按交接继续，没有重做第 0–6 步、核验或正式前向；两份正式输出完成后才运行分析。最初一次受网络权限限制的只读 SSH 未连接成功，获得网络执行权限后继续；未使用密码或读取凭据。已登记的前向尝试没有工程失败。',
              '**获准量纲修复（注册第十三节第 3 条偏离）**：旧名次表仅缺相对值、分母及删除表显式窗口数；旧 mm 数值没有变化。字段与表头审计一次列全 9 张表，见 '+ref('repair/UNIT_AUDIT.md')+'。停止报告 '+ref('STOP_REPORT.md')+' 原样保留。用户授权后仅在副本新增输出，代码差异见 '+ref('repair/analyze_r2.diff')+'（SHA256 `'+sha('repair/analyze_r2.diff')+'`）。旧 analyze.py 哈希 `'+F['files_sha256']['analyze.py']+'`，新哈希 `'+NF['files_sha256']['analyze.py']+'`；冻结时间和全部文件哈希见第 6 节。',
              '新增相对值 = 原格内事件等权均值 ÷ 该格覆盖的不同窗口的 J_1(S0) 均值（窗口等权）；WF Top-1 ADE 和 minADE@6 表分别使用各自基线。概率与计数不换算。平移按名次 × δ 分格，同一名次各 δ 的窗口集合和分母逐格检查一致。',
              '修复前已读取结果的范围：停止前只查看 SF 三张名次 CSV 的表头和前两行；另查看正式完成标记、计数、两本账和分析进程的格数量。审计只看字段与表头，未用真实数值选择修复方式。完整新旧分析文件其后只用于获准严格比对；报告采用修复后的完整结果。详见 '+ref('repair/DEVIATION.json')+'。',
              '严格比对覆盖 19 份分析输出，全部通过，见 '+ref('repair/PARITY.json')+'（SHA256 `'+sha('repair/PARITY.json')+'`）：自助表、cells CSV、输入清单逐字节相同；旧名次 CSV 各行投影到旧列后逐字节相同；JSON 去掉新增名次字段及 meta.started_utc、meta.finished_utc 后原字段序列化字节相同；Markdown 去掉标识的新增量纲块后逐字节相同。没有排除其他字段，没有未授权差异；原 mm 列和原 mm 渲染均不变。',
              '初次回拷没有保存本机系统 PID，只保留工具会话编号 90833，是进程登记偏离；其 161 个原输出已逐项 SHA256 相符，不影响数据。后续所有复制的本机系统 PID、起止与退出码记录在 '+ref('transfer/local_pids.tsv')+'；未按进程模式终止任务。',
              '报告装配脚本只读取已有证据、检查一致性并拼接报告，不计算新的统计量，不修改冻结代码。原分析输出与核验稿保留。',
              'H 提出时已看过 A 部分诊断，分母一侧不是盲的；δ 是数据参照的压力尺度，未量化 nuPlan 标注误差。平移会改变相对位置与交互；名义次数匹配不保证两侧有效搜索次数相同。删除在截断生效窗口中产生 K−1 行、没有原生补位；新前向与 swap 存盘值的批组成不同，既有基线复现和 25 个 swap 的实测范围不覆盖其余全部 swap。WF 历史 checkpoint 与缓存对应关系未认证；结论只描述固定 checkpoint 条件下的开发集窗口。完整版本披露与局限见 '+ref('source/REGISTER_AS_RECEIVED.md')+' 第十一至十三节。','',
              '## 11. 快照、文件清单与回拷','',
              '原脚本 `code/snapshot_after.sh` 完成既有目录前后快照比对，TOTAL_DIFFERING_LINES=0；19 份比较均无文件新增或改动，既有 __pycache__/.pyc 条目数逐项一致。脚本只比较路径、类型、大小和 mtime 元数据，不读取封存窗口内容。`conda list` 所在 /root/miniconda3 未纳入快照，已披露。','', '```text',read('snapshots/compare.txt').strip(),'```','',
              '第 7 步原分析和获准重跑分析均由 code/reg.sh 登记并成功退出。修复版 SF/WF 输入绝对路径、大小与 SHA256 分别列在 '+ref('analysis_r2/inputs_sha256_SF.json')+'、'+ref('analysis_r2/inputs_sha256_WF.json')+'，与旧版输入清单逐字节相同；自助表哈希见第 5 节。',
              '初次整体回拷的 161 个文件逐项 SHA256 相符，见 '+ref('transfer/initial_copy_verification.json')+'。修复版及全部现有实验输出先完成回拷和逐项 SHA256 核验，见 '+ref('transfer/pre_report_copy_verification.json')+'，再装配最终报告。报告与装配脚本随后增量回拷；完整清单见 '+ref('SHA256SUMS_ALL.txt')+'，最终核验见 '+ref('transfer/final_copy_verification.json')+'。清单不列自身；为避免循环自哈希，最后生成的本机核验记录另列其所用清单的哈希和检查范围。',
              '输出包含：结构与动作映射；核验 JSON 与逐窗口核验表；冻结平移/打乱表及自助表；冻结分析代码、人工测试与输出；逐次前向记录、完成标记与 ledger；原始分析 JSON、所有格子的 CSV、名次 CSV、完整结果章节；输入清单、环境与 GPU 证据、PID、阶段日志和前后快照。','',
              '## 12. 分析结果','',
              '以下直接拼接修复后冻结代码生成的 `analysis_r2/section12_SF.md` 与 `analysis_r2/section12_WF.md`，完整保留主口径、固定 M、分层、M=1、删除、换入增量、多样性及名次表，并纳入获准新增的名次相对值、分母与窗口数。主统计量及原 mm 数值保持原值。比值只报告点估计、描述性区间及相对 1 的位置，有符号均值相对 0 描述；不解释为来源占比、headroom 被解释比例或可学习性结论。',
              '统计输出完整性：SF '+str(len(A['SF']['cells']))+' 个统计格、WF '+str(len(A['WF']['cells']))+' 个统计格；指标分别为 SF Top-1 ADE、WF Top-1 ADE 与 minADE@6。输入检查、统计单位与各格的空样本/零分母次数见原 JSON 和 CSV；区间只作描述。','',
              '|模型|分析开始 UTC|分析结束 UTC|统计格|分析输入清单 SHA256|','|---|---|---|---:|---|']
    for m,a in A.items(): lines.append('|%s|%s|%s|%d|`%s`|'%(m,a['meta']['started_utc'],a['meta']['finished_utc'],len(a['cells']),sha('analysis_r2/inputs_sha256_%s.json'%m)))
    lines += ['',read('analysis_r2/section12_SF.md').strip(),'',read('analysis_r2/section12_WF.md').strip(),'']
    text='\n'.join(lines)
    check(re.findall(r'^## (\d+)\.',text,re.M)==[str(i) for i in range(1,13)], 'report section order')
    for m in A: check(read('analysis_r2/section12_%s.md'%m).strip() in text, 'repaired result section copied exactly '+m)
    (R/'report.md').write_text(text,encoding='utf-8')
    print('REPORT COMPLETE; 12 sections; unchanged frozen result sections; SHA256',sha('report.md'))

if __name__=='__main__': main()
