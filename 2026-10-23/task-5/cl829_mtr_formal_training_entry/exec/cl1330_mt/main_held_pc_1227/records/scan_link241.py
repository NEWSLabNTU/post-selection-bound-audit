from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import os
sid='01a2747b-2e5c-7e52-aacc-9b289c34a491'
ck('session',os.environ.get('CODEX_THREAD_ID'),sid)
session=Path.home()/'.codex/sessions/2026/12/14'/('rollout-2026-12-14T20-15-59-'+sid+'.jsonl')
say('Codex single current source',session)
def interval():
    # No other directories or sessions. Seek tail, never decode past turns or tool output.
    marker='已独核 #12742 连接超时，旧单关闭，不重发。工程另单'.encode()
    rows=[]
    with session.open('rb') as h:
        end=h.seek(0,2)
        offset=max(0,end-16*1024*1024)
        h.seek(0)
        skipped=0
        while h.tell()<offset:
            skipped+=h.read(min(offset-h.tell(),1024*1024)).count(b'\n')
        if offset:
            skipped+=h.readline().count(b'\n')
        first=None
        for i,b in enumerate(h,skipped+1):
            if h.tell()>end or not b.endswith(b'\n'):
                break
            if b[:43]<b'{"timestamp":"2026-12-26T17:56:00':
                continue
            if marker in b and b'function_call' not in b[:180] and b'custom_tool_call' not in b[:180]:
                if first is None: first=i
            if b'"type":"response_item"' not in b[:110]:continue
            if b'"type":"custom_tool_call"' not in b[:220] and b'"type":"function_call"' not in b[:220]:continue
            e=json.loads(b)
            p=e['payload']
            if p.get('type') not in ('custom_tool_call','function_call'):continue
            cmd=p.get('input',p.get('arguments',''))
            rows.append((i,e['timestamp'],p['name'],cmd))
    say('dispatch marker line',first,'end byte',end,'scanned through line',i)
    return rows



