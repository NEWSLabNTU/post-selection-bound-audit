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
marker='收到原件及 A 停报，已核诊断'.encode()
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
        if i<=33288:continue
        if marker in b and b'function_call' not in b[:180] and b'custom_tool_call' not in b[:180] and begin is None:begin=i
        if b'"type":"response_item"' not in b[:110]:continue
        if b'"type":"custom_tool_call"' not in b[:220] and b'"type":"function_call"' not in b[:220]:continue
        e=json.loads(b)
        p=e['payload']
        if p.get('type') not in ('custom_tool_call','function_call'):continue
        cmd=p.get('input',p.get('arguments',''))
        if 'liveDecZero' in cmd and first_call is None:first_call=i
        rows.append((i,e['timestamp'],p['name'],cmd))
say('dispatch marker',begin,'first current call',first_call,'previous cutoff 33288','through',last,'snapshot bytes',end)
cut=33289
rows=[row for row in rows if row[0]>=cut]
say('command inputs in scope',len(rows))
pattern=re.compile(r"""(?i)(?:\b(?:remove-item|move-item|rm|rmdir|del|erase|mv|ssh|scp|sftp|rsync|kill|killall|stop-process|start-process|curl|invoke-webrequest|unlink|rmtree|sudo|robocopy|clear-content|set-content|truncate|remove-itemproperty|format-volume|shred)\b|git\s+(?:push|reset|clean|checkout|restore)|\bos\.(?:remove|replace|rename|system)\b|\.open\(['"](?:w|a)|\bwrite_(?:bytes|text)\b|\*\*\* (?:Delete|Update) File|(?:^|[;\s])(?:python|cmd|powershell)?\S*\s+(?:>|>>)\s*[A-Za-z0-9_.$'"/\\]+)""")
def emit(k,s):
    matches=list(pattern.finditer(s))
    for v in matches:say('MATCH',k,'offset',v.start(),repr(s[max(0,v.start()-50):v.end()+60]))
    return len(matches)
hits=0
with (rec/'calls_visit_exit.tsv').open('x',encoding='utf8') as t:
    print('line','UTC','name','input_sha256','input_unmodified_JSON_string',sep='\t',file=t)
    for i,tm,n,c in rows:
        print(i,tm,n,sha(c.encode()),json.dumps(c,ensure_ascii=False),sep='\t',file=t)
        say('CALL',i,tm,n,sha(c.encode()),repr(c[:125]))
        hits+=emit(i,c)

