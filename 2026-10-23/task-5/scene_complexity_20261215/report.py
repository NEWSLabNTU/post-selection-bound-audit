"""Build the Markdown report of this run. Numbers are read from JSON, never from paper tables."""
import json,hashlib,math,sys
from pathlib import Path
D=Path(__file__).resolve().parent
read=lambda f:json.loads((D/f).read_text('utf8'))
digest=lambda f:hashlib.sha256((D/f).read_bytes()).hexdigest()
R,A,B=map(read,['REPLAY.json','RESULTS.json','EXTRA.json'])
for t,p in zip([R,A,B],['replay.py','analyze.py','extra.py']):assert t['script']==digest(p)
assert A['replay']==digest('REPLAY.json') and R['status']=='PASS 8/8'
assert R['lock']==A['lock']==digest('METHODS_LOCK_r4.md') and B['lock']==digest('EXTRA_LOCK.md')
sets={'dev':'开发','WOMD':'WOMD'}
bins=['简单 0–4','中间 5–9','复杂 ≥10']
seeds=['06','07','08','合并']
lines=[]
def p(s):lines.extend([s,''])
def table(headers,rows):
    def row(a):return '| '+' | '.join(map(str,a))+' |'
    lines.extend([row(headers),row(['---']+['---:']*(len(headers)-1))])
    for a in rows:
        assert len(a)==len(headers),(headers,a)
        lines.append(row(a))
    lines.append('')
def F(x,n=2):return ('0' if x==0 else f'{x:+.{n}f}').replace('-','−')
def pct(x):return f'{100*x:.2f}%'
def ci(t,n=2):return '不可估' if t is None else '['+', '.join(F(x,n) for x in t)+']'
def cell(mu,c,n=2):return F(mu,n)+' '+ci(c,n)
def est(a,i=-1,n=2):return cell(a['point'][i],a['ci'][i] if a['ci'] else None,n)
def flip(a):return [-a[1],-a[0]]
def vals(a,n=2):return ' / '.join(F(x,n) for x in a)
def primary(k,method='window'):return A[k][method]['groups'][0]
def contrasts(k,method,opp=False,i=-1):
    if opp:
        a=B[k]['opp'];band=B[k]['opp_ci' if method=='window' else 'opp_day']
        m=[t['mean'][i] for t in a]
        return m+[m[0]-m[2]],[t[i] for t in band]
    if method=='hier':
        m=[t[i] for t in R[k]['means'][:3]]
        return m+[m[0]-m[2]],A[k]['hier95'][:3]+[flip(A[k]['hier95'][3])]
    a=primary(k,method)
    return ([t['point'][i] for t in a['bins']+[a['low_high']]],[t['ci'][i] for t in a['bins']+[a['low_high']]])
def verdict(k,method,opp):
    _,c=contrasts(k,method,opp)
    if c[0][1]<0 or c[2][0]>0 or c[3][1]<0:return '反对'
    sign=all((lambda x:x[0]>0 and x[2]<0)(contrasts(k,method,opp,i)[0]) for i in range(3))
    return '支持' if sign and c[0][0]>0 and c[2][1]<0 and c[3][0]>0 else '无法分辨'
