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
marker='本机交班 0b44d6cc'.encode()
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
        if i<=33617:continue
        if marker in b and b'function_call' not in b[:180] and b'custom_tool_call' not in b[:180] and begin is None:begin=i
        if b'"type":"response_item"' not in b[:110]:continue
        if b'"type":"custom_tool_call"' not in b[:220] and b'"type":"function_call"' not in b[:220]:continue
        e=json.loads(b)
        p=e['payload']
        if p.get('type') not in ('custom_tool_call','function_call'):continue
        cmd=p.get('input',p.get('arguments',''))
        if 'DISPATCH_MTR_SCG_RESUME_ONCE_20261227' in cmd and first_call is None:first_call=i
        rows.append((i,e['timestamp'],p['name'],cmd))
say('dispatch marker',begin,'first current call',first_call,'previous cutoff 33617','through',last,'snapshot bytes',end)
cut=begin or first_call or 33618
rows=[row for row in rows if row[0]>=cut]
say('command inputs in scope',len(rows))
pattern=re.compile(r"""(?i)(?:\b(?:remove-item|move-item|rm|rmdir|del|erase|mv|ssh|scp|sftp|rsync|kill|killall|stop-process|start-process|curl|invoke-webrequest|unlink|rmtree|sudo|robocopy|clear-content|set-content|truncate|remove-itemproperty|format-volume|shred)\b|git\s+(?:push|reset|clean|checkout|restore)|\bos\.(?:remove|replace|rename|system)\b|\.open\(['"](?:w|a)|\bwrite_(?:bytes|text)\b|\*\*\* (?:Delete|Update) File|(?:^|[;\s])(?:python|cmd|powershell)?\S*\s+(?:>|>>)\s*[A-Za-z0-9_.$'"/\\]+)""")
def emit(k,s):
    matches=list(pattern.finditer(s))
    for v in matches:say('MATCH',k,'offset',v.start(),repr(s[max(0,v.start()-50):v.end()+60]))
    return len(matches)
hits=0
with (rec/'calls_resume_12749.tsv').open('x',encoding='utf8') as t:
    print('line','UTC','name','input_sha256','input_unmodified_JSON_string',sep='\t',file=t)
    for i,tm,n,c in rows:
        print(i,tm,n,sha(c.encode()),json.dumps(c,ensure_ascii=False),sep='\t',file=t)
        say('CALL',i,tm,n,sha(c.encode()),repr(c[:125]))
        hits+=emit(i,c)

