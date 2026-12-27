# Writes rows/B.json: area B, the reading of labels, annotations and ledgers. Judged by reading the code.
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'rows' / 'B.json'
T5 = 'D:/Codex/2026-10-23/task-5/'
R3 = T5 + 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md'
REG = T5 + 'cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md'
ADD = 'V/code/projection_sign/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md'
LOCK = T5 + 'cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md'
WALK = T5 + 'cl_mainline_mtr_first_read_20261224/WALK_MTR_WOMD_FIRST_READ_20261224.md'
EVID = T5 + 'cl_mainline_mtr_first_read_20261224/EVIDENCE_MTR_WOMD_FIRST_READ_20261224.md'

SEED = '这一颗的主结果 / 这一颗的交接'
LOST = '这一颗的主结果 / 这一颗的交接 / 合并'
JOINT = '合并 / 主表的写出 / 补充表'
NONE = '不适用（在开标签之前拒，什么也没花）'
END_ONLY = ('什么也做不了：labels41.py:256 接住逐窗的拒绝并记数，扫完由 262 抛出；seed41.py:262 接住后因 truth.scanned 为空只给 end（:266），exit 20，没有 HANDED，'
            '07、08（seed41.py:145）和合并（joint41.py:23）都起不来；close 也不行，没有 F_product。同一份文件再读一次还是一样拒')
F_FIRST = ('F 那一遍（含第二套拟合再开一次 F）触发：经 three_r3.one 到 staged_r11.py:431 记 failed 再抛，seed41.py:262 接住成 HOLD stage_failed，可回 stage 或 end。')
C_TOO = '在 C 那一遍触发时 F_product 已封存：staged_r11.py:480 接住，HOLD C_failed，可回 stage 或 accept，只少 C'
PRE = '真账本免标签预跑（12-24，三颗 rc 0）把 F、O、C、O_CERT 每个分片都过了这一条；正式放行件开标签前 parent41 的 prelabel 还要整遍再过一次；开标签后读的是同一摘要的字节。本区五个程序文件与 12-24 程序清单钉的摘要相同'
NOREAL = '本机 15 次造数整读里没有走到（跟踪为 -，造数走的是 MadeUp）；WALK:16 写真场景文件没有走过，只走过自造文件，与 Wayformer 首读的两个原件逐位相同是执行方自述'

rows = []


def add(members, **e):
    rows.append(dict(id='B-%02d' % (len(rows) + 1), members=members, **e))


L, G, D, O, P = ('labels41.py:', 'ledger41.py:', 'downstream.py:', 'primary_local/order_view.py:', 'primary_local/paired_feed.py:')
m = lambda f, *n: [f + str(k) for k in n]

# ---------------------------------------------------------------- after the opening: the label source
add(m(L, 286), reached='after_open', kind='LABEL',
    condition="need(future[:, 9].all() and np.isfinite(future[:, 0:2]).all(), 'label_window')",
    meaning='每一窗里自车未来第 21 到 50 帧这三十帧都要有效、坐标都是有限数；有一帧无效，这一窗就被拒。',
    source=ADD + ':65 "with all first 30 scoring frames valid"；' + R3 + ':25 "later apply the registered 30-valid-frame rule, reporting retained/final/eligible/abstaining counts"。'
           '两处都把它写成筛窗的口径，没有写整颗停；拒整颗是程序自设，EVID:18 写明“有一帧无效就拒”，LOCK:72 写明后果，负责人已签',
    stops=LOST, main_state='没封存', main_depends='依赖：每窗误差要三十帧真值；但缺一窗时登记的做法是筛掉那一窗再算，不是没有结果',
    way_on=END_ONLY, label_free='部分：要看未来有效位，本程序里只能开标签后知道；可以只读核 Wayformer 首读留下的资格回执在不在、窗数是不是 5,858（LOCK:64 的起跑前条件一）',
    checked=NOREAL + '。那份资格回执核过没有，我读的文件里没有写', ties=False,
    note='R3 是 NDPNet、DenseTNT 的合同，MTR 自己的登记计划和附录 W 不在点名文件里。seed41.py:77 又查一遍同一件事，已属多余。三颗用同一份场景，06 拒则 07、08 必拒')

add(m(L, 262), reached='after_open', kind='BOTH',
    condition="need(not first, first)",
    meaning='5,858 窗要一窗不拒；只要有一窗被拒，扫完全部窗以后整个扫描按第一个拒绝的词抛出，其余好窗也不再给出。',
    source='程序自设；labels41.py:180 "A window that is refused does not end the scan: the others are looked through, none is given out any more"；后果写在 ' + LOCK + ':72 "或有一窗对不上，程序只给 end，那一颗就花掉了"（负责人已签）',
    stops=LOST, main_state='没封存', main_depends='依赖：真值不全就没有主结果；但少一窗对数值的影响很小，整颗停是程序的选择，不是算不出',
    way_on=END_ONLY + '。HOLD 里 windows 一栏写明哪个词、哪一行、多少窗，供人判断',
    label_free='不能：它汇总下面各条逐窗的拒绝，那些条要开场景文件才知道', checked=NOREAL, ties=False,
    note='本组里后果最重的一句：B-01、B-03 到 B-06、读不出和摘要不对的逐窗拒绝都经它变成整颗花掉，三颗和合并一起停')

