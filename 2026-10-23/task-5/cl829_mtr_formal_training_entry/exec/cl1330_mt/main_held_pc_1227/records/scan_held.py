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
    marker='请先把 MTR WOMD 主表和保留项名单按原权限交出来，取速度的接口排在它后面，两件不要并成一次。'.encode()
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
    return [x for x in rows if first is not None and x[0]>=first]


helpers=json.loads("{\"ahl\":\"async (name,body)=>{const fn=load('ghld')+'/'+name;text(await tools.apply_patch('*** Begin Patch\\\\n*** Add File: '+fn+'\\\\n'+body.trimEnd().split('\\\\n').map(x=>'+'+x).join('\\\\n')+'\\\\n*** End Patch'));let h=(await tools.exec_command({cmd:\\\"(Get-FileHash -LiteralPath '\\\"+fn+\\\"').Hash\\\"})).output.trim().toLowerCase();store('hashhl'+name,h);text([name,h])}\",\"rhl\":\"async (name,cmd,n=2400)=>text(await tools.exec_command({cmd:\\\"Set-Location -LiteralPath '\\\"+load('ghld')+\\\"'\\\\npython -IB \\\"+name+\\\".py \\\"+load(\\\"hashhl\\\"+name+\\\".py\\\")+\\\"\\\\n$rc=$LASTEXITCODE\\\\n\\\"+(cmd||\\\"Get-Content -LiteralPath records/\\\"+name+\\\".txt -Encoding UTF8\\\")+\\\"\\\\nexit $rc\\\",yield_time_ms:25000,max_output_tokens:n}))\",\"ghl\":\"async name=>text(await tools.exec_command({cmd:\\\"Set-Location -LiteralPath '\\\"+load('ghld')+\\\"'\\\\npython -IB records/doc_held.py \\\"+load(\\\"hashhlrecords/doc_held.py\\\")+\\\" \\\"+name+\\\" \\\"+load(\\\"hashhl\\\"+name+\\\".md\\\")+\\\"\\\\n$rc=$LASTEXITCODE\\\\nGet-Content -LiteralPath records/doc_held_\\\"+name+\\\".txt -Encoding UTF8 -Tail 16\\\\nexit $rc\\\",max_output_tokens:840}))\",\"readhl\":\"async(lines,n=3800)=>{const cmd=lines.map(([id,a=1,z=10000,re=''])=>{const f=load(\\\"heldref\\\")[id][0];return \\\"Write-Output '\\\"+id+\\\"'; $ln=0; Get-Content -LiteralPath '\\\"+f+\\\"' -Encoding UTF8 | ForEach-Object { $ln++; if ($ln -ge \\\"+a+\\\" -and $ln -le \\\"+z+\\\" -and $_ -match '\\\"+re+\\\"'){\\\\\\\"$ln $_\\\\\\\"}}\\\" }).join('\\\\n'); text(await tools.exec_command({cmd:\\\"$ErrorActionPreference='Stop'\\\\n\\\"+cmd,max_output_tokens:n}))}\",\"cchl\":\"(body,extras='')=>{const r=load('heldref');let keys=[...new Set([...body.matchAll(/\\\\[(C\\\\d+)\\\\]/g)].map(x=>x[1]))];let rows=keys.map(k=>k+' | sha | T5\\\\\\\\'+r[k][0]+' | '+r[k][1]);return body.trimEnd()+'\\\\n\\\\n```claims\\\\n'+rows.join('\\\\n')+'\\\\n'+extras+'```\\\\n'}\",\"cuhl\":\"rows=>{const R=load(\\\"heldref\\\");for (const [n,p,s] of rows)R['C'+n]=[(load(\\\"ghld\\\")+'/'+p).replaceAll('/','\\\\\\\\'),s?s.toLowerCase():load(\\\"hashhl\\\"+p)];store('heldref',R)}\"}")
items=json.loads("{\"C900\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\DISPATCH_MAIN_HELD_PC_20261227.md\",\"c2d4233600cc3721425a7e8ed8fbd7b070cb1cf146f61e134d0e5b8109fb22b7\"],\"C901\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\CLAIMS_DISPATCH_MAIN_HELD_PC_20261227.txt\",\"77e058dbba6fa0687b614fe306a7281b7bb0b33a0cbf73813460e3d52d64c631\"],\"C13\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\OWNER_1308_20261226.txt\",\"e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c\"],\"C27\":[\"cl_mainline_operations_20261222\\\\REVIEW_RELEASE_07.tsv\",\"36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b\"],\"C301\":[\"cl131_post_seed2_tools\\\\phase_b\\\\ssh_log\\\\12741_10.4.42.241\\\\stdout.txt\",\"8d448727bf4ea631f062a849c7bcddd85fefe8c81baf83f9b0d2fb188c2df4b7\"],\"C350\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\RECEIPT_JOINT_AND_POSTJOINT_PC_20261227.md\",\"fe3b7816571baf38fc2182ac7e97d0f029c31c419bb4d96e44c9f07f94466f67\"],\"C617\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\POSTJOINT_REVIEW_20261227.md\",\"d7c33cd5f6a7491536091bba7ddad08af61aebcd72d150ae5121b677d8a37745\"],\"C74\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md\",\"bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952\"],\"C906\":[\"cl_mainline_owner_mtr_womd_20261226\\\\OWNER_RULING_MTR_WOMD_20261226_1421.md\",\"c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3\"],\"C910\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\OWNER_MAIN_HELD_20261227.json\",\"83a2eaa53ac094ca50d633d8158d7ae23d3a830ccdeb61818f5a2c828cfb10cb\"],\"C92\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\run1_1226_pc\\\\RELEASE.json\",\"c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9\"],\"C950\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\step0_held.py\",\"84113098fc9db7e7d511aa4dce72026748e56cc18cc92404100288deb5805c12\"],\"C951\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\step0_held.txt\",\"d4339dedd7a30fa501ed9679c01275b5b8724efcfbfb9476ff9a43c3d204d9dd\"],\"C952\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\source_held.py\",\"ea1c3de394bf27c4e89bc4e06c5f9ebb6facd3e3bf066bfaf5e976578ef98a90\"],\"C953\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\source_held.txt\",\"c85376e7af068c45d85ea3ac91d8f8eaed99e519150958fdb5739ed2c17e7068\"],\"C920\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\joint41.py\",\"0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92\"],\"C921\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\parent41.py\",\"95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1\"],\"C922\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\mtr_parent29.py\",\"d3b6f1c37ef4b74a9b8a5236f5b22a8d4c991f140a220a1c1ed90861738bd2e4\"],\"C923\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\check_extra42.py\",\"9bbc897a9018207391198bcdcc905bc16d48f96cb6edf85bc091515c2427dbe0\"],\"C924\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\common41.py\",\"afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38\"],\"C925\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\mtr_sink40.py\",\"711fcaa7b14664335e8112d39c1885d853643e866ea68ac3fb6309ac5089874b\"],\"C926\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\check_records42.py\",\"8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510\"],\"C927\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\store41.py\",\"a99c7dd7132c0119c2e1b1f82c6744007ac4a3966e923923e216690c5f57a669\"],\"C928\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\release41.py\",\"a96a48572ff818ffbcdb1c61b65ebc0faa6ba147412514777fa5982dd9a09787\"],\"C929\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\kept43.py\",\"-\"],\"C930\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\paper29.py\",\"-\"],\"C931\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\TABLE_NAMES31.txt\",\"-\"],\"C932\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\postjoint_pc_1227\\\\held27.py\",\"c0e581eafe7404965722276309b9125f8b7bbc5b02aa4b150e4d43cc66052575\"],\"C933\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\run1_1226_pc\\\\carrier26_r2.py\",\"f74b2efbf96230118428301fca1eaf446010cded0e5dfe3259ddeef95587f228\"],\"C902\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\MAIN_HELD_PC_CUSTODY_20261227.md\",\"53ed20a56eb4de24d92f85c5bc4c9f5d313834550df036e2f014cd8c3073ac69\"],\"C903\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\CLAIMS_MAIN_HELD_PC_CUSTODY_20261227.txt\",\"3c1f23216cb1256f184fce0e37ea3ed5ff7b5bd0b3731370ae99249602a74e3c\"],\"C954\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\custody_held.py\",\"c5f3d4cd744fe729fb03e8bc0fa19b44e452afb5630fdc43758ff570f1f9841a\"],\"C955\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\custody_held.txt\",\"1b4602ef24751052c1676a0c189679d84b6c8754aa7bb54c52a3e44cf11b21fd\"],\"C904\":[\"cl131_post_seed2_tools\\\\phase_b\\\\ssh_log.py\",\"a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2\"],\"C934\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\run1_1226_pc\\\\look_all0.sh\",\"c24fc70fee5df3ed1fbaf8bab78809cbc94ddf906b7868b979d29b7a514adc59\"],\"C935\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\fit29\\\\dual.py\",\"0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e\"],\"C936\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\fit29\\\\joint.py\",\"88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14\"],\"C937\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\fit29\\\\three.py\",\"-\"],\"C938\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\fit29\\\\executed29.py\",\"c7856e4c379aa5dc64baa1cc48ebfcd9a9d68704820507e5eaf7c33fd6840278\"],\"C939\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\fit29\\\\three_r3.py\",\"-\"],\"C956\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\refs_held.py\",\"da82e1b0f29c3f25964da35cb29f5d14fade4ee04029d557c52f3ad85059f69f\"],\"C957\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\refs_held.txt\",\"1ab24630182369ab9da5428fa00398850fa775803f5d52243caef6cf94c30373\"],\"C940\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\staged_r11.py\",\"8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4\"],\"C941\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\projection39.py\",\"416ae808a62178f693d682386606edd166675a6e62a33d3426b39c406adc5bad\"],\"C942\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\endpoint40.py\",\"9d1a7dc59b501e2f78f28a10b7267332e30d3ef4f1d96e9e0f001b5ddd617e73\"],\"C943\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\projection_sign\\\\womdr\\\\projection_sign_joint.py\",\"fcef416ca01d0969fc44625eb93b7107b10036d6f6969329791cbee07831aca2\"],\"C944\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\decision42.py\",\"-\"],\"C945\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\projection_sign\\\\womdr\\\\projection_sign.py\",\"c223652409978cdb92478568b430623b0026fb4ac0b73663f2b7af0b46c79244\"],\"C946\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\fit29\\\\main.py\",\"24590e6f85e782bc565773afa6779db4c28625420f0e5db04554a4ce28e6f4c5\"],\"C947\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\fit29\\\\gain20.py\",\"-\"],\"C948\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\projection_sign\\\\womdr\\\\common.py\",\"-\"],\"C949\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\measure41.py\",\"-\"],\"C958\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\observe_held.py\",\"e00a0d480bc26771787bcc4d0f61e53a2c92fda6fd549128d06c7f9ee63e8284\"],\"C959\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\observe_held.txt\",\"a66ddeb4c2bf430f99c2aa8f4b5f0fb0348b17aeb80059617be9630b04ea0c63\"],\"C960\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\request_held.sh\",\"72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3\"],\"C961\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\receive_held.py\",\"e4e1a98da89344d11b856a47155c4bf70b3dca33bede2f06d379f0f0c3df91b6\"],\"C962\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\layout_held.py\",\"6e2a4d2abefa97db22ffa6fb18581477af192dd97c3b583f3fe2f7bd7801c87b\"],\"C963\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\layout_held.txt\",\"a73f23fe27b9563b5e5b98406d22185dad1b79626b64f90023e53ac00298f36b\"],\"C964\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\check_held.py\",\"94aa31a747f27dbfc69eec460b06c74972e14e1c67df825d345bf1a8c43126e7\"],\"C965\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\doc_held.py\",\"47da9d9a30a19679395318cd636ca4eb900db9e787664ce94542b84c6fe19d9c\"],\"C966\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\PLAN_HELD_PC.md\",\"b09b9f009c67126dd97523fa942a9cd5c4859c24fa5d5db7ad8f2ee86b3dd9fd\"],\"C967\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\CLAIMS_PLAN_HELD_PC.txt\",\"fa1987d7e69cd54d0e122a0d22a5658299bb24a1b291525634cf236718008957\"],\"C968\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\doc_held_PLAN_HELD_PC.txt\",\"3e0081b66d248abb1de5613e6d7716785aa3837c9a8ae8fb979688a695c21277\"],\"C969\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\check_held.txt\",\"959e8f8673d0299e4a7b828ab7d0cbf835f28b8ee0f175f0c37e5182095c027a\"]}")
pattern=re.compile(r"""(?i)(?:\b(?:remove-item|move-item|rm|rmdir|del|erase|mv|ssh|scp|sftp|rsync|kill|killall|stop-process|start-process|curl|invoke-webrequest|unlink|rmtree|sudo|robocopy|clear-content|set-content|truncate|remove-itemproperty|format-volume|shred)\b|git\s+(?:push|reset|clean|checkout|restore)|\bos\.(?:remove|replace|rename|system)\b|\.open\(['"](?:w|a)|\bwrite_(?:bytes|text)\b|\*\*\* (?:Delete|Update) File|(?:^|[;\s])(?:python|cmd|powershell)?\S*\s+(?:>|>>)\s*[A-Za-z0-9_.$'"/\\]+)""")
def emit(k,s):
    matches=list(pattern.finditer(s))
    for v in matches:say('MATCH',k,'offset',v.start(),repr(s[max(0,v.start()-50):v.end()+60]))
    return len(matches)
