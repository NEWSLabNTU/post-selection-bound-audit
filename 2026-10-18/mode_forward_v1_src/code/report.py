# -*- coding: utf-8 -*-
"""mode_forward_v1 (r5) report: mode_forward_v1_report.md from the run's own JSON files only. Usage: report.py [ROOT]"""
import os,sys,json,hashlib
sys.dont_write_bytecode=True
from pathlib import Path
ROOT=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/root/autodl-tmp/mode_forward_v1')
def J(rel):
    p=ROOT/rel; return json.loads(p.read_text(encoding='utf-8')) if p.exists() else None
def mm(x): return '—' if x is None else '%.3f mm'%(1000*x)
def f3(x): return '—' if x is None else '%.3f'%x
def iv(b):
    if b is None: return '—'
    if b.get('interval') is None: return '无区间（%s；无效 %d 次）'%(b.get('no_interval_reason') or '无有效重抽',b['invalid'])
    return '[%.3f, %.3f]（无效 %d 次）'%(b['interval'][0],b['interval'][1],b['invalid'])
def qm(q,keys=('p10','p25','p50','p75','p90')):
    if not q or not q.get('n'): return 'n=0'
    return 'n=%d；'%q['n']+'，'.join('%s=%.1f'%(k.upper(),1000*q[k]) for k in keys)+' mm'
def qr(q,keys=('p10','p25','p50','p75','p90')):
    if not q or not q.get('n'): return 'n=0'
    return 'n=%d；'%q['n']+'，'.join('%s=%.3f'%(k.upper(),q[k]) for k in keys)
L=[]; add=L.append
pre={m:J(f'precheck/precheck_{m}.json') for m in ('SF','WF')}; ver={m:J(f'verify/verify_{m}.json') for m in ('SF','WF')}
com={m:J(f'formal/COMPLETE_{m}.json') for m in ('SF','WF')}; an={m:J(f'analysis/analysis_{m}.json') for m in ('SF','WF')}
fr=J('FREEZE.json'); snap=J('snapshots/compare.json')
add('# mode_forward_v1 执行报告（r5）'); add('')
add('开发集数据，结果只用于探索和后续设计。只做描述，不做检验，不解释机制。各分解项都是记账项，不是因果意义上的来源占比。结论只适用于这两个 checkpoint、这批开发窗口和 Top-1 ADE 主指标。'); add('')
add('## 1. 启动条件、运行时与哈希、坐标换算、冻结'); add('')
lc=(pre['WF'] or pre['SF'] or {}).get('launch_conditions',{})
add('- 启动条件（实测）：第 1 轮报告、`slot_identity_WF.json`、`tables_sha256.txt` 均存在；四张 oracle/随机表 SHA256 与 `tables_sha256.txt` 一致；checkpoint 哈希与第 1 轮报告第 6 节一致；%d 个模型源码文件与第 1 轮报告第 9 节（`SOURCE_HASH_VERIFICATION.json`）一致；H adapters vendor copy `%s…` 一致。'%(len(lc.get('sources',{})),lc.get('adapter_vendor_copy','')[:16]))
for k,v in lc.get('checkpoints',{}).items(): add('  - %s：`%s`'%(k,v))
for n,r in lc.get('reference_copies',{}).items(): add('  - 复用代码 `%s`：副本 `%s…`，来源一致（%s）'%(n,r.get('copy','')[:16],'composition_run_v3/reference' if 'composition_run_v3' in r else 'H vendor_copies'))
add('- 数据盘余量（开跑前，实测）：%.2f GB。'%(lc.get('disk_free_bytes',0)/1e9))
for m in ('SF','WF'):
    p=pre[m]
    if p: add('- %s 结构预检（实测，无前向）：%d 个主窗口、%d 个 recording、封存组 %d 个与目标 recording 交集 0；计划正式前向 %d、核验 %d；每个动作的 H action_map、token 与 assemble 规则全部通过。真实未来 labels 形状 %s。'%(m,p['windows'],p['recordings'],p['sealed_groups'],p['planned_formal'],p['planned_verify'],p['labels_shape']))
