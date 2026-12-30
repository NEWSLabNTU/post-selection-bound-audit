# -*- coding: utf-8 -*-
from pathlib import Path
import os,re,hashlib,json
dest=Path(__file__).resolve().parent
root=dest.parents[1]
rec=dest/'records'
paths=[[0,"cl_mainline_board_dense_20261222\\codex_science_20261226\\MAINLINE_BOARD_6_20261226_r6.md","cl_mainline_board_dense_20261222\\codex_science_20261226\\CLAIMS_MAINLINE_BOARD_6_20261226_r6_3.txt"],[1,"cl_mainline_private_20261226\\ROUTE_AND_SPEED_20261226.md","cl_mainline_private_20261226\\CLAIMS_ROUTE_AND_SPEED_20261226.txt"],[2,"cl_mainline_private_20261226\\mainline_board6_1228_s23_09\\MAINLINE_BOARD_6_20261228_r6_2.md","cl_mainline_private_20261226\\mainline_board6_1228_s23_09\\CLAIMS_MAINLINE_BOARD_6_20261228_r6_2.txt"],[3,"cl_mainline_board6_20261225\\MAINLINE_BOARD_6_20261226_r5.md","cl_mainline_board6_20261225\\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt"],[4,"cl_mainline_private_20261226\\cl_mtr_womd_1227\\READING_MTR_WOMD_MAIN_AND_CODEX_REVIEW_20261227.md","cl_mainline_private_20261226\\cl_mtr_womd_1227\\CLAIMS_READING_MTR_WOMD_MAIN_AND_CODEX_REVIEW_20261227.txt"],[5,"cl_mainline_private_20261226\\cl_mtr_womd_1227\\READING_MTR_S_CG_20261227.md","cl_mainline_private_20261226\\cl_mtr_womd_1227\\CLAIMS_READING_MTR_S_CG_20261227_2.txt"],[6,"cl_mainline_private_20261226\\four_tables_28g_review_1228_07\\REVIEW_28G_20261228.md","cl_mainline_private_20261226\\four_tables_28g_review_1228_07\\CLAIMS_REVIEW_28G_20261228.txt"],[8,"cl_mainline_private_20261226\\mtr_womd_board_1227\\MTR_WOMD_MAIN_AND_HELD_20261227.md","cl_mainline_private_20261226\\mtr_womd_board_1227\\CLAIMS_MTR_WOMD_MAIN_AND_HELD_20261227.txt"],[11,"cl_mainline_coord_resume_20261226\\takeover\\RECEIVED_MTR_SCG_12749_20261227.md","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIVED_MTR_SCG_12749_20261227.txt"],[12,"cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_AUX_28H_r2.md","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_AUX_28H_r2.txt"],[13,"cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_STUDENT_AND_AUX_28C.md","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_STUDENT_AND_AUX_28C.txt"],[14,"cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_A04_COUNTS_AND_VIEWS_28E.txt"],[15,"cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.txt"],[16,"cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES_2.txt"],[17,"cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE_2.txt"],[18,"cl_mainline_private_20261226\\debt_r8_review_1227_01\\REVIEW_DEBT_AND_MTR_20261227_r2.md","cl_mainline_private_20261226\\debt_r8_review_1227_01\\CLAIMS_REVIEW_DEBT_AND_MTR_20261227_r2.txt"],[20,"cl_mainline_private_20261226\\loss_split_20261226\\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md","cl_mainline_private_20261226\\loss_split_20261226\\CLAIMS_LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.txt"],[21,"cl_mainline_private_20261226\\mtr_sci_review_1227_01\\MTR_MAIN_AND_MECHANISM_REVIEW_20261227_r3.md","cl_mainline_private_20261226\\mtr_sci_review_1227_01\\CLAIMS_MTR_MAIN_AND_MECHANISM_REVIEW_20261227_r3.txt"],[23,"cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.txt"],[25,"cl_mainline_coord_resume_20261226\\takeover\\RESOLVE_118_DEV08_REPORT_ONLY_20261228.md","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOLVE_118_DEV08_REPORT_ONLY_20261228.txt"],[26,"cl_mainline_coord_resume_20261226\\takeover\\HANDOFF_118_K407_AND_DEV08_20261228.md","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_HANDOFF_118_K407_AND_DEV08_20261228.txt"],[27,"cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.txt"],[28,"cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md","cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN_2.txt"],[29,"cl1329_keyan11\\b2_1226\\deliv\\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","cl1329_keyan11\\b2_1226\\deliv\\CLAIMS_B2_BATCH2_K115_FSTAT_ITEM4A_20261226_2.txt"],[30,"cl1329_keyan11\\b2_1226\\deliv3\\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md","cl1329_keyan11\\b2_1226\\deliv3\\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt"],[37,"cl_mainline_threeway_20261226\\DECISION_LOCAL_ACL_20261226.md","cl_mainline_threeway_20261226\\CLAIMS_DECISION_LOCAL_ACL_20261226.txt"]]
assets=[["cl_mainline_board_dense_20261222\\codex_science_20261226\\seven.png","4ce64662bed4251f6c80785ec961879964068c8f68680f4ccc2edc923f78ae5a"],["cl_mainline_private_20261226\\mainline_board6_1228_s23_09\\WOMD_budget_by_group.png","8d3749cfbf353420eb7bab39a06a3248a3bcfd4dbafc97abdd19258d6decc56e"],["cl_mainline_private_20261226\\mainline_board6_1228_s23_09\\WOMD_budget_by_group.pdf","159501dff8f028db681cd50bbc6acd2b388756ebcde1715a902adaa57a4b66de"],["cl_mainline_private_20261226\\debt_r8_review_1227_01\\records\\mtr.txt","596399565c6ec01aae800ea762458a305de8f3c0f8ff7d8b4fe58c6f90a9729b"],["cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r11.html","42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42"],["cl_mainline_private_20261226\\mtr_womd_sc_resume_1227\\tail.json","946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8"]]
name='MAINLINE_BOARD_6_20261228_r7.md'
def digest(b): return hashlib.sha256(b).hexdigest()
def same(key,v,w):
    print(key,'observed',v,'expected',w)
    if v!=w: raise ValueError(key)
