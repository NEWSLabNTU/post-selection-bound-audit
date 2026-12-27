import json
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'rows' / 'E.json'
T5 = 'D:/Codex/2026-10-23/task-5/'
G = T5 + 'cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_s_donor/code/projection_sign/governing/projection_sign/'
REG = T5 + 'cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md'
IMPL, AMD, ADD = G + 'IMPLEMENTATION_SPEC_v1.md', G + 'SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md', G + 'ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md'
S, P, E, F, D = 'staged_r11.py', 'projection39.py', 'endpoint40.py', 'profile39.py', 'decision42.py'
W = 'projection_sign/womdr/'
REAL = '12-24 真账本免标签预跑（三颗各 5858 窗，替身真值，C 也走到底）走过这里，没停（那之后 staged_r11.py 只多了 F_statistics 里 Sdonor_choice 一列和说明，这几行没动）；15 次造数整遍也没停'
MADE = '真账本上还没走过；15 次造数整遍的合并都走过，没停（真账本接造数真值的整遍正在 241 上跑）'
NONE = '没有：没有哪次跑到过这一行'
AGAIN = 'stage 一次（真值还在内存，整段重算）；同样的字节会同样再停，再停就只能由负责人回 end：这一颗花掉，没有交接，07、08 和合并都不起'
SIDE = '程序自己先 finish 两次（重读一遍 F 账本再算），算得出就过；同样的错会同样再来，然后停在 records_open 等人回 accept；接着验收拒绝（check_records42.py:646-647），要第二次 accept，才交接'
PART_C = '停在 C_failed 等人：stage（连 F 整段重算，同样的字节同样再停）或 accept（这颗不带 C 往下走，验收退出码 3，算过）'
JOIN = '合并不读标签，可以重起；字节和程序不变会原样再停，要先换回好的文件或改程序；三颗封存的记录不动'
CAUGHT_J = '不用谁放行，主表照样写出；重起合并会得到同样结果；合并验收退出码 1（check_extra42.py:195、212、219），所以 parent41 不算合并做完'
rows = []


def add(members, reached, kind, condition, meaning, source, stops, main_state, main_depends, way_on, label_free, checked, ties=False, note=''):
    file = None
    out = []
    for m in members:
        if isinstance(m, str):
            file = m
        else:
            out.append('%s:%d' % (file, m))
    rows.append(dict(id='E-%02d' % (len(rows) + 1), members=out, reached=reached, kind=kind, condition=condition, meaning=meaning, source=source, stops=stops, main_state=main_state,
                     main_depends=main_depends, way_on=way_on, label_free=label_free, checked=checked, ties=ties, note=note))


# ---------------------------------------------------------------- before the first window
add([S, 402, 403, 404, 405], 'not_after_open', 'LEDGER', 'need(seed==view.seed==binding.seed and ...); need(len(set(ids))==len(origin)==n==binding.counts[0]); need(len(view.cuts)==2 ...); need(view.table[0].shape==(9,) ...)',
    '种子、名单（不重、数目对）、历史分层切点和修正表的形状必须对', '程序自设', '这一颗的主结果', '没封存', '依赖，名单和修正表进主结果',
    '第一次起跑时在开标签之前：退出码 10，什么都没花，改好再起', '能：名单和表都不含标签', REAL, note='标签在 F 的第一窗才打开（common41.stage 的 stream），这几行在它前面。只有人回了 stage、整段重来时才会在开标签之后再走一遍，那时停就是 stage_failed')
add([P, 67, 69], 'not_after_open', 'SELF', "C.check_sha(PKG / rel, sha, rel); need(Path(m.__file__).resolve().parent == PKG / 'womdr', 'another womdr is loaded')",
    '随包的登记文件逐个对摘要，载入的模块必须是包里这一份', '程序自设（projection39.py:65 "Before any label is read: the packaged bytes ... Raises."）', '这一颗的主结果', '没封存', '不依赖，保护的是投影那一项；但它没被接住，停的是整颗',
    '第一次起跑时在开标签之前：退出码 10，什么都没花', '能：只对文件摘要', REAL, note='staged_r11.py:406 调用。回 stage 重来时在开标签之后再走一遍；那之间有人动过程序文件，才会在标签开着时停')
add([W + 'common.py', 79, W + 'projection_sign.py', 44, W + 'projection_sign_joint.py', 29, 35, 38, 40, 41, 43, 44, 45, 46], 'joint', 'SELF',
    "if got != want: raise Stop('input_digest', ...); if ... sha256_file(path) != PB.CORE[rel]: raise Stop('projection_binding', 'core module'); if len(found) != 1: raise Stop('frozen_literal', ...); if len(clauses) != 3: raise ...",
    '合并时再读一次登记的措辞和三个核心程序：摘要不变，每句措辞在登记文件里恰好出现一次', AMD + ':40 "Unequal donor digests or any exception give a failed state for this analysis"', '只这一项分析 / 验收', '主表没写出',
    '不依赖，只管投影那一页的措辞和核心程序', CAUGHT_J, '能：只对文件摘要和登记文本', '每颗开标签前 ready() 走同一套，真账本预跑过；' + MADE,
    note='合并里由 projection39.together 接住（:272），主表接着写。开标签前由 ready() 走一遍（那时停不花标签）。单颗验收也会调 load_core（check_records42.py:313），不对就报 F_projection 不过')
