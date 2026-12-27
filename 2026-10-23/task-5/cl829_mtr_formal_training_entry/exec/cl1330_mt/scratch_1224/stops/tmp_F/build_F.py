"""Area F: writes rows/F.json. Every entry was decided by reading the code; the machine list only gives the members."""
import json
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'rows/F.json'
R, X = 'check_records42.py', 'check_extra42.py'
REG = 'cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md'
R3 = 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md'
SPEC = 'V/code/projection_sign/governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md'
ADD = 'V/code/projection_sign/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md'
LOCK = 'cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md'
EVI = 'cl_mainline_mtr_first_read_20261224/EVIDENCE_MTR_WOMD_FIRST_READ_20261224.md'
doc = lambda lines, quote: '程序自设（check_records42.py:%s “%s”）' % (lines, quote)
docx = lambda lines, quote: '程序自设（check_extra42.py:%s “%s”）' % (lines, quote)

SEED_WAY = ('HOLD acceptance_refused（seed41.py:321）：check 再验一遍，结果相同（只读封存件，算法是确定的）；accept 只由负责人回（SCIENCE_LOCK 第 66 行），'
            '回了就写 HANDED，joint41.py:24 认它；end 就没有 HANDED')
JOINT_WAY = ('没有 accept 的口子：joint41.py:50 退 1，parent41.py:116 只认 0/2/3，joint 永远不算做完。再起一次 joint 会另写一个 aNN，同样被拒；不花标签。'
             '要人裁定照收这份已写出的表，或改程序后再验')
CHK = ('造数整遍：V/records/stops47/hostile_1、hostile_2、hostile_4、hostile48_5、hostile48_6.txt，15 种造数真值（25 窗、三颗）里 14 种没被拒（各颗验收 0，合并验收 2），'
       '第 15 种 heavy_2 只拒在第 443 行。真账本上验收还没跑出过结果（12-24 预跑不留记录；chain48.py 在 241 上跑，结果我没看到）')
SEED_DEP = '不依赖：F_product 和其余封存件都已写好，这里只判收不收'
JOINT_DEP = '不依赖：主表、补充表和几份私有件都已写在 joint/aNN 里，这里只判收不收'
rows = []


def one(members, kind, condition, meaning, source, note, *, prog=R, label_free='不能单独先查：要有本颗的封存件；造数整遍能走到，真账本配造数真值也能走（chain48.py）', checked=CHK, ties=False,
        reached='acceptance', stops=None, state=None, depends=None, way=None):
    seed = prog == R
    rows.append(dict(id='F-%02d' % (len(rows) + 1), members=['%s:%d' % (prog, k) for k in members], reached=reached, kind=kind, condition=condition, meaning=meaning, source=source,
                     stops=stops or ('验收 / 这一颗的交接' if seed else '验收'), main_state=state or ('已封存' if seed else '主表已写出'),
                     main_depends=depends or (SEED_DEP if seed else JOINT_DEP), way_on=way or (SEED_WAY if seed else JOINT_WAY), label_free=label_free, checked=checked, ties=ties, note=note))


BYBUILD = '正当的封存件拒不了：'
# ------------------------------------------------------------------------------------------------ check_records42.py, files and journal
one([125], 'ENV', "if k in have: raise ValueError('two files named ' + p.name)", '同一个记录名在一颗的几个文件夹里只能有一份文件。', doc('8', 'the last one written under its name counts'),
    BYBUILD + '写的时候名字不重用（staged_r11.py:157 keep）。异常往上走：第 610、628 行调用时没有人接，到 verdict 第 751 行变成“not readable”、退出码 1；第 618 行调用时被第 620 行接住')
one([138], 'SELF', "if rest: raise ValueError('bytes left over')", '一份记录的字节要正好用完，不能多。', doc('131', 'every byte must be used'),
    BYBUILD + '头里的形状就是写数组时记的。被 Seed.open 第 648 行接住，成为“not readable”，由第 650 行拒')
one([190], 'SELF', "set(h) != HEAD or h['version'] != 2 or h['arm'] != name or h['columns'] != COLUMNS ... or b'FDE' in blob[:at] ...", 'F（C）流水的头要是第 2 版，列名、单位、摘要各格都对，头里不许出现 FDE。',
    doc('4-7', 'journal version 2: exactly the six permitted columns per action'), BYBUILD + '头是同一个程序照常量写的。REG 第 127 行另要求单窗的 FDE 不进任何记录，这里的 FDE 一条与它相合')
one([199, 200, 202], 'SELF', "assert set(r) == ROW and np.isfinite(x).all() and np.isfinite(o).all(); assert r['fixed'] is None if name == 'F' else len(r['fixed']) == 5", '流水每一窗的行名、行数、数值（都是有限数）要对，直到最后一个字节。',
    doc('4', 'exactly the six permitted columns per action and two per order row, nothing over'), BYBUILD + '写流水时已经要求每个数都是有限数。两处 assert 被第 201 行接住，变成第 202 行“layout after window k”；C 的这一条单独出现、又没有 C 的记录时，算“C 不在”（第 708-711 行，退出码 3），不算拒')
one([205], 'SELF', "np.array_equal(x[0, :3] - x[:, :3], x[:, 3:]) and np.array_equal(x[0, 0] - o[:, 0], o[:, 1])", '流水里的收益要逐位等于 S0 的误差减去该动作的误差。', doc('5', 'gains equal S0 minus the action'),
    BYBUILD + '写的时候就是这两个数相减（staged_r11.py 的 loss），同一对双精度数再减一遍，逐位相同')