def grab(p,h):
    b=(root/p).read_bytes()
    same(p,digest(b),h)
    return b
def local(p):return os.path.relpath(root/p,dest).replace('\\','/')
def md(i,txt=None):
    return '['+(txt or Path(files[i]).name)+']('+local(files[i])+')'
def L(i,n):return D[i][n-1]
def span(i,a,b):return '\n'.join(D[i][a-1:b])
def excerpt(i,n):return L(i,n).split('〔')[0].rstrip()
expected={}
for f in ['inputs_matched','additional']:
    for s in (rec/(f+'.txt')).read_text(encoding='utf-8-sig').splitlines():
        if s.startswith('DOC '):
            _,k,h,hr,_v=s.split()
            expected[int(k)]=h,hr
files={};D={};newrefs=[]
for i,p,q in paths:
    h,r=expected[i]
    rb=grab(q,r).decode('utf-8-sig').strip()
    same(str(i)+' claims',(rb.splitlines()[-1],h in rb),('RESULT: PASS',True))
    files[i]=p
    D[i]=grab(p,h).decode('utf-8-sig').splitlines()
    newrefs.extend(['C%d | sha | T5\\%s | %s'%(100+i,p,h),'C%d | sha | T5\\%s | %s'%(200+i,q,r)])
for j,(p,h) in enumerate(assets):
    b=grab(p,h)
    if j<3:
        with (dest/Path(p).name).open('xb') as f:f.write(b)
        same('image bytes '+str(j),digest((dest/Path(p).name).read_bytes()),h)
    if j==5:tail=json.loads(b.decode('utf-8-sig'),parse_float=str)
    newrefs.append('C%d | sha | T5\\%s | %s'%(300+j,p,h))
# Only copy point estimates from the delivered fields. No arithmetic on measurements.
def arm(scope,k,key):return tail['by_support'][scope]['arms'][k][key]
def own(k):return arm("own",k,'native')
def gain(k):return arm("all",k,'increment')
body=[]
intro=f"""# 论文主线总表（六）第七版 · 合并版

Tier 1 - 分母、参照或可用证据错位会改变论文判断。全窗、各自可换窗、共同可换窗与模拟验证分别列示。〔[C100][C101][C102][C121]〕
Action: none

**五个模型，八个评估格｜2026 年 12 月 28 日｜仅限负责人在本机原账户内使用。** 含 DenseTNT、MTR 和三模型共同窗的受限汇总。总表、图和核对件沿用原保护级别，不外发。〔[C137][C100][C102][C105][N01]〕

**本合并版同时接替以下两份“第六版”，后续引用以本版为准。** 旧件留作历史依据，原登记及各项签署范围不变。〔[C100][C102][N01]〕

| 来源 | 本版如何承接 |
|---|---|
| 12 月 26 日 {md(0)} | 作为底本，保留五模型八格、三项审计与原证据边界。并入{md(1,'速度与路线补页')}。〔[C100][C101]〕 |
| 12 月 28 日 {md(2)} | 将原 §2.3 的固定预算英文段、原图和图注移入本版 §4.4「菜单规模」。〔[C102][C301][C302]〕 |
| {md(3,'第五版第 8、9 节')} | 已定事项见 §8，证据现状、研究路线和历史判断索引见 §9。〔[C103][C101][C112]〕 |

**查表。** §1.1 列出 MTR 首读八行，§2.2 并列四模型的 S 减借菜单，§2.3 列十项固定修正。§4.4 区分菜单三分与共同窗对象数分档，§7.3 单列三模型合并结果。§5 区分已定方法、合成验证与真实读数。〔[C121][C129][C105][C106][C113][C123]〕"""
body.append(intro+'\n')
e={}; after={}
e[12]='**主结论。** 五个 WOMD 模型的事后单换上界都远高于决策时 S 相对 N6 的点差。换用带门整段修正 CG(F0) 作主对照后，在有同口径十臂同时带的四格里，只有 Wayformer 胜过全部十条。NDPNet 和 MTR 胜过登记对照 N6，与 CG 的差均未分出。AutoBot 对这两条都未分出。DenseTNT 相对 N6 的差为负，解释时保留 K6 正控例外，十臂同时比较缺列。每格的判断限该格拟合和支持，不能从显著性不同推出模型之间有显著差异。〔[C05] 46–107，[C12] 182–200，[C28] 19，[C105][C118][C121]〕'
e[14]='**比较次序。** 主对照用 CG(F0)，原登记的 W2 保留。按内折效用选臂单列。先查实际出手范围，再分解相对校准的改善和同窗动作差，最后与同起点的校准菜单上界比较。q_min 按独立穷举验收。〔[C01] 48–51、81–90，[C02] 13、20–21、59–74，[C128][C123]〕'
e[30]='| **MTR WOMD** | 2.530 | 0.314 [0.005, 0.613] | 0.591 [0.225, 0.962] | 0.905 [0.451, 1.367] |'
e[35]=L(0,35).replace('〔','〔[C104] 30–37，[C121] 20–35，')
e[37]='- WOMD 五格共用同一批 5,858 个场景。各格 W2 区间的上端都低于本格 Δ。Wayformer、NDPNet、MTR 的带在零以上，AutoBot 的带含零，DenseTNT 的带在零以下。五格没有提供五批独立场景，也不能据此合称等效。Δ 限登记分母。AutoBot nuPlan 的 W2 两带均高于零且都包含 Δ。〔[C21] 24–39，[C12] 277–290，[C104][C121]〕'
after[39]='''#### MTR WOMD 首读全表

三颗各自的全窗点值、合并点值和原配对 95% 带，单位 mm。等级按原件保留，横杠表示该行无等级。〔[C108][C121] 20–35〕

'''+span(21,20,29)+'''

W2 逐颗区间依次为 [0.030, 1.035]、[0.244, 1.046]、[−0.210, 1.396]。三颗点值同向，08 单颗未分出。W4 三个单颗区间都含零。保留名单是 profile/12b/C 与 profile/12b/F 的小样本字段及原因组合，主表八行不扣窗。〔[C108][C121] 31–35〕'''
after[48]='| MTR | 2.012 | 2.216 | −0.204 [−0.521, 0.109] | 2.326 / 2.917 | 0.110 / 0.701 |'
e[50]=L(0,50)+' MTR 末栏两项仅有点差，06 的 N6 相对训练校准为 −0.034。〔[C104] 36–37，[C121] 33〕'
def addcol(a,vals,sub=False):
    for i,x in enumerate(vals,a):
        old=L(0,i)
        if sub:old=old.rsplit('待收',1)[0].rstrip()
        e[i]=old+' '+x+' |'