de=primary('dev');wo=primary('WOMD')
assert all(verdict('dev','window',a)=='反对' and verdict('dev','day',a)=='反对' and verdict('WOMD','window',a)=='无法分辨' for a in (False,True))
p('# 车辆越多，换预测对象就越有利吗？')
p('**数据反对。** 这里检验的是“简单场景修正更好、复杂场景换对象更好”这一方向假设。E = S − N6，是单次换对象与一次前向修正的 F0 总 ADE 之差，单位毫米。**E < 0 表示换对象更好，E > 0 表示修正更好**。全文均为 AutoBot 事后探索性分析，非登记读数 [C31][C32][C36][C38]。')
p(f'决定判断的是简单档。开发集等窗 E 为 **{est(de["bins"][0],-1,3)}**，限于有机会时为 **{cell(B["dev"]["opp"][0]["mean"][-1],B["dev"]["opp_ci"][0][-1],3)}**。两个 95% 区间都落在负侧，整日重抽也如此。证据有边界，原开发层级权重下简单档为 {cell(R["dev"]["means"][0][-1],A["dev"]["hier95"][0])}，WOMD 等场景为 {est(wo["bins"][0])}。后两者都无法单独判定反转。这个判断取决于等窗目标，不能推广到任意权重或其他模型 [C34][C36][C38]。')
p('**论文可写**　以锚点周围车辆数度量密度时，两个集合均未显示跨种子稳定的单调变化。简单场景中一次修正占优的预想与开发集等窗结果相反。现有精度不足以断言选择收益独立于密度，也不足以确定统一的变化方向。')
p('问题来自你在 12 月 14 日向科研（9）的转述，消息 01a274a6-6344-7e40-aa67-142a33542a47。经你确认沿用这份记录，未取得施吉昇教授逐字稿。')
p('> 施教授今天在组会上提了一个问题：AutoBot 的「换对象 vs 一次前向修正」是否和场景复杂度有关，例如简单场景修正更好、复杂场景换对象更好？他建议按场景拆开看。')
p('## 1　分开检验简单档、复杂档和两端差')
p('令 D = 简单减复杂。方向假设要求简单 E > 0，复杂 E < 0，因此 D > 0。按冻结规则，三项双侧 95% 区间均在指定一侧且三颗种子都符合反转才算支持。任何一项区间在相反侧就判反对，其余无法分辨。全体为总判断，机会条件化为单独核查。两集合都支持且开发对照一致才给总体支持，有明确反向证据则总体反对。这是探索性的交叉核查，没有多重校正 [C31][C32]。')
rows=[]
for opp in [False,True]:
    for k,method,label in [('dev','window','开发·窗'),('dev','day','开发·整日'),('WOMD','window','WOMD·场景')]+([] if opp else [('dev','hier','开发·原层级')]):
        m,c=contrasts(k,method,opp)
        rows.append([('有机会' if opp else '全体')+' · '+label]+[cell(x,y) for x,y in zip(m,c)]+[verdict(k,method,opp)])
table(['范围与重抽','简单 E','中间 E','复杂 E','D','该行'],rows)
p('全体与有机会两套检验的总体判断一致，均为**数据反对**。D 的区间全部跨零。即使 D 为正，也可能只是两个负均值大小不同。WOMD 的复杂档偏向换对象，简单档未显示修正占优。两端均值之差不足以识别中间起伏 [C34][C36][C38]。')
p('主分析按窗等权，每个 WOMD 场景算一窗。三个训练种子 20261006、07、08 在同窗各占三分之一。先在每窗求三颗平均再算合并分布。每集合 PCG64 以 20261215 有放回抽等量窗口 10,000 次，同一索引用于三颗、分档与差值，按抽中数重算均值。开发对照以 20261216 在城市内抽整车辆日，仍对抽中的窗等权。区间取第 2.5 和 97.5 百分位，不把三颗当三倍样本。原层级口径见第 2 节 [C31][C35][C37]。')
p('## 2　复现先于新分析')
p('原文件的两列是相对同一基线的收益，所以按 N6 收益减 S 收益得到 E。保留未换入、无法换入和零差。K 统计锚点时自车 30 米内当前有效的非自车车辆，边界计入，合并上下文和候选。开发按 window_id 配对，WOMD 依最终名单和 compact_ordinal 核对，不以普查全集为分母 [C01][C05][C11][C14][C33]。')
rows=[]
for k,label in sets.items():
    for j,x in enumerate(R[k]['checks']):
        fmt=(lambda a:F(a,6)) if j<3 else (lambda a:ci(a,6))
        rows.append([label,(bins[j] if j<3 else '高减低 '+('98.75%' if k=='dev' else '95%')),fmt(x['original']),fmt(x['computed']),format(x['error'],'.3g'),'通过'])
table(['集合','核对项','原输出','独立复现','最大绝对差 mm','结果'],rows)
p('八项以原文件未舍入值核验，容差 1e−9 mm。原汇总全部三颗的分档与总体点值、三档原带也对上。下表为原权重，差值改用**复杂减简单**，与第 1 节 D 方向相反 [C06][C22][C33][C34]。')
rows=[]
for j,name in enumerate(bins+['高减低']):
    def old(k):
        a=R[k]['means']
        return a[j][-1] if j<3 else a[2][-1]-a[0][-1]
    rows.append([name,F(old('dev'),3),ci(A['dev']['hier95'][j],3),ci(R['dev']['bands'][j],3),F(old('WOMD'),3),ci(R['WOMD']['bands'][j],3)])