helpers=json.loads("{\"ahl\":\"async (name,body)=>{const fn=load('ghld')+'/'+name;text(await tools.apply_patch('*** Begin Patch\\\\n*** Add File: '+fn+'\\\\n'+body.trimEnd().split('\\\\n').map(x=>'+'+x).join('\\\\n')+'\\\\n*** End Patch'));let h=(await tools.exec_command({cmd:\\\"(Get-FileHash -LiteralPath '\\\"+fn+\\\"').Hash\\\"})).output.trim().toLowerCase();store('hashhl'+name,h);text([name,h])}\",\"rhl\":\"async (name,cmd,n=2400)=>text(await tools.exec_command({cmd:\\\"Set-Location -LiteralPath '\\\"+load('ghld')+\\\"'\\\\npython -IB \\\"+name+\\\".py \\\"+load(\\\"hashhl\\\"+name+\\\".py\\\")+\\\"\\\\n$rc=$LASTEXITCODE\\\\n\\\"+(cmd||\\\"Get-Content -LiteralPath records/\\\"+name+\\\".txt -Encoding UTF8\\\")+\\\"\\\\nexit $rc\\\",yield_time_ms:25000,max_output_tokens:n}))\",\"ghl\":\"async name=>text(await tools.exec_command({cmd:\\\"Set-Location -LiteralPath '\\\"+load('ghld')+\\\"'\\\\npython -IB records/doc_held.py \\\"+load(\\\"hashhlrecords/doc_held.py\\\")+\\\" \\\"+name+\\\" \\\"+load(\\\"hashhl\\\"+name+\\\".md\\\")+\\\"\\\\n$rc=$LASTEXITCODE\\\\nGet-Content -LiteralPath records/doc_held_\\\"+name+\\\".txt -Encoding UTF8 -Tail 16\\\\nexit $rc\\\",max_output_tokens:840}))\",\"cuhl\":\"rows=>{const R=load(\\\"heldref\\\");for (const [n,p,s] of rows)R['C'+n]=[(load(\\\"ghld\\\")+'/'+p).replaceAll('/','\\\\\\\\'),s?s.toLowerCase():load(\\\"hashhl\\\"+p)];store('heldref',R)}\",\"cchl\":\"(body,extras='')=>{const r=load('heldref');let keys=[...new Set([...body.matchAll(/\\\\[(C\\\\d+)\\\\]/g)].map(x=>x[1]))];let rows=keys.map(k=>k+' | sha | T5\\\\\\\\'+r[k][0]+' | '+r[k][1]);return body.trimEnd()+'\\\\n\\\\n```claims\\\\n'+rows.join('\\\\n')+'\\\\n'+extras+'```\\\\n'}\",\"linkrun\":\"async (step,args='')=>text(await tools.exec_command({cmd:\\\"Set-Location -LiteralPath '\\\"+load('ghld')+\\\"'\\\\npython -IB -X utf8 records/port_link241.py \\\"+load('hashhlrecords/port_link241.py')+\\\" \\\"+step+\\\" \\\"+args+\\\"\\\\n$rc=$LASTEXITCODE\\\\nGet-Content -LiteralPath records/port_link241_\\\"+step+\\\".txt -Encoding utf8\\\\n(Get-FileHash -LiteralPath records/port_link241_\\\"+step+\\\".txt).Hash\\\\nexit $rc\\\",max_output_tokens:1010}))\"}")
items=json.loads("{\"C904\":[\"cl131_post_seed2_tools\\\\phase_b\\\\ssh_log.py\",\"a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2\"],\"C960\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\request_held.sh\",\"72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3\"],\"C961\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\receive_held.py\",\"e4e1a98da89344d11b856a47155c4bf70b3dca33bede2f06d379f0f0c3df91b6\"],\"C965\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\doc_held.py\",\"47da9d9a30a19679395318cd636ca4eb900db9e787664ce94542b84c6fe19d9c\"],\"C966\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\PLAN_HELD_PC.md\",\"b09b9f009c67126dd97523fa942a9cd5c4859c24fa5d5db7ad8f2ee86b3dd9fd\"],\"C969\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\check_held.txt\",\"959e8f8673d0299e4a7b828ab7d0cbf835f28b8ee0f175f0c37e5182095c027a\"],\"C1001\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\MTR_MAIN_HELD_LINK_CHECK_20261227.md\",\"7f30e752bdd202250d540bbb9ac0e94e369cd2a5644eeb298685fd88adb50d6f\"],\"C1002\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\CLAIMS_MTR_MAIN_HELD_LINK_CHECK_20261227.txt\",\"ccbdb1aceb14d7d6e34d63c1213ca98f5365004c3a8258e2f4f76684a5585795\"],\"C1003\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\step0_link241.py\",\"bd1522892e014412a95512fac3e6890b3e649c668f1ecc4aac49ea533e6fce7b\"],\"C1004\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\step0_link241.txt\",\"f4ce7410d100d29e8055fe4f090c635a23ab1125a2d5b24f89627246c03dd5ec\"],\"C1005\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\make_handoff02.py\",\"284405f3f46c314c7363885651141e9f0aa842bb5c5b08bbe0206b3c66b0db06\"],\"C1006\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\make_handoff02.txt\",\"70f27bc7a7b608f4a7d3ba5a0368ece2a5fcc94548407e5932a6d7178e9b0846\"],\"C1007\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\receive_after_timeout.py\",\"e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89\"],\"C1008\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\handoff02.diff\",\"81507f57404d4a2b43d980f508afec5235c9415adf33eff09458c231c938c99d\"],\"C1009\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\HANDOFF_HELD_PC_r2.md\",\"8f4ff8aa67a3e618c5e5c4705903edc862b2c15da09bacc9c2dd7806a48e78fb\"],\"C1010\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\CLAIMS_HANDOFF_HELD_PC_r2.txt\",\"609452de04fae88d7b9e632f54be3947c9492a8bc7d2e232516ac6e4f0016744\"],\"C1011\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\check_handoff02.py\",\"138ae30e071a86a9636003dd801ce99e88e4d15f3bdc4ec91dcb372218da154e\"],\"C1012\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\PLAN_HANDOFF02.md\",\"020a41eda4604b04f9d8b05dea1abe87248c5acb1e683f901596de50c523c3b1\"],\"C1013\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\CLAIMS_PLAN_HANDOFF02.txt\",\"1469336e6c65c513130a645fca84cae0a5d211f39142e8a882f023b088bfabbe\"],\"C1014\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\check_handoff02.txt\",\"8ed2ec2e3adbc681d71fea34676bea089dc30dd2009c151a5366268fe45436e1\"],\"C1015\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\doc_held_PLAN_HANDOFF02.txt\",\"acd591939742e69b31ba7ab2773d593eab8cb6872c2ba0bb584b9383a9f5417d\"],\"C1016\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\port_link241.py\",\"85e1bdeba4598d19796db6c3c4ee2d86da389098cf6d0bc739588fd7f7d33af0\"],\"C1017\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\port_link241_before.txt\",\"9d01c76ae2689ccb12efbf02170f8d4ac776ff55486b85b7997595269fa0fcc8\"],\"C1018\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\link241_outer.json\",\"36b8d12d1cb8784238171bfa3bc68ab6971303b68a85f1deff745bf62f26b2b6\"],\"C1019\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\port_link241_after.txt\",\"6443b31b7fd6e95194d082a14b9770058361bc398df36e4f4552cabe015f9cfc\"]}")
pattern=re.compile(r"""(?i)(?:\b(?:remove-item|move-item|rm|rmdir|del|erase|mv|ssh|scp|sftp|rsync|kill|killall|stop-process|start-process|curl|invoke-webrequest|unlink|rmtree|sudo|robocopy|clear-content|set-content|truncate|remove-itemproperty|format-volume|shred)\b|git\s+(?:push|reset|clean|checkout|restore)|\bos\.(?:remove|replace|rename|system)\b|\.open\(['"](?:w|a)|\bwrite_(?:bytes|text)\b|\*\*\* (?:Delete|Update) File|(?:^|[;\s])(?:python|cmd|powershell)?\S*\s+(?:>|>>)\s*[A-Za-z0-9_.$'"/\\]+)""")
def emit(k,s):
    matches=list(pattern.finditer(s))
    for v in matches:say('MATCH',k,'offset',v.start(),repr(s[max(0,v.start()-50):v.end()+60]))
    return len(matches)