addcol(56,['3,247 / 5,858','只交全窗，见 §4.3','未并入原四格交集','未单列',arm('own','N6|F0','increment'),'1.067 [0.407, 1.735]',arm('own','S|F0','increment'),'未交','全窗见 §4.3','全窗见 §4.3','全窗见 §4.3','逐颗计数见下','逐颗计数见下'],True)
after[70]='''**MTR 的分母。** 列在可换窗列的数只用该分母的原交付。原生单换 H 及其占比只在全窗交付，未按窗数折算。可换窗校准 B 未单独列出。下表为每颗 3,247 个可换窗中的实际出手数。〔[C105][C111][C118][C303][C305]〕

| MTR WOMD | S | CG(F0) | N6 |
|---|---:|---:|---:|
| 06 | 1,354 | 1,127 | 919 |
| 07 | 2,901 | 1,025 | 923 |
| 08 | 1,060 | 452 | 664 |'''
addcol(78,['MTR 各自 3,247 窗','---:','未单列',own('S|F0'),own('CG|F0'),own('C|F0'),own('M1'),own('N6|F0'),'逐臂见下','0.220 [−0.377, 0.815]','1.067 [0.407, 1.735]','未交'])
addcol(95,['MTR','---:','0.905 [0.451, 1.367]',gain('CG|F0'),gain('C|F0'),gain('M1'),'0.314 [0.005, 0.613]','逐臂见下'])
e[91]=L(0,91)+' MTR 的单臂点值按补交汇总原精度转录，S 与对照的普通配对带另列。〔[C105] 33–36，[C303][C305]〕'
after[104]='''**MTR 的其余固定臂。** 左列与 §2.1 同分母、同起点，右列与 §2.2 同分母、同起点。只转录原点值。〔[C111][C305]〕

| 臂 | 可换窗相对原生 | 全窗相对折外校准 |
|---|---:|---:|
'''+'\n'.join('| '+k.split('|')[0]+' | '+own(k)+' | '+gain(k)+' |' for k in ['N1|F0','N2|F0','N3|F0','N4|F0','N5|F0','N6-1se'])+'''

#### S 减借菜单，四个模型

主行用全部 5,858 窗，单位 mm，列普通配对 95% 带。另列对主对照的差和各自可换窗的借菜单差，便于核对分母。〔[C129] 60、78、96，[C120] 59–75，[C105] 33–36，[C118] 17–24〕

| 已执行策略的差 | NDPNet | Wayformer | AutoBot | MTR |
|---|---:|---:|---:|---:|
| **S 减借菜单（全部窗）** | 0.393 [0.027, 0.761] | 1.499 [0.856, 2.147] | 6.672 [4.918, 8.500] | 0.590 [0.219, 0.972] |
| S 减 CG(F0)（全部窗） | 0.291 [−0.065, 0.647] | 0.983 [0.391, 1.577] | 2.309 [−0.318, 5.211] | 0.122 [−0.209, 0.452] |
| S 减借菜单（各自可换窗） | 0.709 [0.049, 1.371] | 2.705 [1.540, 3.877] | 7.861 [5.795, 10.006] | 1.065 [0.396, 1.746] |

借菜单臂 S_donor 用速度匹配供窗的候选位移，按目标窗先验打分，依本臂规则选参。四格均优于这份借法。MTR 同时显示，优于借菜单仍可能与 CG 分不出高下。此比较不在十条固定修正内，不能证明先验以外的信息。它与 §4.3 更换误差后重选、跨颗照搬和 §5.5 重配权重后的己行各问不同的问题。DenseTNT 不以其他汇总补入本行。〔[C120][C129][C115][C116][C105][C118]〕'''