table(['原档','开发 E','开发二级 95%','开发二级 98.75%','WOMD E','WOMD 95%'],rows)
p('开发集原估计在档内按录制段内窗等权、车辆日内段等权、车辆日等权，种子再等权。城市层内抽车辆日，日内再有放回抽完整录制段，保留段内各窗。PCG64 种子 20261021，共 10,000 次。两列二级带共享抽签，98.75% 每端留 0.625%，95% 每端留 2.5%。这里复现的是二级带，与原报告另列的学生化日带有别。档内重建的三套权重不能按窗数还原总体 [C01][C05][C08][C34]。')
p('WOMD 原口径是最终场景等权，按 PCG64 种子 20261115 抽场景 20,000 次，取等尾 95%。新表重抽次数与种子统一后端点略变，点值相同。所有区间对固定三颗模型成立，不包含再训练的不确定性 [C11][C14][C34][C36]。')
p('## 3　三档分布与种子差异')
p('每行给窗口数、等窗均值和 95% 重抽区间、样本标准差、线性插值分位数、严格负值及零值比例。◆ 表示均值与中位数的绝对差达到同集合全窗合并均值的绝对值，供判断量级。末列为均值减中位数 [C31][C36]。')
for j,label in enumerate(bins):
    p('### '+label+' 辆')
    rows=[]
    for k,name in sets.items():
        a=A[k]['dist'][j]
        for i,seed in enumerate(seeds):
            mark='◆' if abs(a['gap'][i])>=abs(A[k]['window']['main']['point'][-1]) else ''
            rows.append([name+' '+seed,a['n'],est(primary(k)['bins'][j],i),f"{a['sd'][i]:.2f}"]+[F(t[i]) for t in a['q']]+[pct(a['negative'][i]),pct(a['tie'][i]),F(a['gap'][i])+mark])
    table(['集合 / 种子','n','均值 [95%]','SD','P5','P25','中位','P75','P95','E<0','E=0','均−中'],rows)
p(f'开发差距最大的是复杂档 07，均值减中位数 {F(A["dev"]["dist"][2]["gap"][1])} mm。WOMD 最大的是简单档 08，差 {F(A["WOMD"]["dist"][0]["gap"][2])} mm。两者中位数均为零。WOMD 08 简单档的零差占 {pct(A["WOMD"]["dist"][0]["tie"][2])}。负均值不代表多数窗口受益 [C36]。')
p('### 三颗种子下的复杂减简单')
rows=[]
for k,name in sets.items():
    a=R[k]['means']
    rows.append([name+' 原权重']+[F(h-l,3) for h,l in zip(a[2],a[0])])
    rows.append([name+' 等窗']+[est(primary(k)['high_low'],i) for i in range(4)])
    m=B[k]['opp']
    rows.append([name+' 有机会']+[cell(m[2]['mean'][i]-m[0]['mean'][i],flip(B[k]['opp_ci'][3][i])) for i in range(4)])
table(['高减低，mm']+seeds,rows)
p('06、07 在两集合均为负，车多时相对更利于换对象。08 均为正，方向相反。WOMD 的 07 和 08 区间甚至落在零的两侧。三颗的平均接近零掩盖了这种分歧。这里没有足够独立训练重复来估计训练种子总体的方向概率 [C34][C36][C38]。')
p('## 4　08 的异向来自哪里？')
p('**少数窗口放大了差异，但前 20 个不足以解释方向。** 定义同窗 Z = E₀₈ − (E₀₆ + E₀₇)/2。按各窗对 Z 高减低的正贡献排序，高档计 Z/n高，低档计 −Z/n低。三个种子同时删去这些窗口后重建均值。下表的净占比用删除前的总差作分母。定向删窗是压力测试，不能充当无偏估计 [C32][C37][C38]。')
rows=[]
for k,name in sets.items():
    t=B[k]['hetero']
    rows.append([name,F(t['z']),'/'.join(map(str,t['which'][::2])),pct(t['fraction']),F(t['removed_z']),vals(t['removed_delta'][:3])])
table(['集合','Z 高减低','前20 低/高','净占比','删除后 Z 差','删除后 06 / 07 / 08 高减低'],rows)
rows=[]
for k,name in sets.items():
    for j,t in enumerate(B[k]['hetero']['shape']):
        rows.append([name+' '+bins[j],vals(t['q']),str(t['negative'])+' / '+str(t['positive']),F(B[k]['hetero']['nonzero_shape'][j]['q'][2],3)])