one([178, 207], 'SELF', "(r['order_rows'], r['rows']) == (m, 1 + m + m * k) and (r['cv_mm'] is None or number(r['cv_mm'])) and (... 'selected' ... 'fixed' ...)", '流水每一窗只许有对象名、由它推出的行数和一个匀速误差。', doc('6', 'a row only names of agents, the counts that follow from them and one number (CV)'),
    BYBUILD + '行数由同一份菜单推出；没有合格历史的窗 cv_mm 写 null，这里认')
one([211], 'LEDGER', "any(len({r[k] for r, _ in rows}) != len(rows) for k in ('sid', 'ix'))", '同一窗不能在流水里出现两次。', '程序自设', BYBUILD + '名单重复在开标签前就停（staged_r11.py 的 seed_stage 开头）', label_free='能：名单不含标签，每次起跑都在开标签前查过')
one([264], 'SELF', "d['order_sha256'] != P3.C.ids_digest(ids)", '投影、终点、动作、决定量四份记录写的窗口名单摘要要等于 F 流水的名单。', REG + ':108 “One ordered roster is required. Each passing seed records the digest of its ordered scene list”',
    BYBUILD + '四处用的是同一份名单。登记页要的是合并时三颗同一名单，这里提前在单颗上核')
# ------------------------------------------------------------------------------------------------ projection
one([287], 'SELF', "wrong = [k for k in KEYS if k not in have] + [k + ' is not a registered name' for k in have if k not in KEYS and ...]", '投影记录的名字要和 KEYS33.txt 的 385 个完全一样。', REG + ':42 “Outputs are summaries structured as the S1 rows with the site name and site index replaced”',
    BYBUILD + '没有一个动作时各格仍写全名、值为空（cl485_core.py 的 distribution、cell、donor_table，cl474_core.py 的 Group.finish），名字不随标签变；拒了以后这一份的其余检查不再做')
one([294, 305], 'SELF', "d['suppressed'] != due_markers(d); elif k in hidden and not kept_back(v, hidden[k])", '投影里该盖住的格子要正好是窗数不超过四的那些，盖住的格子里不能有数。', REG + ':42 “A cell supported by four or fewer scenes keeps its identification and suppression metadata and no value”；' + SPEC + ':138 “at 4 or fewer”',
    BYBUILD + '标记和这里用的窗数来自同一份记录，写的程序（projection_sign.py 的 publish_*）和这里逐项对应；支持窗为 0 时整数 0 允许留下，两边口径一致')
one([299], 'SELF', "k.split('/')[-1] in ('magnitude_motion', 'sign_motion') ... [] if v is None else [... ' has a value']", '两列移动量登记为不算，必须空着。', REG + ':38 “Not computed at S7, and written as absent in the output: ... (c) that table’s two movement columns”', BYBUILD + 'projection39.py:208 把两列写成空')
one([296, 330], 'LABEL', "{k: d['support'][k] for k in behind(f)} != behind(f); not all(map(small, (a['losses'], a['actions'], b['losses'], b['actions'], last), counted(f)))；counted：(x[:, k] < -1).sum()、(abs(x[:, k]) > 1).sum()",
    '投影记录里“损失超过 1 毫米”和“收益绝对值超过 1 毫米”的删除个数、背后窗数，要和从 F 流水数出来的一样。', doc('30-31', 'losses, actions, deletions and the windows behind them = those of the F journal') + '；1 毫米的界在 ' + ADD + ':41-42',
    '会误拒，但实际碰不到：两边的平均误差算式不同，流水是 1000*norm.mean()（fit29/native.py:62），投影是 1000.0*norm.sum()/30（cl240_core.py:51），末位可差。造例：一个删除把每一帧都推远正好 1 毫米，一边算 -1.0000000000002，另一边算 -0.9999999999998，只有一边计数，正当记录被拒',
    label_free='部分：两种算式的差可以用造数量，真标签下有没有动作正好落在界上要开了才知道', checked='tmp_F/t1_round.py（造数轨迹，不碰标签和账本）：60 万个收益，两式最多差 4.5e-13 毫米，没有一个只被一边计数；专门造的“纸上正好 -1 毫米”2 万个里有 2438 个只被一边计数。' + CHK,
    )
one([306, 307], 'LABEL', "elif not (number(v) or (isinstance(v, list) and len(v) == 3 and all(map(number, v)))): bad.append(who + k)；前面 blank(v) and (k in hidden or lone(k)) 放行", '投影里没有被盖住的格子必须是有限的数。', doc('31-32', 'a value is held back exactly where the rule asks for it; what is not computed is absent, never a number'),
    '造不出误拒：相关系数在全部相等时程序写空，只有“全体合并”一格会遇到，lone 认得它（那时每窗自己的相关也都没有）；cl240_core.py 的 pearson、spearman 不会给出 NaN；比值分母为 0 的格子窗数也是 0，已被盖住',
    ties=True, label_free='部分：造数真值能走到各种空格；stands_still、exact_cv 等已走过')
rows[-1]['note'] += '。ties：所有删除的收益或投影全相等（例如预报全部重复）时相关没有值，靠 lone 放行'
one([311, 324], 'SELF', "r.shape != (1000, 5); ok = v == again[k]", '一千次重抽要齐，由它们重算的区间要逐位等于记录里的区间；被盖住的那一项重抽和区间都空。', REG + ':37 “Bootstrap: 1000 draws, SeedSequence([20261122, 35, 7])”', BYBUILD + '同一个函数、同一批数再算一遍。某次重抽里没有动作时区间为空、记次数，这里认，写成 HELD')
one([326], 'LABEL', "k in 'LKp' and not v.get('na') and v['interval'] and abs(r[:, j].mean() - p['primary'][k]) > r[:, j].std() + 1e-12", 'L、K、p 的点值离它一千次重抽的均值不能超过一个标准差。', doc('29', 'L, K and p lie where their replicates do'),
    '一条统计上的粗界，不是登记规则。靠少数几个动作很多的窗撑起比值时差距最大；五窗以上、每次重抽都有值才查。照中位数与均值的关系，点值落在重抽的中段时差不会超过一个标准差，造不出误拒',
    label_free='部分：能用造数的窗和登记的重抽流先试', checked='tmp_F/t4_ratio.py：S7 的重抽流、5858 窗、5 到 12 个有动作的窗、个数极不均匀，十二万五千多种里没有一种被拒，最大为 0.82 个标准差。' + CHK)
