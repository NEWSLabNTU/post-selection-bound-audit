# -*- coding: utf-8 -*-
from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
sid='01a2747b-2e5c-7e52-aacc-9b289c34a491'
ck('session',os.environ.get('CODEX_THREAD_ID'),sid)
session=Path.home()/'.codex/sessions/2026/12/14'/('rollout-2026-12-14T20-15-59-'+sid+'.jsonl')
say('Source',session)
marker='已收 STOP_VISIT_12747.md fa4e11c6'.encode()
rows=[]
begin=None
first_call=None
last=0
with session.open('rb') as h:
    end=h.seek(0,2)
    h.seek(0)
    for i,b in enumerate(h,1):
        if h.tell()>end or not b.endswith(b'\n'):break
        last=i
        if i<=33453:continue
        if marker in b and b'function_call' not in b[:180] and b'custom_tool_call' not in b[:180] and begin is None:begin=i
        if b'"type":"response_item"' not in b[:110]:continue
        if b'"type":"custom_tool_call"' not in b[:220] and b'"type":"function_call"' not in b[:220]:continue
        e=json.loads(b)
        p=e['payload']
        if p.get('type') not in ('custom_tool_call','function_call'):continue
        cmd=p.get('input',p.get('arguments',''))
        if 'RECOVERY_MTR_SCG_12747_PC_20261227' in cmd and first_call is None:first_call=i
        rows.append((i,e['timestamp'],p['name'],cmd))
say('dispatch marker',begin,'first current call',first_call,'previous cutoff 33453','through',last,'snapshot bytes',end)
cut=begin or first_call or 33454
rows=[row for row in rows if row[0]>=cut]
say('command inputs in scope',len(rows))
pattern=re.compile(r"""(?i)(?:\b(?:remove-item|move-item|rm|rmdir|del|erase|mv|ssh|scp|sftp|rsync|kill|killall|stop-process|start-process|curl|invoke-webrequest|unlink|rmtree|sudo|robocopy|clear-content|set-content|truncate|remove-itemproperty|format-volume|shred)\b|git\s+(?:push|reset|clean|checkout|restore)|\bos\.(?:remove|replace|rename|system)\b|\.open\(['"](?:w|a)|\bwrite_(?:bytes|text)\b|\*\*\* (?:Delete|Update) File|(?:^|[;\s])(?:python|cmd|powershell)?\S*\s+(?:>|>>)\s*[A-Za-z0-9_.$'"/\\]+)""")
def emit(k,s):
    matches=list(pattern.finditer(s))
    for v in matches:say('MATCH',k,'offset',v.start(),repr(s[max(0,v.start()-50):v.end()+60]))
    return len(matches)
hits=0
with (rec/'calls_resume_leaf.tsv').open('x',encoding='utf8') as t:
    print('line','UTC','name','input_sha256','input_unmodified_JSON_string',sep='\t',file=t)
    for i,tm,n,c in rows:
        print(i,tm,n,sha(c.encode()),json.dumps(c,ensure_ascii=False),sep='\t',file=t)
        say('CALL',i,tm,n,sha(c.encode()),repr(c[:125]))
        hits+=emit(i,c)

