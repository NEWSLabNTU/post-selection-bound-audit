import os, sys, json, shutil, hashlib, difflib
from pathlib import Path
sys.dont_write_bytecode = True
ROOT = Path(r'C:\Users\12254\Documents\Codex\2026-10-14\zhe-g\outputs\matching_subset_v1')
OLD = Path(r'C:\Users\12254\Documents\Codex\2026-10-07\referenced-chatgpt-conversation-this-is-an-4\outputs\matching_precount_v1\server')
SRC = Path(r'C:\Users\12254\Downloads\第八版组合对照注册：本场景候选与外来供体（草案）.md')
assert not ROOT.exists(), 'New output directory already exists'
for p in [ROOT/'server'/'code', ROOT/'server'/'reference', ROOT/'server'/'protocol', ROOT/'server'/'work', ROOT/'server'/'tables', ROOT/'server'/'logs', ROOT/'server'/'snapshots', ROOT/'server'/'env']:
    p.mkdir(parents=True, exist_ok=True)
orig = SRC.read_bytes()
(ROOT/'server'/'protocol'/'registration_v8_original.md').write_bytes(orig)
text = orig.decode('utf-8-sig').replace('\r\n','\n')
def replace(a,b):
    global text
    assert text.count(a)==1, ('Replacement mismatch',a[:80],text.count(a))
    text=text.replace(a,b)
def section(name, next_name, body):
    global text
    a=text.index(name); b=text.index(next_name,a)
    text=text[:a]+name+'\n\n'+body.strip()+'\n\n'+text[b:]
start=text.index('状态：'); end=text.index('\n\n## 一',start)
text=text[:start]+'''状态：第九版，2026-10-14。按用户授权改为固定 (ℓ=3 m, s=1/2, u=3) 下严格匹配子集的描述性开发评估。原第八版正文的状态行仍写第七版，本版统一纠正；原件、哈希和差异保留。matching_precount_v1 已在 F 按原规则停止：SF/WF 各 27 档、共 54 档均未达到原候选覆盖 50%，不得改写为原注册通过。本设置是在查看只含输入特征与计数的阶梯后固定，两个模型均使用同一设置；并非原 ℓ→s→u 规则选出。卡尺、自然性筛查、尺度、时间、排序与分层平衡原判据不变；R1/R2 不采用。当前仅授权 CPU 完整标量重判、主/互换 G 表生成与核验，不授权任何模型前向、收益分析、封存集访问或另一个设置。CPU 规则在执行前锁定并记录 SHA256；G 表执行方自行核对后封存，前向协议与分析代码仍须另行完备及冻结。'''+text[end:]
replace('本注册只覆盖 Q1 中的场景错配供体部分：在匹配条件与相同搜索预算下，固定同一换出者，本场景截断外候选换入后的事后收益，是否大于匹配的外来供体。','本注册只覆盖 Q1 中的场景错配供体部分：在冻结供体库、固定匹配算法和相同搜索预算下，描述成功配对窗口与动作中真实侧和供体侧的事后收益差与比值。严格匹配子集是有限供体库和算法下的操作定义，不等同于总体的共同支持或可因果识别的人群。')
replace('它是 Q1 的开发集预登记核心评估之一，不是独立确认；','它是 Q1 的描述性开发评估；设置在输入阶梯之后登记，不是原注册已通过，也不是独立确认；')
replace('沿用 H 的窗口、模型与工程规则','以 H 的原目标窗口为输入白名单，收益评估只限本次匹配子集；沿用 H 的模型与工程规则')
a=text.index('   - 选择：按第四节第 4 条的次序'); b=text.index('\n   - 推断：',a)
text=text[:a]+'''   - 固定设置：SF/WF 均取 ℓ=3 m、s=1/2、u=3，不重新选择设置。原阶梯、原覆盖与平衡判定完整保留为历史。主分析仍须满足原全部平衡要求及 G_c≥20；候选/窗口覆盖仅描述和限制外推，不把原 50%/70% 改成更低的通过线。互换分析的覆盖、平衡与组数仅描述。G_c≥20 只是计算支持下限，不代表精度足够。两个模型使用同一设置不代表目标/匹配窗口相同，另报交集与差集。'''+text[b:]
replace('按规则选中的拆分表与供体表经人工核对后冻结。','本次固定设置的拆分表、供体表、sidecar 与配对表经全量重判及执行方自行核对后封存。')
replace('u 按第四节第 4 条的固定阶梯确定。','本次固定 u=3；报告组内轨迹复用次数分布和跨目标组复用，不把重复供体当独立样本。')
a=text.index('   - 阶梯与选择次序：'); b=text.index('\n   - 缓存：',a)
text=text[:a]+'''   - 固定设置与历史：本次仅 (3 m, 1/2, 3)，不重新运行阶梯。原 27 档×2 模型和 ℓ→s→u 次序原样保留在 matching_precount_v1；原规则取消覆盖门槛会选 (2, 2/3, 1)，本次未采用。固定当前档是查看输入阶梯后作出的设计修订：两个模型原平衡合格设置中该档的候选覆盖均最高。不得据任何收益再换设置。
   - 完整重判：复用缓存前逐一重判主分析 T 及互换目标 D 中全部合法候选（含原自然性筛查失败者），核对原始输入、标识、特征和筛查；对全部同城同类型供体库实例逐对标量判定卡尺、两项时间、严格名次、欧氏距离与目标场景筛查。缓存+过滤的合格集合及数值、独立标量贪心分配、轨迹组内 u=3 和同窗唯一性都必须一致；任一不符停止，不生成可用 G 表。
   - 本次不修改固定条件，所以允许读取旧缓存；任何固定条件变化必须重建，不能沿用此结论。'''+text[b:]
