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
marker='正式实办单，仅原241保管岗，台北此刻交你独占时段'.encode()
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
        if i<=33119:continue
        if marker in b and b'function_call' not in b[:180] and b'custom_tool_call' not in b[:180] and begin is None:begin=i
        if b'"type":"response_item"' not in b[:110]:continue
        if b'"type":"custom_tool_call"' not in b[:220] and b'"type":"function_call"' not in b[:220]:continue
        e=json.loads(b)
        p=e['payload']
        if p.get('type') not in ('custom_tool_call','function_call'):continue
        cmd=p.get('input',p.get('arguments',''))
        if 'live_visit_zero' in cmd and first_call is None:first_call=i
        rows.append((i,e['timestamp'],p['name'],cmd))
say('dispatch marker',begin,'first current call',first_call,'previous cutoff 33119','through',last,'snapshot bytes',end)
cut=begin or first_call or 33120
rows=[row for row in rows if row[0]>=cut]
say('command inputs in scope',len(rows))
pattern=re.compile(r"""(?i)(?:\b(?:remove-item|move-item|rm|rmdir|del|erase|mv|ssh|scp|sftp|rsync|kill|killall|stop-process|start-process|curl|invoke-webrequest|unlink|rmtree|sudo|robocopy|clear-content|set-content|truncate|remove-itemproperty|format-volume|shred)\b|git\s+(?:push|reset|clean|checkout|restore)|\bos\.(?:remove|replace|rename|system)\b|\.open\(['"](?:w|a)|\bwrite_(?:bytes|text)\b|\*\*\* (?:Delete|Update) File|(?:^|[;\s])(?:python|cmd|powershell)?\S*\s+(?:>|>>)\s*[A-Za-z0-9_.$'"/\\]+)""")
def emit(k,s):
    matches=list(pattern.finditer(s))
    for v in matches:say('MATCH',k,'offset',v.start(),repr(s[max(0,v.start()-50):v.end()+60]))
    return len(matches)
hits=0
with (rec/'calls_live_stop.tsv').open('x',encoding='utf8') as t:
    print('line','UTC','name','input_sha256','input_unmodified_JSON_string',sep='\t',file=t)
    for i,tm,n,c in rows:
        print(i,tm,n,sha(c.encode()),json.dumps(c,ensure_ascii=False),sep='\t',file=t)
        say('CALL',i,tm,n,sha(c.encode()),repr(c[:125]))
        hits+=emit(i,c)

