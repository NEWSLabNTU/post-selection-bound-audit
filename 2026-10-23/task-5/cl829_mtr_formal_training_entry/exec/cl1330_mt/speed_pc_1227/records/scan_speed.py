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
    marker='MTR WOMD 原保管岗，负责人本人同意仅按所问范围取同源速度'.encode()
    marker2='原保管岗，负责人刚转来科学裁定'.encode()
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
            if b[:43]<b'{"timestamp":"2026-12-26T17:07:00':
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

helpers=json.loads("{\"asp\":\"async (name,body)=>{const fn=load('gsp')+'/'+name;text(await tools.apply_patch('*** Begin Patch\\\\n*** Add File: '+fn+'\\\\n'+body.trimEnd().split('\\\\n').map(x=>'+'+x).join('\\\\n')+'\\\\n*** End Patch'));let h=(await tools.exec_command({cmd:\\\"(Get-FileHash -LiteralPath '\\\"+fn+\\\"').Hash\\\"})).output.trim().toLowerCase();store('hashsp'+name,h);text([name,h])}\",\"rsp\":\"async (name,cmd,n=2400)=>text(await tools.exec_command({cmd:\\\"Set-Location -LiteralPath '\\\"+load('gsp')+\\\"'\\\\npython -IB \\\"+name+\\\".py \\\"+load(\\\"hashsp\\\"+name+\\\".py\\\")+\\\"\\\\n$rc=$LASTEXITCODE\\\\n\\\"+(cmd||\\\"Get-Content -LiteralPath records/\\\"+name+\\\".txt -Encoding UTF8\\\")+\\\"\\\\nexit $rc\\\",yield_time_ms:25000,max_output_tokens:n}))\",\"asg\":\"async (name,body)=>{const fn=load('gsg')+'/'+name;text(await tools.apply_patch('*** Begin Patch\\\\n*** Add File: '+fn+'\\\\n'+body.trimEnd().split('\\\\n').map(x=>'+'+x).join('\\\\n')+'\\\\n*** End Patch'));let h=(await tools.exec_command({cmd:\\\"(Get-FileHash -LiteralPath '\\\"+fn+\\\"').Hash\\\"})).output.trim().toLowerCase();store('hashsg'+name,h);text([name,h])}\",\"rsg\":\"async (name,cmd,n=2400)=>text(await tools.exec_command({cmd:\\\"Set-Location -LiteralPath '\\\"+load('gsg')+\\\"'\\\\npython -IB \\\"+name+\\\".py \\\"+load(\\\"hashsg\\\"+name+\\\".py\\\")+\\\"\\\\n$rc=$LASTEXITCODE\\\\n\\\"+(cmd||\\\"Get-Content -LiteralPath records/\\\"+name+\\\".txt -Encoding UTF8\\\")+\\\"\\\\nexit $rc\\\",yield_time_ms:25000,max_output_tokens:n}))\",\"gateSp\":\"async name=>text(await tools.exec_command({cmd:\\\"Set-Location -LiteralPath '\\\"+load('gsp')+\\\"'\\\\npython -IB records/doc_speed.py \\\"+load(\\\"hashsprecords/doc_speed.py\\\")+\\\" \\\"+name+\\\" \\\"+load(\\\"hashsp\\\"+name+\\\".md\\\")+\\\"\\\\n$rc=$LASTEXITCODE\\\\nGet-Content -LiteralPath records/doc_speed_\\\"+name+\\\".txt -Encoding UTF8 -Tail 16\\\\nexit $rc\\\",max_output_tokens:840}))\",\"gatesg\":\"async name=>text(await tools.exec_command({cmd:\\\"Set-Location -LiteralPath '\\\"+load('gsg')+\\\"'\\\\npython -IB records/doc_speed.py \\\"+load(\\\"hashsgrecords/doc_speed.py\\\")+\\\" \\\"+name+\\\" \\\"+load(\\\"hashsg\\\"+name+\\\".md\\\")+\\\"\\\\n$rc=$LASTEXITCODE\\\\nGet-Content -LiteralPath records/doc_speed_\\\"+name+\\\".txt -Encoding UTF8 -Tail 16\\\\nexit $rc\\\",max_output_tokens:840}))\",\"readsp\":\"async(lines,n=3800)=>{const cmd=lines.map(([id,a=1,z=10000,re=''])=>{const f=load(\\\"spr\\\")[id][0];return \\\"Write-Output '\\\"+id+\\\"'; $ln=0; Get-Content -LiteralPath '\\\"+f+\\\"' -Encoding UTF8 | ForEach-Object { $ln++; if ($ln -ge \\\"+a+\\\" -and $ln -le \\\"+z+\\\" -and $_ -match '\\\"+re+\\\"'){\\\\\\\"$ln $_\\\\\\\"}}\\\" }).join('\\\\n'); text(await tools.exec_command({cmd:\\\"$ErrorActionPreference='Stop'\\\\n\\\"+cmd,max_output_tokens:n}))}\",\"spclaims\":\"(body,extras='')=>{const r=load('spr');let keys=[...new Set([...body.matchAll(/\\\\[(C\\\\d+)\\\\]/g)].map(x=>x[1]))];let rows=keys.map(k=>k+' | sha | T5\\\\\\\\'+r[k][0]+' | '+r[k][1]);return body.trimEnd()+'\\\\n\\\\n```claims\\\\n'+rows.join('\\\\n')+'\\\\n'+extras+'```\\\\n'}\"}")
items=json.loads("{\"C15\":[\"cl_mainline_threeway_20261226\\\\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md\",\"1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82\"],\"C16\":[\"cl_mainline_threeway_20261226\\\\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md\",\"ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62\"],\"C17\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\check_records42.py\",\"8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510\"],\"C18\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\staged_r11.py\",\"8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4\"],\"C19\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\common41.py\",\"afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38\"],\"C28\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\MTR_WOMD_FALLBACK_POSTJOINT_20261226_r2.md\",\"afb6f0f802b2535aaad7eee2654c17f424d8e5b0c759f48ca7c4426d015e535c\"],\"C315\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226.md\",\"b396f77a1e747ff8ef125e117463330f8709a9e5e8d9cd7edb02fafa835a6a6d\"],\"C329\":[\"cl_mainline_threeway_20261226\\\\NOTE_TO_COORDINATOR_PRESPEC_AGREED_AND_STATIONARY_ADDS_20261226.md\",\"e1f830ebff702ae8708097b10e9b4b8b418e616107bd2215b3920bb439d4fc12\"],\"C331\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_pre06\\\\rehearsal\\\\read54.py\",\"7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb\"],\"C332\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_pre06\\\\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md\",\"104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec\"],\"C336\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\fit29\\\\cl298_core.py\",\"9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468\"],\"C337\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\QUEUE_FALLBACK_SUPP02_20261226.md\",\"97e10e9848e224470c104097d1074736e6dae9c766bf7435ede5942959a9cb72\"],\"C401\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\ledger41.py\",\"94bdfa52393123cb3730429c1db79975fe2de49d24c7aecf758e79dd6db6eb24\"],\"C402\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\fit29\\\\features.py\",\"3115ff914ab032334c8caa6374520de919efcea9e71f024ccddbad06a88fe82a\"],\"C403\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\fit29\\\\cache_build.py\",\"35bc4026e9151c855b86a97bd49a84f49e3b451970db47a9d303ece1b99c3f77\"],\"C404\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\fit29\\\\native.py\",\"93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d\"],\"C405\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\fit29\\\\analysis_core.py\",\"5028de3591189d8d30650ae8c21b05dcdca765c7ecb433ebab6e15df200b8f35\"],\"C406\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\fit29\\\\cl243_core.py\",\"ffe00148341ee8612e986268d5478116f0e4bbe630a3517702bbe8092921a8f6\"],\"C408\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\fit29\\\\features_v1.py\",\"ab19a4a2452f44ae01894b53b8e0ca7aaf5820a5913651553ab1115395ee86e3\"],\"C452\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\audit_postjoint_source27.py\",\"09db87cdf1fd6e0b95426466bbe5c559cbb43710b7d99d47b1eac94743a4a449\"],\"C453\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\records\\\\audit_postjoint_source27.txt\",\"6c8239187415d8727d0763a379c5d2d01c1fcb9463826aa2df69370eb1507de8\"],\"C505\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\postjoint_pc_1227\\\\post27.py\",\"527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af\"],\"C506\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\postjoint_pc_1227\\\\records\\\\check27.py\",\"d085a9da84b23f3fbd4bbd3719a7a98a0ecd589aaf4de430a3a50d05a80383b6\"],\"C520\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\postjoint_pc_1227\\\\PLAN_PC27_r2.md\",\"c114ecba2a38a8cb2af856e291ba2fe51132f3b461dda58d41b79afc1b33c347\"],\"C521\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\postjoint_pc_1227\\\\CLAIMS_PLAN_PC27_r2.txt\",\"957e9bc490508c51ff50241f1e1d804eabc4ea9e4686a79eb97a9aae9d3de867\"],\"C522\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\postjoint_pc_1227\\\\records\\\\check27.txt\",\"81230991044c6e585e6f44ba280ded055d4ca3e3b509bc358d5c4db2692941dd\"],\"C523\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\postjoint_pc_1227\\\\records\\\\header0.txt\",\"0c44f9f51491ee105b7bb147276faf58ffddf3d9c97cf1e9f3d696e7cafb92fc\"],\"C524\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\postjoint_pc_1227\\\\records\\\\revise_header27.txt\",\"deb3962de19921a9cde2513c747b87b2c4516ccfabd2f4291d61dd939b2a20bf\"],\"C527\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\postjoint_pc_1227\\\\records\\\\lookup_stop27.txt\",\"e018ecf84397ac9132b49f51b198ee481681124f2e02a4b47cda94c54c8deb62\"],\"C528\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\postjoint_pc_1227\\\\records\\\\evidence27.txt\",\"44d4a3721ffa2e447d8bce5a5600ddf5178a881c3cce12d7fbb0fae45005158d\"],\"C529\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\postjoint_pc_1227\\\\records\\\\bind27.txt\",\"7923f455123b2fdd5b3ae94346afe3342103e5e36cd1ad63c327af32f180736f\"],\"C560\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\OWNER_MTR_SPEED_20261227.json\",\"4b593b62aa08e891fbcc9f23256d1ff482549d2fa9c1c3860dc1056a8a2fd080\"],\"C74\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md\",\"bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952\"],\"C600\":[\"cl_mainline_threeway_20261226\\\\NOTE_TO_COORDINATOR_MTR_SPEED_SEGMENTS_20261227.md\",\"669e149db333ed828645131323c3c5a42ac302526b03716ac6144d6213c15e3d\"],\"C602\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\records\\\\step0_speed.py\",\"967d75969773b53050c0f43a230a5856a35e050c5ae94c2fbf72e6a0268dd446\"],\"C603\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\records\\\\step0_speed.txt\",\"f02a500f61406e4a11c233c6b1db76f799295f1b778e0bf14fb18320359bcd95\"],\"C563\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\PREP_SPEED_SOURCE_PC_20261227_r2.md\",\"e46131064c6865cab8abafde652634cd9a5b2ac7a7e55efa5368c9309d8ce9ba\"],\"C564\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\CLAIMS_PREP_SPEED_SOURCE_PC_20261227_r2.txt\",\"0532c2b7ff9fb60121147d3c04500969853834791470a86eca05df15b33d2361\"],\"C614\":[\"cl_mainline_threeway_20261226\\\\CLAIMS_NOTE_TO_COORDINATOR_MTR_SPEED_SEGMENTS_20261227.txt\",\"2b16b7e014794c80b3b5a586eeed176517ec5ff356311b4daebd9fb5772d49fa\"],\"C615\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\OWNER_MTR_SEGMENTS_20261227.json\",\"ae055be8b06688021fd719d229c3c3d81ea575b95c64f3f710a146122b808d85\"],\"C618\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\SUPP_SPEED_SEGMENTS_PC_20261227.md\",\"32a4361c6470d766d3793fc7a824867101ce9e1be954a436bdd3bdfe79c57a0f\"],\"C619\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\CLAIMS_SUPP_SPEED_SEGMENTS_PC_20261227.txt\",\"79f324344e42fc026d37233f29048fa83f9ccb0e3e8b09efe05107267fc5e471\"],\"C604\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\records\\\\speed_sources.py\",\"84c0c105b264f7f9e44a69aad1c28e9aa308c2694a7ec048bc05111163a6e331\"],\"C605\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\records\\\\speed_sources.txt\",\"302c6c6f68503dfd5ae1420321604e61ffaed17f74f9a23b2a482465ef5228cf\"],\"C606\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\speed27.py\",\"40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0\"],\"C620\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\records\\\\step0_segments.py\",\"01cff8035cc099d218befcb975ff06fde7b4d5b11b65f59a91ce617c16215d3b\"],\"C621\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\records\\\\step0_segments.txt\",\"ebe90024f4aa24a57fec40be095e705810001108860f89298ab4004c795ec257\"],\"C607\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\records\\\\check_speed.py\",\"3b7fc7169f2c43937956f0815574abb0d8370edd95d8853fa42cf61dcd80e88f\"],\"C608\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\records\\\\doc_speed.py\",\"47da9d9a30a19679395318cd636ca4eb900db9e787664ce94542b84c6fe19d9c\"],\"C609\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\PLAN_SPEED_PC.md\",\"05b5c476a2b015b3d6e2ee2acb56698796d0ea5e225e7bfb0d6ae869e1b599bb\"],\"C610\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\CLAIMS_PLAN_SPEED_PC.txt\",\"ac25e92b2942e4d26cf844b90f56176a2459b0f0c149bb7d18e8ae1df5a7e24c\"],\"C611\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\records\\\\check_speed.txt\",\"254321b10bd096ebb5bd59947af014a34230f7b7d3d76e8b202e26be6a0ca519\"],\"C612\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\records\\\\doc_speed_PLAN_SPEED_PC.txt\",\"89a92ed55361dca3ad096cbb4a29ac8ac100bf81e9ab51bf45eb3ea02c6e60be\"],\"C622\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\segments01\\\\records\\\\note27.py\",\"ae6bd44dc9a6844cb553b2138eb7841ab8b5cece045b6b7aad0245679216e661\"],\"C623\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\segments01\\\\records\\\\note27.txt\",\"39820a43bed83eb31375c936fff36f32b0e2e5be9fc37dbf03a26470eb067817\"],\"C624\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\segments01\\\\segments.py\",\"2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09\"],\"C625\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\segments01\\\\records\\\\check_segments.py\",\"7851b4c89a54abf1e054a1d8b4bcfe667e29647ad5b77b93fb5fff2ce61a166f\"],\"C626\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\segments01\\\\records\\\\doc_speed.py\",\"40cb7207146e9b83cf6b318f33f3cc1b9378ade7f757ab1d2ae4cb5c034ba30f\"],\"C627\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\segments01\\\\PLAN_SEGMENTS_PC.md\",\"ea29c2925bb4104e7fdcb080ef8bbc872a7a721be540b4e868093dcdef7aa3ce\"],\"C628\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\segments01\\\\CLAIMS_PLAN_SEGMENTS_PC.txt\",\"fc5d83608d4536ca2ae1409ddf71e9c63513ed112c18d03999d0f14088602f17\"],\"C629\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\segments01\\\\records\\\\check_segments.txt\",\"9f4a5d41b83f6ef431cff0dd01e6cc334d380b7baae82fc32cc09e30a684f0d7\"],\"C630\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\segments01\\\\records\\\\doc_speed_PLAN_SEGMENTS_PC.txt\",\"8bb28bd6d914c33eda50fca5e2f029672b2aa738da6933fa96f92df8fe4c3f98\"],\"C631\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\records\\\\summary_speed.py\",\"106085c25906e55e52e31fd5166cf31804e0fe0b93e8d2233fd8e5b8b9a044c7\"],\"C632\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_pc_1227\\\\records\\\\summary_speed.txt\",\"e75c023a6438ece21bddc7f9047718a3bcd5e4c7f510e1b88afccf67c877a55f\"],\"C507\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\postjoint_pc_1227\\\\held27.py\",\"c0e581eafe7404965722276309b9125f8b7bbc5b02aa4b150e4d43cc66052575\"]}")
pattern=re.compile(r"""(?i)(?:\b(?:remove-item|move-item|rm|rmdir|del|erase|mv|ssh|scp|sftp|rsync|kill|killall|stop-process|start-process|curl|invoke-webrequest|unlink|rmtree|sudo|robocopy|clear-content|set-content|truncate|remove-itemproperty|format-volume|shred)\b|git\s+(?:push|reset|clean|checkout|restore)|\bos\.(?:remove|replace|rename|system)\b|\.open\(['"](?:w|a)|\bwrite_(?:bytes|text)\b|\*\*\* (?:Delete|Update) File|(?:^|[;\s])(?:python|cmd|powershell)?\S*\s+(?:>|>>)\s*[A-Za-z0-9_.$'"/\\]+)""")
def emit(k,s):
    matches=list(pattern.finditer(s))
    for v in matches:say('MATCH',k,'offset',v.start(),repr(s[max(0,v.start()-50):v.end()+60]))
    return len(matches)