replace('卡尺（草案）：','卡尺（原值保留）：')
replace('末帧位置的欧氏距离 E ≤ ℓ（ℓ 按第 4 条的阶梯取 2、3、4 m）','末帧位置的欧氏距离 E ≤ 3 m（旧阶梯 2、3、4 m 原样保留，不再选择）')
replace('判据（草案）：','判据（原值保留）：')
a=text.index('2. 覆盖下限（每个模型分别判定，草案）：'); b=text.index('\n3. 分组覆盖：',a)
text=text[:a]+'''2. 原覆盖失败记录：原规则要求主分析候选覆盖≥50%、窗口覆盖≥70%，两模型各27档均未整体通过，F停止有效。当前主设置 SF 匹配1,581/4,258（约37.13%）、合格窗口195/236、G_c=27；WF匹配1,516/4,056（约37.38%）、合格窗口192/233、G_c=25。这些须由本轮复现，不作为放宽后的“覆盖通过”。当前覆盖只描述，适用对象收窄到具体匹配窗口与动作，不外推完整H。原平衡三处≤0.1及主G_c≥20仍是CPU表生成检查；不足时停止，不改判据。互换只描述。'''+text[b:]
replace('少组或不均衡（草案）：G\\_c < 20、G\\_eff < 10 或最大占比 > 20% 的格，区间只作描述，不写方向结论。','支持诊断：报告 G\\_c、G\\_eff、最大组占比；原参考线 20、10、20% 保留。全部格子的区间均只作描述，不论是否过线都不作确认性方向或等效结论。')
replace('主区间给出方向、而任一敏感性区间包含参照值时，写作“方向对推断方法敏感”，不作为确定结论。','并列报告区间数值与参照值位置；区间差异只作推断敏感性描述，不作为确定方向或等效的判定。')
replace('“上尾更长”只能由这两项主统计支持（第八节）。','本版仅报告这两项差与区间，不使用“上尾更长”的确认性表述。')
replace('本注册不做样本量规划；最小有意义差异（等效范围）与精度要求随整篇评估方案登记。登记之前，区间包含参照值时只能写“未发现差异”或“未能判定”。','本次描述性开发评估不承诺确认性精度；最小有意义差异（等效范围）与精度要求随整篇评估方案另行登记。本版不作等效、无额外价值、整体高于/低于的确认性判断。')
add='''
10. 可选输入/结果诊断的边界：本轮CPU仅报告匹配距离与子集特征；不读取收益。后续可预先登记 Δ(o,i) 与 E/δ 的描述关系，按依赖组处理相关性，方法与权重在前向前锁定；无趋势只写未发现距离相关变化，不能排除残余失配，有趋势不作距离归因，不据结果重选截点。子集与完整候选的真实侧headroom比较只能在表封存后另行登记并执行，同一窗口、搜索次数与加权；优先用同路径新真实侧与旧存盘一致性证据，批组成差异必须说明。当前不执行这些收益分析。
'''
pos=text.index('\n第 5 条敏感性'); text=text[:pos]+add+text[pos:]
a=text.index('1. 冻结次序（都在任何前向之前）：'); b=text.index('\n2. 核验项：',a)
text=text[:a]+'''1. 当前CPU次序：先核验旧代码、输入清单、缓存、尺度与阈值哈希并保存前快照；A–E及54档阶梯不重做；固定(3,1/2,3)，完整标量重判并复现分配、原9分量平衡与主计数；生成主/互换G及输入诊断；独立核对所有G记录与张量构造（CPU），记录哈希并自行审阅；后快照、回拷与SHA256核验。当前所有模型前向均为0。正式前向之前仍须完备分析代码、人工测试与冻结，以及自助抽样表。'''+text[b:]
section('## 八、报告与解读','## 九、范围外事项与披露','''1. 所有模型/指标/加权/搜索次数/分组完整报告，不挑有利格；同时给两侧收益量、差额、比值、分子分母、计数和描述区间。
2. 全部结果以本供体库、本设置、具体匹配窗口与动作子集为条件；区间相对0/1位置可列数值，但不据此写确认性的“整体高于/低于”“等效”“没有额外价值”。区间宽、零分母或支持有限如实写未能判定。
3. 数值接近仅描述估计接近，不宣布等效；真实侧估计较大也只描述该子集在这些匹配条件下的差异，不解释为真实交互信息、可学收益或组成改变的归因。距离诊断无趋势不能排除残余失配。
4. 原阶梯覆盖失败、事后依据输入阶梯固定设置、卡尺经验性、弱几何筛查、自行车零匹配和城市/行人覆盖都必须披露。3m不保证同车道，多项P95联合筛查不等于恰好排除5%。
5. 与H并列而不直接外推或合并，不改变A未过门槛；公开数据/公开模型与决策时兑现仍是整篇方案的独立证据要求，封存集关闭。''')
pos=text.index('\n4. 局限：',text.index('## 九'))
text=text[:pos]+'''
   - 本次修订：在原54档覆盖失败后，仅查看输入计数与平衡，固定(3,1/2,3)，改为描述性匹配子集；保留原所有判据，R1/R2撤回，原版原表原代码原样保存，附差异与新旧哈希。
   - matching_precount_v1 已披露偏离：发现时间戳结构时打印了首窗口评价时段前3个时间戳（无位置/收益）；锚点实际取 window_time_checks.csv.anchor_us 并核对plan.queue；SF目标native无dist2/original_indices而从pools读取这两成员；缓存标量核对后补且只抽查1600候选；约1秒快照比对进程未登记PID。本次明确锚点来源、对全部目标候选完整重判、执行进程统一run.sh登记，不能抹去旧偏离。
'''+text[pos:]
section('## 十、待定取值','', '') if False else None
a=text.index('## 十、待定取值')
text=text[:a]+'''## 十、本次CPU锁定与后续边界

1. 本次固定：ℓ=3m、s=1/2、u=3，两模型共用；同城、类型精确匹配，recording等权；其余六卡尺、两项5ms、严格名次、重叠及车道P95筛查、9维尺度/距离、SHA256顺序与全部原平衡判据不变。主Gc≥20保留。
2. 尺度与阈值复用 scales_thresholds.json，SHA256 1d22f453f8e04a01d91d2e27aac4a1acf67dc5fb97d52860a8ff1aabbd9d7d2a；列规则 v2 SHA256 ed3951c17ed4afe5835eb43ed1007259f9c652a638afdc467fb433832b58a8f6。
3. 主/互换G均生成，互换仍是描述性稳健性准备，不能把供体来源变异视为已被区间覆盖。CPU阶段不读取J、ADE、gains、未来位置或H收益。
4. 用户授权执行方完成本版和CPU提示词、自检后直接在48329执行，无需另一次用户过目。该授权只覆盖CPU重判/G/核验/回拷；不延伸为正式前向、Q2、Q3、下载数据、开封或实例模式切换。
5. 表生成后逐项自行核对，哈希封存；前向协议具体计数依据本次G更新，分析代码/测试/自助表另行完成后才可启动正式前向。
'''
new=ROOT/'server'/'protocol'/'registration_v9_subset.md'
new.write_text(text,encoding='utf-8',newline='\n')
diff=''.join(difflib.unified_diff(orig.decode('utf-8-sig').replace('\r\n','\n').splitlines(True),text.splitlines(True),fromfile=SRC.name,tofile=new.name))
(ROOT/'server'/'protocol'/'registration_v8_to_v9.diff').write_text(diff,encoding='utf-8',newline='\n')
files=['common.py','sD_features.py','sF_precount.py','sF_verify.py','snapshot.py']
copied=[]
for name in files:
    src=OLD/'code'/name; dst=ROOT/'server'/'reference'/name
    shutil.copyfile(src,dst)
    h=hashlib.sha256(src.read_bytes()).hexdigest()
    assert hashlib.sha256(dst.read_bytes()).hexdigest()==h
    copied.append(dict(original=str(src),server_original='/root/autodl-tmp/matching_precount_v1/code/'+name,copy='reference/'+name,sha256=h))
(ROOT/'server'/'protocol'/'reference_copies.json').write_text(json.dumps(copied,indent=2),encoding='utf-8')
shutil.copyfile(OLD/'column_value_rules_v2.md',ROOT/'server'/'protocol'/'column_value_rules_v2.md')
shutil.copyfile(Path(r'C:\Users\12254\Downloads\matching_precount_v1_prompt_r3.txt'),ROOT/'server'/'protocol'/'matching_precount_v1_prompt_r3_original.txt')
print(ROOT)
print('REG_V8',hashlib.sha256(orig).hexdigest())
print('REG_V9',hashlib.sha256(new.read_bytes()).hexdigest())