table(['集合与档','Z 的 P5 / P25 / 中位 / P75 / P95','Z 负 / 正窗数','非零 Z 中位'],rows)
p('开发集中，异向的差额对少量复杂窗很敏感，删去后仍保留原方向。截尾后 08 高减低仍为正，Z 的中位数略向上，提示中心也有轻微移动，但远小于均值变化。WOMD 的差额更多留在前 20 名之外。其两端 Z 中位数都是零，非零部分和四分位有移动，符合较广的非零差和尾部共同作用，无法说整个分布一致平移 [C38]。')
p('### 截尾与中位数')
p('每格依次列 **均值 / 双侧各 5% 截尾均值 / 中位数**。每端删除 ⌊n/20⌋ 个，合并在同窗求均值后再截尾。最后一列用各自统计量高减低 [C32][C38]。')
rows=[]
for k,name in sets.items():
    for pop,tag in [('all','全体'),('opp','有机会')]:
        for i,seed in enumerate(seeds):
            z=[[t['mean'][i],t['trim'][i],t['q'][2][i]] for t in B[k][pop]]
            rows.append([name+' '+tag+' '+seed]+[vals(q) for q in z]+[vals([b-a for a,b in zip(z[0],z[2])])])
table(['集合 / 范围 / 种子']+bins+['高减低'],rows)
p('### 08 简单档有机会时，哪些窗对负总和贡献最大？')
p('这次按 08 自身 E 最负排序，与上面的 Z 排名分开。开发序号取日志 9008 以左方括号开头的逐窗记录，从 0 计。WOMD 用正式结果 compact_ordinal，从 0 计。可用原文件定位，不展示轨迹。净贡献为单窗 E 除以该档 E 总和。无机会窗差为零，纳入后总和不变。绝对占比以绝对值之和为分母 [C20][C32][C38]。')
rows=[]
for k,name in sets.items():
    t=B[k]['top']; a=B[k]['opp'][0]
    rows.append([name,a['n'],F(a['mean'][2],3),F(a['q'][2][2],3),F(t['sum']),F(t['sum']*t['fraction']),pct(t['fraction']),pct(t['absolute']),F(t['removed_cond']),F(t['removed_delta'][2])])
table(['集合','n','条件均值','中位','总和','前20和','净占比','绝对占比','余下条件均值','删后全体08高减低'],rows)
p('正负值抵消会放大净占比。删除这 20 窗后，两集合的条件均值仍为负，08 全体高减低仍为正。开发原层级权重更集中，按原窗权重乘 E 重新排前 20，净占比为 '+pct(B['dev']['weighted_top']['fraction'])+'，保留其余窗的既有相对权重后条件均值变为 '+F(B['dev']['weighted_top']['removed_cond'])+' mm。这个估计对权重和少量窗口尤其敏感 [C38]。')
rows=[]
for j in range(20):
    row=[j+1]
    for k,item in [('dev','top'),('WOMD','top'),('dev','weighted_top')]:
        idx,e,share=B[k][item]['rows'][j]
        row += [idx,F(e),pct(share)]
    rows.append(row)
table(['名次','开发序号','E','占比','WOMD序号','E','占比','开发原权重序号','E','加权占比'],rows)
p('## 5　机会和车速能解释多少？')
p('L 是可换入候选数，L > 0 才有机会。先给机会比例及条件均值，开发原权重按原档内权重归一，不对机会子集重新构造日和段。速度为锚点自车速度，边界等于 0.5 或 5 m/s 时归入右档 [C05][C14][C37][C38]。')
rows=[]
for k,name in sets.items():
    for j,t in enumerate(B[k]['opp']):
        b=B[k]['original'][j]
        rows.append([name+' '+bins[j],str(t['n'])+'/'+str(B[k]['all'][j]['n']),pct(t['n']/B[k]['all'][j]['n']),pct(b['p']),F(b['conditional'][-1])]+[cell(t['mean'][i],B[k]['opp_ci'][j][i]) for i in range(4)])
table(['集合与档','可换/总窗','等窗 p','原 p','原条件 E']+[s+' 条件 E [95%]' for s in seeds],rows)
p('有机会子集的分布如下。分位数与比例均使用该子集自身的分母 [C38]。')
rows=[]
for j,bname in enumerate(bins):
    for k,name in sets.items():
        z=B[k]['opp'][j]
        for i,seed in enumerate(seeds):
            rows.append([name+' '+bname+' '+seed,z['n'],F(z['mean'][i]),f"{z['sd'][i]:.2f}"]+[F(t[i]) for t in z['q']]+[pct(z['negative'][i])])
