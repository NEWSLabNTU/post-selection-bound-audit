"""The table of stops for the delivery in short form: one row per rule whose firing depends on data, in the order of the run.
Usage: short47.py <rows folder> <FIX.json> <code folder> <out.md>
Places come from the readers' rows (every machine line lies in one of them); wording, source, way out, state and what was looked at are mine.
A row: ids | what it asks | source | way | main result | depends on | can it be looked at without labels; what came out"""
import json
import sys
from collections import OrderedDict
from pathlib import Path

rows, fix, code, out = map(Path, sys.argv[1:])
E = {e['id']: e for k in 'ABCDEF' for e in json.loads((rows / (k + '.json')).read_text('utf-8'))}
F = json.loads(fix.read_text('utf-8'))
for i, v in F['set'].items():
    E[i].update(v)
E.update({e['id']: e for e in F['add']})
CT = 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md'
AW = 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md'
RG = 'cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md'
LK = 'cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md'
PS = 'first_read_s_donor/code/projection_sign/governing/projection_sign/IMPLEMENTATION_SPEC_v1.md'
PA = 'first_read_s_donor/code/projection_sign/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md'
SRC = {                                                    # word -> shown, file, text of its line
    '合同绑定': ('合同', CT, 'Bind model, seed, window, SDC, raw20 pose and ordered physical action'),
    '合同名单': ('合同', CT, 'use the accepted K31 roster and ruled outside ties'),
    '合同三十帧': ('合同（筛窗，不是停）', CT, 'later apply the registered 30-valid-frame rule'),
    '附录人数': ('附录 W（人数是读后才定的量）', AW, 'the final eligible scene count is a later authorized output'),
    '附录顺序': ('附录 W', AW, 'WOMD order comparison:** incorporate'),
    '附录旧项': ('附录 W', AW, 'Carry input/identity checks, native-versus-constant-velocity usability'),
    '附录轨迹': ('附录 W', AW, 'full-64 probability Top-1 uses the signed lowest-raw-ID tie rule'),
    '附录安慰剂': ('附录 W', AW, 'Carry donor/sign/rotation placebo constructions'),
    '附录可用': ('附录 W', AW, 'inherited 95% upper bound strictly below zero required for usability'),
    '附录分折': ('附录 W', AW, 'empty P10 and P3 is failure, not zero correction'),
    '附录训练表': ('附录 W', AW, 'A required training bin with fewer than five records or nonfinite values'),
    '附录各臂': ('附录 W', AW, 'Carry N6/S(F0), CG/C, N1–N5, S_donor, M1/M2/N6-1se'),
    '附录差': ('附录 W', AW, 'Define Delta_MTR_W = 0.01 times'),
    '附录长向': ('附录 W', AW, 'Item 12b: full-distribution longitudinal bias'),
    '合同一倍误差': ('合同（只停这一臂）', CT, 'n<2 stops'),
    '合同恒等': ('合同', CT, 'W1=W4+W2 for paired point estimates'),
    '合同重抽': ('合同', CT, 'PCG64 seed 20261115'),
    '合同零分母': ('合同（写明记空，不是停）', CT, 'zero denominator NA'),
    '合同可用': ('合同', CT, 'the directional gate requires the upper endpoint'),
    '锁容差': ('解锁文件', LK, '第一格对每个量按它存的单位生效'),
    '锁特征': ('解锁文件', LK, '第二格 1e-10 管特征'),
    '锁逐位': ('解锁文件', LK, '两套拟合之间是逐位比的，不走容差'),
    '锁丢失': ('解锁文件', LK, '超了容差，那一颗的读取多半就丢了'),
    '锁场景': ('解锁文件', LK, '或有一窗对不上，程序只给 end'),
    '锁资格': ('解锁文件', LK, '“未来三十帧都有效”的回执'),
    '锁谁回': ('解锁文件', LK, 'accept 和 end 只由负责人回'),
    '锁一次': ('解锁文件', LK, '每颗读一次评测标签'),
    '锁先后': ('解锁文件', LK, '有一项不过就停下报负责人'),
    '锁标注': ('解锁文件', LK, '匀速对照取最近一对相邻有效帧；没有标注的窗不出标签行'),
    '登记供体': ('登记页', RG, 'the analysis fails for that seed if they differ'),
    '登记余项': ('登记页', RG, 'g − B ≤ D ≤ g'),
    '登记投影失败': ('登记页（写明不停别的量）', RG, "A failure of this computation does not stop the host's registered endpoints"),
    '登记终点失败': ('登记页（写明不改别的产物）', RG, 'A failure of this computation changes no other product'),
    '登记名单': ('登记页', RG, 'One ordered roster is required'),
    '登记终点': ('登记页', RG, 'with the S(F0) already selected on ADE'),
    '规格余项': ('投影规格', PS, '128 × float64'),
    '规格一毫米': ('投影规格', PS, '都必须严格满足'),
}
A, B, C, D = '没封存；依赖', '没封存；**不依赖**', '已封存；不依赖', '主表没写；依赖'
G, H = '主表没写；**不依赖**', '主表已写；不依赖'
L, K, M = '标签', '账本', '两样'
T = OrderedDict()
T['一、扫标签和标注（每颗开标签后的第一段）'] = [
    ('B-03', '自车第 20 帧的状态、各槽位对象过去 21 帧的有效位，要与模型吃进去的逐位相同；过去的位置和朝向相差不超过 1e-4', '合同绑定 自设', '甲', A, M, '部分。要开场景文件才看得到，只在自造的场景文件上走过'),
    ('B-04', '场景至少 51 个时刻，过去各帧的时刻与模型吃进去的逐位相同', '自设', '甲', A, M, '同上'),
    ('B-05', '场景里**每一条**轨迹都至少 81 帧，用不到的轨迹短了也拒', '自设', '甲', A, M, '同上'),
    ('B-06', '场景名、自车名与名册一致；未来三十帧的有效标志只能是 0 或 1', '合同绑定 自设', '甲', A, M, '名字与绑定表的一半开标签前已核；其余同上'),
    ('B-01', '自车未来三十帧全部有效，坐标是有限数', '合同三十帧 附录人数 锁资格', '甲', A, L, '不能。旁证：Wayformer 首读 06 的资格回执在，窗数 5,858，它的程序也要求每窗三十帧都有效'),
    ('B-07', '场景文件、标注文件解不开，缺栏，形状不合，都算拒绝', '自设', '甲（标注：乙）', A, L, '部分。开标签前同一段程序解过绑定表和解码程序；场景内容只能开了才知道'),
    ('B-12', '每个文件的摘要等于钉住的摘要', '锁场景', '甲（账本、标注：乙）', A, M, '账本、名册能，三颗全部算过，一致。场景和标注文件开标签前只看在不在，摘要是绑定表里 Wayformer 首读用的那一份'),
    ('B-02', '5,858 窗要一窗不拒；有一窗被上面各条拒了，扫完以后整颗停', '自设 锁场景', '甲', A, M, '不能，它只汇总上面各条'),
    ('A-01', '标签源按名单次序交出每一窗，不多不少，三十帧有限', '锁资格', '甲', A, L, '构：标签源自己先查过同一条'),
    ('G-07', '扫完以后算“最大差”的整数，差不是有限数就出错', '自设', '乙', A, L, '构：有一窗不是有限数，扫描已先拒'),
]
T['二、读标注（主结果用不着，却排在它前面）'] = [
    ('B-08', '标注文件要能一条条拆开，没有残尾，每条带场景名', '自设 锁标注', '乙', B, L, '部分。文件摘要由放行件钉住，与 Wayformer 首读用的是同一份；内容只能开了才知道'),
    ('A-02 G-08', '标注交回的只能是名单里的窗，选中的对象是文字编号', '自设', '乙', B, L, '构：同一个程序交出时已转成这个样子。造'),
    ('C-09', '一窗有没有标注，标签源说的与手里拿到的一致', '自设', '乙', B, L, '构：两个量由同一个字典造出。真、造'),
]
T['三、读 F 账本、名册和历史'] = [
    ('B-15 B-16', '分片解得开；是这一窗、这一颗、这个检查点、这种打包方式的那一片', '合同绑定', '乙', A, K, '能。三颗 F、C 全部走过，没停'),
    ('B-17', '动作单和换完后的对象名单，按槽位和候选的次序一条不差；对象不重名', '合同名单', '乙', A, K, '同上'),
    ('B-18', '64 条预测有限，概率和为 1，留下的六条编号不重、与存的轨迹逐位相同', '附录轨迹', '乙', A, K, '同上。六条里有两条轨迹相同不拒，只要编号不同'),
    ('B-19', '存下的最高概率那一条，是 64 条里概率最大的第一条', '附录轨迹', '乙', A, K, '同上。概率并列取编号最小，与登记一致'),
    ('B-26 E-10', '窗数、动作数、顺序条数正好等于放行件里的数', '自设', '乙', A, K, '同上'),
    ('C-23 E-11', '第几窗就是名单的第几窗；自车位置、替换个数、总窗数对得上', '自设', '乙', A, K, '真、造'),
    ('C-24 C-25', '拟合前把账本各项再核一遍；32 个位置自车在前、连续、编号不重', '附录轨迹 自设', '乙', A, K, '真、造'),
    ('C-26', '有外侧对象的窗，31 个在内对象各至少一帧有效历史；36 个特征都有限', '自设', '乙', A, K, '真、造'),
    ('C-27 E-05', '匀速对照的轨迹有限；没有就记空，不停', '附录可用', '乙', '没封存；依赖（可用性检查用它）', K, '真、造。`staged_r11.py:68` 在 C 段也用，那里只停 C'),
    ('E-12 E-09 C-28 C-29', '真值、误差、逐动作收益、平均收益都有限', '自设', '乙', A, M, '构：预测和真值都先查过有限。真、造'),
]
T['四、读顺序对照，做第 1 至 8 项存档（主结果用不着，却在它封存以前）'] = [
    ('B-20 B-23', '顺序对照的分片与同一窗的 F 配对，每个邻居正好一条', '附录顺序', '乙', B, K, '能。三颗的 O、O_CERT 全部走过，没停'),
    ('B-24 B-25', '顺序对照的预测有限，概率和为 1，最高概率取第一条', '附录顺序', '乙', B, K, '同上'),
    ('C-07 E-08', '每个邻居有一条三十帧有限的顺序对照', '附录顺序', '乙', B, K, '真、造'),
    ('C-08', '边界替换在菜单里正好对应一个动作', '附录旧项', '乙', B, K, '真、造。几个外侧对象等距时取账本里最前的一个，不影响停不停'),
    ('C-02', '外侧对象满 32 个的窗，“随机抽 32 个的最好收益”两种写法相差不超过 1e-9 毫米（裸 `assert`）', '自设', '乙', B, L, '构：两边是同一串随机数、同一百次平均。真、造'),
    ('G-05 G-06', '名册缺栏、菜单长度不合，存档这一步会出错', '自设', '乙', B, K, '能。名册的栏目和取值开标签前逐窗查过；标注那几行只在有标注的窗才走到，读的是同一份名册。造'),
]
T['五、拟合和两套比对（F_product 封存以前）'] = [
    ('C-21', '场景不重复，五折都有窗，抽样表大小对得上', '附录分折', '乙', A, K, '真、造'),
    ('C-22', '两万次场景重抽正好是登记的随机流', '合同重抽', '乙', A, K, '真、造'),
    ('C-19 G-04', '每种折外组合下，每窗都查得到 C-eval 校正；十分位层空了用三档，两层都空就停', '附录分折', '乙', A, K, '真、造'),
    ('C-17', '第二套把 F 账本再打开一遍，次序、菜单、最高概率路径、速度与第一遍一致', '自设', '乙', A, K, '真、造'),
    ('B-21', '第二套特征算得出来，18 个数都有限', '自设', '乙', A, K, '真、造'),
    ('C-16', '两套特征相差不超过 1e-10，用的真值逐位相同', '锁特征', '乙', A, K, '真（三颗最大差 2.8e-14）、造'),
    ('G-01', '求残差主方向的奇异值分解不收敛，两套各一处', '自设', '乙', A, L, '构：输入有限、不空，实际不会遇到。真、造'),
    ('G-02', '岭回归的方程解不出，两套各一处', '自设', '乙', A, K, '构：矩阵加了至少 0.1 的对角项，正定；矩阵只由特征定。真、造'),
    ('**C-12**', '**两套拟合的出手标志、选中的参数和门槛格、S 选中的替换，逐位相同**', '锁逐位', '乙', A, L, '**不能排除**，见第二节第 4 条。真、造都没有不等'),
    ('C-13', '两套的门槛、逐窗 C、W4、W1、W2，相差不超过 1e-7', '锁容差 锁丢失', '乙', A, L, '部分。真（三颗最大差 1.5e-11）、造'),
    ('D-03', '两套的八列逐窗相差不超过 1e-7，其中三列比的是两项之和或差', '锁丢失', '乙', A, L, '同上'),
    ('C-15 D-02', '八列之间的加减关系逐窗成立，相差不超过 1e-7', '合同恒等', '乙', A, L, '构：同一批数相减，只有末位差。真、造'),
    ('D-01', '八列用到的向量窗数齐、都有限', '自设', '乙', A, L, '构：前面查过。真、造'),
    ('E-14', '日志里 S0 的误差与另一处单算的逐位相同', '自设', '乙', A, L, '构：同一串运算。真、造'),
    ('E-13', '这一整段里任何一处出错，原样往上抛（出口，自己不是规则）', '自设', '乙', A, M, '见各条'),
]
T['六、同一段里主结果用不着的'] = [
    ('**C-01**', '**第 12a 项的供体，第二套按真误差排名重抽，每窗每次都要一样**', '附录安慰剂', '乙', B, L, '构：两套的误差是同一串运算，并列都按编号排。真、造'),
    ('**D-16**', '**第 12a 项的分母每窗有限，分子不是无穷**', '附录安慰剂', '丙', B, L, '构：分母是不为负的最大收益，供体只取误差大于零的。真、造'),
    ('C-06', 'S_donor 的供体窗，第二套按速度重找，要一样', '附录各臂', '乙', B, K, '真、造。速度相同按编号排，两套一致'),
    ('C-03', '每个可换的窗，S0 最高概率那条要在它自己的六条里，否则 N4 没有基底', '附录各臂', '乙', B, K, '能。开标签前的那一遍已先问同一条，会在那里停。真'),
    ('G-03', 'N3、N4 和可加性检验的最小二乘不收敛', '附录各臂', '乙', B, K, '构：要分解的矩阵不含标签，真账本上同样的分解都做过。真、造'),
    ('C-04', 'N6-1se 算标准误，折外至少两个场景', '合同一倍误差', '乙', B, K, '能，每折一千多窗。真、造'),
    ('C-14', 'W3 两种写法逐窗相差不超过 1e-7 毫米', '锁容差 附录训练表', '乙', '没封存；只有 W3 和 B_minus_W3 两列靠它', L, '构：表已定，没有拟合。真、造'),
    ('C-20', '训练侧校正表要有九个递增的切点、十层，都有限', '附录训练表', '乙', '没封存；只有 W3 和 B_minus_W3 两列靠它', K, '能，表不含评测标签。真、造'),
    ('D-19 D-20 D-21', '出手窗份额的标志、个数、加减关系要吻合', '自设', '壬', '没封存；不依赖', L, '构。真、造'),
]
T['七、F_product 封存以后，同一颗的其余记录'] = [
    ('E-15', '各臂的出手标志齐；没有替换的窗不出手', '自设', '丁（合并不看它）', C, M, '构。真、造'),
    ('E-16', '抄给 F_decision 的投影，取绝对值要逐位等于 N6 比门槛的那个数', '自设', '丁（合并不看它）', '没封存；不依赖', M, '构：两边取自同一份缓存。造'),
    ('E-37 E-38 E-40 E-41', '投影：动作次序、供体个数（0 或 20）、各量有限', '规格余项 登记投影失败', '丁', '没封存或已封存；不依赖', M, '构。真、造'),
    ('**E-42**', '**投影：每个删除都有 g−B ≤ D ≤ g，只许差舍入**', '登记余项 规格余项', '丁', C, L, '构：对任何真值都成立，只看舍入。真、造'),
    ('**E-43**', '**投影：误差降低超过 1 毫米的删除，g 必须大于 0**', '规格一毫米', '丁', C, L, '构：上一条成立它就成立，而且上一条先查'),
    ('E-46', '12b：两种预测在 1、2、3 秒的纵向误差有限', '附录长向', '丁', '没封存；不依赖', M, '构。真、造'),
    ('E-49 E-50 E-52', '终点误差：第一行是 S0，都有限；S 出了手，号就在替换之内', '登记终点 登记终点失败', '丁', '没封存或已封存；不依赖', M, '构。真、造'),
    ('E-19', '补算一项旁支时重读 F 账本，每窗要与第一遍逐位相同', '自设', '丁', '已封存；若 F_product 也还没写成，它会一起被挡', K, '能，读的是同一份账本。这几行从没有走到过'),
]
T['八、C 账本那一段'] = [
    ('E-25 E-27', 'C 账本逐窗与 F 同窗、同菜单；S 选的号在 C 的菜单里', '自设', '戊', C, K, '真、造'),
    ('E-26 E-28 E-29', 'C 上用到的速度、修正、误差都有限', '自设', '戊', C, M, '构。真、造'),
]
T['九、这一颗的验收（check_records42.py，记录都已封存）'] = [
    ('F-07 F-20', '同一窗不出现两次；12b 各层的窗数加起来等于全部窗', '自设', '己', C, K, '能，分层只看历史。造'),
    ('F-12', '1 毫米以上的删除个数，投影记录与 F 日志数出来的一样', '自设', '己', C, L, '两处的平均误差末位可差。造的 60 万个收益里没有一个数错边；造'),
    ('F-13', '投影里没盖住的格子是有限数', '自设', '己', C, L, '构。造'),
    ('F-15', 'L、K、p 离一千次重抽的均值不超过一个标准差', '自设', '己', C, L, '统计上的粗界，不是登记的规则。造的重尾数据最多到 0.82 个；造'),
    ('F-25', '终点各项的重抽均值离点值不超过 0.2 个标准误，标准差在 0.8 到 1.2 倍之间', '自设', '己', C, L, '同上。造的数据最多 0.087；0.94 到 1.07 倍；造'),
    ('**F-27**', '**第 12a 项的六个比值，用到的窗多于四个就必须有值**', '合同零分母', '己', C, L, '**会误拒**：真收益的均值正好为 0 时程序不给值。25 窗的一种造数真值上遇到；要 5,858 窗每窗最大收益都正好是 0 才会发生'),
    ('F-28', '全表 79 个名字都在，窗数多于四的项各数有限', '自设', '己', C, M, '构：只有某一类窗一个都没有才缺名字。造'),
    ('F-39 F-40', '有可换对象的窗，预测残差长度大于 0，N6 的投影不正好是 0', '自设', '己', C, L, '真值是连续量，实际不会正好是 0。造'),
    ('F-45', '每一处的写法、种类、长度是 SHAPES42.txt 认得的；存成“失败”的分析也在这里拒', '自设', '己', C, L, '部分。随标签变的几种写法都在表里，是读代码核的。造'),
]
T['十、合并，主表写出以前'] = [
    ('B-28', '三份清单同一批窗、同一次序，总数等于登记的数', '登记名单', '庚', D, K, '能，每颗开标签前都读过。造'),
    ('B-29', '名册里对象的类型、有效帧数、距离填得合规', '自设', '庚', G, K, '同上'),
    ('D-07 D-08', '各颗的误差和各列的窗数齐、都有限', '附录差', '庚', D, L, '构：每颗封存前查过。造'),
    ('D-09', '定 A 到 E 时，点值、上下界、Delta 有限，Delta 大于 0', '附录差', '庚', D, L, '构。造'),
    ('E-32', '两处算的过门槛种子、Delta、m 逐位相同', '自设', '庚', D, L, '构：同一串运算。造'),
    ('D-05', '八列的点值和上下界，用第二套拟合、另一种写法重算，相差不超过 1e-7', '自设', '庚', D, L, '构：逐窗已查过不超过 1e-7。造'),
    ('**D-11 D-12 D-15**', '**补充表的四个非负总量：逐窗 W1 减 W4 等于 W2，各均值等于主表的点值，四个量不为负**', '自设', '庚', G, L, '构：都是同一批数的加减关系，只有末位差。造'),
    ('D-22', '各颗的 D_A、T_off 与主表点值、补充表总量相容', '自设', '壬，合并验收拒', '主表没写；接住，主表照写', L, '构。造'),
    ('E-36', 'C 上 W1 等于 W4 加 W2，相差不超过 1e-7', '合同恒等', '壬，合并验收拒', '主表没写；接住，主表照写', L, '构。造'),
]
T['十一、合并，主表写出以后'] = [
    ('D-30', '补充表各列的加减关系成立到 1e-9 毫米，该非负的不为负', '自设', '辛（补充表整张没有）', H, L, '构：收益到 100 米量级也不停。造'),
    ('D-32', '附加列与原有各列相容，相差不超过 1e-6 毫米', '自设', '辛（附加列空着）', H, L, '构。造'),
    ('F-54 F-57', '有一颗过了，主表、补充表和四份私有件都要写成，补充表不许有没说明的空格', '自设', '辛', '主表已写或没写（看状态号）；不依赖', L, '造'),
    ('**F-56**', '**合并统计件里 12a 的每个比值，用到的窗多于四个就必须有值**', '合同零分母', '辛', H, L, '**会误拒**，与 F-27 同一个原因，这里没有 `accept`'),
    ('F-59', 'C 的日志封了的颗，C 的产品要收到，并有 C 对 F 的表', '自设', '辛', H, M, '造'),
    ('F-60', '投影：合并一级和每个过了的颗都要算成', '登记投影失败', '辛', H, L, '见 E-42、E-43'),
    ('F-61', '12b：每颗都要算成', '自设', '辛', H, L, '见 E-46'),
    ('F-62', '终点误差：合并一级和每颗都要算成', '登记终点失败', '辛', H, L, '见 E-49'),
]
T['十二、停住以后的几个出口（自己不是规则）'] = [
    ('A-03 A-06', '种子进程只有两种正常结束：交接写好，或有人回了 `end`；哪一步不是 0，父进程就停', '锁谁回 锁先后', '—', '看停在哪', M, '造'),
    ('A-05 A-08', '标签开过、进程不在了，要有封存的 F_product 才能补交接，否则这一颗不再读', '锁一次', '同甲', A, M, '前面各条的后果'),
    ('A-12', '补交接时验收拒了，要负责人写下 `accept`', '锁谁回', '己', C, M, '同上'),
    ('A-30', '合并步的退出码：0 收；1 验收拒了；10 停在写盘以前，或写完以后留回执时出错', '自设', '庚或辛', '主表写没写，看 joint/aNN 里有没有', M, '造'),
]