one([332, 336, 339], 'SELF', "p['windows'] != n; not (q['equal'] is True and q['item12_sha256'] == q['hook_sha256'] ... and q['draws'] == 20 * (n - p['empty_pool_windows'])); d['seed'] != seed or d['site_index'] != 7 or ... d['absent'] != P3.ABSENT ...",
    '投影要对着全部窗、用 12a 实际抽到的供体（每窗 20 个或供体池空）、写明种子、位置 7、程序摘要和不算的四项。', REG + ':36 “The analysis recomputes the digest of the donor sequence ... the analysis fails for that seed if they differ”；同页 38 行（不算的四项）',
    BYBUILD + '两个供体摘要不等时投影自己先停、存成失败，那时到不了这里，由第 650 行拒')
one([344, 348, 351], 'SELF', "not math.isclose(c[a], c[m] / k, rel_tol=1e-12); a[k] + b[k] != c[k]; c[x] > c[y]", 'L、K、p 要等于自己的命中数除以个数，换与没换两组相加等于总数，命中数不多于个数。', doc('29-31', 'L, K and p of every version = their own counts ... switch and stay add up to the primary version, no more hits than losses or actions'),
    BYBUILD + '个数是整数，同一批动作分两组。六条里并列最优时按登记取最小原始号（REG 第 31 行），会改变一个动作算“换”还是“没换”，不改变相加')
one([355, 356, 359, 360], 'SELF', "not number(m) or (r[k]['actions'] is None) != (0 < m <= 4 and r[k].get('suppressed_small_cell') is True); not number(r['S0_top1_outside_its_six']['windows'])", '原始号的几个计数要有，一到四窗时动作数盖住。', REG + ':33 “Whether a selected ID left or entered the other input’s retained set is recorded”；同页 42 行（四窗以下）',
    BYBUILD + 'projection39.py:168-178 按同一条件写')
# ------------------------------------------------------------------------------------------------ item 12b, endpoint
one([367, 372, 373, 374, 378], 'SELF', "wrong = [...]; [] if set(v) == {'n'} else [...]; not (number(v['mean_m']) and number(v['median_m'])); not band(v['A95']) or v['undefined'] != 0", '12b 的每一格都要在；四窗以下只留窗数；其余均值、中位数是有限数，带要有，除非有的重抽里没有这一层的窗。',
    doc('33', 'every cell; the windows add up') + '；四窗以下的规则见 code/profile39.py:15 “four or fewer windows: the count only”', BYBUILD + '窗数少、有的重抽抽不到时带为空并记次数，第 375 行认，写成 HELD')
one([385], 'LEDGER', "m('all') != n - (CV_missing) or sum(m('p%d')) != m('all') or (label != 'CV' and a0 != n - x['a0_missing'])", '12b 各速度层、加速度层的窗数加起来要等于全部窗（去掉没有匀速或没有加速度的）。', doc('33', 'the windows add up'), BYBUILD + '分层只看历史，不看标签，每窗恰好落一层',
    label_free='能：分层和缺项都由历史定；免标签预跑里同一个 profile39 走过，但没有拿这条去核')
one([392], 'SELF', "(d['analysis'], d['arm'], d['unit'], ...) != (P2.ITEM, arm, 'm', ...) or not d['training'].startswith('not done')", '12b 记录要写明种子、哪一份账本、单位、正负号、窗数和程序摘要，并写明训练侧没有做。', '程序自设', BYBUILD + '都是常量')
one([400, 402], 'SELF', "c['cells'][k] != f['cells'][k] for CV; abs(c mean - f mean - v['mean_m']) > 1e-9", 'C 的匀速各格要和 F 逐位相同，C 减 F 要是两者之差。', doc('33', "C has F's constant velocity and C minus F is the difference"), BYBUILD + 'C 用的就是 F 的匀速、窗和分层；1e-9 米远大于末位差。只影响 C 的判定，但 C 拒也使整颗退出码为 1（第 754 行）')
one([408, 410, 421], 'SELF', "P4.EP.check_seed(d['cells'], n, passed); (windows, columns, unit, adapter, seed, arm) != ...; r.shape != (2000, len(want)) or not np.isfinite(r).all()", '终点误差的格子、窗数、列、单位要对，两千次重抽均值齐且有限。', REG + ':105-106 “point, mm, count of supporting scenes, and the cross-scene standard error ... each seed stores, for each field, the 2,000 replicate means”',
    BYBUILD + 'endpoint40.py 自己写完就用同一个 check_seed 查。check_seed 抛的异常由 Seed.ask 第 659 行接住，由第 660 行拒。没过可用性检查的颗只有前三项（REG 第 100 行），这里认')
