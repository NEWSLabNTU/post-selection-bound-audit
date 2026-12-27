import json, sys
R3='cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md:'
S7='cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md:'
LK='cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md:'
WK='cl_mainline_mtr_first_read_20261224/WALK_MTR_WOMD_FIRST_READ_20261224.md:'
EV='cl_mainline_mtr_first_read_20261224/EVIDENCE_MTR_WOMD_FIRST_READ_20261224.md:'
ALL='这一颗的主结果 / 这一颗的交接 / 合并'
WAY=('没有人接住它：staged_r11.py:431 记一笔再抛，seed41.py:262 停成 stage_failed，只给 stage 和 end。stage 用内存里同一份标签、同样的字节重算，会在同一处再停；'
     'end 之后没有 HANDED，07、08（seed41.py:145）和合并（joint41.py:23）都起不来。改程序再读是第二次用标签，要另批')
WAYL=WAY.replace('会在同一处再停','账本和名单不变就会在同一处再停')
PRE='同一段程序在真账本上用替身真值整段走过（12-24 预跑，三颗都通过）；自造数据的正式段也走过（S）'
def m(f,*n): return ['fit29/%s.py:%d'%(f,k) for k in n]
E=[]
def add(members,reached,kind,condition,meaning,source,stops,main_state,main_depends,way_on,label_free,checked,ties=False,note=''):
    E.append(dict(id='C-%02d'%(len(E)+1),members=members,reached=reached,kind=kind,condition=condition,meaning=meaning,source=source,stops=stops,
                  main_state=main_state,main_depends=main_depends,way_on=way_on,label_free=label_free,checked=checked,ties=ties,note=note))

# ---------------------------------------------------------------- rules the main result does not depend on, before the seal
add(m('independent',175,177,277),'after_open','LABEL',
    "check(count==len(j0)==len(speed)==len(set(lexical))==len(lexical)==len(set(ordered))); check(np.isfinite(j0).all() and min(j0)>=0); check(list(donor_draws(keys,lex,j0,speeds,seed))==result.placebo[1])",
    '第 12a 项（真值安慰剂）抽到的供体，第二遍按真误差排名重抽一次，每一窗的每一次抽取都要一样。',
    R3+'63 "nearest 20 error-rank donors, rescale to recipient J0"；同一行写着 "no donor availability shrinkage of unrelated primary outcomes"。两遍抽取要逐个相同是程序自设，independent.py:173 "No use of returned reader indices as inputs"',
    ALL,'没封存','不依赖：供体只进第 12a 项和投影的供体比较，W4、W2、W1、W3 和八列都不用它',WAY,
    '部分：排名用真误差，开标签前只能用替身真值试；但两遍的误差是同一个算式作用在逐位相同的 S0 和真值上（267、268 行先核过），读代码可知排名不会不同',
    '按构造：native.py:93-95 与 independent.py:276 的算式一样，并列都按场景编号的 UTF-8 字节排；'+PRE,True,
    '误差正好相同的窗按编号排先后，两遍规矩一致。这是主结果不靠、而排名又真由标签决定的唯一一条实质比较；它排在 compare_fold 之后，触发时主结果已经比对通过，仍然封不了 F_product。R3 写的是 NDPNet、DenseTNT 的合同，MTR 自己的登记计划和附录 W 不在点名文件里；本区引 R3 的各条都是如此。')
add(m('statistics_core',54),'after_open','LABEL',
    "if clamp:assert abs(vals[2]-float(np.maximum(maxima,0).mean()))<=1e-9",
    '外侧对象满 32 个的窗，“随机抽 32 个的最好收益”用两种写法各算一遍，差不能超过 1e-9 毫米。',
    '程序自设，没有说明；量本身登记在 '+R3+'71 "D/U1/U32/Uall and adjacent differences"',
    ALL,'没封存','不依赖：它只进第 1 至 8 项的统计存档（items18_k31.py:92），可用性检查和各 W 都不用',WAY,
    '部分：数值随真值变，但两边是同一个随机流、同一百次抽取的平均，只差加法次序',
    '按构造只有末位差；本机自造 300 个菜单、收益大到五十万毫米也没有触发（tmp_C/ties.py）；'+PRE,False,
    '唯一的裸 assert。它在读 F 的途中执行（逐窗），触发时 F 流水也没有封存，比拟合之后的拒绝丢得更多。')