hits=0
rows=[x for x in interval() if x[0]>30622]
say("scope: from line 30623 following previous scan through last complete input at snapshot. Only command event inputs and stored local wrappers. Count",len(rows))
with (rec/"calls_link241.tsv").open("x",encoding="utf8") as t:
    print("line","UTC","name","input_sha256","input_unmodified_JSON_string",sep="\t",file=t)
    for i,tm,n,c in rows:
        print(i,tm,n,sha(c.encode()),json.dumps(c,ensure_ascii=False),sep="\t",file=t)
        say("CALL",i,tm,n,sha(c.encode()),repr(c[:172]))
        hits+=emit(i,c)
for k,v in helpers.items():
    say("WRAPPER",k,v)
    hits+=emit(k,v)
say("lexical hits including literals",hits)
say("Static scan only, not a shell interpreter. Does not open any cited target. Prior scope already inventoried separately.")
say("Bound document tool dependencies and imports are not expanded. After cutoff: inspect own scan, write local handoff, run original document gate, read receipts.")




with (rec/'premises_link241.tsv').open('x',encoding='utf8') as t:
    def row(*x):print(*x,sep='\t',file=t)
    row('role','supports','file or command','basis')
    for k,(f,h) in items.items():
        n=int(k[1:])
        role='工具' if n in (904,965,1003,1005,1011,1016) else '前提'
        section='0' if n in (1001,1002,1003,1004) else ('2' if n>=1016 or n==904 else '1')
        row(role,section,root/f,k+' SHA256 '+h)
    for line in (rec/'step0_link241.txt').read_text(encoding='utf8').splitlines():
        if re.match(r'^\d+ C\d+ \|',line):
            k,kind,name,pin=line.split(' | ')
            row('前提','0 位次按派发 '+k,name,'dispatch binding '+kind+' '+pin)
        if line.startswith('16 python '):row('前提','2',line,'原单第16行，本次唯一命令，02:25:55–02:26:10 +08:00')
    ticket=root/'cl131_post_seed2_tools/phase_b/ssh_log/12743_10.4.42.241'
    for path in ['request.txt','meta.json','stdout.txt','stderr.txt']:
        b=(ticket/path).read_bytes()
        row('前提','2',ticket/path,'#12743 '+('L1-'+str(len(b.splitlines())) if b else 'empty')+' SHA256 '+sha(b)+'; connection timeout; no server observations')
    row('工具','2',ticket.parent,'name count for number only; index.jsonl managed by original wrapper')
    row('前提','1',root/'cl_mainline_private_20261226/mtr_womd_main_held_1227/handoff02','unused per os.path.lexists; not created')
    for k in ['.','mtr_womd_main_held_1227','mtr_womd_main_held_1227/once','mtr_womd_main_held_1227/once/prior','mtr_womd_main_held_1227/handoff02']:row('前提','1',rec/'synthetic_handoff02'/k,'local replacement only')
    row('工具','3',session,'own Codex record after line 30622')
    for name in ['scan_link241.py','scan_link241.txt','premises_link241.tsv','calls_link241.tsv']:row('工具','3',rec/name,'this scan')
    row('工具','3','Python, PowerShell, V8; cl958_reviewer_tools_v6/r3/gate_all.py','bound gates based on original code, no repeats')
    for name in ['DELIVERY_HANDOFF02.md','CLAIMS_DELIVERY_HANDOFF02.txt','records/doc_held_DELIVERY_HANDOFF02.txt']:row('工具','3',home/name,'planned local paperwork after scan, no SSH')
say('coverage observed',bool(rows),'expected',True)
ck('after',sha(src.read_bytes()),sys.argv[1])