one([416, 418], 'SELF', "not all(0 <= c[k]['point'] <= c['E_FDE']['point'] for k in ('H_FDE', 'Hdel_FDE')); abs(c['E_FDE']['point'] - native['S0_FDE30_mm']) > 1e-9", '两项终点收益要在 0 和 S0 终点误差之间；E_FDE 要等于原生合计里的 S0 终点误差。', REG + ':87-89（E_FDE、H_FDE、Hdel_FDE 的定义）', BYBUILD + '逐窗就有 0 <= 收益 <= 误差；同一批数两种求和只差末位，远小于 1e-9 毫米（百米级误差的造数 hundred_metres 也过了）')
one([425], 'LABEL', "abs(x.mean() - c[k]['point']) > .2 * c[k]['se_mm'] or not .8 * c[k]['se_mm'] <= x.std() <= 1.2 * c[k]['se_mm']", '终点各项的两千次重抽，均值离点值不超过 0.2 个标准误，标准差在标准误的 0.8 到 1.2 倍之间。', doc('34', 'the replicates belong to the cells'),
    '统计上的界，不是登记规则。最不利是一窗独大：两千次重抽的标准差误差约 2%，离 20% 很远；全体为 0（谁都没出手）时 0<=0<=0，也过。造不出实际会发生的误拒',
    label_free='部分：登记的前两千行抽样是定的，能拿造数的窗值先试', checked='tmp_F/t2_tolerance.py：登记抽样 PCG64(20261115) 前 2000 行、5858 窗；任一窗单独撑起全部时均值差最多 0.087、标准差 0.937 到 1.071 倍；五种厚尾造数各 400 列，差最多 0.072、倍数 0.945 到 1.057。' + CHK)
# ------------------------------------------------------------------------------------------------ product, statistics
one([433, 438, 440, 453], 'SELF', "np.array_equal(e, [x[0, 0] ...]); abs(math.fsum(e) / n - native['S0_ADE30_mm']) > 1e-9; not np.allclose(v['main'], v['second'], rtol=0, atol=h['eps']); W1, W4, W2, main = 各合计之差", '主结果那份记录的误差、主表各列、两遍计算，要和 F 流水、F_statistics 的合计对得上。',
    doc('13-14', "errors = S0 ADE of the F journal; W1, W2, W4 and main = differences of F_statistics' totals; second = main within its own tolerance"), BYBUILD + '误差逐位相同已在封存 F_product 之前核过，两遍计算用同一容差在封存前核过（dual.py），到这里不会才不等')
one([443], 'LABEL', "第 441 行：not all(set(c) >= {'n', 'used', 'empty'} and c['n'] <= n and (c['used'] <= 4 or c.get('point') is not None) for c in h['item_12a'].values())", '12a 六个比值，凡是用到的窗多于四个，就必须有值。',
    '程序自设（check_records42.py:14 “six item 12a cells”），而且和登记的规则相反：' + R3 + ':63 “zero denominator NA”（A04 第 12a 条，NDP/Dense 合同的转录；MTR 照搬 12a，它自己的附录 W 不在点名文件里，我没有核）',
    '已知的误拒。造例：分母“真实收益的均值”为 0（fit29/joint.py:18-20 就不写值）——换入侧是没有一窗有正的换入收益，原生侧是每一窗 Top-1 都已是六条里最好的。正当记录被拒，且是和登记规则顶着。5858 窗里实际不会每一窗都这样，但规则本身写错了方向。ties：六条全重复的窗收益为 0，也往这边凑，要每一窗都这样才行',
    ties=True, label_free='部分：能不能出现由标签定；这条判法本身现在就能用造数证明是错的', checked='已见到：hostile48_5.txt，heavy_2，07 颗 25 窗，“REFUSED F_product: item 12a”，HOLD 后 end；many48_like2.txt 同一真值 native 三个比值在 07、08 都没有值，而主表和补充表照样写出。tmp_F/t3_extra138.py 又核了一遍')
rows[-1]['way_on'] = SEED_WAY + '。只能靠 accept 过；但受理了以后合并的验收还要在 check_extra42.py:138 再拒一次，那里没有 accept'
one([472], 'BOTH', "absent, small = fields31.missing(...); bad += [who + str(x[1]) for x in absent if x[0] == seed]", '全表的 79 个名字都要在；19 个共用项窗数多于四时均值、带、中位数、四分位都要是有限数。', doc('15-16', 'every name of the whole table'),
    '名字随数据出现：label_ 开头的要至少一窗有标注且换入候选不少于两个；alignment_ 开头的要至少一窗候选不少于 32 个。哪一类一窗都没有，正当记录就被拒。真名单上不会发生；窗数一到四时只写窗数，算 HELD。重抽里抽不到的次数用 nanquantile 略过，带仍有值，不误拒',
    label_free='部分：候选数在账本里，现在就能数；有没有标注要开标注文件', checked='造数里有一窗没有标注（makeup41.py:11），照样过。' + CHK)
one([474], 'SELF', "k not in check_statistics31.NAMES + fields31.KEYS", '统计表里不许有登记以外的名字。', doc('15-16', 'every name of the whole table'), BYBUILD + '名字由同一个程序写')
one([477, 483, 492], 'SELF', "t[k]['n'] != size or size > 4 and abs(t[k]['mean'] - mean) > 1e-9; abs(t['E']['mean'] - fsum(errors)/n) > 1e-9; abs(S 的平均收益 - (S0 - S_native)) > 1e-9", '统计表的七行、平均误差和 S 的合计，要等于从 F 流水重算的数。', doc('16-17', 'the inputs S chose give the native S total; windows and mean of E, H, Hdel, Hdelall, W, CV and model_minus_CV = those worked out from the F journal'),
    BYBUILD + '重算的是同一批数，只差末位；1e-9 毫米有上千倍余量。S 在两个重复的对象之间选哪个，编号在两处是同一个，误差也一样，不影响')