table(['集合与档 / 种子','n','均值','SD','P5','P25','中位','P75','P95','E<0'],rows)
p('**K × 速度九格。** 每格按“窗数 / E”展示三种子等窗均值，左三列全体，右三列限有机会。各格均达到 30 窗，仍可能有同一车辆日内相关。原始逐种子格值见 EXTRA.json 的 speed 和 speedopp [C38]。')
rows=[]
for k,name in sets.items():
    for j in range(3):
        rows.append([name+' '+bins[j]]+[str(z['n'])+' / '+F(z['mean'][-1]) if z['n']>=30 else str(z['n'])+' 小格' for a in ('speed','speedopp') for z in B[k][a][j]])
table(['集合与档','<0.5','0.5–<5','≥5','有机会 <0.5','有机会 0.5–<5','有机会 ≥5'],rows)
p('开发慢速格的高档均值高于低档，中速格却更低。WOMD 慢速和中速格的高档更低，快速格方向相反。密度分组同时改变了行驶状态和可换入机会 [C38]。')
p('**描述性分解。** 对每档，E 均值 = Σ速度格 q × p × m。q 是速度格占比，p 是该格机会率，m 是有机会的平均 E。把低档这三组量逐一换成高档值，平均六种替换顺序下每一项的增量。前三项之和等于高减低。末两列另给不分速度的对称分解 Δp × 平均 m 和平均 p × Δm，两套分解不能相加 [C32][C37][C38]。')
rows=[]
for k,name in sets.items():
    b=B[k]
    for i,seed in enumerate(seeds):
        rows.append([name+' '+seed,F(primary(k)['high_low']['point'][i],3)]+[F(z[i],3) for z in b['three']+b['two']])
table(['集合与种子','高减低','速度构成','同速度机会率','格内条件均值','未分速·机会率','未分速·条件均值'],rows)
for k,name in sets.items():
    q,op,m=[a[-1] for a in B[k]['three']]
    p(f'{name}的速度构成和同速度机会率合计 **{F(q+op,3)} mm**，格内条件均值项为 **{F(m,3)} mm**。两种构成项的符号相反 [C38]。')
p('特别是 WOMD 的三颗格内条件项方向不一致。因此合并后的微小残差无法排除种子差异。上述分解是点估计恒等式，不是因果归因，无法控制未测量因素。净差接近零，不报告容易失真的解释百分比。')
p('## 6　连续关系和替代口径')
p('![车辆数与相对误差的分箱均值和95%区间](curve.png)')
p('连续斜率来自带截距的一元最小二乘，直接使用每窗的整数车辆数，不依赖三档切点。单位 mm/辆。负斜率表示车辆越多，换对象相对越有利。图中各点按箱内实际平均车数定位，开放末箱压缩了稀疏长尾，斜率仍使用全部原值 [C35][C36][C39][C40]。')
rows=[]
for k,name in sets.items():
    for j,r in enumerate(A['radii']):
        rows.append([name,r,'–'.join(map(str,A[k]['range'][j]))]+[est(A[k]['window']['slopes'][j],i,3) for i in range(4)]+[est(A[k]['day']['slopes'][j],-1,3) if k=='dev' else '—'])
table(['集合','半径 m','K 范围']+seeds+['合并整日'],rows)
p(f'在 30 米内，中间档减两端均值这一预设对比，开发为 {est(de["hump"])} mm，WOMD 为 **{est(wo["hump"])} mm**。WOMD 存在中间档相对抬高的探索性信号。这个三档对比无法证明连续曲线呈固定形状，开发也未分辨出同样的起伏 [C31][C36]。')
rows=[]
for k,name in sets.items():
    for a in A[k]['window']['groups']:
        label={'original':'原切点','lower':'较低','higher':'较高','thirds':'三分位'}[a['name']]
        rows.append([name,a['radius'],label,' / '.join(map(str,a['starts'])),' / '.join(map(str,a['n'])),vals([t['point'][-1] for t in a['bins']]),est(a['high_low'])])
