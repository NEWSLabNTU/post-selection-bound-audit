from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)

import json,re
B=T/'cl1329_keyan11/b2_1226'
C=B/'pc_handover_1226_01'
S=B/'pc_b3_speed_synth_1226_01'
print('第0步见 records/handoff_zero01.txt。以下仅静核点名原文、纸面表与源码，不调用研究模块。')
read(D/'records/handoff_zero01.txt','1aa20f672998559815a1055b2d44758f8715d8cf036bbe9861f284746018b205')
print('前提 1-2 已交字段清单与授权边界')
doc=pair(S/'B3_SPEED_SYNTH_20261226.md','eea60336b12cf83298b68b45cbbfd5301a5810e0425685f84f7f1667842c363e','4309dd509816359dba5ef17078b5814215fe2ee4b417b986f8bdc582120980c3')
def lines(rows,nums):
    for i in nums:
        if 0<i<=len(rows): print('L'+str(i),rows[i-1])
lines(doc,[20,21,22,23,24,25,28,30,34,43,68,70,74,75])
sources=[
('前提 1-2 旧资格、字段、切点、重抽',B/'b2_item4b_01.py','b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683',[106,118,261,264,265,266,287,293,295,298,300,301,306,336,337,338,339,340,341,342,365,366,389,393,394,397,398,416,417,418,419,586,596,613,615,705,708,711,714,716,800,810,813,864,874,878,879,880,893,894,895,896,897,898,994,1003,1004,1054,1061,1063,1064,1069,1077,1083,1090,1092]),
('前提 1-2、4 旧基线、同抽、带',B.parent/'deep_1225/deep_02.py','72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2',[70,167,168,169,170,171,172,176,180,185,191,195,198,199,200,201,202,203,204,315,323,324,325,326]),
('前提 1-2 旧乙部',B/'deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md','bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470',[10,11,232]),
('前提 1-2 历史表一件',A/'TAKEOVER_RECEIPTS_20261226_r2.md','195cba5bc8156b06031c919c6c0c3743a4de504845328d147b53318ffa4f0246',[29]),
('前提 1-2 带与分母',A/'NOTE_COORD_STATIONARY_BEFORE_06_20261226.md','efaa0a8ba0c70e9f6579976e6a38313e9db6d0daddb8bba1923636a654dc9402',[10,17]),
('前提 3 旧交付',A/'PAPER_RECEIPTS_20261226.md','f143aa195d23c233e5d7608f20936a41eb5da0c21b3ca5824ae673b0fa663ed2',[13,14,15]),
('前提 3 补页02收讫',A/'RECEIPT_NUPLAN08_WF_AND_SCIENCE_20261226.md','b5b365fa7265dea9275d8cce2b12d7f1a9a755d81b7622c3752d3113c5922c10',[20,22]),
('前提 2-3 第一步',C/'STEP1_WOMD_R5_20261226.md','ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f',[85,89]),
('前提 3 仅纸面',C/'ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.md','df46bd1d33c495141389616a965ca10ef4c1828f8e0beb69a8237d2002c518b4',[1]),
('前提 3-5 旧去重表',C/'B3_CROSSWALK_20261226.md','e5f9c68d0d85828d6aea0ae58a901362e712ba4895733a45105fcd1cb3d960e0',[12,20,21,23,27,29]),
('前提 4-5 原甲部公开说明',B/'deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md','c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9',[48,49,50,53,150,162,365]),
('前提 4-5 原甲部纯源码',B/'b2_item4_03.py','890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30',[72,103,148,149,151,172,205,216,217,234,242,243,246,259,277,586,599,619,621,628,632,633,635,638,645,650,651,652,653,660,673,683,684,748,749,756,764,765,795,800,809,814,830,831,832,849]),
('前提 5 原便条优先次序',T/'cl_mainline_threeway_20261226/NOTE_TO_COORDINATOR_PRESPEC_AGREED_AND_STATIONARY_ADDS_20261226.md','e1f830ebff702ae8708097b10e9b4b8b418e616107bd2215b3920bb439d4fc12',[37,38,39,40,42])]
for label,path,h,nums in sources:
    print(label)
    doc=read(path,h)
    lines(doc,nums)
    if path.suffix=='.md':
        print('定位同首选用语，未命中不代表未批',[(i,t[:90]) for i,t in enumerate(doc,1) if re.search('同首选|同一首选|同模态|同一模态|同一最高|同最高|不换模态|不变模态|同.?Top|H_same|Hsame',t,re.I)])
print('纸面交班清单，未复跑。每个路径的角色与对应序号如上。')
print('1 乙部 L584–617、705–716、800–814、1054–1092。各格各折以其余四折可换窗切，评价全窗含不可换。最低三层平手右入，另做严格小于 0.05 米每秒。逐颗每窗四臂总增益减 B，W1=S−B，W4=N6−B，W2=W1−W4。校准低层回退只归零修正臂增量。AutoBot 旧总量差及旧增量差可交叉核，但都派生。NDPNet 对 F0-29 三存量。')
print('2 每格原 gate.pass，NDPNet 首颗规范序。旧重抽表和三颗资格须独立验真。同抽含重复动态重算 D0、D1、H=D0−D1 和两全窗回退。旧历史表一件限制不授权新取数，首缺合规窄表及其本次用途权。')
print('3 第九节和第五版补页均沿纸面收件边界，无本岗未报执行增量。继续缺项照前提各行。')
print('4 DenseTNT 表 A 对应 I4_SMINUS DenseTNT all Sdonor|F0，差与 A95 均毫米。无授权交数。甲部 C378 仅文件摘要。原保管端单行核交需明确许可，未核原行、有效支持或实值。')
print('5 表 F 的 H_no 由原全菜单赢家分解。先限制同首选再求上界及配对带的原批与时点在所核材料中未定位，交统筹对原批，不代排。')
print('工具 Codex 自扫，仅本次本线程原始调用，路径与行号如下。')
log=Path('C:/Users/12254/.codex/sessions/2026/12/15/rollout-2026-12-15T21-04-44-01a279ce-2ada-7b43-a86a-dfd5b1985e6f.jsonl')
marker=('沿原纸面核对与两格已交'+'合成，交班及汇交').encode()
risk=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget)(?![\w.-])')
first=last=0
calls=[]
with log.open('rb') as f:
    for n,b in enumerate(f,1):
        last=n
        if marker in b and not first:first=n
        if not first or b'call"' not in b:continue
        try: item=json.loads(b)['payload']
        except (ValueError,KeyError): continue
        if not isinstance(item,dict) or item.get('type') not in ('custom_tool_call','function_call'):continue
        arg=str(item.get('input',item.get('arguments','')))
        calls.append((n,item.get('name'),sorted(set(m.group() for m in risk.finditer(arg))),sorted(set(re.findall(r'[\w.-]+\.(?:py|md|txt|ps1|diff|jsonl)\b',arg)))))
print('Codex own record',log,'range',first,last,'calls',len(calls))
for c in calls: print('operation',*c)
print('工具和背景补录：变量 A 为统筹 takeover，B 为 b2_1226，C 为 pc_handover_1226_01，S 为 pc_b3_speed_synth_1226_01。规范 research-core、research-analysis，旧 scope01.py、closure01.py 仅供自扫定位。两次本机行政工具 handoff_zero01.py、handoff_map01.py，输出在同名 records 文本。自扫按调用文字含引文匹配，不推断文件系统行为。截点后只收本次输出和校验身份。无服务器操作，无新增科学性质。')
