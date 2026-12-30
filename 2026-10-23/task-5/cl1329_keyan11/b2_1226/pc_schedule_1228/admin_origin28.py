from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'RESOURCE_RULE_PARALLEL_20261228.md','ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d','643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3')

import re
files=[
 "cl_mainline_coord_resume_20261226/takeover/CLOSE_CUSTODY_PC_20261227.md",
 "cl_mainline_coord_resume_20261226/takeover/COORDINATOR_UPDATE_20261226_r3.md",
 "cl_mainline_coord_resume_20261226/takeover/CORRECTION_AND_PREP_FALLBACK_SUPP02_20261226.md",
 "cl_mainline_coord_resume_20261226/takeover/DISPATCH_B3_SPEED_SYNTH_20261226.md",
 "cl_mainline_coord_resume_20261226/takeover/DISPATCH_FALLBACK_PC_20261226.md",
 "cl_mainline_coord_resume_20261226/takeover/DISPATCH_FALLBACK_SUPP01_SAME_WINDOWS_PC_20261226.md",
 "cl_mainline_coord_resume_20261226/takeover/DISPATCH_NDP_FIRST_BINDING_PC_20261227.md",
 "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PREP_AND_GATE_20261226.md",
 "cl_mainline_coord_resume_20261226/takeover/DISPATCH_R5_FOUR_CHECKS_SYNTH_PC_20261226.md",
 "cl_mainline_coord_resume_20261226/takeover/DISPATCH_WOMD_FIRST_ID_241_20261227.md",
 "cl_mainline_coord_resume_20261226/takeover/DISPATCH_WOMD_FOUR_FIELDS_PC_20261227.md",
 "cl_mainline_coord_resume_20261226/takeover/PAPER_RECEIPTS_20261226.md",
 "cl_mainline_coord_resume_20261226/takeover/PREP_241_FALLBACK_CUSTODY_20261227.md",
 "cl_mainline_coord_resume_20261226/takeover/PREP_CARDS_AND_NONLABEL_ID_20261227.md",
 "cl_mainline_coord_resume_20261226/takeover/PREP_WOMD_FIRST_ID_241_20261227.md",
 "cl_mainline_coord_resume_20261226/takeover/RECEIPT_AND_DISPATCH_FALLBACK_COLUMNS_20261226.md",
 "cl_mainline_coord_resume_20261226/takeover/RECEIPT_B3_SPEED_SYNTH_20261226.md",
 "cl_mainline_coord_resume_20261226/takeover/RECEIPT_CARD27_BYTE27_20261227.md",
 "cl_mainline_coord_resume_20261226/takeover/RECEIPT_FALLBACK_COLUMNS_AND_QUEUE_20261226_r2.md",
 "cl_mainline_coord_resume_20261226/takeover/RECEIPT_FALLBACK_SAME_WINDOWS_20261226.md",
 "cl_mainline_coord_resume_20261226/takeover/RECEIPT_R5_FOUR_AND_WATCH_20261226_r3.md",
 "cl_mainline_coord_resume_20261226/takeover/RECEIPT_R5_SUPP01_20261226_r2.md",
 "cl_mainline_coord_resume_20261226/takeover/RECEIPT_R5_SUPP02_20261226.md",
 "cl_mainline_coord_resume_20261226/takeover/RECEIPT_WOMD_FIRST_ID_241_20261227.md",
 "cl_mainline_coord_resume_20261226/takeover/RECEIPT_WOMD_FOUR_FIELDS_PC_20261227.md",
 "cl_mainline_coord_resume_20261226/takeover/RESOLVE_W4ID241_DOC_20261227.md",
 "cl_mainline_coord_resume_20261226/takeover/RULING_FALLBACK_PLAN_HEADER_20261226.md",
 "cl1329_keyan11/b2_1226/pc_byte27_1227/HANDOFF_BYTE27_CARD243_PC_20261227.md",
 "cl1329_keyan11/b2_1226/pc_fallback_custody_1227/HANDOFF_CUSTODY_PC_20261227.md",
 "cl1329_keyan11/b2_1226/pc_fallback_folds_1226/CHECKLIST_FOLD_TOTALS_PC_20261226.md",
 "cl1329_keyan11/b2_1226/pc_fields_four_1227/HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md",
 "cl1329_keyan11/b2_1226/pc_handover_1226_01/B3_CROSSWALK_20261226.md",
 "cl1329_keyan11/b2_1226/pc_ndp_first_binding_1227/HANDOFF_NDP_FIRST_BINDING_PC_20261227.md"
]
print('Administrative approvals and receipts only. No claim dependencies followed.')
omit=re.compile(r'私有|私件|受限|密文|借菜单|donor|Dense|/mnt/|/home/|[A-Za-z]:[\\/]|内容数值|查看器|逐窗值|真值数|封存|单行|原表值|trace.cuts|[0-9]+\.[0-9]+\s*mm', re.I)
hit=re.compile('前提|同窗|合计|核定|尚|不得|核收|已收|不收|未收|接收|已交|停|未发|未交|缺|不发|许可|授权|另批|补位|上界|配对|同首选|第九|执行|脚本|只做|下一|已有|限于|候选|限本机|只在|只限|实做|接线|待|未证|独立|本人|不接|不进|并行|原批|开工|实取|首颗|首粒|收齐|取数|受托|原域|原件|可用|下一|核过|复核|清点|适配|另发|原岗|新单|仍|启动|证据|落点|核符|接手|可接|可做|拿到|范围|真实|交付|入口|实跑|科研|分工|不动|制约|判明|上线|已知|交还|任务|操作|原列|身份|仅|开站|卡点|核对|完成|可供|实读|原单|交办|合成|自身|确认|阶段|重用|满足|依据|可办|解冻')
for file in files:
    p=T/file
    r=p.with_name('CLAIMS_'+p.stem+'.txt')
    print('ADMIN',file)
    v=r.read_text('utf-8-sig').splitlines()
    ck('tail',v[-1],'RESULT: PASS')
    x=p.read_bytes()
    ck('draft',v[1],'draft sha256 after fill: '+hashlib.sha256(x).hexdigest())
    for i,row in enumerate(x.decode('utf-8-sig').splitlines(),1):
        if row.startswith(chr(96)*3+'claims'):break
        if not row.strip() or row.startswith(('C0','| C','[C0','- C0')):continue
        for part in re.split('(?<=[。；])',row):
            if omit.search(part) or not hit.search(part):continue
            msg=re.sub(r'\[C\d+\]|[A-Fa-f0-9]{16,}|\S+[/\\]\S+|[-+]?\d+\.\d+', '',part)
            print(i,msg[:320])
print('Other possibly relevant administrative title candidates, top level only')
for p in sorted(A.glob('*.md')):
    if p.name.startswith(('RECEIPT','QUEUE','STATUS','PREP','DISPATCH','UPDATE','HANDOVER','CLOSE','REPORT','RULING','REVIEW','CHECKPOINT','PROGRESS','PLAN','RETURN','TAKEOVER')) and not omit.search(p.name) and not re.search('MTR|PRIVATE|SEALED|RESTRICTED|SECRET|HOLDOUT|TRUTH|VIEWER|SINGLE_ROW|OWNER_ONCE|trace.cuts',p.name,re.I) and p.as_posix().split('/')[-1] not in {Path(q).name for q in files}:
        print('title only',p.name)
print('End of index',len(files),'PC administration files + adjacent claims. No data or station verification.')