add(m('native',142),'after_open','LEDGER',
    "if any(a['k0'] is None for a in acts.values()): raise ValueError(\"N4 basis outside offered set: hold affected joint fit, preserve support\")",
    '每个可替换的窗，S0 概率最高的那条路径必须在它自己留下的六条里，否则 N4 没有基底。',
    '程序自设，拒绝的原话是 "hold affected joint fit, preserve support"；N4 登记为描述性对照：'+R3+'47 "N4 S0 native-offset span"、"Report as descriptive controls"',
    ALL,'没封存','不依赖：k0 只给 N4 用（cl298_core.py:317），却在任何一臂拟合之前就拒绝整颗',WAYL,
    '能：只看账本；prelabel41.py:102 开标签前就查 S0_replaceable_outside 为 0，不为 0 直接拒',
    '预跑三颗都过了这一查，账本摘要不变就不会触发',True,
    '最高概率并列时取编号最小的，这一条可能不在六条里，所以与并列有关，但开标签前已知。N1 至 N5、CG、S_donor、M1、M2 与主结果在同一次 score_ext 里算，中间没有任何接住：这些臂里 numpy 自己抛的错（机读清单里没有行）同样会挡住 F_product。对照 '+R3+'61 "not an all-or-nothing deletion of unrelated finite results"。')
add(m('cl298_core',394),'after_open','LEDGER',
    "if D < 2: raise N6SEStop('N6-1se: outer fold %d has D = %d units (< 2)' % (a, D))",
    'N6-1se 选门槛要算标准误，折外至少要有两个场景。',
    R3+'49 "all scenarios including zeros, n<2 stops"；同一行写明它是 "Descriptive tuning sensitivity, not a new main endpoint"',
    ALL,'没封存','不依赖：N6-1se 是登记的描述项；登记的停是这一臂停，程序里停的是整颗',WAYL,
    '能：D 就是名单里不在这一折的场景数','按构造：5,858 个场景分五折，折外总有几千个；'+PRE,False,'')
add(m('cl298_core',397),'after_open','SELF',
    "if len(x['rows']) != 12: raise RuntimeError('N6-1se: expected the 12 P6 rows of (alpha*, kappa*), got %d' % len(x['rows']))",
    'N6 选中的那组参数在网格里必须正好有十二行门槛。','程序自设，没有说明',
    ALL,'没封存','不依赖：只给 N6-1se 用',WAY,'能：读代码可知',
    '按构造：native.Grid 每次固定给出十二个门槛（native.py:119-121），参数组不重复；'+PRE,False,'')
add(m('independent',286),'after_open','LEDGER',
    "check(ans==result.donor[i])",'S_donor 臂每一窗用哪个供体窗，第二遍按速度排名重找，要与第一遍一样。',
    R3+'48 "S_donor selects first different-scenario same-P3 donor by registered speed-rank rule"；逐窗核对是程序自设',
    ALL,'没封存','不依赖：只有 S_donor 臂（以及 M2）用这个供体',WAYL,
    '能：只用速度、编号和有没有外侧对象',PRE,True,'速度正好相同时按场景编号排，两遍一致。')
add(m('native',83),'after_open','LEDGER',
    "order=finite(orders,(m,30,2))",'顺序对照账本里，这一窗每个位置都要有一条三十帧、有限的路径。',
    '程序自设的格式核对；量登记在 '+R3+'71 "order control O_i and boundary-swap retain original source roles"',
    ALL,'没封存','不依赖：顺序对照只进第 1 至 8 项存档和 F 流水',WAYL,
    '能：预跑把 F 旁边的 O 从头读到尾','按构造：同一份数组在 staged_r11.py:117 先过同样的一查；'+PRE,False,
    '在读 F 的途中，触发时 F 流水没有封存。真要停多半停在 staged_r11.py:117 或 paired_feed.py，后果一样。')
add(m('items18_k31',70),'after_open','LEDGER',
    "if len(jb) != 1: raise Stop('boundary_identity', 'boundary swap not unique')",
    '边界替换（最远的在内对象换最近的在外对象）在菜单里必须正好对应一个动作。',
    '程序自设；量登记在 '+R3+'71 "boundary swap needs valid incumbent/outside history, absent valid pair is NA"',
    ALL,'没封存','不依赖：只进第 1 至 8 项存档的 boundary 两行',WAYL,'能：只看菜单和对象表',
    '按构造：菜单先在 native.py:40 核成完整的 31 乘 L，一定正好一个；'+PRE,True,
    '几个外侧对象距离正好相等时取账本里最前的一个，只影响取哪个动作，不影响会不会停。在读 F 的途中，触发时 F 流水没有封存。')