add(m(L, 274, 277, 284), reached='after_open', kind='BOTH',
    condition="np.array_equal(c[0].astype(np.float32), r['center']) ; np.array_equal(past[:, :, 9] != 0, seen[:n]) and not seen[n:].any() ; off <= NEAR",
    meaning='场景文件里自车第 20 帧的状态、各槽对象过去 21 帧的有效位要与模型吃进去的逐位相同，过去的位置和朝向相差不超过 1e-4。',
    source=R3 + ':25 "Bind model, seed, window, SDC, raw20 pose and ordered physical action"（R3 是另两模型的合同）；做法和 1e-4 是程序自设，labels41.py:177 "A window is given out only if the same scene, by the same functions, gives back what the model was fed"',
    stops=LOST, main_state='没封存', main_depends='依赖：坐标系或场景配错，所有误差都错',
    way_on=END_ONLY, label_free='部分：只看过去半段，与未来真值无关，但过去和未来在同一个场景文件里，开它就是开标签；开标签前只核了绑定表和模型输入（B-31）',
    checked=NOREAL, ties=False, note='算式照 UniTraj base_dataset 逐步抄，同一文件同一算式应当差 0（labels41.py:31）；实际差多少，扫描完打印 largest（seed41.py:84）')

add(m(L, 275), reached='after_open', kind='BOTH',
    condition="ts.shape == (51,) and np.array_equal(ts[:21][seen[0]], h[0, seen[0], 32])",
    meaning='场景至少有 51 个时刻，自车有效的过去帧的时刻要与模型吃进去的逐位相同。',
    source='程序自设；labels41.py:178 "the times to the last bit"；时刻偏离 0.1 秒格只计数不拒（labels41.py:179）',
    stops=LOST, main_state='没封存', main_depends='依赖：帧号错位则未来三十帧取错',
    way_on=END_ONLY, label_free='部分：只看时刻和过去，与未来真值无关，但要开场景文件', checked=NOREAL, ties=False, note='时刻不匀不会停，只记数')

add(m(L, 145), reached='after_open', kind='BOTH',
    condition="need(len(a) >= STEPS, 'label_time')",
    meaning='场景里每一条轨迹（不只自车和槽里的对象）都要有至少 81 帧。',
    source='程序自设；labels41.py:145 行尾 "a shorter one is padded in front there, which moves every frame"',
    stops=LOST, main_state='没封存', main_depends='依赖：帧数短会让帧号整体移动；但一条用不到的轨迹短了也会拒',
    way_on=END_ONLY, label_free='部分：只看长度，但要开场景文件', checked=NOREAL, ties=False,
    note='查的是全部轨迹，比主结果所需要的宽')

add(m(L, 269, 285), reached='after_open', kind='BOTH',
    condition="scene['id'] == meta['scenario_id'] == sid and str(meta['sdc_id']) == ego and ego in tracks ; np.isin(future[:, 9], (0, 1)).all()",
    meaning='场景文件里的场景名、自车名要与名册一致，自车未来三十帧的有效标志只能是 0 或 1。',
    source=R3 + ':25 "Bind model, seed, window, SDC"（R3 是另两模型的合同）；有效标志只许 0、1 是程序自设，没有说明行',
    stops=LOST, main_state='没封存', main_depends='依赖：认错场景或自车，误差全错',
    way_on=END_ONLY, label_free='部分：名字这一半与绑定表的场景名、自车名已在开标签前对过（labels41.py:226）；文件里的名字和标志要开文件', checked=NOREAL, ties=False,
    note='285 看未来帧的标志，269 不看未来')

add(m(L, 78, 80), reached='after_open', kind='BOTH',
    condition="except (Refused, MemoryError): raise ; except Exception: raise Refused(word) from None",
    meaning='解场景文件或标注记录时任何意外的错（缺栏、类找不到、形状不合、解码失败）都变成固定词的拒绝；自己的拒绝和内存错原样放过。',
    source='程序自设；labels41.py:74 "A malformed file is a refusal with a fixed word; the text of a foreign exception may hold a name or a value"',
    stops=LOST, main_state='没封存', main_depends='依赖：场景这一处护真值；标注那一处不依赖（见 B-08）',
    way_on='场景（label_scene）：' + END_ONLY + '。标注（annotation_record）：truth.scanned 已有，可回 stage 或 end，但同一文件会同样拒',
    label_free='部分：绑定表和解码程序两处用同一函数，在开标签前已跑（label_bindings、label_proto）；场景和标注的内容只能开标签后知道',
    checked=NOREAL, ties=False, note='一个地方四处使用，后果不同，因每行只能归一条，合在这里：绑定表、解码程序在开标签前；场景只给 end；标注给 stage 或 end。MemoryError 不变成拒绝，扫描里直接抛出，后果同样只有 end')

