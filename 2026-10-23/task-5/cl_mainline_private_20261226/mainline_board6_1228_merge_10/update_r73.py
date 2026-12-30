from pathlib import Path
from hashlib import sha256
p=Path(__file__).resolve().parent
root=p.parents[1]
def check(label,v,w):
    print(label,'observed',v,'expected',w,flush=True)
    if v!=w:raise ValueError(label)
def read(k,expected):
    data=(root/k).read_bytes()
    check(str(k),sha256(data).hexdigest(),expected)
    return data
inputs=[["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_2.md","c3e71f40486cfdadf084ea0f25dcfa88d14f2927473c91dbfffd32df26e34558","CLAIMS_MAINLINE_BOARD_6_20261228_r7_2.txt"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_BOARD6_R7_MERGED_20261228.md","bcd0a3880dca40c1d9a1bb4d84a36dbbfcc42cc3b2ee3a15216c757bddd8b623","CLAIMS_JUDGEMENT_BOARD6_R7_MERGED_20261228.txt"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752","CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES_2.txt"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9","CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE_2.txt"],["cl_mainline_private_20261226\\ROUTE_AND_SPEED_20261226.md","9017e11b90a6eeb7fb8d5ef0b1e404c081a43455b53376532bd8d2c5d219e47c","CLAIMS_ROUTE_AND_SPEED_20261226.txt"],["cl_mainline_private_20261226\\mtr_sci_review_1227_01\\MTR_MAIN_AND_MECHANISM_REVIEW_20261227_r3.md","25dd9892d50df094b02269286ab532373cebf9e728d99fd8a0f0e0e9acc21658","CLAIMS_MTR_MAIN_AND_MECHANISM_REVIEW_20261227_r3.txt"],["cl_mainline_private_20261226\\cl_mtr_womd_1227\\READING_MTR_S_CG_20261227.md","e7c43bfa1c1b1fa3a91ab65de7b2415675a7af52b907b5ea679ffd95a98fec17","CLAIMS_READING_MTR_S_CG_20261227_2.txt"]]
def verify(i):
    path,digest,receipt=inputs[i]
    doc=root/path
    rb=doc.with_name(receipt).read_bytes()
    r=rb.decode('utf-8-sig').splitlines()
    check(receipt,r[-1],'RESULT: PASS')
    check('source SHA receipt '+str(i),r[1].split()[-1],digest)
    print('RECEIPT SHA',receipt,sha256(rb).hexdigest())
    return read(path,digest).decode('utf-8-sig')

import json
from decimal import Decimal as Q
from difflib import unified_diff
t=verify(0)
j=verify(1)
r5=read(r'cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md','219ce4e0354e463863510de749b39f36405fb6e337ea385134a5a50d91468506').decode('utf-8-sig').splitlines()
tail=json.loads(read(r'cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json','946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8'),parse_float=Q)
by=tail['by_support']
own=by['own']
ar=own['arms']
n=own['n']
check('eligible and all denominators',(n,by['all']['n']),(3247,5858))
h=tail['H']['joint_mean']*by['all']['n']/n
check('supplied eligible H at printed precision',format(h,'.2f'),'74.39')
check('supplied own B at printed precision',format(ar['S|F0']['native']-ar['S|F0']['increment'],'.2f'),'1.78')
for arm,ratio in zip(('S|F0','CG|F0','N6|F0'),('4.6%','4.3%','3.2%')):
    check('own numerator and denominator '+arm,format(ar[arm]['native']/h,'.1%'),ratio)
check('number of seed rows',len(own['counts']),3)
for arm,ratio in zip(('S|F0','N6|F0'),('54.6%','25.7%')):
    check('acted '+arm,format(Q(sum(s['acted'][arm] for s in own['counts']))/(3*n),'.1%'),ratio)
for s in ('74.39','1.78','4.6%','4.3%','3.2%','54.6%','25.7%'):
    check('transcription in accepted review '+s,s in j.splitlines()[35],True)
rows=t.splitlines()
def row(i):
    return rows[i-1]
dest=p/'MAINLINE_BOARD_6_20261228_r7_3.md'
source=Path(inputs[0][0]).name
check('old title',row(1),'# 论文主线总表（六）第七版 · 合并版')
check('claim block last',(rows[-1],rows[-2][:3]),(chr(96)*3,'N01'))
a={}
a[8]='**本文件是第七版的唯一引用稿。** 它接替第七版原稿 r7_2 及下列两份“第六版”。旧件保留备查，原登记及各项签署范围不变。〔[C100][C102][C306][C308][N01]〕'
a[16]='**查表。** §1.1 列 MTR 首读八行，§1.3 与 §2.1 列各自可换窗。§2.2 比较四个模型的本窗与借菜单，§2.3 列十项固定修正。§4.4 区分菜单三分和共同窗对象数分档，§7.3 单列三模型合并结果。§4.5 从 D ≤ g 推出事后与决策时的上界，再与整族直接修正比较。§5 区分已定方法、合成验证与真实读数。〔[C121][C129][C105][C106][C113][C123][C308][C116][C310]〕'
for k,v in {85:'74.39',87:'1.78',92:'4.6%',93:'3.2%',94:'4.3%',95:'54.6%',96:'25.7%',116:'1.78'}.items():
    a[k]=row(k).rsplit('|',2)[0]+'| '+v+' |'
a[100]='**MTR 的可换窗分母。** 不可换窗的原生单换增量为零，因此 H_可换 = H_全窗 × 5,858 / 3,247，用全精度汇总换算得 74.39 mm。校准在不可换窗也能改变误差。B 取可换窗上 S 相对原生的改善减去 S 相对校准的改善，得到 1.78 mm。各臂占比用 §2.1 同一批窗相对原生的改善除以 H_可换。出手比例按下表三颗等权。上述补列均为点值，不补区间。〔[C306] 84–106，[C308] 35–36，[C305]〕'
a[127]=row(127).replace('MTR 的单臂点值按补交汇总原精度转录','MTR 的 B 见 §1.3，其余单臂点值按补交汇总原精度转录')+'''

**DenseTNT 的原生菜单能否追上直接修正？** 在本格的可换窗上，带门整段修正 CG(F0) 相对原生的平均改善是原生单换上界 H 的 **1.477 倍 [1.241, 1.736]**，不带门的 C(F0) 为 **1.374 倍 [1.135, 1.634]**。两条区间下端都高于 1。即使知道未来、逐窗在原生单换与不动之间择优，平均改善仍低于这两条修正。这一比较保留 K6 正控例外，只约束原生菜单的均值，不保证逐窗胜出，也不约束校准菜单 H_C。〔[C103] 202，[C315][C28] 19，[C29] 17–28〕'''
a[325]='| MTR | 41.234 / 74.39（换算）〔[C105] 35，[C118][C303][C305][C308] 35–36〕 | 未交 | 未交 | 未交 |'
a[329]='**MTR 的全窗占比。** 全部 5,858 窗的原生单换 H 为 41.234 mm，未交三颗合并的上界区间。S、CG(F0)、N6 相对原生的改善分别占全窗 H 的 7.07%、6.78%、5.64%。分子包含不可换窗的校准效果。§1.3 另列可换窗的同口径占比，两组数都不能替代校准菜单的兑现比例。〔[C105] 35，[C111][C118][C303][C305][C308] 35–36〕'
a[361]='**NDPNet 的 S−CG 净差主要来自最低三层。AutoBot 的低速和高速段点差为正，中段为负。** 按最低三层、中间四层、最高三层对全窗均值的贡献计，NDPNet 依次为 +0.281、+0.015、−0.005 mm。AutoBot 为 +2.302、−2.428、+2.435 mm，最高三层的正贡献略大于最低三层。中间四层抵消了几乎全部高速贡献，合并余七层会掩盖这一点。以上只描述点值。〔[C101] 12–25，[C130] 99–149，[C308] 27–31〕'
a[363]='**低速段的正差含义不同。** AutoBot 的 S 与 CG 都比校准差，S 亏得较少，且 S−N6 的低三层合计为负。NDPNet 的 CG 接近校准，S 相对校准有正改善。两模型最低三层的 S−CG 逐层区间均高于零。AutoBot 最低一层的 S 相对校准区间低于零，NDPNet 最低三层的相应区间均高于零。这些是读后分层的单层区间，不保证六层同时覆盖。〔[C101] 10–25，[C130] 99–149〕'
a[376]='**低速对照的敏感性。** 若仅在最低三层将 CG 换成原校准 C，其他层不变，按原金额线性组合，S 对该参照的全窗点差在 AutoBot 约为 −0.302 mm，在 NDPNet 约为 +0.293 mm。AutoBot 余七层合计约 +0.007 mm，其中 v6 层的 S−CG 带全负，v8 层的带全正。NDPNet 余七层的原带逐层都跨零。两格的绝对速度切点不同。此核对不能证明 CG 过冲，也不能据此设新基线或判胜负。〔[C07] 125–149，[C14] 19–24，[C101] 23，[C130] 99–149〕'
a[380]='**正文建议。** On WOMD, the three lowest speed strata accounted for nearly all of the net difference between replacement and gated direct correction in NDPNet. In AutoBot, replacement gained ground in both the lowest and the highest three strata but lost ground in the four middle strata. In the lowest three strata, replacement improved on calibration in NDPNet. In AutoBot, both strategies performed worse than calibration there, with a smaller loss for replacement. These groupings were exploratory. 〔[C101] 10–25，[C308] 27–31〕'
a[384]='下表在各模型自己的可换窗内按替换数三分。每层列 W2（S−N6，每可换窗 mm）及其逐层区间，出手比例沿用原标记和代理口径。〔[C103] 252–258，[C05] 185–196，[C07] 172–186〕'
a[386]='| WOMD | 最小档 W2 | 中间档 W2 | 最大档 W2 | S 出手比例（小、中、大） |'
a[387]='|---|---:|---:|---:|---|'
for old,fifth in [(388,256),(389,257),(390,258)]:
    m,s1,s2,s3,_=[s.strip() for s in r5[fifth-1].strip('|').split('|')]
    model,triplet,freq=row(old).strip('|').split('|')
    check('menu terciles from fifth '+str(fifth),(m,'、'.join(s.split()[0] for s in (s1,s2,s3))),(model,triplet))
    a[old]='| '+' | '.join((m,s1,s2,s3,freq))+' |'
a[390]+='\n\n三个模型在最大档的 W2 区间都高于零，在最小档都含零。这些区间检验各档内的 S−N6。原表没有给出最大档减最小档的配对区间，不能据此推断优势随菜单扩大而增加。〔[C103] 252–258，[C316][C317][C318]〕'

a[408]='''### 4.5　从 D ≤ g 到决策上界与整族修正对照

**一次替换最多赚到多少？** 设起点预测为 x，未来为 y，残差 u = y − x，候选相对起点的位移为 d。L 表示逐帧欧氏长度的均值，⟨·,·⟩ 表示逐帧内积的均值，长度统一用 mm。令 û 为 u 逐帧归一化后的方向，残差为零的帧取零。实际改善 D(d) = L(u) − L(u − d)，沿误差方向的平均投影 g(d) = ⟨û,d⟩。〔[C311] 19–32，[C310] 19〕

> **g − B_余 ≤ D ≤ g。** 其中 B_余 是逐帧 min{‖dₜ‖²/(2‖uₜ‖), 2‖dₜ‖} 的平均，uₜ 为零时该帧取 2‖dₜ‖。本节的 B_余 对应原命题的 B，与 §1.3 的校准增益分开。〔[C311] 25–32〕

范数的凸性给出 D ≤ g。对非零残差帧，用平方根的切线界可得二次余项，三角不等式又给出两倍步长的界，取较小者。因而 g < 0 时动作必然有害，g > 0 时仍可能走得过远。〔[C311] 25–37〕

**已经测到的量。** AutoBot WOMD 的六模态删除实验中，在使误差增加超过 1 mm 的删除里，g < 0 的比例为 **0.893**。先在每个过门种子内求比例，再对三颗取算术平均。这只刻画已发生的有害删除，不能用来验证下面的决策上界。〔[C312][C313][C314][C319][C310] 47〕

**知道未来和只知道候选，有何差别？** 对前三秒 Top-1 轨迹，令 I 表示决策时可得的信息，包含可见的候选输出。菜单 A 由 I 确定，含不动。记 h_A(w) = max_{d∈A} ⟨w,d⟩，每次选一整条轨迹。令 b 为给定 I 时 û 的条件均值。〔[C310] 21–33，[C308] 17–21〕

- 看到未来再选，E[max_{d∈A} D(d)] ≤ E[h_A(û)]。逐个候选用 D ≤ g，再对同一菜单取最大。〔[C310] 21–33〕
- 只能按 I 决策，sup_π E[D(π(I))] ≤ E[h_A(b)] ≤ E[h_A(û)]。其中 π 仅从菜单中选动作。给定 I 后，选定位移的期望投影等于它在 b 上的投影。先求条件均值再择优，不超过先择优再求条件均值。〔[C310] 21–33〕

若 b 处处为零，任何可执行选择的平均改善都不大于零，不动恰好达到零。事后若仍有一部分窗能找到正收益动作，事后上界就为正。两个投影上界的差不能直接当作实际损失。minADE6 用真实未来选模态，仍可核对单次动作不等式，不能直接套用上述决策界。〔[C310] 21–33，[N02]〕

**把不动换成整族直接修正。** 现在取 u = y − C，v 为“底加本窗”相对 C 的位移。K 是指定对手在规定的分组和系数约束下能配出的所有位移，构成一个凸锥。L 和内积都用同一批窗、种子和帧及相同的评价权重。以 d_K(w) = inf_{k∈K} L(w − k) 表示到该族的最短距离。对手看过答案重调后仍落后的量是 R = d_K(u) − L(u − v)，负值保留。〔[C116] 36–64、82–87、182–196，[C117]〕

取对偶可行方向 z，每帧长度不超过 1，且对所有 k∈K 有 ⟨z,k⟩ ≤ 0。令 ε = d_K(u) − ⟨z,u⟩ ≥ 0。由 L(u − v) ≥ ⟨z,u − v⟩，再用 ⟨z,v⟩ ≤ ⟨z,v − k⟩ ≤ L(v − k)，得到两条界。〔[C116] 182–189〕

> **追不回 R ≤ 瞄准 ⟨z,v⟩ + 求解缺口 ε。** 〔[C116] 182–189〕  
> **瞄准 ⟨z,v⟩ ≤ 新动作 d_K(v)。** 〔[C116] 182–189〕

对偶达到最优时 ε 为零。若 K 只含不动，取 z = û、v = d，第一条就回到 D ≤ g。即使没有最优对偶方向，三角不等式也直接给出 R ≤ d_K(v)。固定各路输出、允许目标任意变化时，取 u = v 即达等号。因此仅凭输出无法给出更小的通用上限。新动作大只说明难以模仿，是否对准剩余误差、是否真的多赚，要分别看瞄准和 R。〔[C116] 182–196，[N02]〕

**论文边界。** §5.5 按已签方案报告求解缺口、左右两端的数值余量和瞄准宽度。新不等式尚无真实格读数，不能据此给任何模型归因。数学推导用凸性、三角不等式与凸对偶，应用首创性待查新。〔[C116] 82–87、182–196，[C117][C308] 17–21〕

'''+row(408)
for i in (414,416,417,432,433,434,435,438):
    a[i]=row(i).replace('g(','D(')
a[414]=a[414].replace('记 u=y−C，','沿用 §4.5 的记号，原设计中表示实际改善的 g 在本表写作 D。记 u=y−C，')
a[546]=row(546)+'''
>
> In all four WOMD systems with a paired donor comparison in this table, replacement performed better with the focal window’s own menu than with a speed-matched donor window’s menu. Both arms used the same selection procedure and tuned their parameters separately. 〔[C129] 60、78、96，[C120] 59–75，[C105] 33–36，[C118] 17–24〕'''
a[556]=row(556).replace('共同窗上的份额和毫米数各按原分母解释。','共同窗上的份额和毫米数各按原分母解释。§4.5 从 D ≤ g 区分事后与决策上界，给出整族直接修正的比较界。').replace('[C106]','[C106][C310][C116]').replace('照搬量不能','整族比较界待真实读数。照搬量不能')
a[623]=row(623).replace('只转录已获准的内部汇总和原有判断。','本次按已有判断件修订第七版，核对原文、公式与已列读数的分母及显示精度。').replace('未重算统计量或重抽','未生成新统计结果或重抽').replace('[N01]','[C306][C308][C305][N01]')
a[737]='''SUPERSEDED-OK MAINLINE_BOARD_6_20261228_r7_2.md 合并后的第七版原稿，限版本沿革与原列定位。〔[C306]〕

SUPERSEDED-OK CLAIMS_MAINLINE_BOARD_6_20261228_r7_2.txt 第七版原稿回执。〔[C307]〕

SUPERSEDED-OK JUDGEMENT_BOARD6_R7_MERGED_20261228.md 本次更正及补列依据。〔[C308]〕

SUPERSEDED-OK CLAIMS_JUDGEMENT_BOARD6_R7_MERGED_20261228.txt 更正依据的配对回执。〔[C309]〕

SUPERSEDED-OK MECHANISM_AUDIT_DEEPENING_D_AND_G_20261227.md 仅引条件投影命题及适用范围。执行范围以已签件为准。〔[C310][C116][C117]〕

SUPERSEDED-OK ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md 仅作历史定义、站点和阈值出处。删除比例直接引用原汇总的 site.mean.primary.L。〔[C311][C312][C313][C314][C319]〕

'''+row(737)
ev=[]
def evhash(n,file,sha):
    ev.append('C%d | sha | T5\\%s | %s'%(n,file,sha))
def evline(n,file,at,phrase):
    ev.append('C%d | line | T5\\%s | %d | contains "%s"'%(n,file,at,phrase))
for i,sha in enumerate(('7a7f3982cf7267c069a2d96f057cfbaca20ea12fa48911cf0fc5d6f8a62c709d','9183c2734119af57bcf01d393a0ef024ffba79c8f0cf23c7f903b9673c22fbf6')):
    path,digest,rc=inputs[i]
    evhash(306+i*2,path,digest)
    evhash(307+i*2,str(Path(path).with_name(rc)),sha)
dg=["cl_mainline_second_use_20261226\\MECHANISM_AUDIT_DEEPENING_D_AND_G_20261227.md","cl486_projection_sign_v0_4\\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md","cl989_keyan3_dispatch_womd_open_readings\\exec\\PROJECTION_SIGN_FIELDS_20261211.json"]
evhash(310,dg[0],'a573d4e6cb272e1b732be09bd9fecb303ab7ba806b7e8d70d26bf582d921dd7d')
evline(311,dg[1],32,'g − B ≤ D ≤ g')
evline(312,dg[1],76,'D < −1 mm')
evline(313,dg[1],82,'arithmetic mean of L_seed')
evline(314,dg[2],95,'0.8929839434706445')
for i,(at,phrase) in enumerate(((202,'1.477 倍 [1.241, 1.736]'),(256,'1.661 [0.175, 3.097]'),(257,'3.644 [0.215, 7.201]'),(258,'3.576 [1.433, 5.716]'))):
    evline(315+i,r'cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md',at,phrase)
evline(319,dg[1],138,'AutoBot, WOMD evaluation set, seeds 20261006/07/08')
a[len(rows)-1]='\n'.join(ev+[row(len(rows)-1),'N02 | nocode | 记号统一、既有命题的推导和解释边界，不新增假设检验。'])
new=[]
for k,s in enumerate(rows,1):
    block=a.get(k,s).split('\n')
    if k in a:print('old',k,'new',len(new)+1,len(new)+len(block),block[0][:18])
    new.extend(block)
final='\n'.join(new)+'\n'
patch=''.join(unified_diff(t.splitlines(True),final.splitlines(True),fromfile=source,tofile=dest.name,n=0))
for f,b in [(p/'records'/'changes_r73.diff',patch),(dest,final)]:
    with f.open('xb') as fp:fp.write(b.encode('utf-8'))
    check('readback '+f.name, f.read_bytes()==b.encode('utf-8'),True)
    print('SHA256',f.name,sha256(f.read_bytes()).hexdigest())