# ---------------------------------------------------------------- journals and records
add([S, 64, 103, 104], 'after_open', 'SELF', "need(isinstance(v,str) and len(v)==64 and all(c in '0123456789abcdef' for c in v)); source=pin(source), order=pin(order),index=pin(index),formal=pin(formal) if formal else None",
    '账本、顺序账本、名单、F 日志的摘要必须是 64 位十六进制串', '程序自设', '只这一项分析 / 这一颗的交接', '已封存', '不依赖（开标签以后只剩 C 日志的头走这里）', PART_C, '能：摘要来自放行件和刚封存的 F', REAL,
    note='F 日志的头在开标签之前就写好了，那时停不花标签。第 64 行是公用函数，合并里也用，各处后果写在各自那条（E-21、E-22、E-30、E-35）')
add([S, 68], 'after_open', 'BOTH', 'finite(x,(30,2))', '匀速外推的轨迹、C 上五个固定预测，都必须是 30×2 的有限数', '程序自设（:71 "Compute private losses, never a second selection or fit."）', '这一颗的主结果 / 只这一项分析 / 这一颗的交接', '没封存',
    '不依赖，匀速那一列只进门槛和统计表；但用在 F 流里没被接住，停的是整颗', 'F 流里：' + AGAIN + '。C 里：' + PART_C, '能：匀速轨迹开标签前就查过有限（ledger41.py:201）；C 的五个预测是有限数相减', REAL,
    note='同一行两处用：:417 在 F 流里（停整颗），:81 在 C 里（只停 C，那时主结果已封存）。按构造不会停')
add([S, 110, 132], 'after_open', 'ENV', 'need(not self.sealed and self.out.write(b)==len(b)); need(self.out.seal_and_verify(token)==token)', '日志写了多少就得落盘多少，封存后读回的摘要要对得上', '程序自设（:45 "must sync, verify bytes on private storage"）',
    '这一颗的主结果 / 只这一项分析 / 这一颗的交接', '没封存', '依赖，F 日志是主结果的来源记录；C 日志不依赖', 'F 日志：停在 stage_failed，腾出盘后 stage 一次通常就过。C 日志：停在 C_failed，stage 或 accept', '不能：看当时的盘', REAL,
    note='盘满时真正抛出的是 store41 的写盘错误，不是这两行；处理的地方一样。写 C 日志时主结果已封存')
add([S, 141, 147], 'after_open', 'ENV', 'need(out.write(b)==len(b)); need(out.seal_and_verify(token)==token)', '每份单独的记录要写全、封存后读回一致', '程序自设（:17 "if that fails, once more under the next free name"）',
    '这一颗的主结果 / 只这一项分析 / 这一颗的交接', '没封存', '依赖（F_product 走这里）；其他记录不依赖', 'keep() 接住，换名再写一次；还不行就由 finish 写到新目录和备用盘，两次后停在 records_open。缺 F_product 时只有 finish 和 end，没有 accept', '不能：看当时的盘', REAL,
    note='同一个 keep() 也接住记录内容算不出来的错。F_product 的内容里要现算 12a（:184 调 fit29/joint.py 的 placebo）和转成 JSON：这两步若有确定性的错，F_product 永远写不出，这颗只能 end。预跑之后 F_statistics 多了 Sdonor_choice 一列，别的没变')
add([S, 117], 'after_open', 'LEDGER', 'finite(order,(n,30,2))', '顺序对照的预测：有几个邻车就有几条，每条 30×2 且有限', '程序自设', '这一颗的主结果 / 只这一项分析 / 这一颗的交接', '没封存', '不依赖，顺序对照不进八列；但在 F 流里没被接住，停的是整颗',
    'F 旁的 O 账本：' + AGAIN + '。C 旁的 O_CERT 账本：' + PART_C, '能：全在顺序账本里', REAL, note='F 的那一份 native.reduce_window 还会再查一遍（native.py:83）')
add([S, 122], 'after_open', 'BOTH', 'need(np.isfinite(v).all())', '写进日志的逐动作误差和增益都必须是有限数', '程序自设', '这一颗的主结果 / 只这一项分析 / 这一颗的交接', '没封存', '依赖，就是逐动作的误差',
    'F：' + AGAIN + '。C：' + PART_C, '能：预测和真值先各自查过有限，差的长度不会溢出', REAL + '（真值是替身）', note='按构造不会停：native.decode 查预测，seed41.py:77-79 查真值')
add([S, 129], 'after_open', 'LEDGER', 'need(not self.sealed and (self.n,self.actions,self.orders)==tuple(expected))', '日志收尾时窗数、动作数、顺序行数要等于放行件里的三个数', '程序自设', '这一颗的主结果 / 只这一项分析 / 这一颗的交接', '没封存', '依赖，少一窗主结果就不是登记的那一批',
    'F：' + AGAIN + '。C：' + PART_C, '能：数账本就知道', REAL, note='paired_feed.py:42 在流的末尾也查同样三个数，会先停')