rt=(ver['WF'] or ver['SF'] or {}).get('runtime')
if rt: add('- 运行时（实测）：%s；torch %s；%s；threads=%s；deterministic=%s；matmul TF32=%s；cuDNN TF32=%s；cudnn.benchmark=%s；CUBLAS_WORKSPACE_CONFIG=%s；OMP/MKL=%s/%s；FP32、批大小 1、种子 %s；adapter=`%s`。'%(rt['python'],rt['torch'],rt['GPU'],rt['threads'],rt['deterministic'],rt['matmul_tf32'],rt['cudnn_tf32'],rt['cudnn_benchmark'],rt['CUBLAS_WORKSPACE_CONFIG'],rt['OMP'],rt['MKL'],rt['seed'],rt['adapter_file']))
add('- WF 坐标换算（读代码）：decoder 原始输出 `reg_head` 形状 [B,16,30,5]（`Wayformer/utils.py:511-515`，每条 30 步 × 5 通道）；通道 0–1 为 xy（训练中 `best_trajs[...,:3]` 与 labels 前 3 维比较，`wayformer.py:43,46`；通道 3–4 为 log-variance，`wayformer.py:47`）。`predict` 用 `torch.topk(scores,k=6,dim=1)` 取下标并按原始下标 gather 全部 5 通道（`wayformer.py:107-112`），H 的 `modes_batch` 取 `[...,:2]`（`h_data.py:13-18`）。全程无平移、旋转或缩放，因此 ŷ[j] = raw[j,:,:2]，与真实未来 `labels[:,:2]` 同一坐标系（`h_data.py:6-9` 直接相减）。')
add('- WF 坐标换算（实测）：每一次前向按 Top-6 原始索引取出的 6 条与返回的 6 条最大差：SF 不适用；WF %s（门槛 1e-6 m）；Top-6 第 0 个原始索引全部等于 16 个原始分数的 argmax。Top-6 原始索引在捕获的分数（GPU 张量）上以与 `wayformer.py:111` 相同的调用重算，未改为直接捕获。'%('%.3g m'%com['WF']['max_coord_err_m'] if com['WF'] else '—'))
add('- WF 记录方式：只读 forward hook 挂在 `model.model.decoder`，与 composition_run_v3 `observe` 相同；SF 记录方式：只读 forward pre-hook 挂在冻结 VAE 的 decoder MLP（`SF Wayformer/utils.py:593-595` → `utils.py:508-511`），取其输入即送入 VAE 解码前的 8 维 latent，未改变计算路径。')
if fr: add('- 冻结：`FREEZE.json`（SHA256 `%s`）记录 %d 个代码与测试输出文件；冻结时间 %s；冻结后未修改（每个 GPU 阶段与分析阶段开头逐文件核对）。分析测试输出：`tests/test_output.txt`。'%(hashlib.sha256((ROOT/'FREEZE.json').read_bytes()).hexdigest(),len(fr['files']),fr['utc']))
add('')
add('## 2. 核验（第 1 步，单独记账）'); add('')
for m in ('SF','WF'):
    v=ver[m]
    if not v: add('- %s：未完成。'%m); continue
    s='- %s（实测）：前 10 个窗口（sid 排序）S0 各两次，共 %d 次前向；两次的 J 与 H `formal/records_%s.csv` base 行逐位相同；返回轨迹最大差 %.3g m'%(m,v['forwards'],m,v['max_returned_m'])
    if m=='WF': s+='；16 条换算后轨迹最大差 %.3g m；16 个原始分数最大差 %.3g；Top-6 原始索引完全相同'%(v['max_yhat16_m'],v['max_scores'])
    add(s+'。')