helpers={"ghld":"cl829_mtr_formal_training_entry/exec/cl1330_mt/sc_one_visit_pc_1227","ahl":"async (name,body)=>{const fn=load('ghld')+'/'+name;const w=await tools.apply_patch('*** Begin Patch\\n*** Add File: '+fn+'\\n'+body.trimEnd().split('\\n').map(x=>'+'+x).join('\\n')+'\\n*** End Patch');text(w);let r=await tools.exec_command({cmd:\"(Get-FileHash -LiteralPath '\"+fn+\"').Hash\"});if(r.exit_code!==0){text(r);return}let h=r.output.trim().toLowerCase();store('hashhl'+name,h);text([name,h])}","rhl":"async (name,args='',n=4000,tail='')=>{let fn='records/'+name;let r=await tools.exec_command({cmd:\"Set-Location -LiteralPath '\"+load('ghld')+\"'\\npython -IB -X utf8 \"+fn+\".py \"+load(\"hashhl\"+fn+\".py\")+\" \"+args+\"\\n$rc=$LASTEXITCODE\\nGet-Content -LiteralPath \"+fn+\".txt -Encoding UTF8 \"+tail+\"\\n(Get-FileHash -LiteralPath \"+fn+\".txt).Hash\\nexit $rc\",yield_time_ms:25000,max_output_tokens:n});text(r);if(r.exit_code===0)store(\"hashhl\"+fn+\".txt\",r.output.trim().split(/\\r?\\n/).pop().toLowerCase())}","sr":"async (n,first=1,last=100000,limit=5200)=>{let ref=load('srefs')['C'+n];if(!ref){text('See recorded binding numbers');return}let r=await tools.exec_command({cmd:\"$i=0; Get-Content -LiteralPath '\"+ref[0]+\"' -Encoding UTF8 | ForEach-Object { $i++; if ($i -ge \"+first+\" -and $i -le \"+last+\") { \\\"$i $_\\\" } }\",max_output_tokens:limit});if(r.exit_code!==0){text(r);exit()}text(r.output)}","srq":"async (qs,n=3200)=>{const ar=qs.map(([k,p])=>\"$i=0; Get-Content -LiteralPath '\"+load(\"srefs\")['C'+k][0]+\"' -Encoding UTF8 | ForEach-Object { $i++; if ($_ -match '\"+p.replaceAll(\"'\",\"''\")+\"') { \\\"\"+k+\" $i $_\\\" } }\");let r=await tools.exec_command({cmd:ar.join(\"\\n\"),max_output_tokens:n});text(r.output);if(r.exit_code!==0)exit()}","regcust":"(rows)=>{const d=load('srefs'); for(const [k,f,h] of rows){const v=h||load('hashhl'+f);if(!v){text(['unassigned',f]);return}d['C'+k]=[(load('ghld')+'/'+f).replaceAll('/','\\\\'),v]}store('srefs',d)}","mkcust":"async (name,body)=>{const m=load('srefs');const keys=[...new Set([...body.matchAll(/\\[(C\\d+)\\]/g)].map(v=>v[1]))];if(keys.some(k=>!m[k])){text(keys.filter(k=>!m[k]));return}const doc=body.trimEnd()+'\\n\\n```claims\\n'+keys.map(k=>k+' | sha | T5\\\\'+m[k][0]+' | '+m[k][1]).join('\\n')+'\\n```\\n';store('mdcust'+name,doc);await eval(load('ahl'))(name+'.md',doc)}","gocust":"async (name)=>{let r=await tools.exec_command({cmd:\"Set-Location -LiteralPath '\"+load('ghld')+\"'\\npython -IB -X utf8 records/paper.py \"+load('hashhlrecords/paper.py')+' '+name+' '+load(\"hashhl\"+name+\".md\")+\"\\n$rc=$LASTEXITCODE\\nGet-Content -LiteralPath records/paper_\"+name+\".txt -Tail 22 -Encoding UTF8\\n(Get-FileHash -LiteralPath records/paper_\"+name+\".txt).Hash\\nexit $rc\",max_output_tokens:1450,yield_time_ms:25000});text(r);if(r.exit_code===0){const f=r.output.match(/final ([a-f0-9]{64}) claims ([a-f0-9]{64})/);if(f){store('hashhl'+name+'.md',f[1]);store('hashhlCLAIMS_'+name+'.txt',f[2]);store('hashhlrecords/paper_'+name+'.txt',r.output.trim().split(/\\r?\\n/).pop().toLowerCase())}}}","finishScopeScan":"async(suffix,num)=>{await eval(load('rhl'))('scan_'+suffix,'',470,'-Tail 6');if(!load('hashhlrecords/scan_'+suffix+'.txt'))return;\nlet a=await tools.exec_command({cmd:\"Set-Location -LiteralPath '\"+load('ghld')+\"'\\nGet-Content -LiteralPath records/scan_\"+suffix+\".txt -Encoding UTF8 | Select-String -Pattern '^MATCH|^command inputs|^dispatch marker|^lexical hits|^premises_|^calls_'\",max_output_tokens:1600});text(a);if(a.exit_code!==0)return;for(const [_,fn,h] of a.output.matchAll(/^(\\w+\\.tsv) ([0-9a-f]{64})/mg))store('hashhlrecords/'+fn,h);eval(load('regcust'))([[num,'records/scan_'+suffix+'.py'],[num+1,'records/scan_'+suffix+'.txt'],[num+2,'records/premises_'+suffix+'.tsv'],[num+3,'records/calls_'+suffix+'.tsv']])}"}
refs={"C13004":["cl1329_keyan11\\b2_1226\\b2_item4_03.py","890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"],"C13043":["cl1329_keyan11\\deep_1225\\deep_02.py","72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"],"C1621":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_pc.py","64df4de2c7cdc5190e0b9c0d1666fad1dd037dd7e2fe928522f985e96c26d811"],"C1625":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\paper.py","bec0d1375454ece2406906e94daefde91153fdca16e906d7939e785b40551d07"],"C1674":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\resource27.py","a7c122b5ea46ef9d3c60cadb0d36d33d08bfb18fa3e86c1386ec49f9e978f9ea"],"C1675":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit_resource.sh","55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c"],"C1676":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract_resource.json","f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b"],"C1677":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resource.py","7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4"],"C1800":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SCG_VISIT_AUTH_20261227.md","bd00e9d00f65fca3f441344b26763ae52660715fe1c6c2ccf963b3b62f74061a"],"C1801":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SCG_VISIT_AUTH_20261227.txt","923af945158e9adf82fb173c64eeafacda31f266273273c6e2aad65e6c5988dc"],"C1731":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\HANDOFF_CPU_ENTRY_27.md","e8d3e8ac8bb8d4ba0c712e681d6d3f0f342fde4f254017bf4980cfbac68167f7"],"C1732":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_HANDOFF_CPU_ENTRY_27.txt","fb32bb03dec18fc2e9e939aadb4c50cf34d52c8d63b6dd518cf6eaea6dd6ae61"],"C1802":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_visit_zero.py","544d32943823ba060b893a6e5e7ccdb29f4162461ed9ab503572979e64e3102c"],"C1803":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_visit_zero.txt","d511c83b694cd2b10037c4624a34740c97a1ed71dc1e2c9911637f6ed3e06560"],"C1804":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_visit_before.py","c8c2857a95328d1196e3f6e0cfa7f6c108dba4219936b7b896746745fad29be2"],"C1805":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_visit_before.txt","4f5053a9a21cb300b06be44ceeb1120f40295d4efc56d574c4bd10b37124405f"],"C1806":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_inspect_evidence.py","4077111f601d5fe2a695a98e907482ff067ae16606e4ceede4fb179f9d7abc98"],"C1807":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_inspect_evidence.txt","08c0ee93e93b8d1c6697e61c3c239758741907913ef59489f07deb15b98acecc"]}
for k,v in helpers.items():
    say('helper',k,v)
    hits+=emit(k,v)