one([479, 499, 553], 'SELF', "h['gate'] != p[0]['gate']（统计、动作、决定量各一处）", '几份记录写的可用性检查结果要一字不差。', doc('15', 'same gate as F_product'), BYBUILD + '同一个对象写了几遍')
one([481], 'SELF', "t['model_minus_CV']['n'] > 4 and h['gate'] != fields31.gate(items18_k31.usability_gate(t))", '可用性检查的结论要等于用登记规则对表里 model_minus_CV 那一行再判一次的结论。', R3 + ':59 “requires the upper endpoint (bootstrap quantile 0.975) ... strictly below zero”', BYBUILD + '同一行数、同一个函数；数经 JSON 存取不变。上端正好为 0 时两边都判不过')
one([487], 'SELF', "set(h['choices']) != CHOSEN or any([r['outer_fold'] for r in x] != list(range(5)) or not all(r['chosen'] for r in x) ...)", '每个臂五折都要有所选的参数。', doc('16', 'five folds per arm'), BYBUILD + '拟合走完就有五折')
# ------------------------------------------------------------------------------------------------ acted, decision
one([504, 509, 511, 515, 517], 'SELF', "np.isin(x, (0, 1)); can != [r['rows'] > 1 + r['order_rows']]; h['counts'][k] != dict(acted, abstained, not_replaceable); (x & ~can).any()", '出手标志只能是 0 或 1，个数要对，没有可换对象的窗不能出手。', doc('18', 'a flag of 0 or 1 per arm and window'), BYBUILD + 'staged_r11.py:206-209 写之前已核过同样的条件')
one([519, 523, 528, 531], 'SELF', "C|F0 == can and M1 == N6|F0; counts S|F0 == native27; S|F0 == (S_choice >= 0); Sdonor|F0 == (Sdonor_choice >= 0) and np.isin(j, np.arange(-1, most))", 'C 能出手就出手，M1 跟着 N6，S 和 S_donor 的标志要和各自选的编号一致。', doc('18-21', 'the S flags = the inputs S chose ... M1 acts where N6 does; C(F0) wherever there is an input to replace'),
    BYBUILD + '标志和编号由同一次打分写出。S_donor 的编号是供体窗里的编号，这里只核不超过最长菜单')
one([532], 'SELF', "(t[k] != t['baseline'])[~x].any()", '说没出手的窗，收益要逐位等于 C-eval。', doc('20', 'an arm that did not act has the gain of C-eval bit for bit'), BYBUILD + '不出手的窗直接抄 C-eval 的数。反过来出手而收益没变（例如换成重复的预报）不拒，只写 HELD')
one([534, 543], 'SELF', "y == INF and on[k][fold == a].any(); x >= y and (one & ~six)[at].any() or x <= y and (six & ~one)[at].any()", '门槛为无穷大的折不能出手；N6-1se 和 N6 谁多谁少要跟门槛高低一致。', doc('21-22', 'no action where the threshold of the fold is infinite; N6-1se and N6 are nested as their thresholds are'), BYBUILD + '两臂用同一个分数、各自的门槛，都是“大于才出手”，门槛相等时出手的窗相同')
one([559, 563, 565, 569], 'SELF', "np.isin(v[k], (0, 1)); v['fold'] == fold; (v[k][~can] != 0).any(); (abs(x) > .9 * v['residual_N6_mm']).any()", '决定量那份记录的标志、折、空处要对，投影不能比残差长度允许的更长。', doc('25-28', 'windows and folds are those of the F journal ... is no longer than the residual allows'),
    BYBUILD + '第 568 行的界能证明：三十帧平均长为 1 的方向，单帧最长 30，所以投影（米）最多是三十帧残差长度之和的 30 倍，而这个和（米）是平均长（毫米）的 0.03 倍，合起来正好 0.9 倍；取等要残差全在一帧，末位差也只在那时要紧，实际没有')
one([567], 'LABEL', "any((v[k][can] <= 0).any() for k in ('residual_N6_mm', 'residual_S_mm'))", '凡是有可换对象的窗，预测残差的长度必须大于 0。', '程序自设（只写在 check_records42.py:567 的拒绝语里；负责人要这三个量见 ' + EVI + ':12）',
    '会误拒，但实际碰不到：岭回归给出的六十个数全部正好为 0 才会触发。造例：训练窗的残差全部正好是 0（每窗的真值就等于修正后的 S0），中心为 0、系数为 0，预测就是 0；拟合本身照样走得通',
    label_free='部分：只有造的真值能触发')
one([572], 'LABEL', "zero = int((axis & (x == 0)).sum()); if zero or h['counts'] != dict(...)", '有方向轴的窗，投影不能正好为 0；四个计数要和数组一致。', '程序自设（只写在拒绝语里：“projections of exactly 0 ... N6 scored other windows”）',
    '会误拒，但实际碰不到：登记的打分（cl259_core.py 的 n6_corr，fit29/independent.py:87 “if proj!=0”）把投影为 0 当作不出手，完全合法；这里见到一个就拒。造例：某窗预测残差和方向轴正好正交，或预测残差正好为 0（和上一条同一情形）。计数那半条由同一批数组算出，不会不等',
    label_free='部分：双精度下正好为 0 只有造的真值能触发；真标签下概率可以当作 0')
one([576, 587], 'SELF', "on = axis & (x != 0) & (abs(x) > tau[fold]); np.array_equal(on, flags[1]['N6|F0'] == 1)；N6-1se 同", 'N6、N6-1se 恰好在投影绝对值大于该折门槛的窗出手。', doc('25-26', 'N6 acted exactly where the size of the projection is above the threshold of its fold, N6-1se above its own'),
    BYBUILD + '比的是打分时用过的同一对双精度数，存取不变；投影正好等于门槛（门槛是分位数，可能就是某窗的分数）时两边都判不出手')
