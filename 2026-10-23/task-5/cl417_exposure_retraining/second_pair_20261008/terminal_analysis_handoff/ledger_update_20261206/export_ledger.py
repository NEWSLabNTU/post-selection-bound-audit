import json, pathlib, hashlib, sys

HERE=pathlib.Path(__file__).resolve().parent
T=HERE.parent
PAIR=T.parent
ROOT=PAIR.parent.parent
class Number(str): pass
def read(p): return json.loads(p.read_text(encoding='utf-8-sig'),parse_float=Number,parse_int=Number)
def dump(v):
    if isinstance(v,Number): return str(v)
    if isinstance(v,dict): return '{'+','.join(json.dumps(k,ensure_ascii=False)+':'+dump(x) for k,x in v.items())+'}'
    if isinstance(v,list): return '['+','.join(dump(x) for x in v)+']'
    return json.dumps(v,ensure_ascii=False)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

report=read(T/'terminal_report.json')
delivery=read(T/'TERMINAL_DELIVERY.json')
ops=read(PAIR/'CL417_SECOND_PAIR_R2_DELIVERY.json')
sign=read(PAIR/'CL417_SECOND_PAIR_SIGNING_INPUTS_241.json')
assert sha(T/'terminal_report.json')==delivery['local_artifacts']['terminal_report.json']['sha256']
assert sha(PAIR/'CL417_SECOND_PAIR_R2_DELIVERY.json')==delivery['second_pair_delivery']['sha256']
for f in ['effective_days.csv','leave_one.csv','terminal_bindings.json','window_supports.json.gz']:
    assert sha(T/f)==delivery['local_artifacts'][f]['sha256']

# Deduplicate only exactly identical coverage objects. Numeric lexemes remain strings
# of their original source tokens, emitted unmodified by dump().
coverage={}
coverage_reverse={}
def pack(v,key=''):
    if isinstance(v,dict):
        if key=='coverage' or key.endswith('_coverage'):
            text=dump(v)
            if text not in coverage_reverse:
                ident='coverage_'+str(len(coverage)+1)
                coverage_reverse[text]=ident
                coverage[ident]=v
            return {'$coverage_ref':coverage_reverse[text]}
        return {k:pack(x,k) for k,x in v.items()}
    if isinstance(v,list): return [pack(x) for x in v]
    return v
def unpack(v):
    if isinstance(v,dict):
        if list(v)==['$coverage_ref']: return coverage[v['$coverage_ref']]
        return {k:unpack(x) for k,x in v.items()}
    if isinstance(v,list): return [unpack(x) for x in v]
    return v
packed=pack(report)
assert dump(unpack(packed))==dump(report)
numeric=[]
def numbers(v,path=''):
    if isinstance(v,Number): numeric.append([path,str(v)])
    elif isinstance(v,dict):
        for k,x in v.items(): numbers(x,path+'/'+k)
    elif isinstance(v,list):
        for i,x in enumerate(v): numbers(x,path+'/'+str(i))
