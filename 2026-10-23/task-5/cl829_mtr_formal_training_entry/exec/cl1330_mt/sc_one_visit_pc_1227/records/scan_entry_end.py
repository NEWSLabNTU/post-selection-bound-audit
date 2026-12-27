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
marker='已核首拒，仅 C1681、C1682 两条旧稿用途未写清'.encode()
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
        if i<=33025:continue
        if marker in b and b'function_call' not in b[:180] and b'custom_tool_call' not in b[:180] and begin is None:begin=i
        if b'"type":"response_item"' not in b[:110]:continue
        if b'"type":"custom_tool_call"' not in b[:220] and b'"type":"function_call"' not in b[:220]:continue
        e=json.loads(b)
        p=e['payload']
        if p.get('type') not in ('custom_tool_call','function_call'):continue
        cmd=p.get('input',p.get('arguments',''))
        if 'resource_doc_observe.py' in cmd and first_call is None:first_call=i
        rows.append((i,e['timestamp'],p['name'],cmd))
say('dispatch marker',begin,'first current call',first_call,'previous cutoff 33025','through',last,'snapshot bytes',end)
cut=33026
rows=[row for row in rows if row[0]>=cut]
say('command inputs in scope',len(rows))
pattern=re.compile(r"""(?i)(?:\b(?:remove-item|move-item|rm|rmdir|del|erase|mv|ssh|scp|sftp|rsync|kill|killall|stop-process|start-process|curl|invoke-webrequest|unlink|rmtree|sudo|robocopy|clear-content|set-content|truncate|remove-itemproperty|format-volume|shred)\b|git\s+(?:push|reset|clean|checkout|restore)|\bos\.(?:remove|replace|rename|system)\b|\.open\(['"](?:w|a)|\bwrite_(?:bytes|text)\b|\*\*\* (?:Delete|Update) File|(?:^|[;\s])(?:python|cmd|powershell)?\S*\s+(?:>|>>)\s*[A-Za-z0-9_.$'"/\\]+)""")
def emit(k,s):
    matches=list(pattern.finditer(s))
    for v in matches:say('MATCH',k,'offset',v.start(),repr(s[max(0,v.start()-50):v.end()+60]))
    return len(matches)
hits=0
with (rec/'calls_entry_end.tsv').open('x',encoding='utf8') as t:
    print('line','UTC','name','input_sha256','input_unmodified_JSON_string',sep='\t',file=t)
    for i,tm,n,c in rows:
        print(i,tm,n,sha(c.encode()),json.dumps(c,ensure_ascii=False),sep='\t',file=t)
        say('CALL',i,tm,n,sha(c.encode()),repr(c[:125]))
        hits+=emit(i,c)