helpers={"ghld":"cl829_mtr_formal_training_entry/exec/cl1330_mt/sc_one_visit_pc_1227","ahl":"async (name,body)=>{const fn=load('ghld')+'/'+name;const w=await tools.apply_patch('*** Begin Patch\\n*** Add File: '+fn+'\\n'+body.trimEnd().split('\\n').map(x=>'+'+x).join('\\n')+'\\n*** End Patch');text(w);let r=await tools.exec_command({cmd:\"(Get-FileHash -LiteralPath '\"+fn+\"').Hash\"});if(r.exit_code!==0){text(r);return}let h=r.output.trim().toLowerCase();store('hashhl'+name,h);text([name,h])}","rhl":"async (name,args='',n=4000,tail='')=>{let fn='records/'+name;let r=await tools.exec_command({cmd:\"Set-Location -LiteralPath '\"+load('ghld')+\"'\\npython -IB -X utf8 \"+fn+\".py \"+load(\"hashhl\"+fn+\".py\")+\" \"+args+\"\\n$rc=$LASTEXITCODE\\nGet-Content -LiteralPath \"+fn+\".txt -Encoding UTF8 \"+tail+\"\\n(Get-FileHash -LiteralPath \"+fn+\".txt).Hash\\nexit $rc\",yield_time_ms:25000,max_output_tokens:n});text(r);if(r.exit_code===0)store(\"hashhl\"+fn+\".txt\",r.output.trim().split(/\\r?\\n/).pop().toLowerCase())}","sr":"async (n,first=1,last=100000,limit=5200)=>{let ref=load('srefs')['C'+n];if(!ref){text('See recorded binding numbers');return}let r=await tools.exec_command({cmd:\"$i=0; Get-Content -LiteralPath '\"+ref[0]+\"' -Encoding UTF8 | ForEach-Object { $i++; if ($i -ge \"+first+\" -and $i -le \"+last+\") { \\\"$i $_\\\" } }\",max_output_tokens:limit});if(r.exit_code!==0){text(r);exit()}text(r.output)}","srq":"async (qs,n=3200)=>{const ar=qs.map(([k,p])=>\"$i=0; Get-Content -LiteralPath '\"+load(\"srefs\")['C'+k][0]+\"' -Encoding UTF8 | ForEach-Object { $i++; if ($_ -match '\"+p.replaceAll(\"'\",\"''\")+\"') { \\\"\"+k+\" $i $_\\\" } }\");let r=await tools.exec_command({cmd:ar.join(\"\\n\"),max_output_tokens:n});text(r.output);if(r.exit_code!==0)exit()}","regcust":"(rows)=>{const d=load('srefs'); for(const [k,f,h] of rows){const v=h||load('hashhl'+f);if(!v){text(['unassigned',f]);return}d['C'+k]=[(load('ghld')+'/'+f).replaceAll('/','\\\\'),v]}store('srefs',d)}","mkcust":"async (name,body)=>{const m=load('srefs');const keys=[...new Set([...body.matchAll(/\\[(C\\d+)\\]/g)].map(v=>v[1]))];if(keys.some(k=>!m[k])){text(keys.filter(k=>!m[k]));return}const doc=body.trimEnd()+'\\n\\n```claims\\n'+keys.map(k=>k+' | sha | T5\\\\'+m[k][0]+' | '+m[k][1]).join('\\n')+'\\n```\\n';store('mdcust'+name,doc);await eval(load('ahl'))(name+'.md',doc)}","live241cmd":"python -IB -X utf8 cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resource.py --approved-once 7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4 55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c","finishScopeScan":"async(suffix,num)=>{await eval(load('rhl'))('scan_'+suffix,'',470,'-Tail 6');if(!load('hashhlrecords/scan_'+suffix+'.txt'))return;\nlet a=await tools.exec_command({cmd:\"Set-Location -LiteralPath '\"+load('ghld')+\"'\\nGet-Content -LiteralPath records/scan_\"+suffix+\".txt -Encoding UTF8 | Select-String -Pattern '^MATCH|^command inputs|^dispatch marker|^lexical hits|^premises_|^calls_'\",max_output_tokens:1600});text(a);if(a.exit_code!==0)return;for(const [_,fn,h] of a.output.matchAll(/^(\\w+\\.tsv) ([0-9a-f]{64})/mg))store('hashhlrecords/'+fn,h);eval(load('regcust'))([[num,'records/scan_'+suffix+'.py'],[num+1,'records/scan_'+suffix+'.txt'],[num+2,'records/premises_'+suffix+'.tsv'],[num+3,'records/calls_'+suffix+'.tsv']])}"}
refs={"C1621":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_pc.py","64df4de2c7cdc5190e0b9c0d1666fad1dd037dd7e2fe928522f985e96c26d811"],"C1674":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\resource27.py","a7c122b5ea46ef9d3c60cadb0d36d33d08bfb18fa3e86c1386ec49f9e978f9ea"],"C1675":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit_resource.sh","55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c"],"C1676":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract_resource.json","f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b"],"C1677":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resource.py","7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4"],"C1800":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SCG_VISIT_AUTH_20261227.md","bd00e9d00f65fca3f441344b26763ae52660715fe1c6c2ccf963b3b62f74061a"],"C1801":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SCG_VISIT_AUTH_20261227.txt","923af945158e9adf82fb173c64eeafacda31f266273273c6e2aad65e6c5988dc"],"C1731":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\HANDOFF_CPU_ENTRY_27.md","e8d3e8ac8bb8d4ba0c712e681d6d3f0f342fde4f254017bf4980cfbac68167f7"],"C1732":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_HANDOFF_CPU_ENTRY_27.txt","fb32bb03dec18fc2e9e939aadb4c50cf34d52c8d63b6dd518cf6eaea6dd6ae61"],"C1802":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_visit_zero.py","544d32943823ba060b893a6e5e7ccdb29f4162461ed9ab503572979e64e3102c"],"C1803":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_visit_zero.txt","d511c83b694cd2b10037c4624a34740c97a1ed71dc1e2c9911637f6ed3e06560"],"C1804":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_visit_before.py","c8c2857a95328d1196e3f6e0cfa7f6c108dba4219936b7b896746745fad29be2"],"C1805":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_visit_before.txt","4f5053a9a21cb300b06be44ceeb1120f40295d4efc56d574c4bd10b37124405f"],"C1806":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_inspect_evidence.py","4077111f601d5fe2a695a98e907482ff067ae16606e4ceede4fb179f9d7abc98"],"C1807":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_inspect_evidence.txt","08c0ee93e93b8d1c6697e61c3c239758741907913ef59489f07deb15b98acecc"],"C1820":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\scan_live_stop.py","2a897fabcf63f1dc6ff24d348fdd59c5aa5d7652cead69615a26bba16b7bbf39"],"C1821":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\scan_live_stop.txt","25b826b1c681bc07e17ab34c477e77317c80446711d2e712afc5abe6d7e4a146"],"C1822":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\premises_live_stop.tsv","ed2aec97aed1f04551235f045982351685be77a76c02192f1b0f9cdfe2b58a49"],"C1823":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\calls_live_stop.tsv","88f70e41f99d5548b59375fcf7ef978d9e85899bed193d91cb345c6966994563"],"C1824":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_exit_copy.py","9d459a8f5c6aea968d65ca3d34de6ac8d0f6cff1a81a5e58bd3abd056a549443"],"C1825":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_exit_copy.txt","a969ee0c39d22601261d00955fa51fcb8e002210f69fe40695e607aa23a85422"],"C1830":["cl_mainline_coord_resume_20261226\\takeover\\DECISION_MTR_PC_INSPECT_COUNT_20261227.md","9f4f5212d04fd428e5803c273e9c3e6dbbe03595b5cb304b7026be5b671423bf"],"C1831":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DECISION_MTR_PC_INSPECT_COUNT_20261227.txt","9cb4f5ae5bd03006ff31e988414aeb9d107354b3192d1b9f013f85876ed50e30"],"C1832":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_decision_zero.py","8851cb635e0ed3308a0545c8664cc5cf7b8e4b772f4d78c84abcbf0c1211c40d"],"C1833":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_decision_zero.txt","b6bf7407e8f5c1c64baa7a3db206101f43e8a986c2e2dfc8a63073b4c6843bd9"],"C1834":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\derive_count_guard.py","e187c18a352fb79bb2084a6e4b4bf8a6bd79edb46da7d84b1b74924400e3e5db"],"C1835":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\derive_count_guard.txt","0b567438dda24b6e529583be20af25d12e315eef3429dd280c5671f537bc51b7"],"C1836":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\inspect_count.diff","dc537a19a9b4c74c33fbe1fb436b7b41da76cd8e8c956c16c164b2696fa2fe1c"],"C1837":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\verify_visit_parent.py","dcbda27d1d7dfc0b0375f6fa47a4e8431676d936da61704fe97cf749f80f3d44"],"C1838":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\verify_visit_parent.txt","9b47ec164bd626f7a556be7c429c269687f8fea291c08913dd9f8cb75b875f49"],"C1840":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_console_12747.json","cd543cbcba351eef55ebcfa19378565cfa635bd841f7cf64a226007ca75458f4"],"C1841":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\audit_12747.py","e16d3301fbfd85881e1acfbe8a3cdf974d945551a876304c66009ec65d29688a"],"C1842":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\audit_12747.txt","8c6050726001e99dcf3cd3e2a8b56730b84de9c50baa5aeaf311bf8bca6c092d"],"C1843":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12747_10.4.42.241\\meta.json","010935b9161c6c5324293017218b2324996a354426d9b95de620ad7c09dd07a1"],"C1844":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12747_10.4.42.241\\request.txt","532b325728616cf020abe213513130a9dd491e264e3d4d33a8d3b4c71af7b03e"],"C1845":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\issue_visit_stop.py","d0a3eae5de3ff39b36f8684d34860ffe58c2967315cc7c457128597dd23051bb"]}
for k,v in helpers.items():
    say('helper',k,v)
    hits+=emit(k,v)
