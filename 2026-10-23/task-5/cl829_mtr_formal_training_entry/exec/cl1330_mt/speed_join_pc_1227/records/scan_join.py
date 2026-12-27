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
    marker='你刚交的 9e71edef… 及旁证、本机五项收妥。'.encode()
    marker2='本批未另派审计附注'.encode()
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
            if b[:43]<b'{"timestamp":"2026-12-26T17:24:00':
                continue
            if marker in b and b'function_call' not in b[:180] and b'custom_tool_call' not in b[:180]:
                if first is None: first=i
            if marker2 in b and b'function_call' not in b[:180] and b'custom_tool_call' not in b[:180]:
                say('correction marker at',i)
            if b'"type":"response_item"' not in b[:110]:continue
            if b'"type":"custom_tool_call"' not in b[:220] and b'"type":"function_call"' not in b[:220]:continue
            e=json.loads(b)
            p=e['payload']
            if p.get('type') not in ('custom_tool_call','function_call'):continue
            cmd=p.get('input',p.get('arguments',''))
            rows.append((i,e['timestamp'],p['name'],cmd))
    say('dispatch marker line',first,'end byte',end,'scanned through line',i)
    return [x for x in rows if first is not None and x[0]>=first]

helpers=json.loads("{\"aj\":\"async (name,body)=>{const fn=load('gj')+'/'+name;text(await tools.apply_patch('*** Begin Patch\\\\n*** Add File: '+fn+'\\\\n'+body.trimEnd().split('\\\\n').map(x=>'+'+x).join('\\\\n')+'\\\\n*** End Patch'));let h=(await tools.exec_command({cmd:\\\"(Get-FileHash -LiteralPath '\\\"+fn+\\\"').Hash\\\"})).output.trim().toLowerCase();store('hashj'+name,h);text([name,h])}\",\"rj\":\"async (name,cmd,n=2400)=>text(await tools.exec_command({cmd:\\\"Set-Location -LiteralPath '\\\"+load('gj')+\\\"'\\\\npython -IB \\\"+name+\\\".py \\\"+load(\\\"hashj\\\"+name+\\\".py\\\")+\\\"\\\\n$rc=$LASTEXITCODE\\\\n\\\"+(cmd||\\\"Get-Content -LiteralPath records/\\\"+name+\\\".txt -Encoding UTF8\\\")+\\\"\\\\nexit $rc\\\",yield_time_ms:25000,max_output_tokens:n}))\",\"gatej\":\"async name=>text(await tools.exec_command({cmd:\\\"Set-Location -LiteralPath '\\\"+load('gj')+\\\"'\\\\npython -IB records/doc_join.py \\\"+load(\\\"hashjrecords/doc_join.py\\\")+\\\" \\\"+name+\\\" \\\"+load(\\\"hashj\\\"+name+\\\".md\\\")+\\\"\\\\n$rc=$LASTEXITCODE\\\\nGet-Content -LiteralPath records/doc_join_\\\"+name+\\\".txt -Encoding UTF8 -Tail 16\\\\nexit $rc\\\",max_output_tokens:840}))\",\"jread\":\"async(lines,n=3800)=>{const cmd=lines.map(([id,a=1,z=10000,re=''])=>{const f=load(\\\"jr\\\")[id][0];return \\\"Write-Output '\\\"+id+\\\"'; $ln=0; Get-Content -LiteralPath '\\\"+f+\\\"' -Encoding UTF8 | ForEach-Object { $ln++; if ($ln -ge \\\"+a+\\\" -and $ln -le \\\"+z+\\\" -and $_ -match '\\\"+re+\\\"'){\\\\\\\"$ln $_\\\\\\\"}}\\\" }).join('\\\\n'); text(await tools.exec_command({cmd:\\\"$ErrorActionPreference='Stop'\\\\n\\\"+cmd,max_output_tokens:n}))}\",\"jc\":\"(body,extras='')=>{const r=load('jr');let keys=[...new Set([...body.matchAll(/\\\\[(C\\\\d+)\\\\]/g)].map(x=>x[1]))];let rows=keys.map(k=>k+' | sha | T5\\\\\\\\'+r[k][0]+' | '+r[k][1]);return body.trimEnd()+'\\\\n\\\\n```claims\\\\n'+rows.join('\\\\n')+'\\\\n'+extras+'```\\\\n'}\",\"ju\":\"rows=>{const R=load(\\\"jr\\\");for (const [n,p,s] of rows)R['C'+n]=[(load(\\\"gj\\\")+'/'+p).replaceAll('/','\\\\\\\\'),s?s.toLowerCase():load(\\\"hashj\\\"+p)];store('jr',R)}\"}")
items=json.loads("{\"C17\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\check_records42.py\",\"8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510\"],\"C18\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\staged_r11.py\",\"8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4\"],\"C19\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\common41.py\",\"afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38\"],\"C216\":[\"cl1329_keyan11\\\\b2_1226\\\\pc_fallback_folds_1226\\\\fallback.py\",\"409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046\"],\"C331\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_pre06\\\\rehearsal\\\\read54.py\",\"7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb\"],\"C332\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_pre06\\\\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md\",\"104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec\"],\"C401\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\ledger41.py\",\"94bdfa52393123cb3730429c1db79975fe2de49d24c7aecf758e79dd6db6eb24\"],\"C505\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\postjoint_pc_1227\\\\post27.py\",\"527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af\"],\"C560\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\OWNER_MTR_SPEED_20261227.json\",\"4b593b62aa08e891fbcc9f23256d1ff482549d2fa9c1c3860dc1056a8a2fd080\"],\"C563\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\PREP_SPEED_SOURCE_PC_20261227_r2.md\",\"e46131064c6865cab8abafde652634cd9a5b2ac7a7e55efa5368c9309d8ce9ba\"],\"C600\":[\"cl_mainline_threeway_20261226\\\\NOTE_TO_COORDINATOR_MTR_SPEED_SEGMENTS_20261227.md\",\"669e149db333ed828645131323c3c5a42ac302526b03716ac6144d6213c15e3d\"],\"C620\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\SUPP_SPEED_SEGMENTS_PC_20261227.md\",\"32a4361c6470d766d3793fc7a824867101ce9e1be954a436bdd3bdfe79c57a0f\"],\"C630\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\speed27.py\",\"40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0\"],\"C640\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\segments01\\\\segments.py\",\"2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09\"],\"C652\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\audit_speed_pc27_r2.py\",\"20930f5f3dc7aee3acb63415e7b389b5c6e88284160bf3af131283b978670df7\"],\"C653\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\records\\\\audit_speed_pc27_r2.txt\",\"6982cf58039c3a14e7d323e44a29d83eb5250e660b53afcea0dd50f8eb21b3c2\"],\"C660\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\HANDOFF_SPEED_PC.md\",\"9e71edefb059f3b14dc43c20dff0269d4ce8702d527f74e5d660e857b8c63830\"],\"C661\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\CLAIMS_HANDOFF_SPEED_PC.txt\",\"5d02f7b30202da974cf48876f7e46faeca14b52377f583d85acdeaf7bfed4126\"],\"C74\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md\",\"bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952\"],\"C700\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\CONNECT_MTR_SPEED_ONCE_PC_20261227.md\",\"dea9a3319bc809e2917ab40de0411301b61ed22a3f1cdc640517c535de49e3d2\"],\"C701\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\CLAIMS_CONNECT_MTR_SPEED_ONCE_PC_20261227.txt\",\"9becf7b14cabcdae3668eaea9c77bf6458a31f0264951f8f0106abc3029e5d78\"],\"C702\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\records\\\\step0_join.py\",\"d8142f12017be573c5e26c55dfe352928a32227db323762930ce4664ae538ed7\"],\"C703\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\records\\\\step0_join.txt\",\"17a5b668e640608ccb83a694644cd4e87548de9bbbc333b63ed45adcea810d73\"],\"C704\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\records\\\\build_join.py\",\"d25f76c5f5737255ccaefc95095ccc06f826338d165687630cef3f4bf988351f\"],\"C705\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\records\\\\build_join.txt\",\"f4e7dbfdd3b786e4991fe9f61fc42a2d343cee4c838964e822569026e17deeb6\"],\"C706\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\reduce_join.py\",\"1deacf02b8945df96654d2b7e52a79e94a626953beb49937bdaa8d1780b8a29f\"],\"C707\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\records\\\\reduction.diff\",\"6d88dcadc0fcbf53b0cf13b1b2a8103b9e049b7ce863112a3d28da2874769414\"],\"C708\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\join27.py\",\"ced961086992e4bfd9d5887b623d532d075e183f16beab7b97577035e1d37e13\"],\"C709\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\records\\\\check_join.py\",\"51ca82b463aea7df246927bb53e6ce2b367f68306febc5256dff303e4dc94e97\"],\"C710\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\records\\\\doc_join.py\",\"47da9d9a30a19679395318cd636ca4eb900db9e787664ce94542b84c6fe19d9c\"],\"C711\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\PLAN_JOIN_PC.md\",\"31936c26003913b10f21997c4e9610c2703f665bcc4d794db53eead7aa831b4f\"],\"C712\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\CLAIMS_PLAN_JOIN_PC.txt\",\"b53e0b721faaec1f138fbc3fce35efcc39f49190cf91851fe656f451c2298a42\"],\"C713\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\records\\\\check_join.txt\",\"dbf73e828e36ef826123724b5ceb0d9f4cd0831ef092d57bd2cab9188f65c441\"],\"C714\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\records\\\\doc_join_PLAN_JOIN_PC.txt\",\"2cfa92f8731f1eb34e7e71d83a9b0da3043645ca5dce008b54bb79de44c84c78\"]}")
pattern=re.compile(r"""(?i)(?:\b(?:remove-item|move-item|rm|rmdir|del|erase|mv|ssh|scp|sftp|rsync|kill|killall|stop-process|start-process|curl|invoke-webrequest|unlink|rmtree|sudo|robocopy|clear-content|set-content|truncate|remove-itemproperty|format-volume|shred)\b|git\s+(?:push|reset|clean|checkout|restore)|\bos\.(?:remove|replace|rename|system)\b|\.open\(['"](?:w|a)|\bwrite_(?:bytes|text)\b|\*\*\* (?:Delete|Update) File|(?:^|[;\s])(?:python|cmd|powershell)?\S*\s+(?:>|>>)\s*[A-Za-z0-9_.$'"/\\]+)""")
def emit(k,s):
    matches=list(pattern.finditer(s))
    for v in matches:say('MATCH',k,'offset',v.start(),repr(s[max(0,v.start()-50):v.end()+60]))
    return len(matches)
