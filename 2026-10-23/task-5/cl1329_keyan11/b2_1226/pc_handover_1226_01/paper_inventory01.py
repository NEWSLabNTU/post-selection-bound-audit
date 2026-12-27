"""Only pinned papers, source texts, old administrative records and this thread's operation names."""
from pathlib import Path
import hashlib,json,datetime,re
D=Path(__file__).resolve().parent
T=D.parents[2]
rows="""C01 cl_mainline_coord_resume_20261226/takeover/COORDINATOR_UPDATE_20261226_r3.md 56164e499ec9390d85a9f1df90bef5f8181fd9b03bab355f40ca04bc9f8e9a27
C02 cl_mainline_coord_resume_20261226/takeover/TAKEOVER_RECEIPTS_20261226_r2.md 195cba5bc8156b06031c919c6c0c3743a4de504845328d147b53318ffa4f0246
C03 cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C04 cl_mainline_threeway_20261226/NOTE_TO_COORDINATOR_DESIGN_R5_FINAL_AND_B3_FIVE_ADDS_20261226.md 201ba50c668b1d1e68262f6de0db485742bb49b6b25df757e06a3b39be892fcb
C05 cl_mainline_coord_resume_20261226/takeover/BOARD_R5_HANDOFF.txt b649d1ec1e5aae4da2247351da2fa94025d0723c03ae2e3914fecb22a2224dca
C06 cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C07 cl1329_keyan11/b2_1226/look_i5_02_call01.txt 1efc978ff56f38cbfde540a729b81e9fadeda876702d0cf2cdd8bc8cbdbfc60e
C08 cl_mainline_coord_resume_20261226/takeover/trace_cuts_01.txt e43e28aaae8b77803dbf31ee82ead46c4851382f74f399e25025b5a359be1140
C09 cl1329_keyan11/b2_1226/look_i5_01_call01.txt present
C10 cl1329_keyan11/b2_1226/deliv/B2_BATCH1_NULL_SEC2_ANSWERS_20261226.md present
C11 cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md present
C12 cl1329_keyan11/deep_1225/sec4/deliv/DELIV_SEC4_20261226_r4.md d89388875b31763a09f91fcb7fbbe91cd49a1a4342097dab4fbf200faef2e013
C13 cl_mainline_round_20261226/NOTE_TO_COORDINATOR_SEC4_ANSWERS_AND_BATCH3_20261226.md 3c907ee31c48e1be703e30cd160fa260a4a60df457928781b62c3bc63edd8043
C14 cl1329_keyan11/b2_1226/deliv/B2_NULLCORE_LEDGERS_20261226.md d54ec18fb633051a849455a0a4b17d4a7b804e3e1ddf526244142a875d28c98c
C15 cl1329_keyan11/b2_1226/deliv/B2_NULL_PERSEED_TABLE_20261226.md f2150ff2fef35a64fb864a3a6fad5b47ab4a3dcf3c6f69b951bc4c4ebf51f4e9
C16 cl1329_keyan11/b2_1226/null_core.py present
C17 cl1329_keyan11/b2_1226/b2_sec2_01.py 91014508b0067aa1f3616b367db0b20c947aeaab8a25c98002dc0655bc3923b4
C18 cl1329_keyan11/b2_1226/b2_item4_03.py 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C19 cl1329_keyan11/b2_1226/b2_item4b_01.py b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C20 cl1329_keyan11/da29/r2/collect_01/fit29/cl298_core.py present
C21 cl1329_keyan11/da29/r2/collect_01/fit29/cl259_core.py present
C22 cl1329_keyan11/da29/r2/collect_01/fit29/cl244_core.py present
C23 cl1329_keyan11/da29/r2/collect_01/fit29/cl243_core.py present
C24 cl1329_keyan11/da29/r2/collect_01/fit29/cl248_core.py present
C25 cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C26 cl_mainline_round_20261226/NOTE_TO_COORDINATOR_NUPLAN_READING_NULL_AND_FSTAT_20261226.md present
C27 cl1329_keyan11/ORDER_TONGCHOU_B2_B3_SCHEDULE_20261226.md a24c503072e867902d9b109e2454dd9bb891fd3fd056a44ff4f3ea36d11ba7df
C28 cl1329_keyan11/b2_1226/pc_handover_1226_01/paper_sources01.py 2d22e8ae9e7a991891fb2b3ed9cab36423aeaf3e9aba63db7fffaaa8727acca3
C29 cl1329_keyan11/b2_1226/pc_handover_1226_01/records/paper_sources01.txt 9642508031accf4ac171163dfca2f8e6ddb42728c413ca226c75dce18fcf8afe
C30 cl958_reviewer_tools_v6/r3/commit_gate.py 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C31 cl958_reviewer_tools_v6/r3/review_rules.py 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505""".splitlines()
for row in rows:
    key,path,want=row.split()
    p=T/path
    got=hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else 'absent'
    print(key,got,'expected',want,'path',path)
    if got=='absent' or want not in (got,'present'): raise SystemExit(1)
print('Bound local paper inventory. present = identity recorded here without a prior pin.')
print('Public names only. No child directories.')
for dirname in ('deliv','deliv3'):
    for p in sorted((D.parent/dirname).glob('B*.md')):
        print('public',dirname,p.name)
a=(D.parent/'look_i5_01_call01.txt').read_text(encoding='utf-8-sig').splitlines()
for j in range(3):
    s=str(20261006+j)
    events=re.findall(r'"time": "([^"]+)"',a[106+j*2])
    dur=datetime.datetime.fromisoformat(events[-1])-datetime.datetime.fromisoformat(events[0])
    print('AB',s,'expected entry/exit positive sec; observed',int(dur.total_seconds()),'from',107+j*2)
    i=189+j*7
    wait=json.loads(a[i].split(' wait ')[1]);start=json.loads(a[i+1].split('start ',1)[1])
    print('WF',s,'expected positive start/wait sec and rc 0; observed',(wait['at']-start['at'])//10**9,'rc',wait['rc'],'from',i+1,i+2)
print('No new remote reads. Only administrative timings. No per-seed extrapolation or result estimates.')
log=Path.home()/'.codex/sessions/2026/12/15/rollout-2026-12-15T21-04-44-01a279ce-2ada-7b43-a86a-dfd5b1985e6f.jsonl'
print('Codex current session audit source',log)
begin=0;calls=[];last=0
marker='本轮本机工作。'+'先核下列两份原件及旁证'
tools=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget)(?![\w.-])')
with log.open('rb') as f:
    for n,line in enumerate(f,1):
        last=n
        if marker.encode() in line and b'"type":"function_call"' not in line and b'"type":"custom_tool_call"' not in line and b'"type":"compacted"' not in line and not begin:
            begin=n
        if not begin or (b'function_call"' not in line and b'custom_tool_call"' not in line):continue
        try: x=json.loads(line)
        except ValueError:continue
        payload=x.get('payload',{})
        if payload.get('type') not in ['function_call','custom_tool_call']:continue
        arg=str(payload.get('input',payload.get('arguments','')))
        names=sorted(set(re.findall(r'(?<![\w.])[\w.-]+\.(?:py|txt|md|jsonl)(?!\w)',arg)))
        calls.append((n,payload.get('name'),','.join(sorted(set(m.group() for m in tools.finditer(arg)))) or '-',','.join(names) or '-'))
print('interval',begin,last,'calls',len(calls),'expected: no destructive command. Lexical hits may be quotation or source text.')
for row in calls:print('call',*row)
print('Preliminary scan through this tool. Call labels and filenames are lexical, not proof of file access. Stored expressions, nested tools and later writing require manual inventory. No SSH in this round.')
