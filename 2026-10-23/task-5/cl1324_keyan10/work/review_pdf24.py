from c24 import *
import fitz,csv,subprocess
out=P/'CL1324_REVIEW.pdf'
src=P/'DELIVERY_CL1324_r1.md'
assert h(src)=='db8a99ff6946eb34e55c04a48b788265ecc71b5939c3566b2ddfbc28fd11dc24'
tab=list(csv.reader(t(P/'AUTOBOT_MAIN.tsv').splitlines(),delimiter='\t'))[1:]
sw=list(csv.DictReader(t(P/'AUTOBOT_SWINGS.tsv').splitlines(),delimiter='\t'))
doc=fitz.open()
fonts=[fitz.Font(fontfile='C:/Windows/Fonts/'+s+'.ttf') for s in ('Deng','Dengb')]
def C(x):return tuple(bytes.fromhex(x)[i]/255 for i in range(3))
ink=C('142D40');teal=C('006F69');sub=C('496173');light=C('ECF5F3');rule=C('D9E4E7');rust=C('A34025');white=(1,1,1)
def tx(x,y,s,z=11,b=0,c=ink,w=511,align=False):
 s=str(s).replace(chr(8722),"-")
 width=fonts[b].text_length(s,fontsize=z)
 if width>w:z*=w/width
 if z<8:print('small',z,s)
 if align:x-=fonts[b].text_length(s,fontsize=z)
 page.insert_text((x,y),s,fontsize=z,fontname=['Reg','Bold'][b],color=c)
def rect(x,y,w,h,c):page.draw_rect(fitz.Rect(x,y,x+w,y+h),fill=c,color=None)
def para(y,*lines):
 for i,s in enumerate(lines):tx(42,y+i*19,s,11)
def sec(y,s):tx(42,y,s,14,1,teal)
def new(key,title,deck):
 global page
 page=doc.new_page(width=595,height=842)
 for k,f in zip(['Reg','Bold'],fonts):page.insert_font(fontname=k,fontbuffer=f.buffer)
 rect(42,33,23,4,teal);tx(74,39,'CL1324   /   科研（10）     '+key,10,1,teal)
 tx(553,39,'2026.12.18     台北时间',10,0,sub,160,True)
 tx(42,86,title,24,1);tx(42,112,deck,11,0,sub)
 rect(42,791,511,0.8,rule);tx(42,810,'来源    DELIVERY_CL1324_r1.md    /    173 项核验通过    /    数值以未舍入表格为准',9,0,sub)
 tx(553,810,str(len(doc)).zfill(2)+'    /    06',9,1,teal,80,True)
def grid(y,cols,widths,rows,r=26,z=10,hot=()):
 assert sum(widths)==511
 for j,row in enumerate([cols]+rows):
  emph=j in hot
  rect(42,y,511,r,ink if j==0 else light if emph else C('F3F6F8') if j%2 else white)
  x=42
  for i,(s,w) in enumerate(zip(row,widths)):
   tx(x+6 if i==0 else x+w-6,y+r*.5+z*.34,s,z,int(not j or emph),white if j==0 else teal if emph else ink,w-12,i!=0)
   x+=w
  y+=r
 rect(42,y,511,.6,rule)
def met(y,items):
 rect(42,y,511,73,light)
 for i,(v,l) in enumerate(items):
  x=55+i*170
  tx(x,y+29,v,18,1,teal,149);tx(x,y+54,l,10,0,sub,149)