after[114]='|MTR|CG|0.122 [−0.281, 0.525]|0.220 [−0.507, 0.947]|3/10|'
e[116]=L(0,116).replace('，MTR 待收。','。').replace('〔','〔[C118] 17–24，')
after[116]='''**MTR WOMD，S 对十项固定修正。** 下表的普通带用于各自的配对比较，同时带用于同一分母的十项判断。全窗和可换窗下，同时带下端为正的都是 N6、N6-1se、M1。S−CG 在两种分母下均未分出。〔[C105] 33–36，[C111][C118][C303]〕

| 对照 | 全窗点差 | 全窗普通 95% 带 | 全窗同时 95% 带 | 可换窗普通 95% 带 | 可换窗同时 95% 带 |
|---|---:|---:|---:|---:|---:|
| CG(F0) | 0.122 | [−0.209, 0.452] | [−0.281, 0.525] | [−0.377, 0.815] | [−0.507, 0.947] |
| C(F0) | 0.301 | [−0.005, 0.616] | [−0.077, 0.679] | [−0.009, 1.110] | [−0.138, 1.225] |
| N1、N2 各自 | 0.370 | [0.018, 0.727] | [−0.063, 0.804] | [0.033, 1.310] | [−0.113, 1.450] |
| N3 | 0.384 | [0.031, 0.740] | [−0.049, 0.818] | [0.057, 1.335] | [−0.088, 1.475] |
| N4 | 0.394 | [0.041, 0.750] | [−0.040, 0.827] | [0.075, 1.350] | [−0.072, 1.492] |
| N5 | 0.321 | [−0.012, 0.659] | [−0.086, 0.729] | [−0.020, 1.188] | [−0.155, 1.315] |
| N6 | 0.591 | [0.225, 0.962] | [0.141, 1.041] | [0.407, 1.735] | [0.256, 1.878] |
| N6-1se | 0.641 | [0.264, 1.030] | [0.171, 1.111] | [0.476, 1.854] | [0.309, 2.003] |
| M1 | 0.465 | [0.106, 0.827] | [0.025, 0.905] | [0.191, 1.491] | [0.046, 1.632] |'''
after[181]='''**MTR 只补可核的覆盖。** §1.3 的出手数对应 S 与 CG 的边际计数。旧复核给出的三颗合计为 5,315 次 S 出手，其中至少 2,711 次（51.0%）落在 CG 弃权处。这是按种子与窗组合计的下界，不能代替独立窗数、净贡献或上表相对 N6 的分解。〔[C118] 42–48，[C303]〕'''
e[249]='| MTR | 41.234 / 仅交全窗 | 未交 | 未交 | 未交 |'
after[251]='''**MTR 只在全部 5,858 窗上报告此处的比例。** 原生单换 H 为 41.234 mm，未交三颗合并的上界区间。S、CG(F0)、N6 相对原生的改善分别占 H 的 7.07%、6.78%、5.64%。分子含校准，不能据此填 §1.3 的可换窗比例或校准菜单兑现率。〔[C105] 35，[C111][C118][C303]〕'''
e[272]=L(0,272).replace('以下把乙部','#### 速度分层与全窗贡献\n\n底本把乙部')
after[281]=excerpt(1,10)+'〔[C101] 10，[C130] 99–149〕\n\n'+'''**速度补页的三段拆分。** 下表继续用全部 5,858 窗作分母，单位 mm。各项是该段对全窗均值的贡献。中间四层和最高三层的分界取自看过符号后的复核，原表有舍入。〔[C101] 12–25、52〕

'''+span(1,14,21)+'\n\n'+excerpt(1,23)+'〔[C101] 23，[C130] 99–149〕\n\n'+excerpt(1,25)+'〔[C101] 25〕\n\n'+excerpt(1,27)+' 〔[C101] 27〕\n\n#### 菜单规模\n\n下表按各模型自己的可换窗和替换数三分。W2 用各组均值，出手比例保留原标记及代理口径。〔[C05] 185–196，[C07] 172–186〕'
after[287]='''**共同可换窗上的逐格判断。** 在 AutoBot、NDPNet 和 Wayformer 共同可换的 3,247 个窗上，按车速十层标准化后，对象数最多档（≥65）减最少档（32–44），**S 减 N6 和 S 减 CG(F0) 在三个模型中逐格都没有分出**。六个区间均含零。十层用 NDPNet 各外折训练侧切点。这里按周边对象数分档，与上表各模型按菜单大小三分的支持不同。三模型合并结果只列在 §7.3。〔[C106] 38–47〕'''
after[289]='''#### 固定搜索次数与完整菜单

图 2 限三模型共同可换的 3,247 窗。分母是每个模型在该档的平均原生误差，与用完整菜单上界作分母的保留率分开。所有预算都允许看过未来以后放弃替换。抽一条对应收益正部的均值。〔[C102] 169–177，[C106]〕

'''+excerpt(2,171)+' 〔[C102] 171〕\n\n'+excerpt(2,173)+' 〔[C102] 173，[C301]〕\n\n'+excerpt(2,175)+' 〔[C102] 175〕\n\n'+excerpt(2,177)+'〔[C102] 177，[C302]〕'
e[291]='## 5　机制读取的已定方法与判读边界'
e[293]='**原设计第五版保留 q_min。** 它描述整份菜单中离 CG 目标最近的合法替换，补足只看 S 赢家时缺少的参照。初始 q_min 不需未来，按 e 分档、求实际增益与核完整流程仍受各格权限约束。原四项问题、五行主表与补充读数分列。本节列判读方法，不填尚未交付的实测结果。〔[C127][C128][C115][C116][C117][C123]〕'
e[301]=L(0,301).split('没有请求')[0].rstrip()
after[323]='''### 5.4　补充 01 与独立验收

- 按同一份门位核全窗增量。分数等于门槛时关门，负无穷门允许有限分数，非有限分数不通过。增益为零也可能出过手，缺原位时保留说明。〔[C101] 46，[C128] 7–24〕
- 双开与可换总体分别报 q_min 的第 10、25、50、75、90 百分位。另报 q_min>2e、q−q_min>2e 及两者同时成立的比例。三者重叠，不能相加，带真实误差的判据不可在线使用。〔[C101] 47，[C128] 26–37〕
- 验收计划的补页另核叠加越过目标、重抽可换分母变化和独立选臂参照。q_min 从合法动作独立穷举，不能只核赢家。〔[C101] 48，[C127][C128]〕

### 5.5　补充 02 第九版与补充 03 第十六版

**补充 02 量的是折外策略差。** 底用 CG 的两轴和 N6，最低三层与余七层分配权重。五种拟合依次为底、底加本窗、底加借来、底加学生、底与学生和本窗合用。下面的减法均指左侧误差减右侧误差。三份速度权重只作敏感性分析，保留与两份权重的直接配对比较。〔[C115] 39–48、69–79〕

| 行 | 原比较 | 能回答的问题 |
|---|---|---|
| 甲 | 底 − 底加本窗 | 重配后，查询本窗候选增加多少改善 |
| 乙 | 底加学生 − 合用 | 已用学生时，再加本窗有多少改善 |
| 丙 | 底 − 单用 S | 单用 S 与成组修正谁更准 |
| 丁 | 底加学生 − 底加本窗 | 两边分别配权，学生替下查询损失多少 |
| 戊 | 底 − 底加学生 | 学生对底的增量 |
| 己 | 底加借来 − 底加本窗 | 本窗相对指定借法的差 |
| 庚 | CG(F0) − 合用、单用 S − 合用 | 两条带均为正才写合用优于二者 |
| 辛 | 单用 S − 底加学生 | 学生路径相对单用 S 的差，方向与丁不同 |

**补充 03 追问改善的来源。** 主体与签署附页合读，冲突处按附页。先按每颗的真实出手标记区分 CG 和 N6 都没动与至少一条动过的窗，分段贡献保持相同可换窗分母。〔[C116] 32–64，[C117][C123]〕

| 量 | 已定的比较与读法 |
|---|---|
| 记账及借菜单 | 把甲分成重调追回、补出手追回、没出手处追不回、出过手处追不回。己按同一状态拆两截。未出手处还比较两笔取小。第三步给对手三种借法及完整 p_S 两轴。只解释为相对指定修正和借法仍保留的改善。〔[C116] 36–64〕 |
| 瞄准与差额 | 记录针对指定对手的投影、数值余量与宽度。A₀ 在同一 p_G 下分别找最近替换，不设门，按每帧共用长度比较朝向。沿轴、轴外、无轴分开。平均投影不代表命中频率。〔[C116] 80–94〕 |
| 七个代表 | 同一起点，完整菜单与七代表都可不动。S 规则固定后重选、重过门。并列报告实际少赚的毫米与按事后保留份额换算的 Q。〔[C116] 95–101〕 |
| 学生同权重替换 | F−V 固定本窗方案的权重，仅以学生位移替下查询。丁允许两条路径重配。二者为正均可能含学生没学好的损失，ρ 只给解释差额所需的门槛，不辨认先验之外的信息。〔[C115][C116][C117]〕 |

对手始终具有 p_S 两轴。仅在原点值块内逐轴证明等价才可合并，尺度按写下的十进制网格精确比较，出过手块还要核 CG 关门窗。先固定再重抽。下端须有可行下界，真实权重给出可达到的对照。两种证法都不能证明的块按规定取零下界，抽次保留。无供窗时，整截 W₂−V 按原分母保留，分解的两条路径各补一次缺供窗项。此处下标属于补充 03，与登记 W2 的含义不同。〔[C116] 53–71、102–117，[C117] 11–34，[C123] 9〕'''
e[330]=L(0,330).replace('增补 12:47:01 封存，早于 12:47:43 构建','增补在构建前封存')
e[349]='| C(F0) 增益占原误差 4.8% 的方向规则，见过前三格后提出 | 每一新格方向 .75 | NDPNet 约 .11%，W2 正，预测高于界（.40）落空。MTR 的 W2 已交，旧复合判断仍缺同义供体、照搬等证据，沿用原结算范围。|[C21] 133–148，[C121]|'
e[352]='**MTR WOMD 的已交结果。** 原判断记录中的 W4 点值低于 2 mm、W2 区间上端低于 Δ、W2 点值为正均已发生。S 对 N6 的正差和对 CG 未分出并存。4.8% 的跨格方向假设用无门 C(F0) 相对折外校准的改善除以全窗原生 ADE，不能作决策规则。本版只摘录已披露的判断，未另开封存件或自行结算。〔[C104] 32，[C121] 31–35，[C118] 17–24，[C21] 145–148〕'
e[362]='|MTR WOMD|三颗首读及保留名单已收，同口径固定臂、借菜单、全窗 H 和出手数已交|主对照差含零。缺同窗净贡献与同起点机制结果。第五格另案登记与放行|[C108][C111][C118][C121][C123][N01]|'
e[365]='|MTR nuPlan|06、07 的次序与装批披露已定，07 跨卡样本核对已交|08 的装批、槽序和精度条件分别保留，开发查因不替代评分或留出验收|[C20][C125][C126][C112]|'
for i in range(8,370):
    body.append(e.get(i,L(0,i)))
    if i in after:body.extend(([''] if i not in (48,114) else [])+[after[i]])