add(m(L, 167, 169, 299), reached='after_open', kind='LABEL',
    condition="i + 12 <= len(data) ; i + 12 + n + 4 <= len(data) ; need(m.scenario_id, 'annotation_record')",
    meaning='标注文件要能按 TFRecord 一条条拆开、没有残尾，每条都带场景名。',
    source='程序自设；labels41.py:164 "The digest of the file stands for the check sums"。没有标注的窗不出标签行是负责人定的：' + LOCK + ':32',
    stops=LOST, main_state='没封存', main_depends='不依赖：标注只进统计表的 label_ 各行（fit29/items18_k31.py:93），W4、W2、W1、W3 和可用性检查都不用它；但标注读在 F 第一窗之前，拒了主结果也没有',
    way_on='HOLD stage_failed，可回 stage 或 end（真值已在内存）；内容问题重来还是拒，只能 end，后果与 262 相同。LOCK:66 另定标注文件摘要被拒时执行会话不回 stage',
    label_free='部分：文件摘要由放行件钉死，与 Wayformer 首读开过的是同一份（release41.py:219）；那次若读完了标注，这一条应当不会触发，但本程序开标签前不拆它',
    checked=NOREAL, ties=False, note='主结果不依赖标注，却会被标注文件挡掉；标注个数认不出只计数（unresolved），不拒')

add(m(L, 207), reached='after_open', kind='ENV',
    condition="if k == self.TRIES or not self.pauses or isinstance(e, Refused) and str(e) != 'file_unreadable': raise",
    meaning='读标签文件时，读不出或内存不够可以再试，每个文件至多十次、整遍至多停六十次；其他拒绝（摘要不对、读时变了、窗对不上）立刻放弃。',
    source='程序自设；labels41.py:200 "A passing fault of the disk or of the memory must not end the only read"；' + LOCK + ':72 "连读十次读不出"',
    stops=LOST, main_state='没封存', main_depends='依赖：读不全真值',
    way_on='扫描场景时：' + END_ONLY + '。读标注时：可回 stage，等盘好了再读，不必然重演',
    label_free='不能：暂时的盘错事先不知道；文件在不在、可不可读开标签前已看过（B-32）', checked='没有（造数整读里没有走到）', ties=False,
    note='内存错试完以后不归为窗的拒绝，直接抛出，后果一样。账本分片没有这种重试（见 B-13）')

add(m(L, 290), reached='after_open', kind='SELF',
    condition="need(self.used == ['scan'], 'label_order')",
    meaning='标注只能在扫描之后读一次成功。', source='程序自设；labels41.py:8 "annotations() may be asked again only if it raised"',
    stops=SEED, main_state='没封存', main_depends='不依赖：只是次序',
    way_on='HOLD stage_failed，stage 会重演', label_free='能：由写法保证，Truth.read（seed41.py:94）先 open 再读标注，成功后不再调用', checked='由写法保证', ties=False,
    note='唯一能走到的路是标注读成功后 seed41.py:99 的 annotation_form 又拒、再回 stage；Converted 给出的总是文字集合，那一句不会拒')

add(m(L, 192, 249), reached='after_open', kind='SELF',
    condition="need(name not in self.used, 'label_source_consumed') ; [scenario_id of rows] == [scenario_id of self.asked]",
    meaning='扫描只做一次，要扫的窗就是建源时给的那些窗。', source='程序自设；labels41.py:8 "scan() is called once, whatever happens"',
    stops=LOST, main_state='没封存', main_depends='依赖：防重复读标签和错名册', way_on='只给 end', label_free='能：同一个列表 rows 既建源又扫描（seed41.py:60、61、76），Truth.open 自己也只许一次（:58）',
    checked='由写法保证', ties=False, note='不会触发')

# ---------------------------------------------------------------- after the opening: files and ledgers
add(m(G, 86), reached='after_open', kind='BOTH',
    condition="need(sha(data) == pin, 'file_digest')",
    meaning='读到的每个文件（账本分片、场景文件、标注文件、名册三件）的摘要都要等于钉住的摘要。',
    source='程序自设；ledger41.py:2 "every byte used comes from Files.get(path, pin), is the byte that was hashed"；' + LOCK + ':72 "有一个摘要不对"',
    stops=LOST, main_state='没封存', main_depends='依赖：F 分片和场景文件的字节就是主结果的来源；O、C、标注不依赖',
    way_on='场景文件：' + END_ONLY + '。F、O 分片：HOLD stage_failed，stage 重读，文件坏了会重演，要先把文件恢复成原字节。C、O_CERT 分片：C_failed，stage 或 accept。合并里的名册：exit 10，可再起',
    label_free='部分：账本能，免标签那一遍把每个分片都算过摘要；5,858 个场景文件和标注文件的摘要，本程序第一次比是在开标签之后，开标签前只看在不在（labels41.py:63），摘要是绑定表里 Wayformer 首读用的那些',
    checked='账本：' + PRE + '。场景和标注文件：没有', ties=False, note='一行多处使用，后果按上面四种分；场景文件一个摘要不对就是整颗花掉')