one([581, 591], 'SELF', "any(r != {k: q[k] for k in r} ...); chosen alpha 相同而 residual_S_mm != residual_N6_mm", '决定量那份记录里的所选参数要和统计表的一样；N6 和 S 选了同一个拟合时两列长度要逐位相同。', doc('26-28', 'thresholds and choices are those of F_statistics ... where N6 and S chose one fit their lengths are equal'), BYBUILD + '同一次拟合、同一个数组')
one([598], 'SELF', "d = lam * long - tau; clear = at & (abs(d) > 1e-6); not np.array_equal(flags[1][k][clear] == 1, d[clear] > 0)", 'N1、N2、CG 恰好在预测残差长度过门槛的窗出手。', doc('28', 'N1, N2 and CG acted by that length'), BYBUILD + '先乘后平均的次序不同，只差末位，1e-6 以内的窗不判，正好等于门槛的也在其中')
# ------------------------------------------------------------------------------------------------ opening, wrapper
one([630, 666, 667], 'ENV', "if blob is None: bad.append(arm + ': absent')；if passed is None: bad.append('gate not known: ...')", 'F 的六份记录（C 走完时还有两份）都要在，至少一份能读出可用性检查的结论。', doc('8', 'every record  of this seed'),
    '记录没写成先停在 HOLD records_open（seed41.py:293，finish/accept/end）；人受理了缺的那份，这里仍会再拒一次，要第二次受理。缺 F_statistics、投影、12b、终点或 C 的两份时，合并的验收还会再拒（F-59 到 F-63），那里没有 accept。连 F_product 都没有时 records_open 只给 finish/end')
one([650], 'LABEL', "wrong += unknown(arm, h)；wrong.append(arm + ': arrays, ...')；d['status'] != 'complete' and d != P3.not_run(self.seed, 'usability_gate') -> wrong.append(d['failure']['category'])；except Exception -> 'not readable'；bad += wrong",
    '每份记录的头、数组（齐、长度对、都是有限数）、每一处的种类和长度都要是 SHAPES42.txt 认得的；存成“失败”的分析也在这里被拒。', doc('9-11', 'every other entry at a place, of a kind and length that SHAPES42.txt knows ... A place that is refused only because no made-up run ever showed it is for a person to judge'),
    '两条路会拒正当的记录。一，白名单：开标签后出现一种造数没见过的写法（新的带数字的话、超过四十个字的话、没见过长度的表）就拒；空格子总是放行。我把随标签变的写法逐个对过 SHAPES42（执行窗缺项的话、无穷门槛、没过可用性检查、只有计数的格子、“无法判断/至少150窗口”），都在。'
    '二，投影、12b、终点三项里哪一项因标签而停（各自接住，存成失败、带类别），先是 HOLD records_open 要一次 accept，再在这里拒、要第二次 accept；合并的验收还会第三次拒，那里没有 accept',
    label_free='部分：换造数真值能多见几种写法；真账本配造数真值（chain48.py）能补上只在 5858 窗才有的写法', checked='SHAPES42 由完整造数颗生成，另有 V/records/stops47 的 15 种真值没有遇到不认得的写法。' + CHK)
one([658, 660], 'SELF', "try: check(*args) except Exception as e: bad.append('%s: %s' % (arm, type(e).__name__))", '任何一条检查自己抛异常，也算这份记录被拒。', doc('655', 'A fault names the record and leaves the others'), '接住异常的地方：检查程序自己的毛病也会显示成“F_x: 异常名”。前面各条里没有我找得到的会随标签抛出的地方')
one([686, 690], 'SELF', "passed and doc('F_projection')['status'] != 'complete'; not passed and status == 'complete'", '过了可用性检查的颗投影要算，没过的不能有投影的数。', REG + ':44 “site values and readings need at least two seeds that pass the usability gate”', BYBUILD + '过了却没算时先由第 650 行以类别拒；这两行只在写错了类别时才轮得到')
one([707], 'ENV', "except Exception as e: ... bad.append('C: not readable, ' + type(e).__name__)", 'C 的流水要读得出。', doc('36', 'C_product'), 'C 是空文件或头坏了才会；没有 C 的两份记录时变成“refused”（第 709 行）。F 的判定不受影响，但整颗退出码仍是 1')
one([721, 722], 'SELF', "head['seed'] != self.seed or head['formal'] != self.pin or same(c) != same(self.rows) or [r['selected'] for r, _ in c] != at", 'C 流水要对着同一颗、同一份 F，窗、对象、匀速误差一样，用的是 F 选定的对象。', doc('5-7', 'C names the input S chose, the same as F_statistics ... the rows of C are those of F'), BYBUILD + 'C 这一遍就是拿 F 封存的选择去读的。C 的名单和 F 不同，跑的时候先停，归别的区')
one([727, 729], 'SELF', "np.array_equal(v['locked'], [r['fixed'] ...]) and np.allclose(v['locked'][:, 3], x[0, 0], atol=1e-6); np.allclose(v['transfer'], locked[:, 3] - locked[:, 4], atol=1e-6)", 'C 的五个定死的选择要和 C 流水一样，C-train 的收益要是两列之差。', doc('36', 'locked = the five choices in the C journal; transfer = S0 minus the C-train choice'), BYBUILD + '同一批数')
one([734], 'SELF', "(x[:, 1] != x[:, 0])[N6 没出手].any() or (x[:, 2] != x[:, 0])[S 没出手].any()", 'F 说 N6 或 S 没出手的窗，C 上它们的误差要逐位等于 C-eval。', doc('22-23', 'on C, S and N6 differ from C-eval only where they acted'), BYBUILD + '没出手的窗用的就是同一条轨迹')
one([761], 'SELF', "code = 1 if f or state == 'refused' else 3 if state == 'not there' else 0; sys.exit(code)", '把上面的结论变成退出码：0 收，1 拒，3 是 F 收而 C 不在。', doc('46-47', 'Exit 0: F accepted ... 1: something refused, each reason named. 3: F accepted, C is not there'),
    '不是一条规则。seed41.py:319 收 0 和 3；1 就 HOLD；被杀或没有最后一行判词算 -1，只给 check/end。按 SCIENCE_LOCK 第 11 行，06 的验收不过就先不起 07、08、先报负责人')