helpers={"ghld":"cl829_mtr_formal_training_entry/exec/cl1330_mt/sc_one_visit_pc_1227","ahl":"async (name,body)=>{const fn=load('ghld')+'/'+name;const w=await tools.apply_patch('*** Begin Patch\\n*** Add File: '+fn+'\\n'+body.trimEnd().split('\\n').map(x=>'+'+x).join('\\n')+'\\n*** End Patch');text(w);let r=await tools.exec_command({cmd:\"(Get-FileHash -LiteralPath '\"+fn+\"').Hash\"});if(r.exit_code!==0){text(r);return}let h=r.output.trim().toLowerCase();store('hashhl'+name,h);text([name,h])}","rhl":"async (name,args='',n=4000,tail='')=>{let fn='records/'+name;let r=await tools.exec_command({cmd:\"Set-Location -LiteralPath '\"+load('ghld')+\"'\\npython -IB -X utf8 \"+fn+\".py \"+load(\"hashhl\"+fn+\".py\")+\" \"+args+\"\\n$rc=$LASTEXITCODE\\nGet-Content -LiteralPath \"+fn+\".txt -Encoding UTF8 \"+tail+\"\\n(Get-FileHash -LiteralPath \"+fn+\".txt).Hash\\nexit $rc\",yield_time_ms:25000,max_output_tokens:n});text(r);if(r.exit_code===0)store(\"hashhl\"+fn+\".txt\",r.output.trim().split(/\\r?\\n/).pop().toLowerCase())}","regcust":"(rows)=>{const d=load('srefs'); for(const [k,f,h] of rows){const v=h||load('hashhl'+f);if(!v){text(['unassigned',f]);return}d['C'+k]=[(load('ghld')+'/'+f).replaceAll('/','\\\\'),v]}store('srefs',d)}","mkcust":"async (name,body)=>{const m=load('srefs');const keys=[...new Set([...body.matchAll(/\\[(C\\d+)\\]/g)].map(v=>v[1]))];if(keys.some(k=>!m[k])){text(keys.filter(k=>!m[k]));return}const doc=body.trimEnd()+'\\n\\n```claims\\n'+keys.map(k=>k+' | sha | T5\\\\'+m[k][0]+' | '+m[k][1]).join('\\n')+'\\n```\\n';store('mdcust'+name,doc);await eval(load('ahl'))(name+'.md',doc)}","gocust":"async (name)=>{let r=await tools.exec_command({cmd:\"Set-Location -LiteralPath '\"+load('ghld')+\"'\\npython -IB -X utf8 records/paper.py \"+load('hashhlrecords/paper.py')+' '+name+' '+load(\"hashhl\"+name+\".md\")+\"\\n$rc=$LASTEXITCODE\\nGet-Content -LiteralPath records/paper_\"+name+\".txt -Tail 22 -Encoding UTF8\\n(Get-FileHash -LiteralPath records/paper_\"+name+\".txt).Hash\\nexit $rc\",max_output_tokens:1450,yield_time_ms:25000});text(r);if(r.exit_code===0){const f=r.output.match(/final ([a-f0-9]{64}) claims ([a-f0-9]{64})/);if(f){store('hashhl'+name+'.md',f[1]);store('hashhlCLAIMS_'+name+'.txt',f[2]);store('hashhlrecords/paper_'+name+'.txt',r.output.trim().split(/\\r?\\n/).pop().toLowerCase())}}}","generateVisit":"async(name,body,ids)=>{const r=load('srefs');let pre=load('s3pre')+'refs='+JSON.stringify(Object.fromEntries(ids.map(k=>[k,r['C'+k]])))+'\\n'+String.raw`def source(k):\n    path,digest=refs[str(k)]\n    b=(root/path).read_bytes()\n    ck('input '+str(k),sha(b),digest)\n    return b.decode('utf8')\ndef save(p,s):\n    b=s.encode('utf8')\n    with (home/p).open('xb') as g:g.write(b)\n    ck('output '+p,sha((home/p).read_bytes()),sha(b))\n    say('saved',p,len(b),sha(b))\n`;await eval(load('ahl'))('records/'+name+'.py',pre+body+\"\\nck('after',sha(src.read_bytes()),sys.argv[1])\\nsay('RESULT: PASS')\")}","runVisitBuild":"async(name,files)=>{await eval(load(\"rhl\"))(name,\"\",780,\"-Tail 11\");if(!load('hashhlrecords/'+name+'.txt'))return;let a=await tools.exec_command({cmd:\"Get-Content -LiteralPath '\"+load(\"ghld\")+\"/records/\"+name+\".txt' -Encoding UTF8 | Select-String -Pattern '^saved '\"});text(a.output);for(const [,n,h] of a.output.matchAll(/^saved (\\S+) \\d+ ([a-f0-9]{64})/mg))store('hashhl'+n,h);eval(load(\"regcust\"))(files)}","srq":"async (qs,n=3200)=>{const ar=qs.map(([k,p])=>\"$i=0; Get-Content -LiteralPath '\"+load(\"srefs\")['C'+k][0]+\"' -Encoding UTF8 | ForEach-Object { $i++; if ($_ -match '\"+p.replaceAll(\"'\",\"''\")+\"') { \\\"\"+k+\" $i $_\\\" } }\");let r=await tools.exec_command({cmd:ar.join(\"\\n\"),max_output_tokens:n});text(r.output);if(r.exit_code!==0)exit()}"}
refs={"C13004":["cl1329_keyan11\\b2_1226\\b2_item4_03.py","890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"],"C13043":["cl1329_keyan11\\deep_1225\\deep_02.py","72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"],"C1699":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\write_scanner_fix.py","f4488194726b3f93434f3d7c18cfc3ddffd874b8215abfd50ba851e8d13c1b3b"],"C1700":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\write_scanner_fix.txt","5c37e04540127365b17327690b5eb4185601f3c92ce545a989c7d9a614325cd0"],"C1701":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\scan_resource_finish.py","7b4f200a56f90a1f147f96898777f742a50d924d06fb808823d71ad37526deeb"],"C1702":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_scan.diff","93acb92bf15ebb25a5e0831bb540d0469f2a03012e3fc59daf3b8a2d28321d37"],"C1703":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\binding_cause.txt","dab553e67fc8eb32db6581cbee2e3c8aca021b49b3ed2f520d90929bf2d7d48b"],"C1704":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\bind_fixture_lines.py","6bb361d513b42b6e10d846b054d8df730d1d8094a2702947d443cd4304c8111b"],"C1705":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\bind_fixture_lines.txt","827254d91cbe687aa2b6e400a3d9c1d058e3ae0a184929a63cea3dd2f5114f16"],"C1706":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\mock_resource_bound.py","eb14d3181ff93dd0e62fc763069a6026f0b5ff599933c3e2d4dda9485303cae7"],"C1707":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_resource_bound.py","f02f1a61e525c7deb893ad50fb2307c1a91257efe71bbc72c285d0781d1fd61e"],"C1708":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\bound_import.diff","ab55bb6af646b343ebe028d7a57969790950d1c1b02c6472c7ef3ebd644e36d3"],"C1709":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\bound_editor.diff","99d5d23612745d0a9e4cf714f30d601a0a239e5503b33b88dd4de84afb11636d"],"C1710":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\scan_resource_finish.py","7b4f200a56f90a1f147f96898777f742a50d924d06fb808823d71ad37526deeb"],"C1711":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\scan_resource_finish.txt","ec2ac68e5169a243882a9f459e98c492f497001e9ca4668e1b9fbcdf2d52fcb0"],"C1712":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\premises_resource_finish.tsv","c881ed6b7dca920ccf5afa541189d8412334ade1485e2da86ca118584eb3174d"],"C1713":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\calls_resource_finish.tsv","273295d44a9b32bc5d3055b3f6537012b9018ffdea66f7cb81db81bbf394b256"],"C1714":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\PLAN_BOUND_RESOURCE_27.md","7f6e958b315452d4e9f33850dbc7ac5eee8ea3b2b5f83f50d697638a838f3749"],"C1715":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\paper_PLAN_BOUND_RESOURCE_27.txt","2a826ddc8c5de1d7e02a158c9423ea775f1c385e779d57136b7773405b2c53de"],"C1716":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_doc_observe.py","b36b4b203273b05226787c3c893842516a41ef5768154ba14fe77dde0d11fa57"],"C1717":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_doc_observe.txt","60c06c7664187b87e156c330d9332983bbaf92a3155f801b9f079dec8100ef57"],"C1718":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\bind_plan_title.py","3b346a0f7f9bb1bfbee547c8f56cc3e9a1e8b1bf3035146e23fb13adf90534ee"],"C1719":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\bind_plan_title.txt","6f132d11a74387e9e44482bfe85498bf4a86a3dc5051c13e1f72ea7da31956dd"],"C1720":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\verify_cpu_entry.py","af3ccf07c515b62e1516c062618249c68d1a02d5663fcf3d99627146d8d0f2a1"],"C1721":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\plan_title.diff","fac21f5906f10a0d0ea3af9c9acbff321fdc7c46a550a51a5d9d7e53fce6e4af"],"C1722":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CPU_ENTRY_SIX_27.md","febd58d5b7eceb4b6e631534404284daf7c71bbf8282c10de208a4fa977dab71"],"C1723":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_CPU_ENTRY_SIX_27.txt","d56f35728885727a50b68041e69bea719139781c10837d315fc2b5e7a1f848e8"],"C1724":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\paper_CPU_ENTRY_SIX_27.txt","292d61fdd038a23a40fa963c3b297390e758a81dfe899c79766f0e0f0883f0ac"],"C1725":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\verify_cpu_entry.txt","977b0a5c6e712bd03688d5de0c86c82080642fa08fd2b837c7c0b26811bd84e9"],"C1726":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_files_bound.tsv","65d5713fc17610992491ecb240bb513cd6b6f823d797c0f44d7902a04d0ee7f6"]}
for k,v in helpers.items():
    say('helper',k,v)
    hits+=emit(k,v)