add(m(G, 74, 76, 84, 85), reached='after_open', kind='ENV',
    condition="p.is_absolute() and p.resolve(strict=True) == p ; stat.S_ISREG(a.st_mode) ; except OSError: raise Refused('file_unreadable') ; same(a) == same(b) == same(c) == same(d) and len(data) == a.st_size",
    meaning='要读的文件不经链接、是普通文件、读得出来，而且读的过程中没有被改动（含改动时刻）。',
    source='程序自设；ledger41.py:63 "Bytes by path and digest, never by path alone"',
    stops=SEED, main_state='没封存', main_depends='依赖：F 分片和场景文件；O、C、标注的读错不影响主结果的算法，但 O 与 F 并排读，O 读错 F 也停',
    way_on=F_FIRST + ' 暂时的盘错重来不会重演，但 stage 要从头读一遍 F。' + C_TOO + '。finish 里再开 F、C 出错由 seed41.py:288 接住，HOLD records_open。扫场景时：只有读不出会重试十次，读时变了（file_changed）立刻拒，只给 end。合并：exit 10，再起即可',
    label_free='不能：暂时的盘错和读时变动事先不知道', checked='没有（触发没见过；这一句本身每个文件都走过）', ties=False,
    note='账本分片读错没有重试：一次读错就停住等人，不像场景文件有十次。机器清单里 85 行有两条（need 和 same），都在这里')

add(m(G, 70), reached='after_open', kind='SELF', condition="need(digest(pin), 'file_pin')", meaning='给来的摘要本身要是 64 位十六进制。',
    source='程序自设', stops=SEED, main_state='没封存', main_depends='依赖：没有摘要就不能认文件', way_on='不会触发', label_free='能：摘要的样子在开标签前都查过（ledger41.py:165、231，labels41.py:226，release41.py:97）',
    checked='由写法保证', ties=False, note='开标签后和合并里都会走到这一句，但要查的摘要都已查过')

add(m(G, 39, 41, 43), reached='after_open', kind='LEDGER',
    condition="except Refused: raise ; except downstream.Reject as e: raise Refused(word + '_' + ...) ; except (ValueError, KeyError, ...): raise Refused(word + '_format')",
    meaning='解账本分片、顺序分片或名册时的错都变成固定词的拒绝。',
    source='程序自设；ledger41.py:35 "A malformed input is a refusal with a fixed word"',
    stops=SEED, main_state='没封存', main_depends='依赖：F 分片解不开就没有主结果；O、C 不依赖', way_on=F_FIRST + ' 内容问题会重演。' + C_TOO,
    label_free='能：' + PRE, checked=PRE, ties=False, note='只是转述下面各条的拒绝。MemoryError 不在它接的名单里，以原名抛出。合并步读名册也用它（跟踪有 J）')

add(m(D, 12, 54, 58, 62, 66, 70), reached='after_open', kind='LEDGER',
    condition="raise Reject(reason) ; sha(blob)==row['sha256'] ; raw.ndim==1 and raw.dtype==np.uint8 ; all(meta[k]==side[k] for k in meta) and side['seed']==head['model']['seed'] and ... ; n==side['n_actions']==row['n_actions']==selected['n_actions'] and ... ; selected['formal_batches']==groups and head['packing']==side['packing'] and ...",
    meaning='F 和 C 的每个分片都要是这一窗、这一颗、这个检查点、这种打包方式的那一片，动作数和分批与名册一致。',
    source=R3 + ':25 "Bind model, seed, window, SDC, raw20 pose and ordered physical action"（R3 是另两模型的合同）；downstream.py:1 "CL1114 MTR K31. One production window at a time"',
    stops=SEED, main_state='没封存', main_depends='依赖：分片配错窗或配错颗，主结果就错（F）；C 不依赖',
    way_on=F_FIRST + ' 内容问题会重演。' + C_TOO, label_free='能：' + PRE, checked=PRE, ties=False,
    note='12 行是本文件所有条件共用的抛出句。54 的摘要在 Files.get 里已先比过，重复一次。F 会读两遍（主、第二套），finish 时还会再读')

add(m(D, 24, 34, 35, 41), reached='after_open', kind='LEDGER',
    condition="len(slots)==32 and slots[0]==meta['target_id'] and ... and len(set(objects))==len(objects) ; x[f].dtype==dt and np.array_equal(x[f],[a[j] for a in acts]) ; lengths of post_ids, post_ids_sha256, tensor_sha256 == n ; after==side['post_ids'][k] and digest_json(after)==side['post_ids_sha256'][k]",
    meaning='每一窗的动作单（不动、删、换）和换完后的对象名单要按槽位和候选的次序一条不差。',
    source=R3 + ':25 "use the accepted K31 roster and ruled outside ties, never a fresh ID sort"（R3 是另两模型的合同）',
    stops=SEED, main_state='没封存', main_depends='依赖：动作次序错，删换的读数就错位（F）；C 不依赖', way_on=F_FIRST + ' 内容问题会重演。' + C_TOO,
    label_free='能：' + PRE, checked=PRE, ties=False, note='对象不许重名；距离并列的对象谁先谁后由名册定死，这里只照抄，不另排')