add(m('main',44),'after_open','LABEL',
    "need(m.has_annotation is (m.selected_ids is not None))",'一窗有没有标注，标签源说的和手里拿到的集合要一致。',
    '程序自设，prelabel41.py:33 "the reader asks that the source\'s word and the set in hand agree"；取值见 '+LK+'32 “没有标注的窗不出标签行”',
    ALL,'没封存','不依赖：标注只进存档里的 label_ 各行',WAY,'能：两个量在 seed41.py:101-102 由同一个字典一起造出，读代码可知不会不同',
    '按构造；'+PRE+'，其中有的窗故意没有标注',False,'')
add(m('main',68,72,77),'after_open','SELF',
    "need(0<=j<len(swaps)); need(j==-1); need(acted+abstain+empty==len(rows))",
    'S 出手的窗要有一个合法的替换编号，没出手的窗编号为 -1，三类窗加起来等于全部。',
    '程序自设，main.py:57 "CL1327 private native Top-1 descriptive totals, never C or refitted"',
    ALL,'没封存','不依赖：这一段只算原始输出的四个平均误差和三个计数（native27）',WAY,'能：读代码可知',
    '按构造：cl298_core.py:292-293 只在出手时写编号，出手又只发生在有替换的窗；'+PRE,False,
    '紧跟在它后面的 executed29 有自己的接住（main.py:31），这三行没有。')
add(m('cl298_core',65,177,233,269,271,304,378,441),'after_open','ENV',
    "if g is not None and g > RSS_LIMIT_GB: raise ResourceStop('resident memory %.2f GB exceeds %.0f GB at %s' % ...)   # RSS_LIMIT_GB = 12.0",
    '拟合途中，种子进程占的内存不能超过 12 GB；在 C 与 CG 之后、每五百窗、S 之后、N1 至 N6 每折之后各量一次。',
    '程序自设（cl298_core.py:36 的常数，没有说明，点名的文件里也没有这个数）',
    ALL,'没封存','不依赖：它只保护主机，不碰任何数；超过的那一刻别的什么都没坏',
    WAY.replace('会在同一处再停','占用多半一样，多半在同一处再停'),
    '部分：占用由窗数决定，不看标签；预跑跑的是同一段程序、同样的窗数。真读多出来的只有标签源占的那点',
    'parent41.py:125 的注释记了一遍的占用，在 12 GB 之下；预跑三颗走完整段没有触发',False,
    '269 行机读清单写 -，是因为走查的窗太少（每 500 个可替换的窗才量一次）；真读按 '+R3+'25 的 3,247 个可替换窗会走到六次。起跑前 seed41.py:147 只查机器上空闲内存够 16 GB，不查这条上限。')

# ---------------------------------------------------------------- the second fit
add(m('independent',203,206,209,211),'after_open','LABEL',
    "check(np.array_equal(observed.acted[key],reference['acted'][arm])); check((h['alpha'],h['p' if arm=='N6' else 'lam'],h['grid'])==v[:3]); check(np.array_equal(observed.s_choice,reference['choice']))",
    '两套分别写的拟合，N6 和 S 在每一窗出不出手、每折选中的参数和门槛格、S 选中的替换动作，都要一个不差。',
    LK+'54 “出手标志、所选超参数、S 的选择，两套拟合之间是逐位比的，不走容差”；'+EV+'10 “负责人 12 月 23 日：两套拟合按容差比”；'+WK+'18',
    ALL,'没封存','依赖：主结果由出手标志和选择决定，这是它唯一的第二遍核对',
    WAY+'。负责人已知情（'+LK+'56、66：stage 只回一次，end 只由负责人回）',
    '部分：替身真值可以试，真标签下两遍会不会在边上分家，开标签前量不了',
    PRE+'，而且容差只给了十分之一；many48.py 正在用更多替身试。本机自造小测：菜单里有逐位相同或只差一格 float32 的动作，两遍选的都一样（64,000 例），等于 S0 的动作两遍得分都正好是 0（18,000 例），门槛两边的窗一个不差（3,600 组），见 tmp_C/ties.py、zero.py',True,
    '逐位相同的替换动作不会让它触发：两遍都取账本里最前的一个。会触发的是末位差正好跨过边：两个不同动作的得分差在 1e-11 毫米上下；两组参数的平均收益之差正好在 1e-6 毫米附近；一窗的得分正好贴着门槛；N6 的内积小到末位、两遍符号相反。都很少见，但在哪一窗出现由标签定。206 行只是折号自查。')