say('lexical hits',hits)
say('Scope: own command payloads + helper text only. Code strings are not actions. No role or research output parsed.')
with (rec/'premises_live_stop.tsv').open('x',encoding='utf8') as f:
    def row(*x):print(*x,sep='\t',file=f)
    row('Role','Statement','Key','File','Scope')
    for k,(file,h) in refs.items():
        n=int(k[1:])
        role='工具' if n in (1625,1802,1804,1806) else '前提'
        row(role,('1,2' if n<=1803 else '2,3') if role=='前提' else '1-3',k,root/file,h)
    body=(root/refs['C1800'][0]).read_text(encoding='utf-8-sig')
    for idx,line in enumerate(body.splitlines(),1):
        if 174<=idx<=317:
            k,kind,name,h=line.split(' | ')
            row('前提','1','dispatch L%d %s'%(idx,k),root/name[3:],'pinned byte comparison '+h)
    row('前提','2','parent ACL only',root/'cl_mainline_private_20261226','metadata only, no child list. L184 of live_visit_before.txt')
    row('工具','2','local ACL process','accepted_pc.py:18,33-47,60-69','exact PowerShell path, original script. No station process.')
    row('背景','-','historical exits','C1210, C1225 and C301 in dispatch only','No current SSH, ticket, expected missing files or server readings. Previous #12746 meta L1-10, #12741 stdout SHA only.')
    row('工具','3','stop memo','records/STOP_BEFORE_VISIT_27.md and corresponding CLAIMS / paper log','after snapshot, document gate only')
    for name in ('research-core','research-analysis'):
        row('背景','-','skill',Path.home()/'.codex/skills'/name/'SKILL.md','standing instructions')
    row('工具','1-4','gate',root/'cl958_reviewer_tools_v6/r3/gate_all.py','document only, internal dependencies by design')
    row('工具','1-4','own session',session,'L%d-%d'%(cut,last))
    for file in ('scan_live_stop.py','scan_live_stop.txt','calls_live_stop.tsv','premises_live_stop.tsv'):
        row('工具','1-4','scanner',rec/file,'command audit')
say('snapshot lines',cut,last)
for file in ('premises_live_stop.tsv','calls_live_stop.tsv'):say(file,sha((rec/file).read_bytes()))
ck('after',sha(src.read_bytes()),sys.argv[1])