numbers(report)
(HERE/'SOURCE_NUMERIC_TOKENS.json').write_text(json.dumps(numeric,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

sources=[T/'terminal_report.json',T/'TERMINAL_DELIVERY.json',PAIR/'CL417_SECOND_PAIR_R2_DELIVERY.json',PAIR/'P6_after_second_r2.json',T/'P6_after_terminal.json',T/'effective_days.csv',T/'leave_one.csv',T/'window_supports.json.gz',T/'terminal_bindings.json',PAIR/'CL417_SECOND_PAIR_SIGNING_INPUTS_241.json',ROOT/'cl131_post_seed2_tools/phase_b/ssh_log/5664_10.4.42.241/stdout.txt',T/'tight_wide_continuation/executor_delivery/TIGHT_WIDE_DELIVERY.json',T/'tight_wide_continuation/executor_delivery/TIGHT_WIDE_EXCLUSION.json',T/'review_01/recomputation.json',T/'tight_wide_continuation/review_results/recomputation.json',ROOT/'cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md',ROOT/'cl844_cl417_design_amendment_01/AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md',ROOT/'cl857_cl417_handoff_session_2/gate_cl844/RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md',ROOT/'cl967_heldout7b_item7_receipt_check/CHECK_CL967_ITEM7_EXPOSURE_RECEIPT_INPUTS.md',HERE/'OWNER_LEDGER_EXCERPT.txt']
for p in sources: assert p.is_file(),p

lines=[f'CL417 第二对 M_X / M_Y 完整结果入账与本线结案 — {sys.argv[1]}（台北）',
'本条按交付原件补齐结果，不凭聊天近似数录入。科学结果单位沿原件为 mm；原数值字符串直接提取，保留全部小数位、符号、指数写法与 null，不重新舍入。下面同时纳入首对、第二对和合并结果，以免割裂第二对的意义。',
'结案范围：第二对训练、F3、评分、持久化、T6、同臂对账、封存、两对终局及既定 dev 敏感性已经完成，tight/wide 后补交付已补齐旧报告的唯一 dev 缺项。本次将 CL417 交叉重训与 dev 分析执行线记为结案。',
'后续归属：冻结设计第 57、198、218 行及修订 01 r5 规定的第二对终局/第三层未启用安排不要求再追加训练或评分；留出线承担第 7 项回执汇编和登记的四个暴露边际。CL967 已核对本线交接输入。论文写法仍按台账 12-05 15:15 记录保留待讨论，不出读法修订、不因此增加本线实验工作。留出分析属于后续研究阶段，不把本线已完成结果再记为待完成。',
'科学解释：三指标两次删表对比的点值均异号，当前没有一致的跨种子点值方向；J、H 未达冻结精度目标，Hdel 达精度目标但方向未定。第二对提供对训练随机路径敏感性的实际证据，两对仍不能充分刻画训练随机性。tight/wide 后首对负点值保留；主分析终局没有改变。论文可进一步讨论效应量级及边界，但不把待讨论写法混入冻结终局。',
'披露：训练正对照 FAIL、已接受的 r5 让步及第二对 disturbed=true 保留。没有读取新的原始标签、没有连接服务器，本次仅使用既有合法放行的交付原件。',
'一、第二对及合并关键结果（原始数值字符串）',
'指标 | 第二对 e | 第二对 lower | 第二对 upper | 第二对车号刀切 SE | 合并 e | 合并 lower | 合并 upper']
for q in ['J','H','Hdel']:
    m=report['metrics'][q]; s=m['supports']['second_common']; b=s['bands']['e']; c=m['supports']['pooled']['bands']['e']
    se=s['jackknife'].get('se_mm',s['jackknife'].get('se'))
    assert se is not None,s['jackknife'].keys()
    lines.append(' | '.join([q,str(b['point']),str(b['lower']),str(b['upper']),str(se),str(c['point']),str(c['lower']),str(c['upper'])]))
lines += ['二、训练结束原始回执（原文，采样为交付时刻，不是当前服务器状态）',sources[10].read_text(encoding='utf-8-sig'),
'三、第二对准备与身份验收记录（签认前历史版本；迁移后实际用途与输出以紧接的 r2 完成交付为准）']
for key in ['seed','second_pair_binding','arm_receipts','label_free_acceptance']:
    lines.append(key+' = '+dump(sign[key]))
lines += ['四、r2 四项用途完成、全部产物路径/SHA 与 P6 交付索引（原文）', (PAIR/'CL417_SECOND_PAIR_R2_DELIVERY.json').read_text(encoding='utf-8-sig'),
'五、全部终局科学结果（无结果删节）',
'包括全部指标、四种支持、六列点与带、退化计数、刀切 SE/逐车剔除、逐车日值、城市/日期/车辆敏感性、三正式系统安慰剂、两对差、触发原记录和终局解释。仅把完全相同的 coverage 对象换为下方字典引用，可无损还原；数值字符串不变。旧 exclusion/source_not_bound 状态属于该原件生成时刻，由第六部分后补交付取代。']
for k,v in packed.items():
    if k=='metrics':
        for q,m in v.items():
            for name,value in m.items(): lines.append('metrics.'+q+'.'+name+' = '+dump(value))
    else: lines.append(k+' = '+dump(v))
lines.append('coverage_dictionary = '+dump(coverage))
lines += ['六、已完成的 tight/wide 全精度剔窗与覆盖（首对敏感性，不冒称第二对重新剔窗）',(T/'tight_wide_continuation/executor_delivery/TIGHT_WIDE_EXCLUSION.json').read_text(encoding='utf-8-sig'),
'七、数据原件与核对来源',
'逐窗/逐动作评分原件的路径与 SHA 已完整保留在第四部分索引；本次不把未读取的远端原始动作表声称为已复制到在线台账。终局全量汇总、日表与留一结果原件如下，源文件均保持不变。']
lines += [str(p)+'\nSHA-256 '+sha(p) for p in sources]
body='\n\n'.join(lines)+'\n'
(HERE/'LEDGER_APPEND.txt').write_text('\n'+body,encoding='utf-8')
(HERE/'EXPORT_RECORD.json').write_text(json.dumps({'sources':{str(p):sha(p) for p in sources},'terminal_numeric_tokens':len(numeric),'lossless_coverage_roundtrip':True,'payload_chars':len(body),'payload_sha256':sha(HERE/'LEDGER_APPEND.txt')},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'chars':len(body),'numeric_tokens':len(numeric),'payload_sha256':sha(HERE/'LEDGER_APPEND.txt'),'keys_jackknife':list(report['metrics']['J']['supports']['second_common']['jackknife'])},ensure_ascii=True))