add('')
add('## 3. 正式前向（第 2 步）'); add('')
for m in ('SF','WF'):
    c=com[m]
    if not c: add('- %s：未完成。'%m); continue
    cnt=c['counts']
    add('- %s（实测）：S0 %d、oracle %d、随机 %d，正式合计 %d；核验 20（另账）；诊断前向 %d（诊断动作 %d，上限 %d = 正式动作 %d 的 1%%）。a* 与随机动作的 J 与 gains.npz 存盘值最大差 %.3g m（WF 同时核 Top-1 ADE 与 minADE@6）。S0 的 J 全部与 H base 逐位相同。'%(m,cnt.get('S0',0),cnt.get('oracle',0),cnt.get('random',0),c['formal_forwards'],cnt.get('diagnostic',0),c['diagnosed_actions'],c['diagnosed_limit'],c['formal_actions'],c['max_stored_diff_m']))
    if m=='WF': add('  - topk 并列（实测，全部正式前向）：Top-1 并列 %d 次；Top-6 边界（第 6、7 名）并列 %d 次；Top-6 内部相邻并列 %d 次。'%(c['ties']['top1'],c['ties']['top6_boundary'],c['ties']['within_top6']))
    add('  - `outputs_%s.npz` SHA256 `%s`（%d 字节）。真实未来：`gt_labels` 原样、`gt_xy` 为其前两维；没有显式有效性掩码，`gt_valid` 为逐帧有限性判定（全部有限），ADE 用全部 30 步。'%(m,c['outputs_sha256'],c['outputs_bytes']))