add(m(D, 43, 45, 48), reached='after_open', kind='LEDGER',
    condition="p.shape==(n,64) and q.shape==(n,64,30,2) and ... ; np.isfinite(q).all() and ... np.allclose(p.sum(1),1,atol=1e-6,rtol=0) ; six distinct ids in 0..63 and np.array_equal(q[np.arange(n)[:,None],r],x['kept_traj'])",
    meaning='每个输入的 64 条预测和概率形状对、都是有限数、概率和为 1，留下的六条编号互不相同并与存的轨迹逐位相同。',
    source=REG + ':31 "take the trajectory with the lowest realised ADE among that input\'s actual retained six"；数值容差是程序自设',
    stops=SEED, main_state='没封存', main_depends='依赖：预测本身就是主结果的来源（F）；C 不依赖', way_on=F_FIRST + ' 内容问题会重演。' + C_TOO,
    label_free='能：' + PRE, checked=PRE, ties=False, note='六条里两条轨迹完全相同不会拒，只要求编号不同。native.decode 对同一批数又查一遍')

add(m(D, 51), reached='after_open', kind='LEDGER', condition="x['top1'].dtype=='int16' and np.array_equal(x['top1'],p.argmax(1))",
    meaning='账本里存的最高概率那一条，要等于 64 条里概率最大的第一条。',
    source=R3 + ':26 "Native Top-1 is the first maximum of each action\'s stored scores"；' + REG + ':98 "ties to the lowest raw ID"',
    stops=SEED, main_state='没封存', main_depends='依赖：W4、W2、W1 用的就是这一条（F）；C 不依赖', way_on=F_FIRST + ' 内容问题会重演。' + C_TOO,
    label_free='能：' + PRE, checked=PRE + '；本机造数账本里有最高概率并列的输入，也都通过（records/stops47/many48_hard.txt）', ties=True,
    note='概率并列时取编号最小的那条；造账本的程序若换了取法，并列的窗会在这里拒')

add(m(G, 122, 123), reached='after_open', kind='LEDGER',
    condition="side['packing'] == role and side['window_id'] == row['window_id'] and side['n_actions'] == row['n_actions'] ; side['seed'] == head['model']['seed'] and side['checkpoint_sha256'] == ...",
    meaning='顺序对照账本（O、O_CERT）的每个分片要是这一窗、这一颗、这个检查点的。',
    source=R3 + ':71 "order control O_i and boundary-swap retain original source roles"；ledger41.py:118 "highest_order.reference"',
    stops=SEED, main_state='没封存', main_depends='不依赖：顺序对照只进统计表的 order_ 各行和日志，W4、W2、W1、W3 不用；但 O 与 F 同窗并排读，拒了 F 就停',
    way_on=F_FIRST + ' 内容问题会重演。O_CERT 拒：' + C_TOO, label_free='能：' + PRE, checked=PRE, ties=False, note='主结果不依赖 O，却会被 O 挡掉；开标签前已全查过，余下的风险只是文件变了')

add(m(G, 283, 285, 289, 304), reached='after_open', kind='LEDGER',
    condition="a.shape[:2] == mask.shape and mask.shape == (32, 21) and mask[0, 20] ; np.isfinite(v) ; need(valid, 'context') ; x.shape == (18,) and np.isfinite(x).all()",
    meaning='第二套特征要能从模型吃进去的历史算出来：自车当前帧有效，可换的窗里 31 个邻居每个至少有一帧有效，算出的 18 个数都有限。',
    source='程序自设；ledger41.py:280 "the 18 context columns and the current speed, written separately from fit29.features"；双算是登记的要求（release41.py 的 ORDER_CONTROL 与 ' + LOCK + ' 第四节）',
    stops=SEED, main_state='没封存', main_depends='不依赖：主结果用另一份特征算；但它是第二套拟合的输入，不通过就不封存 F',
    way_on=F_FIRST + ' 只看历史，会重演', label_free='能：只看历史，prelabel41.py:85 对每一窗都算过一遍', checked=PRE.replace('这一条', '这一条（context 对每一窗都算过）'), ties=False,
    note='只在第二套拟合再开 F 时调用（common41.py:151）；这时 F 日志已封存，F_product 还没有')

add(m(G, 237, 249), reached='after_open', kind='SELF', condition="need(self.fixed is not None, 'roster_first') ; need(self.history is not None, 'histories_first')",
    meaning='要先读名册、再读历史，才能给窗。', source='程序自设', stops=SEED, main_state='没封存', main_depends='依赖：只是次序', way_on='不会触发',
    label_free='能：Seed.__init__（seed41.py:149、151）在开标签前就按次序做了', checked='由写法保证', ties=False, note='')