add(m('independent',201,210,216),'after_open','LABEL',
    "check(h['tau']==v[3] or (np.isfinite(h['tau']) and np.isfinite(v[3]) and abs(h['tau']-v[3])<=eps)); check(value.shape==expected.shape and np.isfinite(value).all() and np.all(np.abs(value-expected)<=eps))",
    '两套拟合每折的门槛，以及每一窗的 C、W4、W1、W2，差不能超过容差第一格（1e-7）。',
    LK+'49 “第一格对每个量按它存的单位生效”，56 “超了容差，那一颗的读取多半就丢了”',
    ALL,'没封存','依赖：核的就是主表各列；但门槛那一行（210）不进任何读数（'+LK+'55）',WAY,
    '部分：替身真值下的差已经量过，真标签下的差开标签前量不了（'+LK+'58）',
    PRE+'，用的是十分之一的容差；量到的差远在容差之下，表在 SCIENCE_LOCK 第四节',False,
    'N6 的门槛以米计，同一个数对它宽得多。会让差变大的情形：某一层残差的前两个奇异值几乎相等（N6 的轴定不稳），或岭回归的方程很病态；两样都随真残差变。201 行只查容差本身是非负数，release41.py:262 起跑前已查过。')
add(m('independent',256),'after_open','LABEL',
    "check(np.all(abs(number(observed,(len(v),))-est)<=eps))",'W3（训练侧校正表的收益）两种写法逐窗相差不能超过 1e-7 毫米。',
    LK+'49（容差）；'+R3+'42 "missing/invalid table leaves C-train, W3 and dependent contrasts pending"：登记的后果只是 W3 挂起',
    ALL,'没封存','依赖：只有 W3 和 B_minus_W3 两列靠它；W4、W2、W1 不靠，程序却一起停',WAY,
    '部分：数值随真值变，但两边只差加法次序',
    '按构造：表已定，没有拟合，只有末位差；'+PRE+'，十分之一容差',False,'它的差没有被预跑单独量过（measure41.py:15 只量 C、W4、W1、W2），只知道过了十分之一的容差。')
add(m('main',54),'after_open','LABEL',
    "need(np.allclose(b,c,rtol=0.,atol=tolerances[0]))",'逐窗 W1 要等于 W4 加 W2，也要等于 S 总收益减 C，差不超过 1e-7 毫米。',
    R3+'58 "W1=W4+W2 for paired point estimates"',ALL,'没封存','依赖：是主表各列之间的恒等式',WAY,
    '能：三个量由同一组数相减得来（native.py:148-149），只有末位差','按构造；'+PRE,False,'')
add(m('independent',268),'after_open','LEDGER',
    "check(np.max(abs(r.X-x))<=tol_feature and np.array_equal(y,r.y))",'第二遍重算的 36 个特征与第一遍差不超过 1e-10，用的真值逐位相同。',
    LK+'50 “第二格 1e-10 管特征”',ALL,'没封存','依赖：特征是 N6 和 S 的输入',WAYL,
    '能：特征只看历史和 S0；真值两遍都来自内存里同一份','prelabel41.py:101 开标签前先比过 18 列上下文；36 列在预跑里按同一容差比过；'+PRE,False,'')
add(m('independent',27,28,30,80,220,222,225,228,231,233,235,236,237,244,245,260,263,265,267),'after_open','LEDGER',
    "check(m.sid==r.key and m.lexical==r.lex and speed==r.v); check(np.array_equal(head,r.Y[0]) and np.array_equal(menu,r.Y[r.kind==2])); check(best==frame['top1'][i]); ...",
    '第二遍把 F 账本再打开一次，窗的次序、菜单、最高概率的路径、六条编号、速度都要与第一遍一致。',
    '程序自设，independent.py:20-21 "Design comes from a second reconstruction"；最高概率的规矩见 '+S7+'98 "Top-1 is the probability winner over all 64 raw queries, ties to the lowest raw ID"',
    ALL,'没封存','依赖：第二遍拟合的输入；第一遍的数本身不用它们',WAYL,'能：没有一条看真值；预跑用同样的摘要读过同一份账本',
    PRE,True,'最高概率并列时两遍都取编号最小的。这里是标签打开之后又一次从盘上读整份 F：盘读不出或文件变了，会在 ledger41.py 里拒（别的分区），那时拟合已经做完，F_product 还没封，stage 要从头再来。')
