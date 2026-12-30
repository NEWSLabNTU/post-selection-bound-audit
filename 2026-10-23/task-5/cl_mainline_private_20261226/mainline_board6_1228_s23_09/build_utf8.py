# -*- coding: utf-8 -*-
"""Bind the immutable board snapshot and insert only the agreed WOMD comparison."""
from pathlib import Path
from hashlib import sha256
import re,sys
from decimal import Decimal
dest=Path(__file__).resolve().parent
t=dest.parents[1]
out=dest/'MAINLINE_BOARD_6_20261228_r6.md'
refs={i:(t/p,h,role) for i,(p,h,role) in enumerate([
  [
    "cl_mainline_board6_20261225\\MAINLINE_BOARD_6_20261226_r5.md",
    "219ce4e0354e463863510de749b39f36405fb6e337ea385134a5a50d91468506",
    "第五版原文，沿用未变的段落与出处"
  ],
  [
    "cl_mainline_board6_20261225\\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt",
    "db0cccd0590e66322388e46a727a3e03ad709f4c05c3ba8aab7a60f0dac5cfc4",
    "第五版原文证，原编号按对应核符行承接"
  ],
  [
    "cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_FIXED_BUDGET_READING_20261228.md",
    "c754b4978a3106cc6e0471551abd2fdde5c8c866705339c5924d1d75fef6c813",
    "本次复盘，核阅对固定次数的限制"
  ],
  [
    "cl_mainline_private_20261226\\cl_dg_1227\\CLAIMS_JUDGEMENT_CODEX_FIXED_BUDGET_READING_20261228.txt",
    "34cc28e4c98e72f7fdc8fa4c036a94b4aef965cbbc1aeb186d01d5c9c104cf3c",
    "复盘的原文证"
  ],
  [
    "cl_mainline_private_20261226\\fixed_search_reassessment_1228_08\\WOMD_FIXED_BUDGET_READING_20261228.md",
    "40dda5bb1b02544f54ed1f4b9bec16b9836156dac6cd0e370bbc2bb965452b90",
    "英文稿及共同窗定义"
  ],
  [
    "cl_mainline_private_20261226\\fixed_search_reassessment_1228_08\\CLAIMS_WOMD_FIXED_BUDGET_READING_20261228.txt",
    "b8a9c4956f977cebafa3b1c010bcfbdea090791603ab14267a33d47d92f927e0",
    "英文稿原文证"
  ],
  [
    "cl1329_keyan11\\four_tables_28f\\table2.py",
    "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30",
    "前提，随机择优、逐窗等量和区间"
  ],
  [
    "cl1329_keyan11\\four_tables_28g\\cells_g.py",
    "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8",
    "前提，三格取数和旧口径核对"
  ],
  [
    "cl_mainline_private_20261226\\fixed_search_reassessment_1228_08\\records\\prior_excerpt.txt",
    "e13bb743c96dbfb141970fef62204b89a7350744076ba900a62604b9e3779b8b",
    "前提，台账两册与日志，限定相关段落"
  ],
  [
    "cl_mainline_private_20261226\\fixed_search_reassessment_1228_08\\records\\audit.txt",
    "bfba8de2c4f3f9c8c175fd267333ed61d247bcc6708c2322c1384a63165d68b0",
    "前提，独立算术与方差近似结果"
  ],
  [
    "cl_mainline_private_20261226\\fixed_search_reassessment_1228_08\\figure.py",
    "8043f9785c74b6a5dfea41bffa67c208c66a3ddbe617cfc992bff835cb22d2fb",
    "工具，固定预算与完整菜单插图"
  ],
  [
    "cl_mainline_private_20261226\\fixed_search_reassessment_1228_08\\WOMD_budget_by_group.png",
    "8d3749cfbf353420eb7bab39a06a3248a3bcfd4dbafc97abdd19258d6decc56e",
    "插图，内部审阅"
  ],
  [
    "cl_mainline_private_20261226\\fixed_search_reassessment_1228_08\\WOMD_budget_by_group.pdf",
    "159501dff8f028db681cd50bbc6acd2b388756ebcde1715a902adaa57a4b66de",
    "插图，同图矢量版"
  ],
  [
    "cl_mainline_private_20261226\\mainline_board6_1228_s23_09\\basis.py",
    "88dee31dfbf50fc6b8e44a4ffcb3564666ba4d298b46039202d7fc95829eed4a",
    "工具，接件及前提核对"
  ],
  [
    "cl_mainline_private_20261226\\mainline_board6_1228_s23_09\\records\\basis.txt",
    "40b5095da78ed091d474f772ef78ab654f1f5af8f4c8f1fd67976a15db2d9e4b",
    "前提，文本和原图核对结果"
  ],
  [
    "cl_mainline_private_20261226\\mainline_board6_1228_s23_09\\overlap.py",
    "4d0c85bcf6cbd58a292600941451e3f022beb7ba51867a415379c2dc00a7d2e9",
    "工具，固定候选配对下的组合计数及递推"
  ],
  [
    "cl_mainline_private_20261226\\mainline_board6_1228_s23_09\\records\\overlap.txt",
    "45822ee111d76ef874b3db81d8b36fcce21493654e047df7e4253c3ba03db3ee",
    "前提，示例中的覆盖数与重复概率"
  ],
  [
    "cl_mainline_private_20261226\\mainline_board6_1228_s23_09\\trace.py",
    "45f7d54ec7f83d5b7f8459631d11ac1688774fc1c048ce6b380b3a9e9af37e3c",
    "工具，本会话命令扫描"
  ],
  [
    "cl_mainline_private_20261226\\mainline_board6_1228_s23_09\\records\\trace.txt",
    "63449bd6fd4dee2567103282df7e01ac9389bb892ee8a5646e81bc87f03b685a",
    "工具记录，扫描范围及技能摘要"
  ]
],50)}
def check(label,v,e):
    print(label,'observed',v,'expected',e)
    assert v==e,label