say('lexical hits',hits)
say('Scope: own command payloads + helper text only. Code strings are not actions. No role or research output parsed.')
with (rec/'premises_entry_end.tsv').open('x',encoding='utf8') as f:
    def row(*x):print(*x,sep='\t',file=f)
    row('Role','Statement','Key','File','Scope')
    for k,(file,h) in refs.items():
        n=int(k[1:])
        row('工具' if n in (1699,1700,1701,1702,1704,1716,1718) else '前提','2-4',k,root/file,h)
    row('前提','3','approved test objects','records/resource_files_bound.tsv','per-file details and hashes')
    for name in ('research-core','research-analysis'):
        row('背景','-','skill',Path.home()/'.codex/skills'/name/'SKILL.md','standing instructions')
    row('工具','1-4','gate',root/'cl958_reviewer_tools_v6/r3/gate_all.py','document only, internal dependencies by design')
    row('工具','1-4','own session',session,'L%d-%d'%(cut,last))
    for file in ('scan_entry_end.py','scan_entry_end.txt','calls_entry_end.tsv','premises_entry_end.tsv'):
        row('工具','1-4','scanner',rec/file,'command audit')
say('snapshot lines',cut,last)
for file in ('premises_entry_end.tsv','calls_entry_end.tsv'):say(file,sha((rec/file).read_bytes()))
ck('after',sha(src.read_bytes()),sys.argv[1])

with session.open('rb') as f:
    for i,b in enumerate(f,1):
        if i<33026 or marker not in b or b'call' in b[:230]:continue
        a=b.decode()
        tail='按原授权尽快回。'
        if tail in a:say('authorization',i,sha(b),a[a.index(marker.decode()):a.index(tail)+len(tail)]);break
say('after',sha(src.read_bytes()))