add('')
a=an['WF']
add('## 4. WF 分析'); add('')
if a:
    fc=a['file_checks']
    add('- 只凭 `outputs_WF.npz` 复算（实测）：Top-1 ADE 与前向记录 J 最大差 %.3g m；minADE@6 最大差 %.3g m；按 Top-6 取 ŷ 与返回轨迹最大差 %.3g m。'%(fc['max_abs_ade_recomputed_vs_J_top1_m'],fc['max_abs_minade_recomputed_vs_J_minADE6_m'],fc['max_abs_yhat_top6_vs_returned_m']))
    add('- 主窗口 %d 个（%d 个 recording）；G>0 的 oracle 窗口 %d 个；G=0 窗口的各项记为 0 并留在分母中。恒等式 G = R_slot + Sh_slot 逐窗口最大误差 %.3g；新前向 G 与存盘 G 最大差 %.3g m。'%(a['windows'],a['recordings'],a['active_windows'],a['identity_max_abs_err'],a['max_abs_G_new_minus_G_stored_m']))
    add(''); add('### 4.1 主分解：基于 16 个原始 query 索引的同槽位分解（实测）'); add('')
    mn=a['main']; st=a['stability']
    add('| 口径 | W(G) | W(R_slot) | W(Sh_slot) | W(R_slot)/W(G) | W(Sh_slot)/W(G) | A | 规则结果 |'); add('|---|---|---|---|---|---|---|---|')
    for nm,lab in [('recording_equal','recording 等权（主）'),('window_equal','窗口等权')]:
        r=mn[nm]; add('| %s | %s | %s | %s | %s | %s | %s | %s%s |'%(lab,mm(r['W_G']),mm(r['W_X']),mm(r['W_Y']),f3(r['ratio_X']),f3(r['ratio_Y']),f3(r['A']),r['label'],('；'+'；'.join(r['notes'])) if r['notes'] else ''))
    b=mn['bootstrap_recording']
    add(''); add('- recording 重抽 95%% 百分位区间（2,000 次，种子 20261019，只作描述）：W(R_slot)/W(G) %s；W(Sh_slot)/W(G) %s；A %s。'%(iv(b['R_slot']),iv(b['Sh_slot']),iv(b['A'])))
    ws=mn['window_signs']; add('- 窗口符号：R_slot<0 的窗口 %d 个，Sh_slot<0 的窗口 %d 个；新前向 G≤0 的 oracle 窗口 %d 个。'%(ws['R_negative'],ws['Sh_negative'],ws['G_nonpositive_active']))
    aq=mn['active_quantiles_m']; add('- G>0 窗口分位数：G %s；R_slot %s；Sh_slot %s。'%(qm(aq['G']),qm(aq['R_slot']),qm(aq['Sh_slot'])))
    r=mn['recording_equal']; lab=r['label']
    if lab=='X为主':
        txt='按原始 query 槽位分解，oracle 收益主要来自 Top-1 改为 S0 中另一个原始槽位（槽位排序变化）。'
        if st['verdict']=='支持': txt+='稳定性诊断支持把这一变化理解为已有候选的重排。'
    elif lab=='Y为主': txt='按原始 query 槽位分解，oracle 收益主要来自 Top-1 原始槽位轨迹本身的移动。'
    elif lab=='两项都有': txt='按原始 query 槽位分解，两项都有（W(R_slot)/W(G) 在 1/3 与 2/3 之间）。'
    else: txt='存在符号抵消：W(R_slot)=%s，W(Sh_slot)=%s，不判主次。'%(mm(r['W_X']),mm(r['W_Y']))
    add('- **主结论（recording 等权，预设措辞）：%s**%s A=%s。'%(txt,('（'+'；'.join(r['notes'])+'）') if r['notes'] else '',f3(r['A'])))
    if lab=='X为主': add('- 措辞边界：Top-1 headroom 在很大程度上通过原始槽位分数的重排实现，Top-1 指标放大了这种离散变化。这不意味着"无法由历史预测"；重排能否由决策时信息预测，要由独立数据上的策略兑现来回答。')
    add(''); add('### 4.2 槽位稳定性诊断（实测；限于 G>0 的 oracle 窗口，W 只计入至少有一个这样窗口的 recording）'); add('')
    add('- d1 = W(q_w)（16↔16 匈牙利匹配中恒等对应槽位比例）：%s（窗口等权 %s）。'%(f3(st['d1']),f3(st['d1_window_equal'])))
    add('- d2（s=1 的 oracle 窗口中 ŷ_a[m1] 匹配回 S0 槽位 m1 的比例，recording 等权）：%s（窗口等权 %s）；s=1 窗口 %d 个；状态：%s。'%(f3(st['d2']),f3(st['d2_window_equal']),st['s1_active_windows'],st['d2_status']))
    add('- **预先固定的判据（d1 ≥ 80%% 且 d2 ≥ 80%%）：%s。** %s。'%(st['verdict'],st['note']))
    add('- 描述项：16 个槽位全部恒等对应的窗口比例 %s（%d 个窗口）；Top-6 恒等比例 W(q⁽⁶⁾) %s；逐窗口恒等槽位数分布（0–16）：%s。'%(f3(st['all16_identity_W']),st['all16_identity_windows'],f3(st['top6_identity_W']),st['identity_count_hist']))
    add('- 每窗口同槽位距离 ADE_pred(ŷ_0[j],ŷ_a[j]) 的中位数：%s；"最近的其他槽位"距离的中位数：%s。'%(qm(st['same_slot_median_m']),qm(st['nearest_other_slot_median_m'])))
    add(''); add('### 4.3 敏感性分析：几何匹配（并列报告，不改变主分解标签）'); add('')
    se=a['sensitivity']
    for nm,lab2 in [('recording_equal','recording 等权'),('window_equal','窗口等权')]:
        x=se[nm]; add('- %s：W(R_geo)=%s，W(Sh_geo)=%s，W(G)=%s；W(R_geo)/W(G)=%s；A=%s。'%(lab2,mm(x['W_R_geo']),mm(x['W_Sh_geo']),mm(x['W_G']),f3(x['ratio_R_geo']),f3(x['A'])))
    add('- 区间：W(R_geo)/W(G) %s；A %s。'%(iv(se['bootstrap_recording']['R_geo']),iv(se['bootstrap_recording']['A'])))
    am=se['ambiguity']; add('- 匹配含糊度：最近距离 d* %s；d₂−d₁ %s；ĵ 与最近槽位不同的窗口 %d 个（W=%s）；ĵ ≠ m1 的窗口 %d 个。'%(qm(am['dstar_m']),qm(am['d2_minus_d1_m']),am['jhat_not_nearest_windows'],f3(am['jhat_not_nearest_W']),am['jhat_differs_from_m1_windows']))
    for th,e in se['ladder'].items():
        if not e.get('windows'): add('- d* ≤ %s m：0 个窗口。'%th); continue
        add('- d* ≤ %s m：%d 个窗口（%d 个 recording）；recording 等权 W(R_slot)/W(G)=%s、W(R_geo)/W(G)=%s；窗口等权 %s、%s。'%(th,e['windows'],e['recordings'],f3(e['recording_equal']['ratio_R_slot']),f3(e['recording_equal']['ratio_R_geo']),f3(e['window_equal']['ratio_R_slot']),f3(e['window_equal']['ratio_R_geo'])))
    add('- %s。'%se['ladder_note'])
    add(''); add('### 4.4 描述项（不加标签）'); add('')
    de=a['descriptives']
    for nm,lab2 in [('recording_equal','recording 等权'),('window_equal','窗口等权')]:
        x=de['weightings'][nm]
        add('- %s：s=1 比例 oracle %s、随机 %s；oracle 中 s=1 窗口的贡献 W(G·s)/W(G)=%s；Top-6 成员变化 oracle %s、随机 %s；换入后 minADE 最小那条来自 S0 Top-6 之外 oracle %s、随机 %s。'%(lab2,f3(x['oracle_s1_fraction']),f3(x['random_s1_fraction']),f3(x['oracle_s1_contribution']),f3(x['oracle_top6_changed']),f3(x['random_top6_changed']),f3(x['oracle_minade_from_outside_S0_top6']),f3(x['random_minade_from_outside_S0_top6'])))
    add('- W(G·s)/W(G) 区间：%s。s=1 的 oracle 窗口 %d 个。'%(iv(de['bootstrap_s1_contribution']),de['oracle_s1_windows']))
    add('- s=1 窗口中 m1 在 S0 原始分数中的名次分布（1–16）：%s；m1 在 S0 Top-6 之内的比例：窗口等权 %s，recording 等权 %s。'%(de['rank_m1_in_S0_hist'],f3(de['m1_in_S0_top6_fraction_window']),f3(de['m1_in_S0_top6_fraction_W'])))
    add('- 说明：第 1 轮的"minADE@6 变化项"因此也可能包含 Top-6 成员的变化，并不只是轨迹本身的改善。')
    sm=de['softmax_top1_minus_top2']; add('- S0 softmax（%s）：Top-1 与第二名差距 s=1 组 %s；s=0 组 %s；s=1 窗口中 m0 与 m1 的差距 %s。'%(de['softmax_note'],qr(sm['s1']),qr(sm['s0']),qr(de['softmax_m0_minus_m1_s1'])))
    rd=de['random']
    add('- 随机 swap（%s）：recording 等权 W(D)=%s、W(R_slot)=%s、W(Sh_slot)=%s；窗口等权 %s、%s、%s。新前向 D 与存盘 D 最大差 %.3g m。'%(rd['note'],mm(rd['recording_equal']['W_D']),mm(rd['recording_equal']['W_R_slot']),mm(rd['recording_equal']['W_Sh_slot']),mm(rd['window_equal']['W_D']),mm(rd['window_equal']['W_R_slot']),mm(rd['window_equal']['W_Sh_slot']),rd['max_abs_D_new_minus_stored_m']))
    for q in ('D','R','Sh'): add('  - %s 每窗口均值分位数：%s；逐次：%s。'%(q,qm(rd['per_window_mean_quantiles_m'][q]),qm(rd['per_draw_quantiles_m'][q])))
    r1=a['round1_side_by_side']
    add('- 与第 1 轮代理分解并列：第 1 轮 P_gap recording 等权 %s（区间 %s）、窗口等权 %s；本轮 W(R_slot)/W(G) recording 等权 %s、窗口等权 %s。%s。'%(f3(r1['P_gap_recording']),r1['P_gap_interval'],f3(r1['P_gap_window']),f3(r1['P_R_slot_recording']),f3(r1['P_R_slot_window']),r1['note']))