add(m('independent',63,91,95,100,121,255,276),'after_open','SELF',
    "length(...)",'只是求平均距离的小函数，里面没有判断，不会拒绝。','程序自设',ALL,'没封存','依赖：第二遍拟合的算式',
    '不会停；数组形状真的错了才会由 numpy 抛错，后果同 stage_failed','能：读代码可知',PRE,False,'机读清单按名字收进来的，不是停止点。')

# ---------------------------------------------------------------- fit inputs
add(m('analysis_core',64)+m('independent',37,42),'after_open','LEDGER',
    "if strict and not np.isfinite(values).all(): raise ValueError(f\"C-eval NaN for exclusion ...\"); check(keep.any()); number(profile,(n,30,2))",
    '每种折外组合下，每一窗按速度都要查得到 C-eval 校正：十分位层空了用三档速度层，两层都空就停。',
    R3+'43 "both empty or nonfinite is a stop"',ALL,'没封存','依赖：C 是 W4、W1 和八列里 B 的基线',WAYL,
    '能：哪一层空只由速度、折和有没有外侧对象决定','预跑用的是同样的速度和折，三颗都过；'+PRE,False,'')
add(m('analysis_core',34)+m('independent',249,250,251),'after_open','LEDGER',
    "if self.cuts.shape != (9,) or self.values.shape != (10, 30, 2) or not np.isfinite(...) or np.any(np.diff(self.cuts) < 0): raise ValueError(\"Invalid external correction table\"); check(np.all(np.diff(cut)>=0) ...)",
    '训练侧校正表要有九个递增的速度切点和十层校正，都是有限数。',
    R3+'42 "nine linear-quantile cuts defining P10"；同一行 "missing/invalid table leaves C-train, W3 and dependent contrasts pending"',
    ALL,'没封存','依赖：只有 W3 和 B_minus_W3 两列；W4、W2、W1 不用这张表，登记的后果只是 W3 挂起',WAYL,
    '能：表在开标签前由 ledger41.py:331 查过同样几条','按构造（内存里只读，ledger41.py:332）；'+PRE,False,
    'analysis_core.py:34 在 C 段还会再走一次（staged_r11.py:457），那里被 480 行接住，只是 C_failed，F 已封存。')
add(m('native',128,130)+m('independent',23,25),'after_open','LEDGER',
    "need(n==len(set(keys))==len(set(r.lex for r in rows))); need(set(folds)==set(range(5)) and shared.shape==(20000,n))",
    '场景不重复、五折都有窗、共用抽样表的大小对得上窗数。',R3+'44 "Fold = integer SHA-256 ... modulo 5"、60',
    ALL,'没封存','依赖：折和名单定错，拟合就错',WAYL,'能：只看名单',PRE,False,'')
add(m('independent',147,152,271)+m('items18_k31',174),'after_open','LEDGER',
    "check(rows.shape==(20000,n)); check(np.array_equal(rows[start:start+100],rng.integers(0,n,size=(100,n)))); if indices.shape != (2000, N): raise ValueError(...)",
    '两万次场景重抽要正好是种子 20261115 的那一条随机流，前两千行给基础量用。',
    R3+'60 "PCG64 seed 20261115, first 2000 rows for base quantities followed by 18000 from the same generator"',
    ALL,'没封存','依赖：各带和可用性检查都用这张表',WAYL,'能：只由窗数定；prelabel41.py:73 开标签前核过',
    PRE,False,'compare_indices 在合并里还会走（staged_r11.py:500、556），那时三颗都已封存，拒了就没有主表，退出码 10；表由同一个函数 common41.registered 造出，不会不同。')
add(m('main',42,43,46,49),'after_open','LEDGER',
    "need(m.sid==ordered[i] and m.superset_index==superset[i]); need(m.ego==m.slots[0]); need(row.X.shape==(36,) and int((row.kind==2).sum())==31*row.L); need(len(rows)==len(ordered))",
    '逐窗读进来的次序、自车位置、替换动作个数和总窗数都要与名单一致。','程序自设，main.py:34 "Caller has applied eligibility, authorization and census checks"',
    ALL,'没封存','依赖：次序错了，各臂和真值就配错窗',WAYL,'能：只看名单和账本','按构造：staged_r11.py:414 和 paired_feed.py:35 先查过同样的次序；'+PRE,False,'')