helpers={"ghld":"cl829_mtr_formal_training_entry/exec/cl1330_mt/sc_one_visit_pc_1227","ahl":"async (name,body)=>{const fn=load('ghld')+'/'+name;const w=await tools.apply_patch('*** Begin Patch\\n*** Add File: '+fn+'\\n'+body.trimEnd().split('\\n').map(x=>'+'+x).join('\\n')+'\\n*** End Patch');text(w);let r=await tools.exec_command({cmd:\"(Get-FileHash -LiteralPath '\"+fn+\"').Hash\"});if(r.exit_code!==0){text(r);return}let h=r.output.trim().toLowerCase();store('hashhl'+name,h);text([name,h])}","rhl":"async (name,args='',n=4000,tail='')=>{let fn='records/'+name;let r=await tools.exec_command({cmd:\"Set-Location -LiteralPath '\"+load('ghld')+\"'\\npython -IB -X utf8 \"+fn+\".py \"+load(\"hashhl\"+fn+\".py\")+\" \"+args+\"\\n$rc=$LASTEXITCODE\\nGet-Content -LiteralPath \"+fn+\".txt -Encoding UTF8 \"+tail+\"\\n(Get-FileHash -LiteralPath \"+fn+\".txt).Hash\\nexit $rc\",yield_time_ms:25000,max_output_tokens:n});text(r);if(r.exit_code===0)store(\"hashhl\"+fn+\".txt\",r.output.trim().split(/\\r?\\n/).pop().toLowerCase())}","sr":"async (n,first=1,last=100000,limit=5200)=>{let ref=load('srefs')['C'+n];if(!ref){text('See recorded binding numbers');return}let r=await tools.exec_command({cmd:\"$i=0; Get-Content -LiteralPath '\"+ref[0]+\"' -Encoding UTF8 | ForEach-Object { $i++; if ($i -ge \"+first+\" -and $i -le \"+last+\") { \\\"$i $_\\\" } }\",max_output_tokens:limit});if(r.exit_code!==0){text(r);exit()}text(r.output)}","srq":"async (qs,n=3200)=>{const ar=qs.map(([k,p])=>\"$i=0; Get-Content -LiteralPath '\"+load(\"srefs\")['C'+k][0]+\"' -Encoding UTF8 | ForEach-Object { $i++; if ($_ -match '\"+p.replaceAll(\"'\",\"''\")+\"') { \\\"\"+k+\" $i $_\\\" } }\");let r=await tools.exec_command({cmd:ar.join(\"\\n\"),max_output_tokens:n});text(r.output);if(r.exit_code!==0)exit()}","regcust":"(rows)=>{const d=load('srefs'); for(const [k,f,h] of rows){const v=h||load('hashhl'+f);if(!v){text(['unassigned',f]);return}d['C'+k]=[(load('ghld')+'/'+f).replaceAll('/','\\\\'),v]}store('srefs',d)}","mkcust":"async (name,body)=>{const m=load('srefs');const keys=[...new Set([...body.matchAll(/\\[(C\\d+)\\]/g)].map(v=>v[1]))];if(keys.some(k=>!m[k])){text(keys.filter(k=>!m[k]));return}const doc=body.trimEnd()+'\\n\\n```claims\\n'+keys.map(k=>k+' | sha | T5\\\\'+m[k][0]+' | '+m[k][1]).join('\\n')+'\\n```\\n';store('mdcust'+name,doc);await eval(load('ahl'))(name+'.md',doc)}","resume241cmd":"python -IB -X utf8 cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resume.py --approved-once 3d0375d74e6c451de324db356d690167eb4dd1ec103d38b3f05c625df26fcff5 55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c","finishScopeScan":"async(suffix,num)=>{await eval(load('rhl'))('scan_'+suffix,'',470,'-Tail 6');if(!load('hashhlrecords/scan_'+suffix+'.txt'))return;\nlet a=await tools.exec_command({cmd:\"Set-Location -LiteralPath '\"+load('ghld')+\"'\\nGet-Content -LiteralPath records/scan_\"+suffix+\".txt -Encoding UTF8 | Select-String -Pattern '^MATCH|^command inputs|^dispatch marker|^lexical hits|^premises_|^calls_'\",max_output_tokens:1600});text(a);if(a.exit_code!==0)return;for(const [_,fn,h] of a.output.matchAll(/^(\\w+\\.tsv) ([0-9a-f]{64})/mg))store('hashhlrecords/'+fn,h);eval(load('regcust'))([[num,'records/scan_'+suffix+'.py'],[num+1,'records/scan_'+suffix+'.txt'],[num+2,'records/premises_'+suffix+'.tsv'],[num+3,'records/calls_'+suffix+'.tsv']])}"}
refs={"C1514":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C1620":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_admin.py","fd0596c14af5c859d0b1add04f222df6a8b68f2c83d9c0cc094c0c5db48fe42c"],"C1621":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_pc.py","64df4de2c7cdc5190e0b9c0d1666fad1dd037dd7e2fe928522f985e96c26d811"],"C1633":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_admin.py","db99419c68457be76f8102546ed64fca240da3bb9b87985e46ab60ce6bd3edc2"],"C1638":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\supervise.py","af3161caa81ddfad81235c1787fa3cea763f594417873f2655eff73ec03df88e"],"C1675":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit_resource.sh","55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c"],"C1676":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract_resource.json","f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b"],"C1868":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resume.py","3d0375d74e6c451de324db356d690167eb4dd1ec103d38b3f05c625df26fcff5"],"C1881":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\HANDOFF_RESUME_LEAF_27.md","0b44d6ccac6624e3c4b42d4805d0777a3d998aa285386a2b70d548630f3d683d"],"C1882":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_HANDOFF_RESUME_LEAF_27.txt","2978fc9ff4c628b23a9107f267ca9c761776bb3ae160eb4606ae3de7bc66a963"],"C1900":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SCG_RESUME_ONCE_20261227.md","8a4594044deeb126e3df9505ced228d2c5c4fcde8966107406edeb8a1a9c29de"],"C1901":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SCG_RESUME_ONCE_20261227.txt","a210b251d03fbf196bf3c76e9b3c832af06188810b7c37806941a94ac0e9c0f7"],"C1902":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resume_once_zero.py","cdeb56f71b845615044e67fa2e8f5d5a9f7cee443ad1de462e20213dbf53cb80"],"C1903":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resume_once_zero.txt","7f5546f9a5c8ea6dbcfe0b2a70815e8b32d1aa898e6513033a66c96ab4092b33"],"C1904":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resume_once_before.py","12e68f63ec888cde84fa818674ec287c5ff9306d1882bd9ea696e03238d73107"],"C1905":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resume_once_before.txt","408f3bc99599bbe2ecdb81e444187306a8ce5a71b1ae34d5968491f2413ca50d"],"C1906":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\relay_12749.json","03d4e916d8466a05e23e8afdbfea5a3f548a4b13c2cb50fe46c0112c5648c46d"],"C1907":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resume_readback_12749.py","257eaa95b1e007ea08508967e945e4a6e52ba5277dcbcfbb6f6dae6367c0a255"],"C1908":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resume_readback_12749.txt","333df52dfbef2c6c6147d2cdf7d840f19df44b4bfee780ad8174a2ade60a5433"],"C1909":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12749_10.4.42.241\\meta.json","5bece28027992ed00432f2dc167b4b2b6a3942fa43d8745123801bfef1971bf1"],"C1910":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12749_10.4.42.241\\request.txt","532b325728616cf020abe213513130a9dd491e264e3d4d33a8d3b4c71af7b03e"],"C1911":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\voucher_12749.py","03cfc1542d262b74db708abfb7c1ed142d9392f80a98fc74c9a79d3fd0d5f436"]}
for k,v in helpers.items():
    say('helper',k,v)
    hits+=emit(k,v)