hits=0
rows=interval()
say("scope: current dispatch through last complete input at snapshot. Only command event inputs and stored local wrappers. Count",len(rows))
with (rec/"calls_join.tsv").open("x",encoding="utf8") as t:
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
say("Bound document tool dependencies and imports are not expanded. After cutoff: inspect own receipts, add handoff, run document gate, read receipts.")

def section(k):
    n=int(k[1:])
    if n in [700,701,702,703,660,661]:return ("前提","0")
    if n in [704,705,706,707,708,630,640,505,216]:return ("前提","1/2/3")
    if n in [709,711,712,713,714]:return ("前提","1/2")
    if n in [17,18,19,74,331,401]:return ("前提","2/3")
    if n in [710,652]:return ("工具","0/4")
    return ("背景","0/3")
with (rec/'premises_join.tsv').open('x',encoding='utf8') as t:
    def row(*x):print(*x,sep='\t',file=t)
    row('分类','支持章节','编号','具名来源','既有摘要','用途或依据')
    for k,(name,h) in items.items():
        n=int(k[1:])
        why="范围或既有说明。仅为派发已有引用，非实物证据"
        if 700<=n<=701:why="新派发及相邻旁证"
        if n>=702:why="本批新增。第零步、生成、计划与文证、接入及原始核验，按实际命令底单"
        if n in [505,630,640,216]:why="核固定点、在本机合成中复用函数"
        if n in [17,18,19,401,74,331,652,653,660,661]:why="只读原源码、已交说明、核摘要或核字段。不执行既有核验"
        row(*section(k),k,'T5\\'+name,h,why)
    row('工具','4','session',session,'-','本批派发后本会话函数命令，范围见原扫描')
    for f in ['scan_join.py','scan_join.txt','premises_join.tsv','calls_join.tsv']:
        row('工具','4','scan',rec/f,'-','本次扫描，摘要随文')
    for f in ['gate_all.py','review_rules.py','commit_gate.py']:
        row('工具','0/4','v6',root/'cl958_reviewer_tools_v6/r3'/f,'-','原绑定文证入口及依赖，按原程序自动读')
    for k in ['research-core','research-analysis']:
        row('工具','0/4','scope',Path.home()/'.codex/skills'/k/'SKILL.md','-','承接已读规范')
    row('工具','4','runtime','Python / NumPy / PowerShell / V8 / built-in modules','-','宿主依赖，未逐个展开')
    row('工具','4','in-memory','prior pinned code templates, synthetic schema and scan helper','-','只复用本会话已有模板，未执行旧测试')
    for f in ['HANDOFF_JOIN_PC.md','CLAIMS_HANDOFF_JOIN_PC.txt','records/doc_join_HANDOFF_JOIN_PC.txt']:
        row('工具','4','after',home/f,'-','快照后交接及其文证，以实出为准')
say('references',len(items),'plus tool and snapshot notes. No station reads in scope.')
say('completeness observed',bool(rows),'expected',True)
ck('after',sha(src.read_bytes()),sys.argv[1])