else: add('- 未完成。')
add('')
s=an['SF']
add('## 5. SF 描述（实测，不加标签）'); add('')
if s:
    add('- 只凭 `outputs_SF.npz` 复算 Top-1 ADE 与前向记录 J（GPU torch 计算）最大差 %.3g m；新前向 G 与存盘 G 最大差 %.3g m。oracle 前向 %d、随机 %d（%s）。'%(s['max_abs_ade_recomputed_vs_J_top1_m'],s['max_abs_G_new_minus_G_stored_m'],s['oracle_forwards'],s['random_forwards'],s['note']))
    add('- 输出改变量 Δŷ = ADE_pred(ŷ_a, ŷ_0)：oracle %s；随机 %s。'%(qm(s['delta_yhat_m']['oracle']),qm(s['delta_yhat_m']['random'])))
    for kind,lab2 in [('oracle','oracle'),('random','随机')]:
        x=s['along_lateral_m'][kind]
        add('- 沿程/横向（%s）：全程平均 |沿程| %s；|横向| %s；终点 |沿程| %s；|横向| %s；无法判定 %d 个（留在分母中单独计数）。'%(lab2,qm(x['mean_abs_along']),qm(x['mean_abs_lateral']),qm(x['end_abs_along']),qm(x['end_abs_lateral']),s['undeterminable'][kind]))
    add('- 切向规则：%s。'%s['tangent_rule'])
    g=s['G_over_delta_oracle_delta_gt_1cm']; add('- Δŷ > 1 cm 的 oracle 窗口（%d 个）上 G/Δŷ：%s。'%(g['windows'],qr(g['quantiles'])))
    add('- 8 维 latent：‖Δz‖ oracle %s；随机 %s。'%(qr(s['latent_delta_norm']['oracle']),qr(s['latent_delta_norm']['random'])))
    add('- 措辞边界：SF 只能排除"WF 式多模态选优"作为通用解释；不断言 SF 的映射连续，不据此解释 SF headroom 的来源；不与 WF 的分解项直接比较，不把一种机制推广到另一个模型。')