say('lexical hits',hits)
say('Scope: own command payloads + helper text only. Code strings are not actions. No role or research output parsed.')
with (rec/'premises_visit_exit.tsv').open('x',encoding='utf8') as f:
    def row(*x):print(*x,sep='\t',file=f)
    row('Role','Statement','Key','File','Scope')
    for k,(file,h) in refs.items():
        n=int(k[1:])
        if n in (1802,1804,1806,1820,1824,1832,1834,1837,1841,1845):
            row('工具','1-4',k,root/file,h)
        else:
            col='1,2' if n<1840 else '3,4'
            if n in (1675,1676,1677,1621,1800,1830):col='1-4'
            row('前提',col,k,root/file,h)
    for num,first,lastline in [(1800,174,317),(1830,16,30)]:
        body=(root/refs['C'+str(num)][0]).read_text(encoding='utf-8-sig')
        for idx,line in enumerate(body.splitlines(),1):
            if first<=idx<=lastline:
                k,kind,name,h=line.split(' | ')
                row('前提','1','C%d L%d %s'%(num,idx,k),root/name[3:],'byte comparison '+h)
    row('工具','2,3','ACL and in-flight check','accepted_pc.py:18,33-47,60-69 / verify_visit_parent.py','original local PowerShell, SID and ACL, local process count only')
    row('前提','2','numbering only',root/'cl131_post_seed2_tools/phase_b/ssh_log','name-only at precheck, not peer content')
    row('前提','3','PC invocation',helpers['live241cmd'],'same registered receiver, one session with two empty polls')
    row('前提','3','transport','ssh -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o ServerAliveInterval=15 -o ServerAliveCountMax=4 thsxw@10.4.42.241 "bash --noprofile --norc -s"','requested only. No server observation. PC 2026-12-27 17:34:01 to 17:34:16 +08:00')
    row('前提','3','ticket',root/refs['C1843'][0],'L1-10. #12747 only. PC observation in C1842')
    row('前提','3','intended stdin',root/refs['C1844'][0],'L1-302. Request recorded. Transport failed, not asserting receipt.')
    row('工具','3','wrapper append only',root/'cl131_post_seed2_tools/phase_b/ssh_log/index.jsonl','by design L55-56 of wrapper. Not read.')
    custody=root/'cl_mainline_private_20261226/mtr_womd_sc_visit_1227'
    for path in (custody.parent,custody):
        row('前提','2,3','exact metadata',path,'ACL by original utility. No list of other directories.')
    for filename,span in [('stdout.txt','0 bytes, no lines'),('stderr.txt','L1'),('stopped.json','L1')]:
        row('前提','3','custodian only',custody/filename,span+' PC observation 2026-12-27 17:35:08 +08:00 C1842')
    for name in ('first.json','first.proof.json','tail.json','complete.json'):
        row('前提','3','not issued, exact name only',custody/name,'os.path.lexists in C1841. Not required under stopped.')
    for name in ('stdout.txt','stderr.txt'):
        row('前提','3','ordinary stream name check',(root/refs['C1843'][0]).parent/name,'os.path.lexists in C1841. Must be absent.')
    row('工具','4','post-snapshot','records/STOP_VISIT_12747.md, records/CLAIMS_STOP_VISIT_12747.txt and records/issue_visit_stop.txt','current document, receipt and raw output. No separate pre-stop memo.')
    for name in ('research-core','research-analysis'):
        row('背景','-','skill',Path.home()/'.codex/skills'/name/'SKILL.md','standing instructions')
    row('工具','1-4','gate',root/'cl958_reviewer_tools_v6/r3/gate_all.py','document only, internal dependencies by design')
    row('工具','1-4','own session',session,'L%d-%d'%(cut,last))
    for file in ('scan_visit_exit.py','scan_visit_exit.txt','calls_visit_exit.tsv','premises_visit_exit.tsv'):
        row('工具','1-4','scanner',rec/file,'command audit')
say('snapshot lines',cut,last)
for file in ('premises_visit_exit.tsv','calls_visit_exit.tsv'):say(file,sha((rec/file).read_bytes()))
ck('after',sha(src.read_bytes()),sys.argv[1])