new('01    论文结论','五模型进度与可用论文结果','本轮未新增正式模型读数。可引用结果仍来自 AutoBot，其他四个模型的待测项保留空缺。')
met(137,[('+1.209 mm','WOMD · W2 方向未定'),('+3.794 mm','nuPlan · 原留出汇总'),('19.666 GiB','DenseTNT · 已观测进程峰值')])
sec(248,'换对象 S 相对同信息输出修正 N6 的净增量')
para(276,'以三秒首选轨迹的平均位移误差（ADE）为准，正数表示换对象后误差降低。','WOMD 三颗在同一批 5,858 个场景上比较，原 95% 配对区间为 [−0.573, 3.070] mm。','nuPlan 每颗 4,817 窗，按日、记录、窗分层等权。原名义 98.75% 日带 [1.981, 5.607]，','聚类带 [1.755, 5.833] mm。两条合并区间均在零上方，单颗 08 的两条区间均跨零。')
sec(383,'原生与冻结校准双基线   /   mm')
rows=[]
for domain,vals in [('WOMD',tab[24:32]),('nuPlan',tab[56:64])]:rows.append([domain]+[f'{float(v[3]):.3f}' if v[3] else '未设' for v in vals])
grid(403,['数据域','B','W3','B-W3','W4','B+W4','W2','W1','B+W1'],[75]+[54]*7+[58],rows,28)
para(516,'B、W3 分别衡量冻结校准、训练校准相对原生的改善。W4 和 W1 分别衡量 N6 和 S','相对冻结校准的改善。两者之差为 W2。原生对照的相加点值没有借用分量的区间。')
sec(579,'当前能交付到哪一步')
para(609,'DenseTNT 已启用统一 B 来源。合成正控首组未收齐，尚无真实评分。','Wayformer 已部署等待入口，未收齐三颗 O。AutoBot 多对象留出 HP07 尚未开 H。','MTR 两台服务器继续各自的计算和验收。NDPNet 保留原账，独立准备无噪声主读。')
rect(42,694,511,65,C('F3F6F8'));tx(54,718,'阅读顺序',11,1,teal)
tx(54,742,'第 2 页看正负贡献，第 3 页看正控风险，第 4 页看交接条件，第 5 至 6 页核逐颗区间。',10,0,sub,485)
new('02    AutoBot WOMD','正负贡献大幅抵消','按同窗同折、同一支持计算。损失在下表按幅度列出，图中向左表示损失。')
fig=fitz.open(P/'AutoBot_WOMD_CL1324.pdf');page.show_pdf_page(fitz.Rect(31,133,564,357),fig,0)
sec(391,'平均绝对变化 54.430 mm，净改善 1.209 mm')
rows=[]
for v in sw:rows.append([v['member'] if v['member']!='mean' else '等权']+[f"{float(v[k+'_mm']):.3f}" for k in ('N6_positive','N6_negative','W2','net_improve','net_avoid','R')])
grid(409,['种子','正贡献','反向损失','W2','净多改善','净少损失','事后 R'],[87,69,75,58,75,75,72],rows,26,10,[4])
para(571,'正向贡献 27.819 mm，反向损失 26.611 mm。各列按原始点值独立四舍五入至三位小数。','07 的净多改善为负，08 的净少损失为负。三颗的分解不支持稳定的机制解释。')
sec(640,'事后选择对照回答了什么')
para(667,'若事后逐窗选择校准 C 和 N6 中误差更小的一个，S 相对它的正贡献为 16.057 mm，','反向损失为 34.239 mm，净值 R 为 −18.182 mm。每颗都存在 S 同时胜过两者的场景。','这些结果无法证明决策时能找到这些场景，也无法证明优于同窗随机替换。','新增分解仅作描述，不增加实验、重抽或置信保证。四项原量及反向代价见补充表。')
new('03    DenseTNT WOMD','已切换统一 B，正控预算告急','仅 E9 合成目标。首组回执仍缺，不能填写完整耗时、全程完成日或正式评分。')
met(137,[('615.420 s','初始化 I · 已收'),('待收','完整首组 G · 含独算'),('1,235.84 s','G 的理论上限 · 约值')])
sec(247,'从完整验收到私表交接')
para(274,'07 补窗后于 02:41 验收，08 于 08:24 验收。118 留 60 帧，241 收前 30 帧和原分数。','B3 传输后，中转脚本舍入四个纳秒整数，触发 #9690 锁停。按批准用两端原回执','无损补验通过，保留原锁，未重传或重读研究件。B4、B5 分别在 10:17、10:24 通过。','10:38 启用统一 B。a01 因旧 12 GiB 进程检查中断，11:11:49 外层退出 1，未收首组。')
sec(376,'a02 原进程 531296   /   241 自主执行')
grid(395,['时间','已核实事件','进程峰值'],[82,312,117],[['11:34:25','两端密文交接完成，服务器独立接管','未报'],['11:41:41','三颗缓存就绪，初始化结束','10.008 GiB'],['12:26:57','断网后核对原号，仍在运行','19.560 GiB'],['13:38:19','等候查询到限，未见预算决定或退出','未报'],['13:39:58','7.010 秒内用掉 53.34 CPU 秒，约 7.61 核','19.666 GiB']], [26][0],10,[5])
sec(581,'如何判定剩余 106 组')
para(610,'按 ceil(I + 133.5G) + 7,200 秒核算，首组计入 107 组，总计最多 48 小时。','截至 13:38，缓存就绪已约 6,998 秒，预算风险很高。墙钟间隔不能代替 G。','原规则另查剩余有效期、实际耗时和资源。#9726 原查询退出未知，未重发作业。','本次 E9 进程检查为 32 GiB。末次常驻 16.985 GiB，另有约 27.064 GiB 未映射缓存。','保留 70 GiB 作业安排和至少 24 GiB Wayformer 预留，HP07 与 K6 内存峰值错开。','若资源或预算未通过，保留原号并停。完整正控通过后再合送 T1 及对应私表用途。')
new('04    资源与原端交接','交接以验收和实际空卡为准','12 月 18 日台北时间。下列时间按观测速度外推，未预订卡时。')
sec(152,'MTR   /   两路各自验收')
grid(171,['原端及观测时间','C 已提交窗','C 已提交动作','预计 C 完算'],[132,100,132,147],[['241 · 06    13:43','5,107 / 5,858','2,745,998 / 3,150,786','12/19 05:26 至 09:41'],['139 · 07    12:14','2,512 / 5,858','1,403,548 / 3,150,786','12/20 19:14']],28)
para(284,'241 最近 200 和 50 窗分别为 7.143 和 5.626 动作/秒。若收尾两小时，最早约 12/19','07:26 才有交卡机会。须验 F/C 退出、回读及完整和原 32 窗对照，现场确认可用时段。','139 按本机 8.824 动作/秒外推。接续已移交服务器，桌面签发停用。07 验收及共性','风险核清后接 08。假设同速并加 6.605 小时开销，约 12/25 05:02 收齐。')
sec(387,'Wayformer 与 AutoBot HP07   /   241 接卡顺序')
para(414,'若均就绪且 Wayformer 只缺 O 与签署，先做 O。若另有实质阻塞且 HP07 已就绪，','先做 HP07。两者都需确认空卡、连续时段、隔离和有效资源，不并卡。','Wayformer 已核 81 件绑定。三颗净前向估 11 分钟，含装载和回读预排 120 至 150 分钟。','HP07 受理程序已部署。仍需原号独立受理、未用锁、净内存至少 107,045,211,160 B、','逐阶段核量和连续租约。未读 H，无 O/U 实测速率，未涉及 Q6。')
sec(540,'其他主线与证据边界')
para(569,'243 保留 NDPNet 的 N1 三颗和 N2 的 06，噪声线暂停。142 的 MTR 07 自然完训，','08 不恢复，Wayformer 7b 继续暂停。133 不跨数值环境换卡。','正式读取仍需分模型核对 12 GiB 历史检查。32 GiB 仅限本次 DenseTNT E9。','本机派发正文曾被误删，已按原摘要恢复并复核 41 项引用。历史失败与锁号均保留。')
rect(42,683,511,75,light);tx(55,709,'现在需要负责人决定的事项',13,1,teal);tx(55,735,'暂无新申请。先按既有授权核验原号回执，T1 和正式首读仍须分别满足条件。',11,0,ink,478)
for k in range(2):
 new('附表   /   '+str(k+1),['AutoBot WOMD 逐颗与合并','AutoBot nuPlan 原留出逐颗与合并'][k],['单位 mm。原带一为 95% 配对区间，原带二沿用 AF。缺格与未报告的原配对带均留空。','单位 mm。两条原带均为名义 98.75%。该域未设 W3，相关格留空。'][k])
 rows=[]
 for r in tab[k*32:k*32+32]:
  band=lambda i:'['+format(float(r[i]),'.3f')+', '+format(float(r[i+1]),'.3f')+']' if r[i] else ''
  rows.append([r[1] if r[1].isdigit() else '合并',r[2],f'{float(r[3]):.3f}' if r[3] else '',band(5),band(8)])
 grid(136,['种子','对照','点值','日带' if k else '配对带','聚类带' if k else 'AF'],[85,62,66,149,149],rows,17.8,9.6,[6,14,22,30])
 para(751,*[['241 双 RTX 5090，原 F 批量上限 128，三颗复核时首选变化均为零。历史 F 的完整构建和','Torch 版本未核实。逐颗 W4 为同支持差值。详见总报的原实验环境和复现范围。'],['每颗 4,817 窗。完整留出前向的机器、构建和批位等证据未查齐。历史环境限制与','缺格原因详见总报及 AUTOBOT_MAIN.tsv。此表不含 HP07 或新多对象实验结果。']][k])
doc.set_metadata({'title':'CL1324 五模型进度与可用论文结果','author':'科研（10）'})
doc.subset_fonts()
doc.save(out,garbage=4,deflate=True)
with fitz.open(out) as a:
 assert len(a)==6 and all('173' in p.get_text() for p in a)
print(out.stat().st_size,h(out))
subprocess.run(['pdftoppm','-scale-to','730','-png',str(out),str(B/'read24')],check=True)