add(m('native',40,49,51,52,53,55,56,58),'after_open','LEDGER',
    "need(list(physical)==menu(slots,outs)); finite(raw['traj'],(n,64,30,2)); need(k.shape==(n,6) ...); need(np.array_equal(q[r[:,None],k],raw['kept_traj'])); need(np.all(p>=0) and np.allclose(p.sum(1),1,rtol=0,atol=1e-6)); need(raw['top1'].dtype==np.int16 and np.array_equal(raw['top1'],win))",
    '每一窗的账本要完整：动作表对、64 条路径有限、六条编号不重复、概率和为 1、记下的最高概率路径就是编号最小的那个最大值。',
    '格式核对是程序自设；最高概率的规矩：'+S7+'98 "ties to the lowest raw ID"',
    ALL,'没封存','依赖：主结果直接用这些路径',WAYL,'能：main.prelabel 开标签前对 F 和 C 每一窗跑的就是这个函数',
    '按构造：downstream.check_arrays 每次开分片先查同样几条；'+PRE,True,
    '同一窗在读 F 时走两次（staged_r11.py:415、native.py:70），C 段再走（466）：C 里的拒绝被 480 行接住，只是 C_failed。F 里触发时 F 流水没有封存。')
add(m('native',31,33,34),'after_open','LEDGER',
    "need(len(slots)==32 and slots[0] is not None); need(list(slots)==ids+[None]*(31-m) and (m==31 or not outs)); need(all(isinstance(k,str) and k ...) and len(set(ids+list(outs)))==len(ids)+len(outs))",
    '一窗的 32 个位置要自车在前、对象连续排，满了才有外侧对象，编号不重复。',
    '程序自设，native.py:35 只有列的说明；菜单为 31 乘 L 见 '+R3+'71 "31 × L matrix"',
    ALL,'没封存','依赖：动作表由它生成',WAYL,'能：ledger41.py:164 开标签前读名单时每一窗都算过','按构造；'+PRE,False,
    '封存之后还有两处用它：F_acted（staged_r11.py:205，被 keep() 接住，只缺那份记录）和合并进程读名单（在合并计算之前）。')
add(m('features',32)+m('features_v1',89,108,195,200,202)+m('native',78),'after_open','LEDGER',
    "if len(v) == 0: raise FeatureError('object without a valid history frame'); if not bool(np.asarray(s0_mask)[0][ANCHOR]): raise FeatureError('ego invalid at the anchor frame ...'); feature=finite(np.r_[...],(36,))",
    '有外侧对象的窗，自车和 31 个在内对象都要至少有一帧有效历史，自车在当前帧有效；每一窗的 36 个特征都有限。',
    'features_v1.py:195 "P3: such a window must not exist; stop"（引的那份规格不在点名文件里）；36 列见 '+R3+'29',
    ALL,'没封存','依赖：这些特征是 N6 和 S 的输入',WAYL,'能：只看历史；prelabel41.py:84 逐窗算过',PRE,False,
    '在读 F 的途中，触发时 F 流水没有封存。')
add(m('native',82),'after_open','LEDGER',
    "cv_mm=None if cv is None else 1000*np.linalg.norm(finite(cv,(30,2))-y,axis=1).mean()",'匀速对照若有，就要是三十帧有限的路径；没有就记空，不停。',
    '格式核对是程序自设；取法：'+LK+'32 “匀速对照取最近一对相邻有效帧”；用处：'+R3+'59 "ADE(model)−ADE(CV)"',
    ALL,'没封存','依赖：可用性检查用它，检查不过这一颗就没有 W',WAYL,'能：ledger41.py:201 开标签前每窗查过','按构造；'+PRE,False,
    '可用性检查不过不是停：native.py:133 直接交回，F_product 照样封存，只有检查结果和逐窗误差，这一颗不进合并。')
add(m('native',62,89,123)+m('three_r3',36,37,41)+m('cl298_core',164)+m('independent',31,86,96,110),'after_open','LABEL',
    "z=finite(y,(30,2)); check(delta.shape==(30,2) and np.isfinite(delta).all()); if not (E.shape == (n, 30, 2) ... and np.isfinite(E).all()): raise ValueError('error / S0 arrays'); check(np.isfinite(gains).all()); check(np.isfinite(quality))",
    '真值、逐窗误差、每个动作的收益、每组参数的平均收益都要是有限数。','程序自设',
    ALL,'没封存','依赖：主结果由这些数平均而来',WAY,'能：真值进来时 seed41.py:79 和 staged_r11.py:416 已查过有限，预测有限也查过，有限数相减求平均不会变成无限',
    '按构造；'+PRE,False,'native.py:62 在 C 段也走（staged_r11.py:471），那里被接住，只是 C_failed。native.py:123 对 N1 至 N5、S_donor 这些非主结果的臂也查，同样按构造不触发。')