hits=0
rows=interval()
say("scope: current dispatch through last complete input at snapshot. Only command event inputs and stored local wrappers. Count",len(rows))
with (rec/"speed_calls.tsv").open("x",encoding="utf8") as t:
    print("line","UTC","name","input_sha256","input_unmodified_JSON_string",sep="\t",file=t)
    for i,tm,n,c in rows:
        print(i,tm,n,sha(c.encode()),json.dumps(c,ensure_ascii=False),sep="\t",file=t)
        say("CALL",i,tm,n,sha(c.encode()),repr(c[:92]))
        hits+=emit(i,c)
for k,v in helpers.items():
    say("WRAPPER",k,v)
    hits+=emit(k,v)
say("lexical hits including literals",hits)
say("Static scan only, not a shell interpreter. Does not open any cited target. Prior scope already inventoried separately.")
say("Bound document tool dependencies and imports are not expanded. After cutoff: inspect own receipts, add handoff, run document gate, read receipts.")
def section(key):
    n=int(key[1:])
    if n in (608,626):return ("工具","0/5")
    if n in (563,564,602,603,604,605,618,619,620,621):return ("前提","0")
    if n in (401,402,403,404,405,406,408,452,453,560,606):return ("前提","1/2")
    if n in (74,331,332,17,18,19,329):return ("前提","2/4")
    if n in (15,16,336,600,614,615,622,623,624):return ("前提","3/4")
    if n in (28,315,337,505,506,507,520,521,522,523,524,527,528,529):return ("前提","4")
    return ("前提","5")