body.append('''
### 7.3　附录口径 · 周边对象数档的合并结果

三模型共同可换窗上，在各速度层内取高对象档减低对象档，再按共同速度频率标准化，三模型等权。场景重抽在模型间共用。以下单位为 mm，保留已交描述规则，逐格结论见 §4.4。〔[C106] 38–49〕

| 策略差的高档减低档 | 未调速 | 三档标准化 | 十层标准化及配对 95% 带 | 原描述规则 |
|---|---:|---:|---:|---|
| S 减 CG(F0) | 2.310 | 2.629 | 2.698 [−0.160, 5.614] | 未过 |
| S 减 N6 | 2.742 | 2.724 | 2.742 [0.300, 5.149] | 通过 |

保留 N6 的合并结果，同时注明它对模型权重和区间宽度敏感。主对照的合并差含零。两项都不能据以认定单个模型存在相同效应，或把周边对象数等同于急刹、急转和近距离冲突。〔[C106] 38–49〕

## 8　已定事项与论文表述

### 8.1　比较规则

| 已定事项 | 当前口径 |
|---|---|
| 问题与贡献 | 撤下缺少参照的“更强选择器”。保留三层量与三项审计，把同一先验设计下的直接修正一族列为对象选择的对照。候选查询与计算成本另报。〔[C103] 321–345，[C101] 35–37〕 |
| 主对照与登记 | CG(F0) 为带门整段修正。W2 仍相对 N6。校准 C 与无门 C(F0) 区分。S 和各路修正按各自规则选参。既定终点沿用原表、原带、原分母。〔[C103] 325–332，[C101][C127]〕 |
| 内折选臂 | 每颗、每外折按训练侧内折效用最高者选，依 C(F0)、CG(F0)、N1 至 N6 破并列。M1、N6-1se 没有同义内折效用，单列。旧版用其余外折选臂的结果保留为敏感性比较。〔[C103] 331、379–380，[C05][C127]〕 |
| 事前与事后 | 首次读取前写定主判据和关键量。读后机制分析标明时序。看过结果挑出的臂、门槛与窗群，须在折外或另一评估格验证后才能作对应推断。几何零模型保留原定义，迁移到未读格时先固定程序和摘要。〔[C103] 326–332，[C101][C127]〕 |
| nuPlan 额外起点 | Wayformer、MTR 的未读留出格保留 N6 实际连续修正后的起点，不给 N6 虚设替换序号。各格评分与留存按对应签署件执行。〔[C103] 324、330，[C101] 37、40，[C03] 35–37〕 |
| 机制读数 | 首批四格同版，MTR WOMD 已定另行登记为第五格。补充 03 第十六版与附页签定量法和读法。真实读取另批，既有首读终点不重出。〔[C123] 5–10，[C127] 144–153，[C304]〕 |

### 8.2　正文可用的范围

> In three WOMD systems, seven replacements selected for output diversity retained 98.2–98.8% of the mean hindsight improvement, compared with 35.0–43.6% for seven uniformly sampled replacements. Both comparisons allowed abstention and used the observed future to select the best remaining action. Across the five WOMD predictors, the upper endpoint of each paired interval for replacement versus the principal-axis correction fell below that predictor’s reference threshold. Of the four systems with simultaneous intervals for ten fixed corrections, only Wayformer improved over all ten. NDPNet and MTR improved over the principal-axis correction, while their intervals against gated full correction included zero. AutoBot showed no clear advantage over either comparator. DenseTNT favored the principal-axis correction under a qualified positive-control exception.

正文用语限本表实收拟合及场景，固定预算分组段落和图注见 §4.4。上述措辞是内部草稿。优先权、公开数据范围与对外发布均另核。正文交代影响解释的数值条件和已知例外，详细运行记录留在技术材料。〔[C100] 379–381，[C103] 344–345，[C118][C121][C105][C137]〕

## 9　研究路线与当前证据

### 9.1　论文的三项审计

| 审计 | 现有证据落点 | 哪个问题仍在等证据 |
|---|---|---|
| 一　事后机会 | §4 分开报告完整上界、固定预算、几何零模型、换供体后重选和跨颗照搬。共同窗上的份额和毫米数各按原分母解释。〔[C100][C102][C106]〕 | 固定最大位移首步后，余下六席的分散选择比随机扩充多保留多少。照搬量不能单独定位误差差异或模型响应差异。〔[C101] 35，[C112]〕 |
| 二　直接修正 | §2 列 CG、N6、固定族与内折选择。MTR 已有两种分母的固定臂和借菜单对照。〔[C101] 36，[C111][C118]〕 | 未留内折效用的格仍需核实可恢复性。菜单里的最优策略与不受菜单限制的修正各有自己的参照。〔[C127][C304]〕 |
| 三　实际增量 | §3 记录已交出手和配对贡献。相对 CG 的差、相对借菜单的差和已修正后再叠加原选分别报告。〔[C101] 37，[C120][C129][C130]〕 | §5 的同窗贡献、补位、叠加和校准菜单界可区分不同解释。学生替换的损失只能限制在该学生与该拟合设计内。〔[C115][C116][C117]〕 |

### 9.2　主线进度与次序

截至本版所据 12 月 28 日统筹 28H 记录。表内“已收”限注明的那项证据。工作状态按回执记录，不推断当前机器占用。〔[C112][C304]〕

| 分支 | 已收 | 仍待处理 |
|---|---|---|
| MTR WOMD | 先前单起 06 的首读流程已结。三颗主表及保留项、同口径十臂、借菜单与全窗 H 分别核收。〔[C101] 38，[C108][C111][C304]〕 | 速度接口、补位、同窗及第五格响应表分开核。机制第五格单独登记，后定的补充如实标明已见过首读结果。〔[C112][C118][C123][C304]〕 |
| 四格机制 | AutoBot、NDPNet、Wayformer、DenseTNT 的共用程序已有同轴合成验证。三模型的对象数与车速四表已有交付。〔[C106][C113][C123][C304]〕 | 合成验收、真实账本上的模拟演练和二次真实读取分开。各格的缺项见 §9.3 和 §9.6。〔[C112][C114][C304]〕 |
| AutoBot nuPlan | 留出登记结果及 Q6 原判见 §1、§6。〔[C21][C100]〕 | 开发集两项上界的配对差带暂缓。旧汇总缺的同窗贡献不从其他格回填。〔[C112][C304]〕 |
| Wayformer nuPlan | 三颗正式无标签账已收，增补接线、故障隔离和父端合成已核。〔[C112][C304]〕 | 同次评分仍须核首行前接入、缓冲持有、规模内存、实际私存与独立回读。套用、读数和留存分别依原权限。〔[C112][C304]〕 |
| MTR nuPlan | 07 固定样本每种装批 32 窗、18,832 个动作，同批法跨卡五字段逐字节相同。08 近邻合判 N1–N4 均真。〔[C126] 11，[C304]〕 | 08 槽序 B01、精度 D01 与装批 P01 保留原停点。近邻结果不改变原判。06、07 判定与评分各另批，留出仍待开发条件与正式许可。〔[C125][C112][C304]〕 |

沿用第五版的写作排期记录，摘要目标为 1 月 14 日，全文目标为 1 月 22 日。本版未另核会务日期。〔[C103] 353，[N01]〕

### 9.3　机制读取的现行版本与已完成验证

'''+f"""现行组合为{md(27,'设计第五版')}、{md(28,'补充 01')}、{md(15,'补充 02 第九版')}、{md(16,'补充 03 第十六版')}与{md(17,'签署附页')}。附页优先。§5.3 的五行无论正负都报，补充读数分列。各臂入选参数、内折效用及其可核范围依设计区分。核对选参需要全部候选的效用，不能由选中值反推。〔[C123][C127][C128][C115][C116][C117]〕
"""+'''
- **四格共用合成。** 四种模拟目标为无信号、仅修正、仅位移、两者都有。独立回读首拒保留，频率单位修复后 1,512 个值通过。范围限同轴手例，多臂一般二维和原域核对分别验收。〔[C123] 7–11，[C113] 23，[C304]〕
- **学生正控。** 1,200 个纯余弦随机特征，训练侧内部留一折选参。成对二值门与固定动作是唯一正式正控，恢复比 99.7305%，超过 90% 门槛。连续门 79.4452%、正倍率变步长 99.4075% 只作描述。不能由合成通过推断真实格的学生能替代查询。〔[C113] 13–23，[C304]〕
- **原域模拟。** 仅随各格另获准的演练，按正式主视图造信号，NDPNet、DenseTNT 用 F0-29。同格同窗共用模拟目标。模仿降幅、恢复比戊/甲、丁及同权重 F−V 逐颗和合并都列。分母非正时不报对应比值。模拟差额不能从真实结果中扣除。〔[C114][C304]〕
- **真实读取。** 原四格使用同一版，旧臂重算用于逐窗核对首读身份，不一致即停。登记次数外的读取须单独批准。原域验证和真实读取不得以合成件替代，真实读数失败不自行重跑。MTR WOMD 另案。〔[C127] 144–153，[C123][C304]〕

### 9.4　历史判断索引

沿用第五版的已披露记录。此表的结算状态对应当时的记录，后来已交的主表见 §1，判断更新见 §7.1。未打开封存预测，未给旧预测重新计分。〔[C103] 367–375，[C101] 31，[C121] 35〕

| 原记录 | 管理的问题 | 当时已披露的状态 |
|---|---|---|
| SJ_STRENGTHEN_BATCH2_AND_MTR_20261225 | 第二批与 MTR | 折外选臂三项中两项发生，NDPNet 一项未发生。〔[C103] 371〕 |
| SJ_BATCH3_FAMILY_AND_SPEED_LAYER_20261226 | 第三批与速度层 | 旧索引未结。速度证据按 §4.4 分组解释。〔[C103] 372，[C101]〕 |
| SJ_SECOND_USE_MECHANISM_PASS_20261226 及补充 01、02 | 机制读取 | 旧索引未结，方法签定与合成通过另列。〔[C103] 373，[C123]〕 |
| SJ_CONSULT_SECOND_USE_DESIGN_20261226 | 跨家族复核 | 十一项中六项发生、两项部分发生、三项未发生。〔[C103] 374〕 |
| SJ_INNER_SELECTED_AND_MTR_NULL_20261226 | 内折选臂、MTR 零模型、115 窗 | AutoBot 多数选 CG 未发生，区间含零已发生。名册差异不能由编号写法解释。另三格首读效用缺失。〔[C103] 375，[C100] 120–131、268〕 |

### 9.5　实现和解释容易混淆的地方

- NDPNet 与 DenseTNT 的动作键相同。Wayformer 对上 99.0%，AutoBot 对上 NDPNet 键的 45.2%、自己键的 63.7%。名册 14 位与 31 位及候选池差异都要计入。不能从共同窗数推出动作键一致。〔[C103] 381、398，[C100] 253–268〕
- Wayformer 未存选中编号，原选移回比例缺失，出手只给代理或下界。NDPNet 的 W4 含零。DenseTNT 的数值、衍生量和历史例外均留在原保护范围。〔[C103] 382–384，[C100][C137]〕
- 未出手时的序号 −1 不能拿来索引菜单。门前赢家从打分取。程序残差方向为输出减真值，构造加到校准上的修正时取反号。负门槛下，修正后重挑也可能开门。〔[C103] 385–387，[C127][C128]〕
- 原合同读取次数和本次科学设计分开。Wayformer nuPlan 计划覆盖关门窗的校准后替换误差，计划范围不能当作已收字段。〔[C103] 388–389，[C101][C304]〕

### 9.6　按现有证据更新的缺项

| 问题 | 当前边界 |
|---|---|
| 身份与首读复现 | AutoBot 的部署及三颗签收到动作、折、门位的对应仍缺，NDPNet 首颗绑定未证，Wayformer 缺实际写端、提交与成员的独立关联，DenseTNT 三颗行政记录已核但 B 账到最终写端及逐窗门位仍缺。旧账来源与要求统一的原话分列。〔[C103] 393–395，[C101] 42，[C304]〕 |
| 特征、速度和供窗 | 模拟指定主视图不能证明历史实用列序和宽度。Wayformer 旧 cuts 的 19、21 指历史有效帧数，条件四仍停。拟合时供窗映射、安慰剂抽号、借菜单差各自核对。NDPNet 与 Wayformer 的 115 窗已知名册划分不同，原因未据此定论。〔[C103] 394–400，[C112][C114][C304]〕 |
| 历史动态范围 | A04 仅有八格本机适配与三格既有计数候选。全窗和实际可换窗、缺速与资格未知分列。历史距离在 WOMD 用同帧双方，在 nuPlan 开发集用锚点固定原点。有效分母各计，不能直接作跨集同尺度比较。〔[C112] 22–26，[C114][C304]〕 |
| 受限与缺带 | DenseTNT 全窗借菜单单行按原保管渠道交负责人，本文四格不代填。原生 H、校准菜单 H_C 及各自区间分列。nuPlan 不能由已点名的两份旧件拼出留出原生误差总均值。〔[C103] 397，[C112][C304]〕 |
| 数值与噪声 | MTR nuPlan 的次序敏感界见 §6，开发 08 的三项停点见 §9.2。NDPNet、MTR 的零幅原判保留。Wayformer、DenseTNT 的接口或存在性证据不等于噪声读数。低幅子集不能代替大幅曲线。〔[C100] 332–333，[C112][C304]〕 |

### 9.7　原待转事项与辅助路线

第五版的待转清单按后续凭据归档。MTR WOMD 的正控及首读已有后续交付，MTR nuPlan 06、07 的披露按已签稿。旧设计第四版已由 §9.3 的组合接替。原清单不再作为发令依据。〔[C103] 403–411，[C101][C108][C111][C123][C126]〕

'''+f"""辅助进度以[统筹辅助表 28H]({local(assets[4][0])})及{md(12,'核收说明')}为索引。75 项中已收 24 项、未结 51 项，另列相邻主线。AutoBot、NDPNet 的低速实算、AutoBot nuPlan 开发集两上界差带和四代表中间点仍按原决定暂缓。已交对象数组别与速度标准化结果保留，不据此增加读取。〔[C112][C304][C106]〕"""
)