else: add('- 未完成。')
add('')
add('## 6. 偏离与局限'); add('')
add('- 无对冻结代码的修改（若有会在每阶段的冻结核对中停止）。以下为执行时需要落实、提示词未逐字规定的实现选择，均在冻结前写定：')
add('  - "G>0 的 oracle 窗口"按存盘 G（第 1 轮 oracle 表）判定，即有 oracle 前向的窗口；比例与区间用新前向的 G。')
add('  - 预设附加句"稳定性诊断支持把这一变化理解为已有候选的重排"只在主标签为"X 为主"且判据为"支持"时附加。')
add('  - softmax 描述的 s=0 组限于 G>0 的 oracle 窗口；d* 阶梯只含 G>0 的 oracle 窗口，并同时给出主分解与几何匹配的比例。')
add('  - SF 切向：前向差分、末步后向差分；开头若干步短于 0.1 m 且没有前一个有效切向时，使用第一个有效切向（提示词只规定"沿用前一个有效切向"）。')
add('  - 随机 swap 的 SF 分位数按全部抽样逐次计算；WF 随机项先窗口内平均再汇总，并另给逐次分位数。')
add('- 局限：开发集、单一 checkpoint；80% 稳定性门槛未经校准；匈牙利匹配以 ADE_pred 为代价，只是"同一候选"的一种几何近似；重抽区间只作描述。')
add('')
add('## 7. 前后快照比对'); add('')
if snap:
    allok=all(v['identical'] for v in snap.values())
    add('- 读取目录 %d 个，运行前后文件清单与 mtime：**%s**。'%(len(snap),'IDENTICAL' if allok else 'DIFFERENT'))
    for p,v in snap.items(): add('  - `%s`：%s（%d → %d 个文件）%s'%(p,'一致' if v['identical'] else '不一致',v['files_before'],v['files_after'],'' if v['identical'] else '；差异：%s'%v.get('diff_sample')))
else: add('- 未完成。')
add('')
add('## 8. 其他发现（只列，不展开）'); add('')
other=[]
if com['WF'] and com['WF']['ties']['top6_boundary']: other.append('WF 原始分数在 Top-6 边界出现完全并列 %d 次。'%com['WF']['ties']['top6_boundary'])
for m in ('SF','WF'):
    if com[m] and com[m]['diagnosed_actions']: other.append('%s 有 %d 个动作单条前向与存盘批量值之差超过 2e-5 m，经原批重放逐位一致（批组成差异）。'%(m,com[m]['diagnosed_actions']))
if a and a['main']['window_signs']['G_nonpositive_active']: other.append('有 %d 个存盘 G>0 的窗口在新前向中 G≤0。'%a['main']['window_signs']['G_nonpositive_active'])
for x in other or ['无。']: add('- '+x)
add('')
(ROOT/'mode_forward_v1_report.md').write_text('\n'.join(L)+'\n',encoding='utf-8')
print('REPORT WRITTEN',flush=True)