say('lexical hits',hits)
say('Scope: own command payloads + helper text only. Code strings are not actions. No role or research output parsed.')
with (rec/'premises_resume_12749.tsv').open('x',encoding='utf8') as f:
    def row(*x):print(*x,sep='\t',file=f)
    row('Role','Statement','Key','File','Scope')
    for k,(file,h) in refs.items():
        n=int(k[1:])
        if n in (1902,1904,1907,1911):
            row('工具','1-4',k,root/file,h)
        else:
            col='1' if n in (1881,1882,1903,1905) else '2,3'
            if n in (1675,1676,1868,1621,1900,1901):col='1-4'
            row('前提',col,k,root/file,h)
    body=(root/refs['C1900'][0]).read_text(encoding='utf-8-sig')
    for idx,line in enumerate(body.splitlines(),1):
        if 155<=idx<=261:
            k,kind,name,h=line.split(' | ')
            row('前提','1','dispatch L%d %s'%(idx,k),root/name[3:],'byte comparison '+h)
    row('工具','1,3','ACL / process count','accepted_pc.py:18,33-47,60-69 and resume_once_before.py','original PowerShell. Only local checks.')
    row('前提','1','numbering only',root/'cl131_post_seed2_tools/phase_b/ssh_log','names only for numbering, no peer content')
    row('前提','2','PC invocation',helpers['resume241cmd'],'one receiver, one foreground session, two empty polls')
    row('前提','2','transport','ssh -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o ServerAliveInterval=15 -o ServerAliveCountMax=4 thsxw@10.4.42.241 "bash --noprofile --norc -s"','PC wrapper interval 2026-12-27 17:47:40 to 17:47:54 +08:00. No separate probe.')
    row('前提','2','ticket',root/refs['C1909'][0],'L1-10. #12749 only. C1908 L25-29')
    row('前提','2','request as stdin',root/refs['C1910'][0],'L1-302. C1908 L30-32. Bound program reads only, no independent re-open.')
    row('工具','2','wrapper append only',root/'cl131_post_seed2_tools/phase_b/ssh_log/index.jsonl','by design wrapper L55-56. Not opened for reading.')
    custody=root/'cl_mainline_private_20261226/mtr_womd_sc_resume_1227'
    for path in (custody.parent,custody):
        row('前提','1,3','exact metadata',path,'ACL by approved utility, pre and post as applicable. No sibling listing.')
    for filename,span in [('stdout.txt','L1-2 first, L3-4 tail'),('stderr.txt','0 bytes, no lines'),('first.json','L1'),('first.proof.json','L1'),('tail.json','L1'),('complete.json','L1')]:
        row('前提','2,3','private custody',custody/filename,span+' PC administrative check 2026-12-27 17:49:26-27 +08:00 C1908. No copy.')
    for name in ('stdout.txt','stderr.txt'):
        row('前提','3','exact ordinary name check',(root/refs['C1909'][0]).parent/name,'os.path.lexists in C1907. Must be absent.')
    row('工具','4','post-snapshot','records/HANDOFF_241_RESUME_12749.md, records/CLAIMS_HANDOFF_241_RESUME_12749.txt and records/voucher_12749.txt','document and original gate records')
    for name in ('research-core','research-analysis'):
        row('背景','-','skill',Path.home()/'.codex/skills'/name/'SKILL.md','standing instructions')
    row('工具','1-4','gate',root/'cl958_reviewer_tools_v6/r3/gate_all.py','document only, internal dependencies by design')
    row('工具','1-4','own session',session,'L%d-%d'%(cut,last))
    for file in ('scan_resume_12749.py','scan_resume_12749.txt','calls_resume_12749.tsv','premises_resume_12749.tsv'):
        row('工具','1-4','scanner',rec/file,'command audit')
say('snapshot lines',cut,last)
for file in ('premises_resume_12749.tsv','calls_resume_12749.tsv'):say(file,sha((rec/file).read_bytes()))
ck('after',sha(src.read_bytes()),sys.argv[1])