body.append('''
---

<details>
<summary>来源、版本与核对范围</summary>

本版按 research-core 与 research-analysis 整理。只转录已获准的内部汇总和原有判断。原编号所带的行号仍指底本列出的原来源，旧证据通过底本声明逐条定位。下列文稿与回执按实际摘要配对。旧文件及拒件留存，未运行原实验、未重算统计量或重抽、未读取真实标签、逐窗记录或封存预测。〔[C100][C200][C101][C201][C102][C202][N01]〕

**核对范围。** 旧稿证据索引按原件保留。原版八格复核和九问保留推导、历史假设与登记分母，未出同义量的格不补零。原三模型固定预算段落仅换本版引用编号，图件沿用原文件字节。底本图保留。〔[C10][C21][C37][C100][C102][C300][C301][C302]〕

**合并依据。** 底本的设计、首读、数值复核和交接材料沿原核验范围引用。下列旧回执按底本所列有效版本追溯，不重新读取其上游资料。〔[C15][C61][C62][C63][C65][C66][C67][C70][C71][C72][C76][C77][C81]〕

本机记录保留[首次定位](records/inputs.txt)、[回执清点](records/receipt_inventory.txt)、[匹配核对](records/inputs_matched.txt)、[补充依据](records/additional.txt)、[图件及已交汇总](records/links.txt)。首次定位命中底本早期拒件。校正仅依已交正文的摘要匹配有效回执，未替换原件。〔[C100][C200][N01]〕
''')
old=[]
for i in range(392,445):
    s=L(0,i); tag,kind,file,h=s.split(' | ')
    old.append('%s | line | T5\\%s | %d | contains "%s"'%(tag,files[0],i,h))