def digest(path):
    return sha256(path.read_bytes()).hexdigest()
print(sys.version)
for i,(p,h,role) in refs.items():
    check('C%d %s'%(i,p.name),digest(p),h)
def rows(i):
    return refs[i][0].read_text(encoding='utf-8-sig').splitlines()
def link(p):
    return 'T5\\'+str(p.relative_to(t))
def rec(i):
    p,h,r=refs[i]
    return 'C%d | sha | %s | %s'%(i,link(p),h)
old=rows(50)
receipt=rows(51)
for i in (50,52,54):
    check('receipt C%d'%i,rows(i+1)[-1],'RESULT: PASS')
    check('received exact digest C%d'%i,refs[i][1] in rows(i+1)[1],True)
check('previous edition',old[0],'# 论文主线总表（六）第五版')
fence=chr(96)*3
marker=old.index(fence+'claims')
# Keep the historical text, with each original citation tied to that edition's exact acceptance line.
claims=[]
for row in old[marker+1:]:
    if row.startswith('N'):
        claims.append(row)
    if not row.startswith('C'): continue
    tag,kind,*fields=row.split(' | ')
    indexes=[j for j,line in enumerate(receipt) if line.startswith(tag+' '+kind+' ')]
    assert len(indexes)==1
    idx=indexes[0]
    key=fields[-1] if kind=='sha' else fields[-1].split('"')[1]
    check('inherited '+tag,(key in receipt[idx],receipt[idx].endswith(' | MATCH')),(True,True))
    claims.append('%s | line | %s | %d | contains "%s"'%(tag,link(refs[51][0]),idx+1,key))
check('historical claims',len(claims),52)
claims.extend(rec(i) for i in refs)
def cited(tag,i,n,key):
    check('new '+str(tag)+' source line '+str(n),key in rows(i)[n-1],True)
    claims.append('C%d | line | %s | %d | contains "%s"'%(tag,link(refs[i][0]),n,key))
for args in [(69,57,92,'for i in ids[1:] for j in other'),(70,56,99,'over a uniformly random m-subset'),(71,56,119,'np.maximum(0.,g).mean()'),(72,56,163,'np.divide(v,v[:,0:1]'),(73,56,158,'np.quantile(x[1:]'),(74,54,10,'Among WOMD windows'),(75,54,14,'低档 1,133 窗'),(76,59,32,'SINGLE AutoBot rm15'),(77,59,39,'SINGLE NDPNet rm15'),(78,59,40,'SINGLE NDPNet H'),(79,59,46,'SINGLE Wayformer rm15'),(80,59,47,'SINGLE Wayformer H'),(81,52,34,'完整五行'),(82,58,7,'等共同窗的数'),(83,58,18,'不再加表')]:
    cited(*args)
claims.append('N10 | nocode | 第六版的编辑范围、图注措辞、比较解释及本机工具使用说明。')
para=rows(54)[9].split(' 〔')[0]
for n,s in [(32,'2.78'),(39,'−0.22'),(40,'5.85'),(46,'+0.23'),(47,'6.28')]:
    cells=rows(59)[n-1].split()
    diff=Decimal(cells[4])-Decimal(cells[3])
    check('two decimals using printed group shares, line '+str(n),diff.quantize(Decimal('0.01')),Decimal(cells[5]).quantize(Decimal('0.01')))
    check('paper wording at '+str(n),s in para and abs(Decimal(s.replace('−','-')))==abs(diff.quantize(Decimal('0.01'))),True)