add(m(O, 12, 20, 23, 24, 25, 26, 27, 29, 30, 31, 32, 33, 34, 35, 36), reached='after_open', kind='LEDGER',
    condition='raise ValueError("order window mismatch") ; slots == (ego,)+neighbors+(None,)*(31-n) ; window_id, seed, packing, input_sha256, checkpoint_sha256 of the order shard == those of the native shard ; slot_ids, order_object_ids, n_actions, batches ; o_slot == 1..n, a_type == 3, i_index == -1',
    meaning='顺序对照的分片要和同一窗的 F（或 C）分片配对：同窗、同颗、同检查点、同输入、同槽位，动作正好是每个邻居一条。',
    source=R3 + ':71 "order control O_i and boundary-swap retain original source roles"；order_view.py:1 "In-memory projection for the pending MTR reader"',
    stops=SEED, main_state='没封存', main_depends='不依赖：顺序对照不进 W4、W2、W1、W3；但它随 F 一起读，拒了 F 就停',
    way_on=F_FIRST + ' 内容问题会重演。O_CERT 对不上：' + C_TOO, label_free='能：' + PRE, checked=PRE, ties=False,
    note='所有条件只有一个文字“order window mismatch”，而且不是 Refused：HOLD 的 fault 里 category 是 none，只能从行号看出是哪一句')

add(m(O, 38, 39, 40, 41), reached='after_open', kind='LEDGER',
    condition='prob.shape == (n, 64) and traj.shape == (n, 64, 30, 2) ; float32 and top.dtype == np.int16 ; finite, prob >= 0 ; np.allclose(prob.sum(axis=1, dtype=np.float64), 1, atol=1e-6, rtol=0)',
    meaning='顺序对照的预测和概率形状、类型对，都是有限数，概率和为 1。', source='程序自设（容差与 F 的一样）',
    stops=SEED, main_state='没封存', main_depends='不依赖：同上，只进顺序对照各行', way_on=F_FIRST + ' 内容问题会重演。O_CERT：' + C_TOO,
    label_free='能：' + PRE, checked=PRE, ties=False, note='没有邻居的窗 n = 0，空数组通过')

add(m(O, 44), reached='after_open', kind='LEDGER', condition='np.array_equal(top, win)',
    meaning='顺序对照里存的最高概率那一条要等于 64 条里概率最大的第一条。',
    source='程序自设；order_view.py:42 "Registration r10_r7 L294 uses the first maximum across all 64 queries"（那份登记不在点名文件里）；' + R3 + ':26 "first maximum"',
    stops=SEED, main_state='没封存', main_depends='不依赖：同上', way_on=F_FIRST + ' 内容问题会重演。O_CERT：' + C_TOO, label_free='能：' + PRE, checked=PRE, ties=True,
    note='概率并列时取编号最小的，与造账本的取法不一致就会拒')

add(m(P, 35, 36, 42), reached='after_open', kind='LEDGER',
    condition="n < self.binding.counts[0] and len(m.physical) == native_side['n_actions'] ; side['checkpoint_sha256'] == self.z['checkpoint'] ; (n, actions, orders) == tuple(self.binding.counts)",
    meaning='每窗动作数与分片一致，顺序账本是放行件写的检查点，走完时窗数、动作数、顺序条数正好等于登记的总数。',
    source=R3 + ':25 "Retain 5,858 IDs"、' + R3 + ':197 "S0 5858 D 148468 R 2996460 O 148468"（R3 是另两模型的合同）；数写在 release41.py:38',
    stops=SEED, main_state='没封存', main_depends='依赖：少一窗，主结果的人群就变了（F）；C 不依赖',
    way_on=F_FIRST + ' 会重演。' + C_TOO, label_free='能：' + PRE, checked=PRE, ties=False,
    note='总数那一句在最后一窗之后才查：F 差一条时日志已写满但没封存')

add(m(O, 17) + m(P, 26, 33, 50, 54, 61), reached='after_open', kind='SELF',
    condition="arm in ('F','C') and seed in (...) ; name not in self.spent ; len(fields) == (4 if arm == 'F' else 2) ; self.formal_exhausted ; self.pending is None ; self.pending is not None",
    meaning='F 先走完才走 C，每条流只走一次，C 每走一窗正好取一条顺序对照。', source='程序自设；order_view.py:4 "O_CERT only inside the later C pass after F is sealed and accepted"、paired_feed.py:58 "Never prefetch the next window"',
    stops=SEED, main_state='没封存', main_depends='依赖：只是次序', way_on='不会触发', label_free='能：由 common41.stage 和 staged_r11.py:460-464 的写法保证', checked='由写法保证；免标签预跑和 15 次造数整读都走过', ties=False,
    note='每次 stage 都新建一个 Pair（common41.py:178），再来一次不会撞上“只走一次”')

# ---------------------------------------------------------------- the joint step
add(m(G, 154, 156, 158, 159, 165, 166, 167, 170), reached='joint', kind='LEDGER',
    condition="stage superset_index == 0..N-1 ; ids unique and == selection ; superset order strictly rising ; stage join ; file names and digests ; (n_actions, n_valid, L_mtr) ; slots[0] == target_id == sdc_id ; tuple(totals) == self.counts",
    meaning='输入清单、挑选清单、阶段清单三件要是同一批窗、同一次序，总数等于登记的数。',
    source=REG + ':108 "One ordered roster is required"；' + R3 + ':25 "use the accepted K31 roster"',
    stops=JOINT, main_state='主表没写出', main_depends='依赖：合并按这一个次序平均和重抽', way_on='joint41.py:56 接住，exit 10；不碰标签，可再起，但内容问题会重演',
    label_free='能：三件的摘要写在放行件里，免标签那一遍和每颗种子开标签之前都用同一函数读过', checked=PRE.split('；')[0] + '，名册同一函数读过；合并步读的是同一摘要的字节，内容不会变', ties=False,
    note='种子步也走这些句，但都在 ACCESS 之前（seed41.py:149），那时拒了不花标签')

