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
    marker='已核你方停报、HANDOFF_HELD_PC.md af1bf350…、records/doc_held_HANDOFF_HELD_PC.txt a9905813…'.encode()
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



helpers=json.loads("{\"ahl\":\"async (name,body)=>{const fn=load('ghld')+'/'+name;text(await tools.apply_patch('*** Begin Patch\\\\n*** Add File: '+fn+'\\\\n'+body.trimEnd().split('\\\\n').map(x=>'+'+x).join('\\\\n')+'\\\\n*** End Patch'));let h=(await tools.exec_command({cmd:\\\"(Get-FileHash -LiteralPath '\\\"+fn+\\\"').Hash\\\"})).output.trim().toLowerCase();store('hashhl'+name,h);text([name,h])}\",\"rhl\":\"async (name,cmd,n=2400)=>text(await tools.exec_command({cmd:\\\"Set-Location -LiteralPath '\\\"+load('ghld')+\\\"'\\\\npython -IB \\\"+name+\\\".py \\\"+load(\\\"hashhl\\\"+name+\\\".py\\\")+\\\"\\\\n$rc=$LASTEXITCODE\\\\n\\\"+(cmd||\\\"Get-Content -LiteralPath records/\\\"+name+\\\".txt -Encoding UTF8\\\")+\\\"\\\\nexit $rc\\\",yield_time_ms:25000,max_output_tokens:n}))\",\"ghl\":\"async name=>text(await tools.exec_command({cmd:\\\"Set-Location -LiteralPath '\\\"+load('ghld')+\\\"'\\\\npython -IB records/doc_held.py \\\"+load(\\\"hashhlrecords/doc_held.py\\\")+\\\" \\\"+name+\\\" \\\"+load(\\\"hashhl\\\"+name+\\\".md\\\")+\\\"\\\\n$rc=$LASTEXITCODE\\\\nGet-Content -LiteralPath records/doc_held_\\\"+name+\\\".txt -Encoding UTF8 -Tail 16\\\\nexit $rc\\\",max_output_tokens:840}))\"}")
pattern=re.compile(r"""(?i)(?:\b(?:remove-item|move-item|rm|rmdir|del|erase|mv|ssh|scp|sftp|rsync|kill|killall|stop-process|start-process|curl|invoke-webrequest|unlink|rmtree|sudo|robocopy|clear-content|set-content|truncate|remove-itemproperty|format-volume|shred)\b|git\s+(?:push|reset|clean|checkout|restore)|\bos\.(?:remove|replace|rename|system)\b|\.open\(['"](?:w|a)|\bwrite_(?:bytes|text)\b|\*\*\* (?:Delete|Update) File|(?:^|[;\s])(?:python|cmd|powershell)?\S*\s+(?:>|>>)\s*[A-Za-z0-9_.$'"/\\]+)""")
def emit(k,s):
    matches=list(pattern.finditer(s))
    for v in matches:say('MATCH',k,'offset',v.start(),repr(s[max(0,v.start()-50):v.end()+60]))
    return len(matches)
hits=0
rows=[x for x in interval() if x[0]>30372]
say("scope: current dispatch through last complete input at snapshot. Only command event inputs and stored local wrappers. Count",len(rows))
with (rec/"calls_held_r2.tsv").open("x",encoding="utf8") as t:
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
say("Bound document tool dependencies and imports are not expanded. After cutoff: read own audit and report. No new document gate.")