check('AutoBot fall',Decimal(rows(59)[31].split()[5])<0 and 'fell by' in para,True)
caption='With more than one draw, distinct swaps can share an incoming or outgoing agent, so the same search budget can cover different numbers of agents across scenes.'
intro="""# 论文主线总表（六）第六版

Tier 1 - 若混用上界保留率与原生误差占比，会误读固定搜索次数的结果。可由既有汇总和抽样定义复核。〔[C50][C54][C56][C59][N10]〕
Action: none

> **内部版，限负责人与主线总表（二）。** 本版仅在第 2.3 节加入三模型共同可替换窗的英文段落、五行图和图注。其余正文保留第五版 12 月 26 日的记录，包括当时的进度、待办和设计版本。请勿据此判断当前执行状态。〔[C50][C51][C52][C81][N10]〕

**第五版原编者说明**〔[C50]〕
"""
section="""#### 同一批 WOMD 场景下，固定搜索次数后还能获得多少事后收益？

上表的保留率以各模型的完整菜单上界为分母。下图限定三模型共同可换的 3,247 窗，比较其中对象数最低和最高的两档，分母改用各模型在该档的平均原生误差。每个预算都允许事后不换，因此抽一条得到的是正收益部分的均值。〔[C50][C54][C70][C71][C72][C75][N10]〕

"""+para+""" 〔[C59][C74][C76][C77][C78][C79][C80]〕

![三模型在两档周边对象数下的事后收益占比，分别考察 1、3、7、15 条及完整菜单](WOMD_budget_by_group.png) 〔[C60][C61][C81]〕

*"""+caption+"""* 〔[C57][C65][C66][C69][C70][N10]〕

[矢量图 PDF](WOMD_budget_by_group.pdf) · 横线为各档各自的名义 95% 区间。图中未画两档之差的配对区间。〔[C62][C73][C75][N10]〕

"""

oldtext='\n'.join(old[4:old.index(next(x for x in old if x.startswith("SUPERSEDED-OK ")))]).rstrip()
anchor='## 3　审计二：同等信息条件下的输出修正'
check('insertion point',oldtext.count(anchor),1)
main=oldtext.replace(anchor,section+anchor)
notes="""<details>
<summary>本版依据与核对范围</summary>

原稿的引文编号逐项对应第五版已核符的文证行。原始出处保存在该版。本次只复核新增部分，未重开旧引文指向的研究材料。接件时核对了第五版、英文稿及本次复盘与各自回执。沿用已核算的三模型共同窗结果和原图。台账与日志只用上次摘录定位。〔[C50][C51][C52][C53][C54][C55][C58][C59][C60][C61][C62][C63][C64][C82][C83][N10]〕

图注依据配对构造和均匀无放回抽样。用精确组合数和逐次计数两法核对换入、换出对象的覆盖，仅检验抽样含义。未复跑复盘中的模拟，未接站或打开逐窗数据与标签。原图的两个版本均按原字节放在本版同目录。〔[C52][C56][C57][C61][C62][C65][C66][C69][C70][C71][N10]〕

研究技能第 07 版。使用本机 Python 标准库，在任务目录以 python -B -u 调用核对、组合计数与本会话扫描脚本。扫描覆盖本会话第 32039 至 32157 行的 17 次工具输入，原始输出见扫描件。截点后只做已列文本核阅、编排、回读与本机文证检查。〔[C63][C64][C65][C66][C67][C68][N10]〕
"""
for i,(p,h,role) in refs.items():
    notes+='\nSUPERSEDED-OK '+p.name+' '+role+'。〔[C%d]〕\n'%i
notes+='\n</details>\n'
board=intro+'\n'+main+'\n\n'+notes+'\n'+fence+'claims\n'+'\n'.join(claims)+'\n'+fence+'\n'
for target in (out, dest/refs[61][0].name, dest/refs[62][0].name):
    check(target.name+' new destination',target.exists(),False)
for i in (61,62):
    p,h,_=refs[i]
    f=dest/p.name
    with f.open('xb') as w:
        w.write(p.read_bytes())
    check(f.name+' original bytes',digest(f),h)
with out.open('xb') as w:
    w.write(board.encode('utf-8'))
r=out.read_text(encoding='utf-8')
check('saved text match',r==board,True)
check('old narrative preserved',r[len(intro)+1:].split('\n\n<details>\n<summary>本版依据')[0].replace(section,'' )==oldtext,True)
check('paragraph, caption, image and PDF counts',[r.count(x) for x in (para,caption,'(WOMD_budget_by_group.png)','(WOMD_budget_by_group.pdf)')],[1]*4)
check('both in 2.3',r.index('### 2.3')<r.index(para)<r.index(caption)<r.index(anchor),True)
check('old board unchanged',digest(refs[50][0]),refs[50][1])
print('Heading of insert line',1+r[:r.index('#### 同一批 WOMD')].count('\n'))
print('BOARD',out.name,digest(out))
print('PASS')