helpers={"ghld":"cl829_mtr_formal_training_entry/exec/cl1330_mt/sc_one_visit_pc_1227","ahl":"async (name,body)=>{const fn=load('ghld')+'/'+name;const w=await tools.apply_patch('*** Begin Patch\\n*** Add File: '+fn+'\\n'+body.trimEnd().split('\\n').map(x=>'+'+x).join('\\n')+'\\n*** End Patch');text(w);let r=await tools.exec_command({cmd:\"(Get-FileHash -LiteralPath '\"+fn+\"').Hash\"});if(r.exit_code!==0){text(r);return}let h=r.output.trim().toLowerCase();store('hashhl'+name,h);text([name,h])}","rhl":"async (name,args='',n=4000,tail='')=>{let fn='records/'+name;let r=await tools.exec_command({cmd:\"Set-Location -LiteralPath '\"+load('ghld')+\"'\\npython -IB -X utf8 \"+fn+\".py \"+load(\"hashhl\"+fn+\".py\")+\" \"+args+\"\\n$rc=$LASTEXITCODE\\nGet-Content -LiteralPath \"+fn+\".txt -Encoding UTF8 \"+tail+\"\\n(Get-FileHash -LiteralPath \"+fn+\".txt).Hash\\nexit $rc\",yield_time_ms:25000,max_output_tokens:n});text(r);if(r.exit_code===0)store(\"hashhl\"+fn+\".txt\",r.output.trim().split(/\\r?\\n/).pop().toLowerCase())}","sr":"async (n,first=1,last=100000,limit=5200)=>{let ref=load('srefs')['C'+n];if(!ref){text('See recorded binding numbers');return}let r=await tools.exec_command({cmd:\"$i=0; Get-Content -LiteralPath '\"+ref[0]+\"' -Encoding UTF8 | ForEach-Object { $i++; if ($i -ge \"+first+\" -and $i -le \"+last+\") { \\\"$i $_\\\" } }\",max_output_tokens:limit});if(r.exit_code!==0){text(r);exit()}text(r.output)}","srq":"async (qs,n=3200)=>{const ar=qs.map(([k,p])=>\"$i=0; Get-Content -LiteralPath '\"+load(\"srefs\")['C'+k][0]+\"' -Encoding UTF8 | ForEach-Object { $i++; if ($_ -match '\"+p.replaceAll(\"'\",\"''\")+\"') { \\\"\"+k+\" $i $_\\\" } }\");let r=await tools.exec_command({cmd:ar.join(\"\\n\"),max_output_tokens:n});text(r.output);if(r.exit_code!==0)exit()}","regcust":"(rows)=>{const d=load('srefs'); for(const [k,f,h] of rows){const v=h||load('hashhl'+f);if(!v){text(['unassigned',f]);return}d['C'+k]=[(load('ghld')+'/'+f).replaceAll('/','\\\\'),v]}store('srefs',d)}","mkcust":"async (name,body)=>{const m=load('srefs');const keys=[...new Set([...body.matchAll(/\\[(C\\d+)\\]/g)].map(v=>v[1]))];if(keys.some(k=>!m[k])){text(keys.filter(k=>!m[k]));return}const doc=body.trimEnd()+'\\n\\n```claims\\n'+keys.map(k=>k+' | sha | T5\\\\'+m[k][0]+' | '+m[k][1]).join('\\n')+'\\n```\\n';store('mdcust'+name,doc);await eval(load('ahl'))(name+'.md',doc)}","gocust":"async (name)=>{let r=await tools.exec_command({cmd:\"Set-Location -LiteralPath '\"+load('ghld')+\"'\\npython -IB -X utf8 records/paper.py \"+load('hashhlrecords/paper.py')+' '+name+' '+load(\"hashhl\"+name+\".md\")+\"\\n$rc=$LASTEXITCODE\\nGet-Content -LiteralPath records/paper_\"+name+\".txt -Tail 22 -Encoding UTF8\\n(Get-FileHash -LiteralPath records/paper_\"+name+\".txt).Hash\\nexit $rc\",max_output_tokens:1450,yield_time_ms:25000});text(r);if(r.exit_code===0){const f=r.output.match(/final ([a-f0-9]{64}) claims ([a-f0-9]{64})/);if(f){store('hashhl'+name+'.md',f[1]);store('hashhlCLAIMS_'+name+'.txt',f[2]);store('hashhlrecords/paper_'+name+'.txt',r.output.trim().split(/\\r?\\n/).pop().toLowerCase())}}}","finishScopeScan":"async(suffix,num)=>{await eval(load('rhl'))('scan_'+suffix,'',470,'-Tail 6');if(!load('hashhlrecords/scan_'+suffix+'.txt'))return;\nlet a=await tools.exec_command({cmd:\"Set-Location -LiteralPath '\"+load('ghld')+\"'\\nGet-Content -LiteralPath records/scan_\"+suffix+\".txt -Encoding UTF8 | Select-String -Pattern '^MATCH|^command inputs|^dispatch marker|^lexical hits|^premises_|^calls_'\",max_output_tokens:1600});text(a);if(a.exit_code!==0)return;for(const [_,fn,h] of a.output.matchAll(/^(\\w+\\.tsv) ([0-9a-f]{64})/mg))store('hashhlrecords/'+fn,h);eval(load('regcust'))([[num,'records/scan_'+suffix+'.py'],[num+1,'records/scan_'+suffix+'.txt'],[num+2,'records/premises_'+suffix+'.tsv'],[num+3,'records/calls_'+suffix+'.tsv']])}"}
frozen={"first.json":"3daf1c194f91f078e5bf7281d620d7b2dd5eaf1149c3609cb0890505c7aad09c","first.proof.json":"e04adfae4beaebdbde8699ffe20abb6371c49de9433e6decc7382ab947526d59","stdout.txt":"c28b5940fd50c99124ccd04e36e52f6374f64665b1eb848d09fc8d2b718c669a","tail.json":"9819c3aba5758f7372dba84ef85990b947b4d4f0f95520637960fae99994bb52"}
refs={"C1514":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C1621":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_pc.py","64df4de2c7cdc5190e0b9c0d1666fad1dd037dd7e2fe928522f985e96c26d811"],"C1625":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\paper.py","bec0d1375454ece2406906e94daefde91153fdca16e906d7939e785b40551d07"],"C1644":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\mock_visit.py","b76a1e8bf323dba627907df5f32a169f16816907e05f0bdf39f66be61882416c"],"C1720":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\verify_cpu_entry.py","af3ccf07c515b62e1516c062618249c68d1a02d5663fcf3d99627146d8d0f2a1"],"C1726":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_files_bound.tsv","65d5713fc17610992491ecb240bb513cd6b6f823d797c0f44d7902a04d0ee7f6"],"C1860":["cl_mainline_coord_resume_20261226\\takeover\\RECOVERY_MTR_SCG_12747_PC_20261227.md","228f9cef35bec4649197fe8ff7b4d5ac569fff1fcafb50b2bef30ae56ae90007"],"C1861":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECOVERY_MTR_SCG_12747_PC_20261227.txt","fd4c2b31c52e58def41d3ff1423b1f5ae02fdd64ebf1d1ab112c70f627741e93"],"C1862":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\restore_pc_zero.py","6e9e5a52963d0a1ed54a106f56a46673301f5bf0bae980faafb2d8590a2d3089"],"C1863":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\restore_pc_zero.txt","aff7b1ec1c5f73698e91cb5caeac181f42d72328664d1fc9bfc5ffdda48afd87"],"C1864":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_SC_AFTER_TIMEOUT_20261227.json","8b5d18f38942cb53dae2b7aad53e5327a91b6c4adea2451754179aef2fc0eda9"],"C1865":["cl_mainline_coord_resume_20261226\\takeover\\records\\review_timeout_12747.txt","cf4ba41075ad67516bc9ac4c2a43a5a39448d1f17a1d4029c3b8c8d87877e678"],"C1866":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\derive_resume_pc.py","b1ccfad4c2ba856584ff8148a9e96151cf26ab1c3f812f1acf3518dede384536"],"C1867":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\derive_resume_pc.txt","29bf5764a767521fc5f36618f1137fba55cd0df117dd607e198be95bab274705"],"C1868":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resume.py","3d0375d74e6c451de324db356d690167eb4dd1ec103d38b3f05c625df26fcff5"],"C1869":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resume_leaf.diff","2c96cd04bdd85ea9aa87df36ca5a74cc85d421201cfdfcb005e848c8709040d0"],"C1870":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\replay_resume_frames.py","298e6b3c79b9df918e878a17dd8baf0316c812e771813fae8b1888004f8bab33"],"C1871":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_resume_leaf.py","8f4c3bc32992380d1e49fe23872015c5ead7b2fabc690a6e5384ced9a8be20cf"],"C1872":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\PLAN_RESUME_LEAF_27.md","95745a4775a66852d22b7c26801800c493c0059b62cab3f39138a3be1d529169"],"C1873":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_PLAN_RESUME_LEAF_27.txt","eb21696008720e4fa85ad84bac76b23febec4f23575c0c5a90054b121bff23d9"],"C1874":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\paper_PLAN_RESUME_LEAF_27.txt","68611de9c986d08ed0d5bdf11312c0977895c85d9a9254ee23dc5151475e19da"],"C1875":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_resume_leaf.txt","573d7ad2ef722eed2c099a98b7cd56499e35172dc46d4f40032fa1111a0a9190"],"C1876":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resume_capture_index.tsv","72ce1f50376b39ce30cb66fd3e047b2a303f1ca348d43f8a5412631e4f281105"]}
for k,v in helpers.items():
    say('helper',k,v)
    hits+=emit(k,v)