for i,p,q in paths:
    role={0:'底本与历史证据定位',1:'速度和路线补页',2:'指定图文来源',3:'已定事项及路线原索引',4:'MTR 首读填表与原判断',5:'MTR 追加对照',6:'三格共同窗及十层读法',8:'首读与保留名单',11:'同口径补交核收',12:'辅助进度',13:'学生合成判据与结果',14:'历史范围及原域模拟视图',15:'学生及五种拟合',16:'补充读法',17:'签署解释优先',18:'MTR 对照与覆盖界',20:'借菜单定义与差',21:'首读各行、等级和基线',23:'已签组合与第五格范围',25:'开发查因原判',26:'跨卡工程范围',27:'主设计，与补充合读',28:'门位与最短距离补充',29:'直接臂与借菜单原行',30:'原速度层',37:'本机保护范围'}[i]
    body.append('SUPERSEDED-OK '+Path(p).name+' '+role+'。〔[C%d]〕\n\nSUPERSEDED-OK '%(100+i)+Path(q).name+' 同一稿的配对回执。〔[C%d]〕\n'%(200+i))
body.append('图与补表沿原证，附图、原精度汇总及辅助进度只在本版相应范围使用。〔[C300][C301][C302][C303][C304][C305]〕\n\n</details>\n')
body.append('<details>\n<summary>逐项文证与源文件摘要</summary>\n')
fence=chr(96)*3
body.extend([fence+'claims']+old+newrefs+['N01 | nocode | 版本接替、编辑说明、原账户内使用及工作范围。',fence,'','</details>'])
result='\n'.join(body)+'\n'
out=dest/name
with out.open('xb') as f:f.write(result.encode('utf-8'))
print('MD',out.name,'SHA',digest(out.read_bytes()))