import difflib
p=home/'HANDOFF_HELD_PC.md'
t=home/'HANDOFF_HELD_PC_r2.md'
r=home/'CLAIMS_HANDOFF_HELD_PC_r2.txt'
b=p.read_bytes()
new=t.read_bytes()
rc=r.read_bytes()
ck('first',sha(b),'af1bf3505a2601e5ae6884c39506027e21e0b5a52dec9de18b7fe5012b229afd')
ck('old refusal',sha((rec/'doc_held_HANDOFF_HELD_PC.txt').read_bytes()),'a9905813459d760fbebbeaa1abe72d66eab9a0b758deb741c41bf838d55a1f4a')
ck('filled',sha(new),'8f4ff8aa67a3e618c5e5c4705903edc862b2c15da09bacc9c2dd7806a48e78fb')
ck('new receipt',sha(rc),'609452de04fae88d7b9e632f54be3947c9492a8bc7d2e232516ac6e4f0016744')
lines=rc.decode('utf-8-sig').splitlines()
ck('new receipt last',lines[-1],'RESULT: PASS')
ck('new receipt reference',[x for x in lines if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(new)])
ck('all original claims unchanged',new.split(b'\x60\x60\x60claims')[1]==b.split(b'\x60\x60\x60claims')[1],True)
ck('count',len(re.findall(rb'^C[0-9]+ \| sha \| ',new,re.M)),56)
rawdiff=''.join(difflib.unified_diff(b.decode('utf8').splitlines(True),new.decode('utf8').splitlines(True),fromfile=p.name,tofile=t.name,n=0))
with (rec/'held_r2_final.diff').open('xb') as f:f.write(rawdiff.encode('utf8'))
say(rawdiff)
say('diff digest',sha(rawdiff.encode('utf8')))
refs=json.loads("{\"C900\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\DISPATCH_MAIN_HELD_PC_20261227.md\",\"c2d4233600cc3721425a7e8ed8fbd7b070cb1cf146f61e134d0e5b8109fb22b7\"],\"C901\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\CLAIMS_DISPATCH_MAIN_HELD_PC_20261227.txt\",\"77e058dbba6fa0687b614fe306a7281b7bb0b33a0cbf73813460e3d52d64c631\"],\"C902\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\MAIN_HELD_PC_CUSTODY_20261227.md\",\"53ed20a56eb4de24d92f85c5bc4c9f5d313834550df036e2f014cd8c3073ac69\"],\"C903\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\CLAIMS_MAIN_HELD_PC_CUSTODY_20261227.txt\",\"3c1f23216cb1256f184fce0e37ea3ed5ff7b5bd0b3731370ae99249602a74e3c\"],\"C92\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\run1_1226_pc\\\\RELEASE.json\",\"c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9\"],\"C943\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\projection_sign\\\\womdr\\\\projection_sign_joint.py\",\"fcef416ca01d0969fc44625eb93b7107b10036d6f6969329791cbee07831aca2\"],\"C945\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\projection_sign\\\\womdr\\\\projection_sign.py\",\"c223652409978cdb92478568b430623b0026fb4ac0b73663f2b7af0b46c79244\"],\"C960\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\request_held.sh\",\"72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3\"],\"C961\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\receive_held.py\",\"e4e1a98da89344d11b856a47155c4bf70b3dca33bede2f06d379f0f0c3df91b6\"],\"C964\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\check_held.py\",\"94aa31a747f27dbfc69eec460b06c74972e14e1c67df825d345bf1a8c43126e7\"],\"C965\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\doc_held.py\",\"47da9d9a30a19679395318cd636ca4eb900db9e787664ce94542b84c6fe19d9c\"],\"C969\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\check_held.txt\",\"959e8f8673d0299e4a7b828ab7d0cbf835f28b8ee0f175f0c37e5182095c027a\"]}")
with (rec/'premises_held_r2.tsv').open('x',encoding='utf8') as tsv:
    def row(*x):print(*x,sep='\t',file=tsv)
    row('分类','环节','路径','用途或原摘要')
    for k,(name,pin) in refs.items():row('前提','第零步及并用说明，原其余绑定见首批底单',root/name,pin)
    for v in [p,t,r,rec/'doc_held_HANDOFF_HELD_PC.txt',rec/'doc_held_HANDOFF_HELD_PC_r2.txt',rec/'held_r2_final.diff',rec/'held_r2_draft.diff']:
        row('前提','原拒绝、正文更正或文证回执',v,sha(v.read_bytes()))
    for v in ['basis_held_r2','diag_make_held_r2','diff_make_held_r2','make_held_r2_cont']:
        for ext in ['py','txt']:
            f=rec/(v+'.'+ext)
            row('工具' if ext=='py' else '前提','核原件或辅助纠正',f,sha(f.read_bytes()))
    for v in ['make_held_r2.py','make_held_r2_first.txt','reason_make_held_r2.txt','make_held_r2_cont.diff']:
        f=rec/v
        row('前提','辅助纠正',f,sha(f.read_bytes()))
    row('背景','首次解析即停，未生成此输出，输出另存原始会话项',rec/'make_held_r2.txt','见仅具名路径的观测 diag_make_held_r2.txt')
    for v in ['scan_held_r2.py','scan_held_r2.txt','calls_held_r2.tsv','premises_held_r2.tsv']:
        row('工具','本机命令扫描及其原始附件',rec/v,'本轮')
    row('工具','扫描',session,'仅本次和上次扫描后的当前会话输入，另保留首次辅助失误输出')
    row('工具','原门',root/'cl958_reviewer_tools_v6/r3/gate_all.py','沿用原版本，原绑定和内部读取见首批底单')
    row('工具','宿主','V8 / Python / PowerShell','仅本机，快照后只回读刚生成的附件')
say('coverage observed',bool(rows),'expected',True)
say('no station access. Earlier inventory covers through 30372. This supplement covers later calls.')
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