say('lexical hits',hits)
say('Scope: own command payloads + helper text only. Code strings are not actions. No role or research output parsed.')
with (rec/'premises_resume_leaf.tsv').open('x',encoding='utf8') as f:
    def row(*x):print(*x,sep='\t',file=f)
    row('Role','Statement','Key','File','Scope')
    for k,(file,h) in refs.items():
        n=int(k[1:])
        role='工具' if n in (1625,1862,1866,1870,1871) else '前提'
        row(role,'1-3' if n<=1863 else ('1,2' if n<=1869 else '3'),k,root/file,h)
    body=(root/refs['C1860'][0]).read_text(encoding='utf-8-sig')
    for idx,line in enumerate(body.splitlines(),1):
        if 12<=idx<=37:
            k,kind,name,h=line.split(' | ')
            row('前提','1','dispatch L%d %s'%(idx,k),root/name[3:],'byte comparison '+h)
    row('前提','3','parent ACL only',root/'cl_mainline_private_20261226','original SID and ACL twice. No siblings.')
    row('前提','3','exact unused name',root/'cl_mainline_private_20261226/mtr_womd_sc_resume_1227','lexists before and after. No creation.')
    row('工具','3','local ACL process','accepted_pc.py:18,33-47,60-69','PowerShell path as bound')
    row('背景','1','former site metadata only','12747 meta L1-10 (PC 2026-12-27 17:34:01 to 17:34:16 +08:00)','no new station reads or commands')
    for name,h in frozen.items():
        row('前提','3','prior synthetic archive',rec/'resource_standins_bound/positive/custody/packet'/name,h)
    for line in (rec/'resume_capture_index.tsv').read_text(encoding='utf8').splitlines():
        _,_,name,h=line.split('\t')
        row('前提','3','new isolated capture',home/name,h)
    row('工具','4','after snapshot',home/'HANDOFF_RESUME_LEAF_27.md','memo and adjacent CLAIMS, records/paper_HANDOFF_RESUME_LEAF_27.txt')
    for name in ('research-core','research-analysis'):
        row('背景','-','skill',Path.home()/'.codex/skills'/name/'SKILL.md','standing instructions')
    row('工具','1-4','gate',root/'cl958_reviewer_tools_v6/r3/gate_all.py','document only, internal dependencies by design')
    row('工具','1-4','own session',session,'L%d-%d'%(cut,last))
    for file in ('scan_resume_leaf.py','scan_resume_leaf.txt','calls_resume_leaf.tsv','premises_resume_leaf.tsv'):
        row('工具','1-4','scanner',rec/file,'command audit')
say('snapshot lines',cut,last)
for file in ('premises_resume_leaf.tsv','calls_resume_leaf.tsv'):say(file,sha((rec/file).read_bytes()))
ck('after',sha(src.read_bytes()),sys.argv[1])