table(['集合','米','规则','中/高起点','低/中/高 n','低/中/高 E','高减低 [95%]'],rows)
p('三分位使用各集合各半径按秩取值，平手不拆分，所以窗数不严格相等。开发 30 米的三分位和原切点重合，另两套固定切点提供不同划分。WOMD 在 15 米沿用原切点时高档稀少，高减低区间落在负侧，改用同半径三分位后点值换号。多个半径的合并斜率区间均含零，原切点的局部结果不构成稳定方向 [C36]。')
p('## 7　现有样本能看见多大差异？')
p('以双侧 5% 一类错误率、80% 功效、加性位置变化和正态近似，最小可检差 MDE ≈ 2.802 × SE。等窗 SE = √(s²高/n高 + s²低/n低)，合并 s 取同窗三种子均值的样本标准差。整日对照的 SE 取配对重抽差的标准差。量级对照采用同权重全体 E，另列原主表 E。MDE 针对高减低，不直接衡量简单档符号的检验能力 [C31][C35][C36]。')
rows=[]
for k,name in sets.items():
    for method in (['window','day'] if k=='dev' else ['window']):
        a=A[k][method];b=a['groups'][0]
        for i,seed in enumerate(seeds):
            mde=b['mde'][i]
            rows.append([name+('·窗 ' if method=='window' else '·整日 ')+seed,F(R[k]['means'][3][i]),est(a['main'],i),est(b['high_low'],i),f"{b['se'][i]:.2f}",f"{mde:.2f}",f"{mde/abs(a['main']['point'][i]):.1f}×"])