add(m(G, 109, 111, 113, 172, 175), reached='joint', kind='LEDGER',
    condition="stage objects of a window == slots + outs ; rank == i, object_type a string, current_valid a bool, 0 <= history_valid_frames <= 21 ; current_distance finite and >= 0 iff current_valid ; VEHICLE, PEDESTRIAN, CYCLIST all appear ; np.isfinite(self.cuts).all()",
    meaning='阶段清单里每窗的对象与槽位、候选一致，类型、有效帧数、距离填得合规，三类对象都出现，历史长度的分界是有限数。',
    source='程序自设；ledger41.py:171 "other words would leave the registered cells by type empty without a message"',
    stops=JOINT, main_state='主表没写出', main_depends='不依赖：对象类型、距离、历史长度只进统计表的 label_ 和边界对换各行，合并步读了名册却不用这些',
    way_on='joint41.py:56 接住，exit 10；可再起，但会重演', label_free='能：同 B-28', checked='同 B-28', ties=False,
    note='距离可以并列，名次由清单给定，这里只查名次是 1..N，不查并列')

add(m(G, 143), reached='joint', kind='SELF', condition="need(cv_rule in RULES, 'cv_rule')", meaning='匀速的取法要是两种里的一种。',
    source=LOCK + ':32 "匀速对照取最近一对相邻有效帧"；release41.py:41 钉死', stops=JOINT, main_state='主表没写出', main_depends='依赖：可用性检查用匀速作对照；合并步只是经过',
    way_on='不会触发', label_free='能：release41.py:263 先查过', checked='由写法保证', ties=False, note='')

# ---------------------------------------------------------------- not after the opening
na = dict(stops=NONE, main_state='没封存')
add(m(L, 215, 219, 226, 227, 228, 231), reached='not_after_open', kind='LEDGER',
    condition="self.asked not empty ; bindings name the release's annotation file and proto ; locator: scenario_id, sdc_id, digest, path form, converted_root, no path twice, ego once ; every slot object in track_id_counts ; frame-20 pose of the fed history",
    meaning='绑定表要把每一窗对到一个场景文件，自车和槽里的对象都在表里，模型吃进去的历史以自车第 20 帧为原点。',
    source='程序自设；labels41.py:213 "All that can be asked without looking at a label file"', main_depends='依赖：配错场景就取错真值',
    way_on='拒在 ACCESS 之前，exit 10，改好放行件再起', label_free='能：prelabel41.py:76 对三颗都问，seed41.py:62 开标签前再问一次', checked='WALK:13 写：真绑定文件上 5,858 窗的绑定和历史核过（执行方自述）', ties=False,
    note='只由 ready() 调用；开标签之后没有一步再走到', **na)
add(m(L, 238), reached='not_after_open', kind='ENV', condition="all(map(there, (*sorted(self.paths), annotations path)))",
    meaning='5,858 个场景文件和标注文件都在、可读、不经链接。', source='程序自设；labels41.py:3 "raises Refused unless all it will open is there"', main_depends='依赖：缺一个就读不全',
    way_on='拒在 ACCESS 之前，补齐文件再起', label_free='能：只看在不在，不开', checked='WALK:13 写：场景文件在不在，到正式起跑才第一次问；仍在花费之前', ties=False, note='只看不开，不算摘要', **na)
add(m(L, 316, 318), reached='not_after_open', kind='SELF', condition="not rel.free ; kind in KINDS and (kind != 'made-up' or rel.mode == 'made-up')",
    meaning='放行件写了可用的标签源，真读不许用造数源。', source='程序自设；labels41.py:1 "attach() takes the kind the release names"', main_depends='依赖：防用错标签源',
    way_on='拒在 ACCESS 之前', label_free='能：release41.py:326 已查过', checked='由写法保证', ties=False, note='一颗只 attach 一次，在写 ACCESS 之前（seed41.py:61）；再来一次 stage 不再 attach', **na)
add(m(L, 42), reached='not_after_open', kind='SELF', condition="raise Called('label_source_in_a_label_free_run')", meaning='免标签的那一遍里谁要标签就当场停。',
    source='程序自设；labels41.py:11 "close() shuts this module for the rest of the process"', main_depends='不依赖', way_on='只在免标签放行件的 prelabel 里装上，exit 11', label_free='能：只在免标签那一遍存在', checked='12-24 预跑 rc 0，没有触发', ties=False,
    note='正式读取的进程不调用 close()', **na)