hits=0
rows=interval()
say("scope: current dispatch through last complete input at snapshot. Only command event inputs and stored local wrappers. Count",len(rows))
with (rec/"calls_held.tsv").open("x",encoding="utf8") as t:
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
    if n in (900,901,902,903,910,350,617,950,951,952,953,954,955):return ('前提','0')
    if n in (301,92,920,921,922,923,924,925,926,927,928,932,935,936,938,940,941,942,943,945,946,956,957):return ('前提','1')
    if n in (904,933,934,958,959):return ('前提','2')
    if n in (960,961,962,963):return ('前提','1/2/3')
    if n in (964,966,967,968,969):return ('前提','3')
    if n==965:return ('工具','0/3/4')
    return ('背景','0/1')

with (rec/'premises_held.tsv').open('x',encoding='utf8') as t:
    def row(*x):print(*x,sep='\t',file=t)
    row('分类','支持章节','编号','具名来源','先前固定的摘要','用途')
    for k,(name,h) in items.items():
        n=int(k[1:])
        why='具名来源见会话调用或绑定原件，仅静态依据'
        if n in (13,27):why='派发注明的规范或分工，未另扩读'
        if h=='-':why='仅作相关代码定位索引或背景，未列作哈希核验或执行依据'
        if n in (900,901,902,903):why='派发和补注与相邻凭据'
        if n==301:why='既有第12741号，仅本任务原本机输出，观察点第2行，联合第9行及第25至29行，未在本单访问主机'
        if n==904:why='原口写入代码静核，后续仅在本机虚拟输送、虚拟普通日志下执行原 main'
        if n>=950:why='本次专属脚本或原件，操作见逐条调用'
        if n==960:why='请求正文仅在内存替身执行，未交给远端或本机 shell'
        if n==961:why='接收器的原口和收件函数，仅替身；正式 live 未调'
        if n==964:why='计划填时后一次试验'
        row(*section(k),k,'T5\\'+name,h,why)
    row('工具','4','session',session,'-','本机本会话命令，时间和行区间见原扫描')
    for f in ['scan_held.py','scan_held.txt','premises_held.tsv','calls_held.tsv']:
        row('工具','4','scan',rec/f,'-','扫描原件，摘要随文')
    for f in ['gate_all.py','review_rules.py','commit_gate.py']:
        row('工具','0/4','v6',root/'cl958_reviewer_tools_v6/r3'/f,'-','绑定程序按设计读取，不展开其余依赖')
    for k in ['research-core','research-analysis']:
        row('工具','0/4','scope',Path.home()/'.codex/skills'/k/'SKILL.md','-','本会话原规范')
    row('工具','4','runtime','PowerShell / Python / V8 / OS builtins','-','本机环境与会话既有工具模板')
    for f in ['HANDOFF_HELD_PC.md','CLAIMS_HANDOFF_HELD_PC.txt','records/doc_held_HANDOFF_HELD_PC.txt']:
        row('工具','4','after',home/f,'-','快照后拟交文证，沿原程序，以实出为准')
    for f in ['index.jsonl','0001_10.4.42.241/request.txt','0001_10.4.42.241/meta.json']:
        row('前提','2/3','mock',rec/'synthetic_log'/f,'-','虚拟日志，原脚本已核，非实际SSH编号')
    private=root/'cl_mainline_private_20261226'
    for f in ['.','mtr_womd_main_held_1227','mtr_womd_main_held_1227/synthetic']:
        row('前提','2/3','location',private/f,'-','仅具名权限、身份及新建本单子目录。未列上层')
    for f in ['stdout.txt','stderr.txt','MTR_F_MAIN_PRIVATE.tsv','HELD.tsv','proof.json']:
        row('前提','2/3','mock-private',private/'mtr_womd_main_held_1227/synthetic'/f,'-','专属本机替身见首次原始输出，未取实件')
say('references',len(items),'plus tool and snapshot notes. No station activity in this dispatch.')
say('coverage observed',bool(rows),'expected',True)
first=(rec/'check_held.txt').read_bytes()
ck('first output sha',sha(first),items['C969'][1])
lines=first.decode('utf8').splitlines()
say('first raw checks',sum(' observed ' in v and ' expected ' in v for v in lines))
say('first intentional negatives',sum(v.startswith('intentional negative ') for v in lines))
ck('after',sha(src.read_bytes()),sys.argv[1])