table(['集合 / 种子','原主表 E','全体等窗 E [95%]','高减低 [95%]','SE','MDE','MDE / 全体绝对值'],rows)
p(f'开发与 WOMD 的合并等窗最小可检差约为 **{de["mde"][-1]:.2f} 和 {wo["mde"][-1]:.2f} mm**，都大于各自的总体选择收益。即使真实密度差和总体收益一样大，当前设计也很可能看不清。整日重抽保留相关性，区间未必更宽，且开发只有 40 个车辆日。样本内离散度估计和偏态尾部也会影响功效近似 [C01][C36]。')
p('回答跨训练重复的方向，优先增加独立训练种子。要在固定模型下分辨小差异，需要更多独立车辆日和场景，不能把同一天的窗口数直接当独立样本量。若科学问题是交互而非车流密度，应另行预定输入侧交互指标。这里没有扩大实验范围。')
p('## 8　留出状态与可复核材料')
p('**留出分组未执行。** 已有速度和难度汇总不能还原逐窗配对。拟议方案是在多对象获准的同一次处理中，主表优先，按输入预先分组，在内存聚合单次 S 与 N6。计次 A 已签，分组披露方案尚待决定。还需扩签用途与登记、核对小格及可反推风险、正式身份和隔离依赖、外置计次与日志、独立终审及按摘要放行。CL1264 交付止于离线衔接。此次未接触留出输入、真值或运行入口，新增诊断不会自动转入留出 [C24][C26][C27][C28][C29]。')
p('所有结果均为事后探索。主快照在新分析前固定，追加快照是在已知主分析的斜率与端点差、尚未计算新诊断时固定。两次文档检查退件保留，原因分别为声明类型与来源标记、零值定义缺标记。未改动检查或已冻结文件，未读取新真值、调用模型或使用 GPU [C31][C32][C41][C42][C43][C44]。')
p('路径及 SHA-256 见 [SOURCES.txt](SOURCES.txt)。其中 PC 根目录为 D:\\Codex\\2026-10-23\\task-5。开发原文件是 CL259 三份 PER_WINDOW 表，车辆数和车速来自 9008。其他半径按同批历史对象锚点计数，逐窗核回原 K。WOMD 用 241 原 ARM_GAINS、正式次序、普查距离和历史特征。速度文件与摘要如下 [C14][C20][C30][C33][C35][C37][C45]。')
p('速度文件为 /mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/FEATURES_WOMD_HISTORY.csv，SHA-256 与原脚本绑定，详见 extra.py 中对 hist 的摘要核验 [C14][C37]。')
p(f'分析环境为本机 Python 3.12.14 / NumPy {R["numpy"][0]}，241 Python {A["WOMD"]["python"]} / NumPy {R["numpy"][1]}。图用本机 Python 3.9.13 / Matplotlib 3.9.4。原机日志编号依次为 {R["log"]}、{A["log"]}、{B["log"]}。WOMD 完整逐场景表没有外传。报告按此次要求导出前 20 的序号和差值，不含真实轨迹 [C33][C34][C35][C36][C37][C38][C39]。')
p('复现时在 T5 下另建空目录，放入脚本、SOURCES.txt、两份生效快照、各自的 CLAIMS 回执及两份退件回执。把原 RESULTS.json 另存为父目录的 scene_complexity_archive/RESULTS.json。用原环境在 T5 运行下列命令。前三个分析脚本连接原机。重跑会产生新的日志编号。追加诊断绑定原版 RESULTS.json 的完整字节，所以分目录保留原件，并在数值一致后用原件复核追加诊断。不要替换旧结果或已冻结文件 [C33][C35][C37][C39][C46]。')
p('~~~powershell\n$py = "$env:USERPROFILE\\.cache\\codex-runtimes\\codex-primary-runtime\\dependencies\\python\\python.exe"\nSet-Location .\\scene_complexity_repro\n& $py -B replay.py\nif ($LASTEXITCODE) { throw "replay" }\n& $py -B analyze.py\nif ($LASTEXITCODE) { throw "analysis" }\nNew-Item -ItemType Directory -Path ..\\scene_complexity_extra_repro -ErrorAction Stop\nCopy-Item replay.py,extra.py,SOURCES.txt,METHODS_LOCK_r4.md,CLAIMS_METHODS_LOCK_r4.txt,EXTRA_LOCK.md,CLAIMS_EXTRA_LOCK.txt -Destination ..\\scene_complexity_extra_repro\nCopy-Item ..\\scene_complexity_archive\\RESULTS.json ..\\scene_complexity_extra_repro\n& $py -B -c "import json; a,b=[json.load(open(f)) for f in [\x27RESULTS.json\x27,\x27../scene_complexity_extra_repro/RESULTS.json\x27]]; assert all(a[k]==b[k] for k in [\x27dev\x27,\x27WOMD\x27])"\nif ($LASTEXITCODE) { throw "numeric mismatch" }\n& $py -B ..\\scene_complexity_extra_repro\\extra.py\nif ($LASTEXITCODE) { throw "diagnostics" }\nCopy-Item ..\\scene_complexity_extra_repro\\EXTRA.json .\\EXTRA.json\npython -B plot.py\nif ($LASTEXITCODE) { throw "plot" }\n& $py -B report.py\n~~~')
p('### 审查记录与证据索引')
p('SUPERSEDED-OK ssh_log.py 初交时检查提示同目录有更新的 ssh_log_cl447_s15.py。本次运行核验并调用了清单第 30 项 ssh_log.py，保留实际执行版本的证据 [C30][C33][C45]。')
p('SUPERSEDED-OK CLAIMS_METHODS_LOCK.txt 保留首稿退件证据 [C41]。')
p('SUPERSEDED-OK CLAIMS_METHODS_LOCK_r3.txt 保留补充零值标记前的退件证据 [C42]。')
p('Tier 1 - Exploratory estimates can be recovered from the same stored scores.\nAction: none\n\nresearch-core · research-analysis · v6 [C91][C92]。')
refs=[]
for i,s in enumerate((D/'SOURCES.txt').read_text().splitlines()[1:31],1):
    h,f=s.split('  ',1)
    if i in [1,2,3,5,6,8,11,14,20,22,24,26,27,28,29,30]:refs.append(f'C{i:02} | sha | T5\\{f} | {h}')
for i,f in enumerate(['METHODS_LOCK_r4.md','EXTRA_LOCK.md','replay.py','REPLAY.json','analyze.py','RESULTS.json','extra.py','EXTRA.json','plot.py','curve.png','CLAIMS_METHODS_LOCK.txt','CLAIMS_METHODS_LOCK_r3.txt','CLAIMS_METHODS_LOCK_r4.txt','CLAIMS_EXTRA_LOCK.txt','SOURCES.txt','report.py'],31):
    if (D/f).exists():refs.append(f'C{i:02} | sha | T5\\{D.name}\\{f} | {digest(f)}')
refs.extend(x for x in (D/'EXTRA_LOCK.md').read_text('utf8').splitlines() if x.startswith(('C91 |','C92 |')))
tick=chr(96)*3
lines.extend([tick+'claims',*refs,tick])
with (D/'REPORT.md').open('x',encoding='utf8',newline='\n') as f:f.write('\n'.join(lines)+'\n')