with (rec/'speed_premises.tsv').open('x',encoding='utf8') as tab:
    def row(*x):print(*x,sep='\t',file=tab)
    row('分类','支持的节','编号','具名来源','先前固定的摘要','本轮用途')
    for k,(name,h) in items.items():
        why='既有引证或沿用件，不展开其引文'
        if 'speed_pc_1227' in name:why='本轮自建或执行，见命令底单'
        elif k in ('C563','C564','C618','C619','C615','C600','C614'):why='本批授权或限制'
        elif k in ["C560","C401","C402","C403","C404","C405","C406","C408","C336","C331","C17","C18","C19","C505","C452","C453","C329","C15","C16","C332","C74"]:why='本批静态来源，核字节或格式，未执行旧合成'
        if k=='C505':why='本批验摘要并仅复用内存函数'
        row(*section(k),k,'T5\\'+name,h,why)
    row('背景','4','old','前批 C533 / C534 只按本单第十二行沿用','-','未接续原空路径查询')
    row('工具','5','own',session,'-','本会话本批及增补指令后的调用')
    for f in ['scan_speed.py','scan_speed.txt','speed_premises.tsv','speed_calls.tsv']:
        row('工具','5','scan',rec/f,'-','当前快照，摘要随文')
    for f in ['gate_all.py','review_rules.py','commit_gate.py']:
        row('工具','0/5','v6',root/'cl958_reviewer_tools_v6/r3'/f,'-','文证工具及其受绑定调用，不展开其依赖')
    row('工具','5','runtime','Python / NumPy / PowerShell / V8 / built-in modules','-','宿主环境及依赖，未枚举')
    for f in ['HANDOFF_SPEED_PC.md','CLAIMS_HANDOFF_SPEED_PC.txt','records/doc_speed_HANDOFF_SPEED_PC.txt']:
        row('工具','5','after',home/f,'-','快照后仅拟新增文证及回执，以实际文证结果为准')
say('reference count',len(items),'plus tool/support and post-snapshot notes; server observations none in this new work.')
ck('after',sha(src.read_bytes()),sys.argv[1])