# ------------------------------------------------------------------------------------------------ check_extra42.py
one([66, 70, 73], 'ENV', "len(have) != 1; sha256(F) != state['receipts']['F']; names not in (None, ids) or state['seed'] in parts", '重做合并时，三颗的每份记录恰有一份、F 和收条一致、三颗同一份窗口名单。', docx('2-3', 'It repeats the joint step in memory from the sealed records of the three seeds'), '异常由第 241 行接住：“the joint step cannot be repeated”。joint41.py:34-35 刚用同样的件做成过一遍，这里不会才不行，除非文件在这几秒里坏了；三颗名单不同先停在合并', prog=X, label_free='能：名单和收条不含标签的数')
one([102, 246], 'LABEL', "e['status'] == (0 if passers else 3)；primary、supplement 都要绑上；statistics、projection、profile、endpoint 的 note 都要是 'recorded'", '只要有一颗过了，合并就要以 0 结束，主表、补充表和四份私有件都要写成。', docx('6-8', 'what is due is asked for on its own: the exit status, main table and supplement as soon as one seed passed'),
    '程序照设计保住主表、只缺补充表时（退出码 5，mtr_parent29.py:85-90），验收照样拒。补充表因标签而缺，只可能是末位差超界（见 F-57）；状态 4、6 是主表没写成，那时主表没写出，属合并区。没有一颗过时应为 3，这里认', prog=X,
    label_free='部分：真账本配造数真值的合并已走过一批', checked='many48_*.txt（25 窗、15 种真值）合并全部 status 0、补充表 formed；hostile 的 stands_still、exact_cv、cv_near 三颗都没过，合并 3、验收 2')
rows[-1]['main_state'] = '主表已写出 / 主表没写出'
one([126, 128, 132, 134, 136, 265], 'SELF', "len(x) > LONGEST and not names_of_cells; k in names or x in names; set(x) != set(ABSENT) ...; k in ABSENT and x is not None ...; not stated", '合并写出的件里不许有长过五的表、不许有窗名；不算的四项要写明不算，不能有数。', REG + ':42 “No scene key and no action key is exported”；同页 38 行（不算的四项写成缺）', BYBUILD + '最长的登记表是五项合并字段；被盖住的格子名单（projection 的 suppressed）另外放行。265 是把这几条和 item 12a 那一条、reported() 的结果一起收进来的行', prog=X)
one([138], 'LABEL', "for s, c in v['per'].items() if c['used'] > 4 and c.get('point') is None", '合并统计件里 12a 的每颗每个比值，用到的窗多于四个就必须有值。', '程序自设（check_extra42.py:119 “What no member may hold”没有说到它），和登记的规则相反：' + R3 + ':63 “zero denominator NA”',
    '和 check_records42.py:443 同一类误拒，更重：造例相同（分母“真实收益的均值”为 0），那一颗受理过了，合并照样把主表、补充表写出，然后在这里必拒，而且没有人能受理。5858 窗下实际不会出现，但改件时两处要一起改：used > 4 而没有值，应当写 HELD。ties：六条全重复的窗收益为 0，也往这边凑', prog=X,
    ties=True, label_free='部分：能不能出现由标签定；判法本身现在就能用造数证明是错的', checked='tmp_F/t3_extra138.py（只调用 joint.placebo 和 check_extra42.contents）：真实收益全为 0 的 25 窗，比值没有值、used 25，contents 就报“25 windows and no value”。整遍还没走到这里：heavy_2 在 07 颗回了 end（hostile48_5.txt）；many48_like2.txt 说明合并本身照样写出两张表')
one([149, 269], 'LABEL', "[r['member'] for r in rows] != members；(held if why and own else bad).append('%s, %d blank cells, %s')", '补充表每颗一行、两颗以上加一行平均；除了封存件自己说明缺执行窗份额的那几列，不许有空格。', docx('7-8', 'no blank cell in the supplement but where the sealed record of a seed itself says why'),
    '补充表的四个量在末位差超过容差时整颗留空（fit29/gain20.py:57-58 返回 None），执行窗那几列在合并时重核不过也留空；这两种封存件里都没有理由，就在这里拒，没有人能受理。造例：一窗误差大到加减的末位差超过容差。百米级误差的造数没有触发，实际不会', prog=X,
    label_free='部分：换造数真值和真账本先走', checked='many48_*.txt 15 种真值（含 hundred_metres）补充表都是 formed、执行窗 same_read；hostile 各整遍合并验收为 2，没有空格被拒')
one([170, 248], 'SELF', "'C' not in state['receipts'] and not state['failure'] and (Path(f) / 'C').exists()；248: bad += lost", '过了的颗，盘上有 C 的流水，收条里就要有它的摘要或失败的缘由。', docx('8', 'for every passing seed whose C journal is sealed its C status and its table of C against F'), '状态由 staged_r11.handed 写，两样必有其一。248 只是把 due_of_C 的结果收进来（177、179、181 也从这里进）', prog=X)
one([177, 179, 181], 'BOTH', "x.get('state') != 'received'；s not in tables；'joint' not in tables", 'C 的流水封了的颗，C 要被合并收下，并有 C 对 F 的表；都有时还要有三颗合起来的表。', docx('8', 'its C status and its table of C against F'),
    '某颗 C_product 没写成、由人受理了，合并时 C 是 None，这里必拒，没有人能受理。paired() 里容差不过或算不出也只记异常名（staged_r11.py:570、577），同样在这里拒。C 整条没走成（没有收条）只算 HELD，退出码 3', prog=X, label_free='部分：C 的名单、菜单不含标签，对 F 的表含', checked='造数整遍里三颗都有 C，全部收下。' + CHK)