add([S, 414], 'after_open', 'LEDGER', 'need(i<n and (m.sid,m.superset_index)==(ids[i],origin[i]))', 'F 账本第 i 窗必须是名单的第 i 窗', '程序自设', '这一颗的主结果', '没封存', '依赖，次序决定重抽样和跨种子对齐', AGAIN, '能：名单和账本里就有', REAL)
add([S, 416], 'after_open', 'LABEL', 'y=finite(y,(30,2))', '每窗的真值必须是 30×2 的有限数', '程序自设', '这一颗的主结果', '没封存', '依赖，真值就是主结果的分母', AGAIN, '部分：这一行不会先停，真正会停的是前面扫标签那一处；那一处开标签前不知道', REAL + '（真值是替身）',
    note='seed41.py:77-79 扫标签时已经逐窗查过同样的条件（label_window），在那里停只给 end。到这一行时按构造都过')
add([S, 433], 'after_open', 'BOTH', "except Exception as e: private.failed(...); raise", '收 F、两套拟合、门槛、12a、第二套核对这一整段里任何一处出错，都原样往上抛', '程序自设（:426 "The full F iterator must finish before fit_seed"）', '这一颗的主结果', '没封存', '依赖，主结果就是这一段算出来的', AGAIN,
    '部分：账本那一半能，随标签变的那一半（两套拟合逐位比选择、差不过容差等）要在 fit29 那几区逐条看', '真账本预跑和造数整遍里，这一段都从头走到尾，没有出过错，所以这一行的重抛还没有真的发生过', ties=True, note='它自己不是规则，是出口。标签在这一段里从头到尾开着，F 日志此时可能已经封存，但没有程序从它接着算。转手的规则里有靠并列次序的（compare_fold 逐位比 S 的选择），见 fit29 的条目')
add([S, 434], 'after_open', 'LABEL', "need('F' in receipts and np.array_equal(np.asarray(fbase)[:,0],err))", 'F 日志已封存，而且日志里 S0 的误差与另一处单算的 S0 误差逐位相同', '程序自设', '这一颗的主结果', '没封存', '依赖，S0 误差定出门槛 Delta 和 m', AGAIN,
    '能：两处是同一串运算（three_r3.py:38 与 native.py:62），换什么真值都逐位相同', REAL + '（真值是替身）；另用随机数在本机比过 400 次，0 次不同', note='在 try 之外，没有人接；按构造不会停')
add([S, 206, 207], 'after_open', 'BOTH', "need(set(acted)==set(z.fit.totals)-{'baseline'} and np.array_equal(can,acted['C|F0'])); need(all(v.dtype==bool and v.shape==can.shape and not (v&~can).any() ...))",
    '每个臂都有出手标志；没有替换对象的窗一个臂也不许出手；C(F0) 在有替换对象的窗上全出手', '程序自设（:199 "copied and never worked out from a gain"）', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖，合并不打开 F_acted', '停在 records_open，等人回 accept；验收说 F_acted 不在而拒绝，要第二次 accept；重算会同样再停',
    '能：有没有替换对象只看账本；标志由 score_ext 只在有替换对象的窗上写（cl298_core.py:211、231）', REAL + '（真值是替身）', note='keep() 接住（:164）。按构造不会停')
add([D, 36, 37], 'after_open', 'BOTH', "need(x['ch']['tau'] == six['tau'] and np.array_equal(where, np.flatnonzero(dev.repl & (dev.fold == a)))); need(np.array_equal(x['sc'], np.where(axis & (inner != 0), np.abs(inner), np.nan), equal_nan=True))",
    '抄给 F_decision 的 N6 投影，取绝对值后必须逐位等于 N6 当时用来比门槛的分数', '程序自设（decision42.py:28 "What N6 decided on must be the size of the projection given here."）；负责人 12-23 20:50 的裁定只见于该文件开头，原件不在点名的文件里', '只这一项分析', '没封存',
    '不依赖，拟合的结果原样返回', '什么都不用做：记一个词（box[\'fault\']），拟合和别的记录照常；F_decision 之后写不成', '能：两边取自同一份缓存（cl298_core.py:312-343）', '造数整遍走过，没停；真账本预跑里这一步也走，但它出错不会让预跑停，要看回执的 unrecorded 一栏才知道', note='由 watch().with_port 接住（decision42.py:54）。按构造不会停')
add([D, 69], 'after_open', 'SELF', 'need(set(box) == set(ARRAYS))', '六列都取到了才写 F_decision', '程序自设（:69 "\'fault\' stands in it where they could not be taken"）', '只这一项分析', '已封存', '不依赖', '什么都不用做：没有任何停；验收只多一行 HELD（check_records42.py:677-678）', '能', '造数整遍走过，没停；真账本预跑同上一条',
    note='keep() 接住，试两次后记进 unrecorded。unfinished() 不点名它，所以不停、不等人。验收另有一条：投影恰好为 0 就拒（check_records42.py:570-572），见验收区')