add(m(L, 90, 94, 101, 106), reached='not_after_open', kind='SELF', condition="name not in self.used ; files there ; ids == scenario_ids ; self.used == ['scan']",
    meaning='造数标签源的次序和名册检查。', source='程序自设；labels41.py:84 "Made-up truth and annotations of a rehearsal"', main_depends='不依赖：正式读取不用这个源',
    way_on='正式读取不建 MadeUp（labels41.py:318、release41.py:326 不许）', label_free='能', checked='15 次造数整读和本机走查都走这个源', ties=False,
    note='跟踪里有 S 是因为造数走查；所以造数走查没有走过真标签源 Converted 的任何一句', **na)
add(m(G, 182, 190, 191, 192, 193, 195, 201), reached='not_after_open', kind='LEDGER',
    condition="roster first ; dtype and shape of history, masks, candidate masks, center ; ego seen at frame 20 ; history flags == stage list ; cv finite (30, 2)",
    meaning='每窗的历史文件形状对、自车当前有效、有效帧数与阶段清单一致、匀速外推是有限数。', source='程序自设；ledger41.py:4 "One window order holds in INPUT, SELECTION, stage list and all four ledgers"', main_depends='依赖：特征和匀速都从这里来',
    way_on='拒在 ACCESS 之前，exit 10', label_free='能', checked=PRE.split('；')[0] + '，历史也同时读过', ties=False, note='只由 prelabel41.py:74 和 seed41.py:151 调用；之后都用内存里的历史', **na)
add(m(G, 211, 212, 219, 222, 223, 224, 225, 226, 227, 231, 233, 244, 245) + m(D, 76), reached='not_after_open', kind='LEDGER',
    condition="pins ; readback pin except 07 C ; merged parts ; role and batch size ; run identity ; s4b pass ; precision highest ; seed, epoch 40, checkpoint ; input and selection digests ; ordered windows ; file names ; totals ; F/O and C/O_CERT same model",
    meaning='四本账本的头、运行身份、检查点、精度、批大小、窗次序和总数都要对得上放行件和名册。', source=R3 + ':25 "Bind model, seed, window"；ledger41.py:4 "headers, run identities, checkpoint, seed, precision, batch sizes and totals agree"', main_depends='依赖：配错账本全错',
    way_on='拒在 ACCESS 之前，exit 10', label_free='能', checked=PRE.split('；')[0] + '，表头和账本行也用这同一函数查过', ties=False,
    note='feed() 开标签后也调用 open()，但这一颗已在内存里就直接返回（ledger41.py:238），这些句不再走', **na)
add(m(G, 314, 318, 321, 324, 326, 328, 329, 331), reached='not_after_open', kind='LEDGER',
    condition="canonical JSON ; keys of the table entry ; rows == 36854 and exit digest ; names of the files ; support >= 5 per band ; support sums ; cuts (9,) rising, values (10, 30, 2), finite",
    meaning='校准表的来源链、每档样本数和形状都要对。', source='程序自设；ledger41.py:309 "the digest chain of feed29.table"；' + R3 + ':42 "each at least five finite rows"', main_depends='依赖：W3 用这张表',
    way_on='拒在 ACCESS 之前，exit 10', label_free='能', checked='真放行件的校准表在 12-24 预跑里读过（三颗 rc 0）', ties=False, note='只由 prelabel41.py:70 和 seed41.py:153 调用', **na)
add(m(D, 85, 90, 95, 102, 111, 116, 118), reached='not_after_open', kind='LEDGER', condition="stream() and primitives() of the original adapter",
    meaning='原来整本流式读取和逐窗误差两个函数里的检查。', source='程序自设；downstream.py:81 "External receipt includes per-file hashes"', main_depends='不依赖：没有一步调用',
    way_on='不会走到', label_free='能：V/code 里没有别处调用这两个函数（全部程序文件里查过名字）', checked='由写法保证', ties=False, note='同样的检查在 ledger41.head 里另写了一份', **na)
add(m(P, 16, 17, 18, 19), reached='not_after_open', kind='SELF', condition="binding.seed == z['seed'] ; precision == 'highest' and release is False ; (F, C) receipts == sealed ; (O, O_CERT) closed == sealed",
    meaning='配对器拿到的回执要与放行件一致。', source='程序自设；paired_feed.py:3 "Use the identical authenticated bundle"', main_depends='依赖：防配错账本',
    way_on='不会触发', label_free='能：两边都取自同一份放行件（common41.py:117-126），等于自己比自己', checked='由写法保证', ties=False,
    note='每次 stage 新建；第一次在 ACCESS 之前，再来一次 stage 时在之后，但取的还是同一份放行件。这四句不核回执是不是已收下的那一份（release41.py:20 也这样写）', **na)

blob = json.dumps(rows, ensure_ascii=False, indent=1) + '\n'
for short, path in (('EVID:', EVID + ':'), ('WALK:', 'WALK_MTR_WOMD_FIRST_READ_20261224.md:'), ('LOCK:', 'SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md:')):
    blob = blob.replace(short, path)
OUT.write_text(blob, encoding='utf-8')
print(len(rows), 'entries written to', OUT)