add(m('native',9,12)+m('independent',10,13)+m('three_r3',14),'after_open','BOTH',
    "if not flag: raise ValueError(\"incompatible native record\"); need(a.shape==shape and np.isfinite(a).all()); if not x:raise ValueError('incomplete or inconsistent independent evidence')",
    '几个文件共用的拒绝语句和“形状对、都是有限数”的核对，自己不带规矩。','程序自设',
    ALL,'没封存','依赖：看是谁调用，各条见本区其他条目',WAY,'部分：看调用处','看调用处',False,
    'need 和 finite 也被 staged_r11.py、C 段和合并借用：在 keep()、analyses() 和 C 段里会被接住，不挡主结果；在合并里拒绝则主表不写出。HOLD 里只留类名和行号，三句话的原文不留。')

# ---------------------------------------------------------------- not after the opening
add(m('main',8,9,10,36,37,38,39)+m('three_r3',29,30),'not_after_open','LEDGER',
    "need(features_v1.K==cl240_core.K==31 and len(features.REP_NAMES)==36); need(model in ('WF','MTR') and seed in (...)); need(train is not None and len(train)==2); independent.compare_indices(draws,len(ordered)); ...",
    '模块是配套的一组，种子、校正表、名单次序和抽样表都对。','程序自设；抽样表见 '+R3+'60',
    ALL,'没封存','依赖：输入配错，主结果就错','第一次起跑时还没写 ACCESS，拒了不花标签（seed41.py:263 直接抛出，退出码 10）','能：全在开标签前算','P 和 b 段都走过；'+PRE,False,
    '这几行在要第一窗之前执行，标签源是要第一窗时才开的（common41.py:180-182）。只有人回了 stage、整段重来时才会在标签打开之后再走一遍，输入没变，不会有新的拒绝。')
add(m('main',17,24),'not_after_open','LEDGER',"need(meta.sid==roster[i] and meta.sid not in seen); need(len(seen)==len(roster))",
    '免标签那一遍逐窗核名单。','程序自设，main.py:14 "Feed from the authorized existing integrity pass only"',
    ALL,'没封存','不依赖：只在预跑里','预跑拒了不花标签，改好再跑','能','预跑三颗通过',False,'只有 prelabel41.py:100、103 调用。')
add(m('features_v1',77,78),'joint','SELF',"assert len(X_OI_NAMES) == 111 and len(X_O_POS) == 43 and len(CTX_NAMES) == 18; assert X_OI_NAMES[69] == ...",
    '特征名字表的长度和位置是固定的。','程序自设','合并 / 验收','主表没写出','不依赖：查的是写死的名字表','只有程序文件坏了才会触发；换回原文件再起合并或验收，不花标签','能：导入时就知道',
    '按构造：常数；每个进程导入时都走，包括预跑',False,'种子进程在写 ACCESS 之前就已导入；标签打开之后只有验收和合并这两种新进程再导入一次。机读清单写 -，因为跟踪从导入之后开始。')
add(m('three_r3',18,20,22,24,62,63,65,67,69,70,74,83,97,98,102),'not_after_open','LEDGER',
    "before_targets(...) 和 collect(...) 里的 check(...)",'一个进程里连读三颗的老入口所用的核对。','程序自设，three_r3.py:17 "Called only within an independently allowed unlabelled receipt"',
    ALL,'没封存','不依赖：本程序不走这两个函数','不会走到','能：读代码可知','按构造：staged_r11.py 只取 three.one、compact、attach_executed 和 SEEDS',False,
    'collect 里 97、98 行那种名次与阈值核对，合并时在 staged_r11.py:517 另有一份，属别的分区。')
add(m('three',14,18,20,22,24,29,30,36,37,41,62,63,65,67,69,70,74,79,92,93,97),'not_after_open','LEDGER',
    "three.py 里全部 check(...)",'旧版的同一文件。','程序自设；已被 three_r3.py 取代',ALL,'没封存','不依赖：没有程序导入它','不会走到','能：读代码可知','按构造：staged_r11.py:56 导入的是 three_r3',False,'')