add([S, 272], 'after_open', 'SELF', "need(doc['status'] in ('complete','failed') and (doc['status']=='complete' or doc['failure']['category']))", '四项旁边的分析，各自交回的状态只能是算成或算不成，算不成要带原因', '程序自设（:255 "Whatever goes wrong in one is that document\'s own state."）', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖', SIDE, '能：只看程序自己', REAL)
# ---------------------------------------------------------------- finish() and restore()
add([S, 287, 290, 293], 'after_open', 'LEDGER', 'need((m.sid,m.superset_index)==(h.ids[i],h.origin[i])); need(first[i] is not None and mark(...)==first[i]); need(n==len(h.ids))', 'finish 重读账本时，每窗的误差、保留的六个编号、历史轨迹要与第一遍逐位相同，窗数也一样',
    '程序自设（:283 "The same, or this is not the ledger that was read."）', '只这一项分析 / 这一颗的交接', '已封存', '不依赖；但见备注', 'finish 整个退回，什么都没写；seed41 接住，两次后停在 records_open，可再回 finish 或 accept', '能：两遍读的是同一份钉了摘要的账本', NONE + '：造数整遍里没有一次要重读',
    note='只有某项分析第一遍没算成时才走。次序要知道：finish() 先重读、后补写 F_product（:304-314），所以若 F_product 也还没写成，这里一停它也写不了，那时没有 accept')
add([S, 300, 301], 'after_open', 'SELF', 'need(h is not None); main.independent.compare_indices(draws,len(h.ids))', 'finish 只能在内存里还留着这一颗时叫，重抽样的抽号必须是登记的那一份', '程序自设（:27 "the draws must be the registered ones"）', '这一颗的主结果 / 只这一项分析 / 这一颗的交接', '已封存', '依赖（F_product 没写成时靠 finish 补写）', '停在 records_open；同样的错会同样再停', '能：抽号由固定种子生成', NONE,
    note='若缺的正是 F_product，那时它没封存。按构造不会停：seed41 只在 unfinished 不为空时叫，那时 held 一定还在；抽号还是第一遍查过的那个数组')
add([S, 323, 326, 330, 333], 'joint', 'SELF', "need(sha256(blob).hexdigest()==pin(token)); need((h['version'],h['seed'],h['arm'])==(1,seed,arm)); need(len(rest)>=size); need(not rest)", '合并打开一份封存的记录时，摘要、种子、名字、长度都要对，一个字节不多不少',
    '程序自设（:342 "read(arm) returns the bytes of one sealed record"）', '合并 / 主表的写出', '主表没写出', '依赖（F_product 走这里）', JOIN, '能：对摘要就知道', MADE, note='F_product 坏了没人接：合并退出码 10。别的记录坏了被接住（:371、:380），只少那一项。补交接（seed41.py:513）和合并验收（check_extra42.py:75）也走这里')
add([S, 345, 347], 'joint', 'SELF', "need(arm and state['index']==index and not (failure and kept(receipts,'C_product'))); need(h['index']==pin(index) and h['source']==receipts['F'])", '交接里必须有 F_product，名单摘要与合并的一样，不能既说 C 断了又有 C 的产品，F_product 要出自那份 F 日志',
    '程序自设', '合并 / 主表的写出', '主表没写出', '依赖，F_product 就是主表的来源', JOIN, '能：都是摘要和状态', MADE, note='按构造不会停：没有 F_product 的种子不给 accept，走不到交接。补交接时先试开一遍（seed41.py:507-516），不行就不写交接')
add([S, 365, 368], 'joint', 'SELF', "need(g['source']==receipts[part[0]] and g['index']==index); need(g['formal']==receipts['F'])", '统计表、投影、12b、终点误差、C 的 12b 这五份，各要出自这一颗的 F 或 C 日志和同一份名单', '程序自设（:360 "one that cannot be opened is named and left out, the others go on"）', '只这一项分析 / 验收', '主表没写出', '不依赖',
    CAUGHT_J, '能：都是摘要', MADE, note='接住（:371），记成 not restored，主表照写')
add([S, 378], 'joint', 'SELF', "need(c['source']==receipts['C'] and c['formal']==receipts['F'])", 'C 的产品要出自这一颗的 C 日志和 F 日志', '程序自设（:375 "a record of it that cannot be opened must not hold back the F tables"）', '只这一项分析 / 验收', '主表没写出', '不依赖', CAUGHT_J.replace('195、212、219', '177'), '能：都是摘要', MADE,
    note='接住（:380），这颗在合并里算 C 失败，三颗一起的 C 对 F 也就没有')
# ---------------------------------------------------------------- the C part
add([S, 454, 461, 463, 465, 474], 'after_open', 'LEDGER', "need(cert.seed==seed and tuple(cert.ordered)==ids); need(i<n and (m.sid,m.superset_index)==(ids[i],origin[i])); need((key,slots,outs)==(m.sid,tuple(m.slots),tuple(m.outs))); need(sid==key and tuple(neighbors)==...); need(next(order_iter,sentinel) is sentinel)",
    'C 账本和它的顺序账本，逐窗的编号、车位、候选、邻车次序必须与 F 一样，走完时一窗不多一窗不少', '程序自设', '只这一项分析 / 这一颗的交接', '已封存', '不依赖，C 只在旁边比', PART_C, '能：四份账本里就有', REAL, note='接住（:480）。门槛没过的种子不走 C')
add([S, 457], 'after_open', 'LEDGER', 'CorrectionTable(*view.table)(finite(speeds,(n,)))', '每窗的当前速度必须有限，训练侧修正表才查得出来', '程序自设', '只这一项分析 / 这一颗的交接', '已封存', '不依赖，这里只给 C 用；F 的 W3 用同一张表另算过', PART_C, '能：速度来自历史轨迹', REAL)
add([S, 75], 'after_open', 'BOTH', 'need((act and 0<=k<len(swaps)) or (not act and k==-1))', 'S 在 F 上出了手，选的号就必须是 C 这一窗菜单里的一个替换；没出手就必须是 -1', '程序自设（:71 "never a second selection or fit"）；用固定选择算 C 见 ' + REG + ':148', '只这一项分析 / 这一颗的交接', '已封存', '不依赖', PART_C,
    '能：同一条件在 F 上先查过（fit29/main.py:68、72），C 的菜单又逐窗等于 F 的', REAL + '（真值是替身）', note='按构造不会停。S 的号是同分里第一个，菜单次序两边相同，所以并列不影响这一条')
add([S, 77, 78], 'after_open', 'LABEL', 'c=finite(z.fit.calibration[i],(30,2)); q=finite(z.fit.n6_fixed[i],(30,2))', 'F 拟合出的 C-eval 修正和 N6 修正，逐窗都必须是有限数', '程序自设', '只这一项分析 / 这一颗的交接', '已封存', '依赖这两个修正，但主结果那边已另查过有限（independent.compare_fold）', PART_C,
    '部分：值随标签变；若不有限，F 那边会先停，走不到这里', REAL + '（真值是替身）')
add([S, 475, 476, 477], 'after_open', 'BOTH', 'locked=finite(fixed_losses,(n,5)); w3=finite(transfer,(n,)); base=finite(cbase,(n,3))', 'C 上五个固定预测的误差、训练侧修正的增益、S0 的三种误差，每窗都要有且有限', '程序自设', '只这一项分析 / 这一颗的交接', '已封存', '不依赖', PART_C, '能：前面各步已查过有限，有限数相减不会变', REAL + '（真值是替身）')
# ---------------------------------------------------------------- the joint step
add([S, 498, 504], 'joint', 'SELF', "need(set(parts)==set(three.SEEDS)); need(x.seed==s and x.index==pin(index) and pin(x.receipts['F']))", '合并要三颗齐，每颗是自己的种子、同一份名单，并有 F 日志的摘要', T5 + 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md:62 "the joint consumer requires three completed seed status records"',
    '合并 / 主表的写出', '主表没写出', '依赖，三颗合起来才有主表的合并行', JOIN, '能：都是种子号和摘要', MADE, note='没人接，退出码 10。joint41.py:23 先要三颗的 HANDED，少一颗在那里就停；因此任何一颗以 end 收场，合并就起不来，除非补交接')
add([S, 500], 'joint', 'SELF', 'main.independent.compare_indices(draws,len(ids))', '两万行重抽样抽号必须与登记的那一串逐个相同', '程序自设', '合并 / 主表的写出', '主表没写出', '依赖，带子由它来', JOIN, '能：固定种子生成', '开标签前每颗都比过同样大小的一份（prelabel41.py:73），真账本预跑过；' + MADE)
add([S, 517], 'joint', 'LABEL', "need(report['passers']==ok and report['Delta']==d and report['m']==(threshold[3] if ok else None))", '合并程序给出的过门槛种子、Delta 和 m，必须与这里另算的逐位相同', '程序自设', '合并 / 主表的写出', '主表没写出', '依赖，Delta 定 A 到 E 的档', JOIN, '能：两处是同一串运算（fit29/joint.py:36-42 与本文件 :511-515），什么误差都逐位相同', MADE,
    note='没人接。按构造不会停；一颗都没过时两边都是空，也相等')
add([S, 555], 'joint', 'SELF', "need(not result.frozen_C and tuple(result.internal['passers'])==ok)", '比 C 与 F 之前，C 的结果还得是空的，过门槛的种子与主结果一致', '程序自设（:551 "After F locks. Preserve all F passers, never form a smaller paired subset."）', '合并 / 主表的写出', '主表没写出', '不依赖，只管 C 对 F；但没被接住，而且在写主表之前', JOIN, '能', MADE,
    note='joint41.py:37 在 :41 写主表之前叫它。按构造不会停：:517 和 :524 刚定下这两样')
add([S, 556], 'joint', 'SELF', 'if ok:main.independent.compare_indices(draws,len(parts[ok[0]].errors))', '比 C 与 F 用的抽号，必须还是登记的那一份', '程序自设（:552 "bands use the unchanged shared scene draws"）', '合并 / 主表的写出', '主表没写出', '不依赖，只管 C 对 F；但没被接住，而且在写主表之前', JOIN, '能', MADE,
    note='按构造不会停：同一个数组在 :500 刚比过')
add([S, 562], 'joint', 'SELF', "pin(p.receipts['C'])", '有 C 结果的种子必须有 C 日志的摘要', '程序自设', '只这一项分析 / 验收', '主表没写出', '不依赖', CAUGHT_J.replace('195、212、219', '177'), '能', MADE, note='接住（:570），记进 certificate_failed，主表照写')
add([S, 566], 'joint', 'LABEL', "need(np.allclose(c['W1'],c['W4']+c['W2'],rtol=0,atol=p.product.duals[2]))", 'C 上每窗 W1 要等于 W4 加 W2，差不超过容差 1e-7 毫米', '程序自设；容差见 ' + T5 + 'cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md:47 "两格填 1e-7 和 1e-10"', '只这一项分析 / 验收', '主表没写出', '不依赖，只管 C', CAUGHT_J.replace('195、212、219', '177'),
    '能：三个数由同三个误差相减，差只剩舍入，约 1e-11 毫米', MADE, note='接住（:570），主表照写。按构造不会停')
# ---------------------------------------------------------------- projection39
add([P, 57], 'after_open', 'BOTH', 'if not ok: raise ValueError(why)', '公用的一行：projection39、profile39、endpoint40 里每条 need 都从这里抛', '程序自设', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖', SIDE, '部分：见各条', REAL, note='自己不是规则。开标签前只有 :69 走它；其余各处都被各分析自己接住')
add([P, 85], 'after_open', 'LEDGER', "need(kind[0] == 0 and np.array_equal(on, np.arange(len(on))) and np.all(np.asarray(kind)[1:len(on)] == 1), 'S0 first, then the deletions')", '每窗的动作次序：先 S0，再各个删除，再替换', '程序自设', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖', SIDE, '能：账本里的动作表', REAL,
    note='在 F 流里就发生，由 Held.add 接住（:115），F 照收、主结果照封存，之后才停。native.decode 先要求动作表等于登记的菜单，所以按构造不会停')
add([P, 128, 191], 'after_open', 'SELF', "need(w.id not in self.rows, 'duplicate window'); need(number in C.SEEDS and [r.id for r in rows] == ids and len(pairs) == n, 'one row per window, in order')", '投影这一项手里的窗，要一窗一行、不重、次序与名单相同，供体也一窗一份', '程序自设', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖', SIDE, '能', REAL,
    note='按构造不会停：:414 已逐窗对过名单')
add([P, 133, 196], 'after_open', 'BOTH', "need(away.shape in ((0, 30, 2), (20, 30, 2)) and np.isfinite(away).all(), 'donor directions'); need(d.shape in ((0,), (20,)) and np.all((0 <= d) & (d < n)), 'donors')", '每窗的供体不是 0 个就是 20 个，号在名单之内，方向是有限数',
    IMPL + ':19 "空池传入形状 (0,30,2) 的方向数组"', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖', SIDE, '能：12a 池空就不抽，不空就抽 20 个（native.py:110）；哪些窗池空随标签变，但两种都放行', REAL + '（真值是替身）')
add([P, 134], 'after_open', 'BOTH', "need(np.isfinite(d).all() and np.isfinite(delta).all() and np.isfinite(e).all(), 'non-finite input')", '增益、位移、S0 的误差都必须是有限数', '程序自设', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖', SIDE, '能：预测和真值先查过有限', REAL + '（真值是替身）')
add([P, 147], 'after_open', 'LABEL', "violation = np.maximum(g-b-d, d-g); tol = 128 * eps * np.maximum(1., scale); if not np.isfinite(b).all() or np.any(violation > tol): raise ArithmeticError('remainder bound failure')",
    '每个删除、两种口径，都必须有 g−B ≤ D ≤ g，只许差一点舍入', IMPL + ':13 "容差取 128 × float64 机器精度 × max(1 mm, …)"；' + REG + ':27 "the bound g − B ≤ D ≤ g"', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖，只管 K 的凭据；八列不用它', SIDE,
    '能：这是三角不等式和凸性，什么真值都成立；会不会停只看舍入，舍入也估得出', REAL + '（真值是替身）；另用随机造的数试了 38.4 万个动作（误差近零、位移沿误差方向、坐标大到 5 公里、路径重复），最大超界只到容差的 3.3%',
    note='projection39.seed 接住（:220），记 compute / unexpected_ArithmeticError。路径重复时三个量都是 0，不会停；并列时取编号最小的那条，只改变 switched 等几个计数，不影响这条。一颗算不成，三颗的 S7 读法就整个没有（projection_sign_joint.py:121-125）')
add([P, 149], 'after_open', 'LABEL', "if np.any((d > 1) & (g <= 0)): raise ArithmeticError('gain-side 1 mm check failed')", '误差降低超过 1 毫米的删除，投影 g 必须大于 0', IMPL + ':15 "主格 D>1 mm 的每个动作都必须严格满足 g>0，逐动作断言"', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖', SIDE,
    '能：D ≤ g 成立它就成立；上一条先查，所以这一条单独永远不会停', REAL + '（真值是替身）；上述随机数里也没有一次', note='只有误差加位移大到约 3.5×10^13 毫米时，上一条的容差才会超过 1 毫米')
add([P, 204], 'after_open', 'SELF', "if not seq['equal']: raise C.Stop('donor_sequence_mismatch', 'item 12a and this analysis')", '这一项用的供体次序，摘要必须等于 12a 抽出的那一份', REG + ':36 "the analysis fails for that seed if they differ"；' + AMD + ':40 "Unequal donor digests or any exception give a failed state"', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖', SIDE,
    '能：两份摘要都从内存里同一个 z.placebo[1] 算（staged_r11.py:260-261）', REAL + '（真值是替身）', note='按构造不会停，因此它也核不出抽号本身对不对；抽号对不对由第二套核对（independent.review 里 donor_draws 那一句）管，那一处停的是整颗')
add([P, 210], 'after_open', 'SELF', "need(order == sorted(ids, key=C.utf8_key), 'bootstrap order')", '自助重抽样的窗次序，要按编号的 UTF-8 字节升序', IMPL + ':25 "窗口按 ID 的 UTF-8 字节升序排列"', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖', SIDE, '能', REAL, note='按构造不会停：cl485_core.bootstrap 用的是同一个排序')
# ---------------------------------------------------------------- profile39
add([F, 34], 'after_open', 'BOTH', "need(np.isfinite(x).all(), 'non-finite coordinate')", '12b：两种预测在 1、2、3 秒的纵向误差必须是有限数', '程序自设（12b 的定义只在 profile39.py:2-13 引作 plan v2，原件不在点名的文件里）', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖', SIDE, '能：预测和真值先查过有限', REAL + '（真值是替身）',
    note='F 的那一份在 F 流里发生，由 Held.add 接住（:62）；C 的那一份在 C 流里，也接住。F 的 12b 若没收成，C 的 12b 也必然没有：again() 要用 F 的行（staged_r11.py:252）')
add([F, 95], 'after_open', 'SELF', "need(len(rows) == n == M.shape[1], 'one row per window')", '12b 手里要一窗一行，与抽号的宽度相同', '程序自设', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖', SIDE, '能', REAL)
add([F, 99], 'after_open', 'SELF', "need(len(formal) == n and all(r[:2] == f[:2] for r, f in zip(rows, formal)), 'tiers of F')", 'C 的 12b 每窗用的速度档和加速度档，要与 F 的相同', '程序自设（profile39.py:48 "tiers and constant velocity as F has them"）', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖', SIDE.replace('重读一遍 F 账本', '重读 F 和 C 两份账本'), '能', REAL,
    note='按构造不会停：C 的两档就是从 F 的行抄来的（:49）')
# ---------------------------------------------------------------- endpoint40
add([E, 47], 'after_open', 'BOTH', "need(kind[0] == 0 and len(kind) == len(end) and np.isfinite(J).all(), 'S0 first, every endpoint finite')", '终点误差：第一行是 S0，每个动作的 3 秒终点误差都有限', '程序自设', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖', SIDE, '能：动作表看账本，有限前面查过', REAL + '（真值是替身）', note='在 F 流里发生，由 Held.add 接住（profile39.py:62），主结果照封存')
add([E, 58], 'after_open', 'BOTH', "need(0 <= k < len(swaps) if act else k == -1, 'the input S chose')", '算 W2 的终点误差时，S 出了手，号就在替换之内；没出手就是 -1', '程序自设；只用按 ADE 定下的选择见 ' + REG + ':91 "with the S(F0) already selected on ADE"', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖', SIDE, '能：main.py:68、72 在 F 上先查过同一条', REAL + '（真值是替身）')
add([E, 72], 'after_open', 'SELF', "need([r[0] for r in rows] == ids and n == M.shape[1] and len(M) >= REPLICATES, 'one row per window, in order')", '终点误差要一窗一行、次序同名单，抽号至少 2000 行', REG + ':108 "One ordered roster is required"', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖', SIDE, '能', REAL)
add([E, 76, W + 'endpoints.py', 19], 'after_open', 'BOTH', "need(np.isfinite(X).all(), 'non-finite value'); if len(values) != n or n < 1 or not all(math.isfinite(v) for v in values): raise Stop('fde_support', ...)", '五个终点量每窗都要有且有限', '程序自设', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖', SIDE, '能：有限前面查过', REAL + '（真值是替身）')
add([E, 78, W + 'endpoints.py', 30, 33, 36, 40, 43, 49], 'after_open', 'SELF', "EP.check_seed(cells, n, fit is not None); if set(cell) != fields or cell['unit'] != 'mm': raise ...; if n <= SUPPRESS_AT: if cell != suppressed(n): raise ...", '每颗的终点误差单元格：过了门槛五个、没过三个，字段、单位、窗数固定，四窗以下只留窗数',
    REG + ':130 "A cell supported by four or fewer scenes has its point, standard error and replicate means suppressed"', '只这一项分析 / 这一颗的交接 / 验收', '已封存', '不依赖', SIDE, '能：格子是同一程序刚造的', REAL + '（真值是替身）',
    note='endpoints.py 这几行合并（:125、:96）和单颗验收（check_records42.py:408）还会各走一遍；在合并里停只少终点误差那一页，见 E-54、E-56')
add([E, 96, W + 'endpoints.py', 57], 'joint', 'SELF', "need({k: out[k] for k in PAIRS} == EP.pool({s: cells[s] for s in passers}, passers, n), 'registered pool'); check_seed(obj, n, seed in passers)", '几颗合起来的 W4、W2 终点值，要与登记程序自己合的逐位相同', '程序自设（:92 "go through the registered pool() as well"）', '只这一项分析 / 验收', '主表没写出', '不依赖', CAUGHT_J,
    '能：两处是同一串运算', MADE, note='endpoint40.together 接住（:135），整页合并值没有，各颗的值还在；主表照写。按构造不会停')
add([E, 105], 'joint', 'SELF', "need(R.shape == (len(passers), REPLICATES, 5) and np.isfinite(R).all(), 'replicates')", '每颗过了门槛的种子要有 2000 行、五列有限的重抽样均值', REG + ':106 "each seed stores, for each field, the 2,000 replicate means"', '只这一项分析 / 验收', '主表没写出', '不依赖', CAUGHT_J, '能', MADE, note='接住（:135），主表照写')
add([E, 123, 125], 'joint', 'SELF', "need(all(d['seed'] == s for s, d in have.items()), 'each record of its seed'); EP.check_seed(d['cells'], d['windows'], s in passers)", '合并用的每份终点误差记录要属于那一颗，格子形状合规', '程序自设', '只这一项分析 / 验收', '主表没写出', '不依赖', CAUGHT_J, '能', MADE,
    note='接住（:135），主表照写。没过门槛的那颗也在查的范围里，它的格子坏了也会让合并值没有')
add([W + 'projection_sign_joint.py', 73], 'joint', 'SELF', "raise Stop('projection_identity', 'suppression marker')", '小格子压掉的记号，名字必须是 point/ 或 companion/ 开头的登记名', AMD + ':154 "Suppressed when the same field is suppressed for any seed in the mean"', '只这一项分析 / 验收', '主表没写出', '不依赖', CAUGHT_J, '能：记号由同一程序造', NONE + '；同一函数里它前面的几条返回，只在有格子不满五窗时才走',
    note='接住（projection39.py:272）。单颗验收也叫这个函数（check_records42.py:235）。按构造不会停')
# ---------------------------------------------------------------- never called by any step
NC = ('not_after_open', '没有哪一步会叫到它')
add(['projection_sign/frozen/cl485_core.py', 124, 126, 140, 157, 159], 'not_after_open', 'LABEL', 'raise ValueError("duplicate window") / ("non-finite trajectory, probability or target") / ("expected zero or twenty ...") ; raise ArithmeticError("remainder bound failure") / ("gain-side 1 mm check failed")',
    '冻结核心里原来的五条检查；MTR 不用它们，用 projection39 里照抄的那几条', IMPL + ':13', '只这一项分析', '已封存', '不依赖', '不适用', '能', '按构造：projection39.py:122-164 的 Seed.add 盖掉了这个方法，没有别处建 K.Seed；造数整遍也从没走到', note=NC[1] + '。对应的活规则是 E-39 到 E-43')
add(['projection_sign/cl298/cl240_core.py', 242], 'not_after_open', 'LEDGER', "raise RuntimeError('swap order is not (o ascending, i ascending)')", '替换动作的次序要先按车位、再按候选升序', '程序自设', '只这一项分析', '已封存', '不依赖', '不适用', '能', '按构造：analyze_window 在整个程序里没有一处被叫', note=NC[1])
add([W + 'draws.py', 25], 'not_after_open', 'LEDGER', "if n <= 0: raise Stop('empty_final_set', 'n=0')", '名单不能是空的', '程序自设', '只这一项分析', '已封存', '不依赖', '不适用', '能', '按构造：build_matrix 没有一处被叫，抽号由 common41.registered 生成', note=NC[1])
add([W + 'inputs.py', 31, 39, 45, 47, 49, 54, 55, 60, 63, 64, 75, 76, 78, 84, 86, 89, 94, 95, 102, 106, 112, 118, 129, 138, 142, 144], 'not_after_open', 'LEDGER', "raise Stop('path_confinement' / 'cache_identity' / 'ledger_provenance' / 'ledger_identity' / 'n2_fields' / 'ledger_values' / 'ledger_native' / 'cl429_binding', ...); check_sha(...)",
    'AutoBot 读本开自己的缓存、账本和训练表时的核对；MTR 的账本由 ledger41 开，不走这里', '程序自设', '只这一项分析', '已封存', '不依赖', '不适用', '能', '按构造：Cache、Ledger、Cl429Tables 没有一处被建；只有同样没被叫的 projection_sign.compute 提到 Ledger', note=NC[1])
add([W + 'projection_sign.py', 166, 180, 190, 200, 204], 'not_after_open', 'BOTH', "raise Stop('donor_sequence_absent' / 'projection_input' / 'donor_sequence' / 'donor_sequence_mismatch' / 'projection_identity', ...)", 'S1 站点那一版的计算和它的五条检查；MTR 用 projection39.seed 代替', AMD + ':40', '只这一项分析', '已封存', '不依赖', '不适用', '能',
    '按构造：compute 和 ProjectionSignHook 没有一处被叫', note=NC[1] + '。对应的活规则是 E-39、E-40、E-41、E-44、E-45')
add([W + 'writers.py', 96, 115, 122, 125, 128, 136, 147, 166, 188, 191, 195, 210, 225], 'not_after_open', 'ENV', "raise Stop('forbidden_field' / 'capacity' / 'writer_class' / 'writer_confinement' / 'writer_unlisted' / 'writer_exists' / 'write_failed' / 'fde_product', ...)", 'AutoBot 读本自己的写盘程序；MTR 用 store41 写', '程序自设', '只这一项分析', '已封存', '不依赖', '不适用', '能',
    '按构造：没有一处建 Writer，MTR 只用这个文件里的 _clean 和两个常量', note=NC[1])
OUT.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(OUT, len(rows))