lines = {}
def text(p):
    if p not in lines:
        lines[p] = p.read_bytes().decode('utf-8', 'replace').replace('\r\n', '\n').split('\n')
    return lines[p]
def tagged(name, p, n):
    """A mark on line n of a file of the program: a piece of the line that the page builder finds again."""
    whole = text(p)[n - 1].strip()
    piece = next((x for w in (60, 40, 26) for at in range(0, max(1, len(whole) - 4), 4) for x in [whole[at:at + w].strip()] if len(x) > 4 and '}' not in x and '{{' not in x and ' ## ' not in x and '|' not in x), None)
    if piece is None:
        sys.exit('no piece on line %d of %s' % (n, name))
    hits = [i for i, x in enumerate(text(p), 1) if piece in x]
    return '{{E first_read_s_donor/code/%s | %s%s}}' % (name, piece, ' ## %d' % (hits.index(n) + 1) if len(hits) > 1 else '')
def places(ids):
    g, first = OrderedDict(), None
    for i in ids:
        for m in E[i]['members'] or E[i]['places']:
            f, n = m.rsplit(':', 1)
            g.setdefault(f, set()).add(int(n))
    show = []
    for f, ns in g.items():
        ns = sorted(ns)
        show.append('`%s:%s` %s' % (f.split('/')[-1] if not f.startswith('fit29/') else f, '、'.join(map(str, ns)), tagged(f, code / f, ns[0])))
    return '，'.join(show)
used, say = [], []
for title, rs in T.items():
    say.append('**%s**\n\n|号|在哪一行；要的是什么|登记出处|停下以后|那时主结果|取决于|不碰标签能不能先查；结果|\n|---|---|---|---|---|---|---|' % title)
    for ids, what, src, way, main, kind, seen in rs:
        plain = ids.replace('*', '').split()
        used += plain
        cites = '；'.join('自设' if s == '自设' else '%s {{E %s | %s}}' % SRC[s] for s in src.split())
        say.append('|%s|%s：%s|%s|%s|%s|%s|%s|' % (ids, places(plain), what, cites, way, main, kind, seen))
    say.append('')
want = {i for i, e in E.items() if e['reached'] in ('after_open', 'joint', 'acceptance') and e['kind'] in ('LABEL', 'LEDGER', 'BOTH')}
print('rows', sum(map(len, T.values())), '| entries', len(used), '| twice', sorted({i for i in used if used.count(i) > 1}), '| left out', sorted(want - set(used)), '| not due', sorted(set(used) - want))
out.write_text('\n'.join(say), 'utf-8', newline='\n')