one([194, 195], 'LABEL', "d.get('status') != 'complete' -> bad.append('projection, joint step' ...)；各颗 x['status'] != 'complete' and d['gates'][s]", '投影这一件，合并一级和每个过了的颗都要算成。', '程序自设（check_extra42.py:11-12 “Then it says what a member itself reports as failed or as held back”）；而登记写明 ' + ADD + ':190 “A failure of this addendum’s computation does not stop the host’s registered endpoints”，REG 第 60 行同',
    '某颗的投影因标签而停（例如 1 毫米核对、余项界），那一颗由人受理过两次，到这里仍必拒，没有人能受理。主表不受影响，但 joint 永远不算做完。登记的读法是“这一项写成读不出”，不是停', prog=X, label_free='部分：投影自己的停法归别的区；这条的后果现在就能用造数走一遍（没有人走过）', checked='没有：造数整遍里没有一次投影失败后受理再合并的例子（我没找到记录）。' + CHK)
one([212], 'LABEL', "not x or x['status'] != 'complete' -> bad.append('item 12b, arm %s, %s: %s')", '12b 每颗（没过的也算）和每个有 C 的颗都要算成。', docx('11-12', 'Then it says what a member itself reports as failed or as held back'), '某颗的 12b 停了、由人受理，这里必拒，没有人能受理。12b 里没有随标签停的地方我没找到，所以多半是程序或盘的毛病', prog=X, label_free='部分')
one([219, 220], 'LABEL', "d.get('status') != 'complete' -> bad.append('endpoint aggregates, joint step: ...')；各颗同", '终点误差合计，合并一级和每颗都要算成。', docx('11-12', 'Then it says what a member itself reports as failed or as held back') + '；而登记写明 ' + REG + ':131 “A failure of this computation changes no other product and asks for no second read”',
    '某颗的终点误差没算成、由人受理，这里必拒，没有人能受理；主表不受影响。只有一颗或没有一颗过时有 reason，写 HELD，不拒', prog=X, label_free='部分')
one([224], 'SELF', "'absent' in d['beside_the_tables'] or any(d['gates'].get(s) is None for s in SEEDS)", '合并统计件要有三颗的全表和表旁的几项。', docx('6-8', 'the four members beside them'), 'F_statistics 没写成而由人受理的颗，全表是空，这里必拒，没有人能受理；表本身不随标签缺', prog=X)
one([234, 253, 256, 262], 'SELF', "e['second_read_requested'] is not False；e[k] != want[k]（除 at_ns）；不该有的件在；have != files[name]", '合并写出的每个件要和在内存里重做一遍得到的字节一模一样，收条除时间外也一样，且不要求再读标签。', docx('2-5', 'It repeats the joint step in memory ... and asks for the same bytes in every member'),
    BYBUILD + '同一批封存件、同一程序、线程都定为 1（parent41.py:59），重做逐位相同；没有随时间或随机的量', prog=X, checked='造数整遍（25 窗）合并验收过了，也就是逐位相同；5858 窗上还没有结果。' + CHK, label_free='能大半：真账本配造数真值走一遍合并和验收就验到（chain48.py）')
one([244], 'ENV', "p.name not in N.values() -> ': does not belong in this folder'", '合并的文件夹里只能有那八个文件。', docx('10-11', 'The folder holds these eight files and no other'), '写盘失败重试会留下“名字.unfinished_k”（store41.py），表都写成了也会因它被拒；再起 joint 是新文件夹，通常就过', prog=X, label_free='能：和标签无关',
    way='再起一次 joint：写进新的 aNN，盘好了就过。这是合并验收里唯一一类重起能过的拒绝')
one([252, 272], 'SELF', "except Exception as x: bad.append('what is due cannot be judged: ...')；bad.append('%s: %s' % (name, type(x).__name__))", '核对某个件时程序自己抛了异常，也算拒。', '程序自设', '接住异常的地方。件缺了（补充表没写成）读不到，也从 272 出来', prog=X)
one([281], 'SELF', "return 1 if bad else 3 if away else 2 if held else 0；sys.exit(code)", '把上面的结论变成退出码：0 齐，2 有格子被盖住，3 某颗没有 C，1 拒。', docx('19-21', 'Exit 0 complete; 1 something absent or wrong'), '不是一条规则。0、2、3 都算过（joint41.py:50）；1 没有任何受理的口子，这是整张清单里合并验收和单颗验收的差别所在', prog=X)
one([36], 'BOTH', "return 1 if absent else 2 if held else 0；sys.exit(code)", '统计件三颗全表的名字齐、19 个共用项各有六个量。', '程序自设（check_statistics31.py:1-6）', '没有哪一步会起这个程序：check_records42.py 只借它的名字表，check_extra42.py:13-14 说“也由它看”，由人手工跑。退出码 2 是有格子只有计数，不等于拒', prog='check_statistics31.py',
    reached='not_after_open', stops='验收', state='主表已写出', depends='不依赖：不在正式流程里', way='没有步骤等它的退出码；人看了再说', label_free='部分：和 F 里第 472 行同一套规则', checked='没有（我没找到它在这一版整遍里的记录）')
OUT.write_text(json.dumps(rows, ensure_ascii=False, indent=1), 'utf-8', newline='\n')
print(len(rows), 'entries', sum(len(r['members']) for r in rows), 'members')