add(m('main',87,88,92,96,99,100,104,105,106),'not_after_open','LEDGER',
    "frozen_C(...) 里的 need(...)",'老入口在 C 账本上重放 F 选择的核对。','程序自设，main.py:85 "Formal choices only"','补充表','已封存','不依赖：C 段的重放在 staged_r11.fixed()',
    '不会走到','能：读代码可知','按构造：只有 three.collect 和 three_r3.collect 调用它，这两个都没有人调用',False,'')
add(m('native',18,21,25,27,43,44,45,46),'not_after_open','LEDGER',
    "census_wf(...) 和 decode 里 model=='WF' 的分支",'Wayformer 那条线的窗数普查和账本格式。','程序自设，native.py:16',ALL,'没封存','不依赖：模型固定为 MTR',
    '不会走到','能：读代码可知','按构造：staged_r11.py:402 要求 model 为 MTR，census_wf 没有人调用',False,'')
add(m('independent',127,128,129,130,136,143,159,162,188,189,275),'not_after_open','BOTH',
    "joint / signed_change / planted / check_cv / cv_gate / ratio 里的 check(...)；review 里 else:check(result.W3 is None)",'第二遍计算库里备用的函数。',
    '程序自设，independent.py:1 "private comparison library"',ALL,'没封存','不依赖：没有人调用','不会走到','能：读代码可知',
    '按构造：V/code 里没有调用；275 行要没有校正表才走，而 main.py:37 先要求有表',False,
    '反过来看：可用性检查（cv_gate）和第 12a 项的比值（ratio）本有第二遍写法，却没有接上，所以这两样在封存前没有第二遍核对。')
add(m('analysis_core',98,114,132,136)+m('cl240_core',242)+m('cl253_core',91)+m('common',79)+m('features',46)+m('features_v1',129)+m('cl298_core',263),
    'not_after_open','SELF',"老程序里留下的 raise 和核对",'原样带进来的旧核心中没有用到的函数或分支。','程序自设',ALL,'没封存','不依赖：不走',
    '不会走到','能：读代码可知','按构造：V/code 里没有调用；cl298_core.py:263 要 workers 大于 1，native.py:145 写死为 1；projection39 用的 check_sha 是 womdr 自己的一份，在 ACCESS 之前',False,'')
add(m('controls',9,13,18,20,21,28,34,35,36,37,38,42,45)+m('k6_cells',6,8,10,14,15,16,23,25,29)+m('k6_second',5,7,19,20,23,24,32,33,41,42,46,58,59,60),
    'not_after_open','SELF',"K6 灵敏度检查三个文件里全部 need(...)",'另外两个模型的 K6 检查汇总。',
    '程序自设，k6_cells.py:1 "Applies only to the two-view DenseTNT/NDPNet proposal"',ALL,'没封存','不依赖：与 MTR 首读无关','不会走到','能：读代码可知',
    '按构造：V/code 里没有程序导入它们',False,'')

rows=[l.split('\t') for l in open(sys.argv[1],encoding='utf-8').read().split('\n') if l]
want={}
for r in rows: want[r[0]+':'+r[1]]=want.get(r[0]+':'+r[1],0)+1
seen={}
for e in E:
    for x in e['members']: seen[x]=seen.get(x,0)+1
print('entries',len(E),'machine rows',len(rows),'distinct file:line',len(want))
print('missing',sorted(set(want)-set(seen)));print('not in list',sorted(set(seen)-set(want)));print('twice',[k for k,v in seen.items() if v>1])
print('rows covered',sum(v for k,v in want.items() if seen.get(k)==1))
ok={'reached':{'after_open','joint','acceptance','not_after_open'},'kind':{'LABEL','LEDGER','BOTH','ENV','SELF'},'main_state':{'已封存','没封存','主表已写出','主表没写出'}}
S={'只这一项分析','这一颗的主结果','这一颗的交接','合并','主表的写出','补充表','验收'}
for e in E:
    assert all(e[k] in v for k,v in ok.items()) and set(e['stops'].split(' / '))<=S and e['main_depends'][:2] in ('依赖','不依') and e['label_free'][:1] in ('能','部','不'),e['id']
open(sys.argv[2],'w',encoding='utf-8',newline='\n').write(json.dumps(E,ensure_ascii=False,indent=1)+'\n')
