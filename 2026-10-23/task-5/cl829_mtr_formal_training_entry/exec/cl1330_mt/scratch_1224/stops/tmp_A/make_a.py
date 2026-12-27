"""Area A of the list of stops: writes rows/A.json and checks that every machine row of the eight files is in exactly one entry."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STOPS = HERE.parent
TSV = STOPS.parents[1] / 'first_read_s_donor' / 'records' / 'stops47' / 'STOPS_WITH_TRACE.tsv'
FILES = ('seed41.py', 'common41.py', 'store41.py', 'parent41.py', 'joint41.py', 'release41.py', 'measure41.py', 'prelabel41.py')
FIELDS = ('members', 'reached', 'kind', 'condition', 'meaning', 'source', 'stops', 'main_state', 'main_depends', 'way_on', 'label_free', 'checked', 'ties', 'note')

LOCK = 'cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md'
WALK = 'cl_mainline_mtr_first_read_20261224/WALK_MTR_WOMD_FIRST_READ_20261224.md'
PAGE = 'cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md'
R3 = 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md'

DRESS = '真账本免标签预跑 2026-12-24 三颗退出码 0'
ENTRIES = []


def at(name, *lines):
    return ['%s.py:%d' % (name, k) for k in lines]


def add(members, **x):
    assert set(x) == set(FIELDS) - {'members'}, sorted(set(x) ^ (set(FIELDS) - {'members'}))
    ENTRIES.append(dict(id='A-%02d' % (len(ENTRIES) + 1), members=members, **x))


# ---------------------------------------------------------------------------------------------- 1. after ACCESS, on the labels
add(at('seed41', 77, 79, 81),
    reached='after_open', kind='LABEL',
    condition="need(i < len(src.ids) and sid == src.ids[i] and np.shape(valid) == (30,) and np.asarray(valid).all(), 'label_window'); need(t.shape == (30, 2) and np.isfinite(t).all(), 'label_window'); need(len(y) == len(src.ids), 'label_count')",
    meaning='标签源要按名单顺序交出每一窗，一窗不多不少，每窗未来三十帧都有效、坐标都是有限数。',
    source=LOCK + ':64 “未来三十帧都有效”；同目录 EVIDENCE_MTR_WOMD_FIRST_READ_20261224.md:18 “有一帧无效就拒”',
    stops='这一颗的主结果 / 这一颗的交接 / 合并', main_state='没封存',
    main_depends='依赖：真值就是主结果的输入，少一窗或有一帧无效，W 各量都没有定义',
    way_on='只能回 end（seed41.py:266：没有扫完就不给 stage）；标签源不会扫第二次（seed41.py:22、58）。这一颗花掉，没有 HANDED，后面的颗和合并都起不了',
    label_free='部分：真场景文件里就是标签，开标签前不能逐窗核；能旁证的只有 Wayformer 首读在同一批文件上的资格回执（SCIENCE_LOCK 第 64 行）。三颗用同一批场景文件和同一份窗口输入，06 扫过以后，07、08 只可能因为盘坏再停',
    checked='按构造：正式标签源 labels41.Converted 在 labels41.py:284-287 先做同样的检查，有一窗不合就在 scan 里拒（labels41.py:262），走不到这三行；自造数据的标签扫描段走过（ran_in = S）',
    ties=False,
    note='真会因标签停下的是 labels41.py:274-286 和 262 行，词同样可能是 label_window，要看 HOLD 里的 where 才分得开；后果由 seed41.py:266 定，与本条相同。')

add(at('seed41', 99),
    reached='after_open', kind='LABEL',
    condition="need(set(found) <= set(ids) and all(isinstance(a['selected'], (set, frozenset)) and all(isinstance(x, str) for x in a['selected']) for a in found.values()), 'annotation_form')",
    meaning='标注源交回的只能是名单里的窗，选中的对象是一组文字编号；编号若是数字会悄悄对不上任何对象。',
    source='程序自设；labels41.py:6-7 “Any other form is refused, and by then the labels are open”，seed41.py:100 “numbers would match no object, silently”',
    stops='这一颗的主结果 / 这一颗的交接 / 合并', main_state='没封存',
    main_depends='不依赖：标注只进统计表的 label_ 各行（fit29/items18_k31.py:93-94），拟合、可用性检查、W1 到 W4 都不用它',
    way_on='HOLD stage_failed，给 stage 和 end。标注已经取过一次，再回 stage 会停在 labels41.py:106 或 290 的 label_order，换个词照样停；实际只剩 end',
    label_free='能：读代码就知道，标注的值改变不了交回的形状',
    checked='按构造不会触发：labels41.py:300-307 只收名单内的窗、编号一律 str()、选中的是 set；自造数据走过（S）',
    ties=False,
    note='同一处更要紧的是 labels41.annotations() 自己的拒绝（文件摘要、annotation_record）：也停在 F_product 之前，挡住不用标注的主结果。那几行属于别的分区，后果在 seed41.py:86-104、266 定。')

# ---------------------------------------------------------------------------------------------- 2. how a stop becomes the end of a seed
add(at('seed41', 571),
    reached='after_open', kind='BOTH',
    condition='sys.exit(rc)，rc 来自 s.run()（0 已交接，20 按 end 结束）或 close()（0）',
    meaning='开标签之后，种子进程只有两种正常结束：交接写好（0），或者有人回了 end（20）。',
    source=LOCK + ':66 “stage、finish、check 由执行会话回，stage 只回一次；accept 和 end 只由负责人回”；停住等人的做法见 seed41.py:6-28 的说明',
    stops='这一颗的主结果 / 这一颗的交接 / 合并', main_state='没封存',
    main_depends='依赖：stage_failed 之后回 end，主结果就没有；其余各处回 end 时 F_product 多半已封存，可以再走补交接',
    way_on='各处停住能回的词：stage_failed 给 stage、end，没扫完只给 end（266 行）；records_open 给 finish、accept、end，F_product 没封存时只给 finish、end（293 行）；F_differs 给 accept、end（299、254 行）；C_failed 给 stage、accept（228 行）；acceptance_refused 给 check、accept、end，验收没有结论时只给 check、end（321 行）；receipt_not_written 只给 finish（336 行）；unexpected 只给 end（567 行）。退出码 20 且有 F_product：再起一次父进程就走 close',
    label_free='部分：各处停不停要看各自的规则；哪处给哪些词，读代码就知道',
    checked='退出这一行自造数据走过（S）；各处 HOLD 不在机器表里，标记看不出走没走过；WALK 第 19 行记着自造数据上走过 C 坏一字节和重算（执行方自述）',
    ties=False,
    note='这些停住不是 need，也不是 raise，机器表没有单列，所以写在这里。CONTEXT 说 F_product 之后每个 HOLD 都能回 accept，代码里有三处例外：验收没有结论、receipt_not_written、unexpected。状态按最坏的 stage_failed 填。')

add(at('seed41', 568),
    reached='after_open', kind='ENV',
    condition="except BaseException: if s and s.truth.opened: s.wait('unexpected', ('end',), ...); sys.exit(20)",
    meaning='开标签之后，凡是没有被别处接住的异常都停在这里，只能回 end。',
    source='程序自设；seed41.py:15 “end the process; what is open stays named and is lost with it”',
    stops='这一颗的交接 / 合并', main_state='已封存',
    main_depends='不依赖：分段计算（261 行）、补写（287 行）、重做 C（235-252 行）、验收（315 行）的异常都在 run() 里接住了，漏到这里的只剩记账、说话和等人这几步',
    way_on='回 end 后再起父进程，走 close 从已封存的记录补交接；F_product 没有封存过的话，close 也救不回来',
    label_free='部分：按代码找不到由标签决定的来路；内存不够这类事先不知道',
    checked='没有见过它触发；按构造只有内存不足、写文件返回 0 字节（Refused written 不是 OSError，189 和 209 行接不住）这类才到得了',
    ties=False,
    note='回 end 时，内存里还没存好的记录随进程一起没了。')

add(at('parent41', 133),
    reached='after_open', kind='BOTH',
    condition="need(not begun or any(STATE_<颗>_*.json) or any(F_product* 在 records_<颗>/*/ 下), 'spare_disk_absent' if r.spare and not r.records(int(name), True).is_dir() else 'attempt_consumed')",
    meaning='一颗的标签已经开过、进程又不在了：至少要有 STATE 或封存过的 F_product 才能补交接，否则这一颗不再读。',
    source=LOCK + ':10 “每颗读一次评测标签”；parent41.py:7-9 “A seed whose access exists without its hand-over is never read again”',
    stops='这一颗的主结果 / 这一颗的交接 / 合并', main_state='没封存',
    main_depends='依赖：保护的是每颗只读一次；触发时这一颗已经没有主结果',
    way_on='没有可回的词，父进程退出码 10，再起还是一样。spare_disk_absent 时把备用盘接回来再起。07、08、合并都排在后面，程序里没有“少一颗继续”的路，要改程序或另批',
    label_free='部分：它是前面拒绝的后果。F_product 之前的确定性拒绝加一个 end，下一次起就必到这里',
    checked='没有（ran_in = -）；按 CONTEXT 第 25 行，正在跑的 chain48 走正式入口，那里没有写它演练“开过标签又死掉”这一路',
    ties=False,
    note='单独点 20261007 也绕不过去：Seed.__init__ 要读 HANDED_06，没有就拒（见 order_of_seeds 那条）。登记里两颗也能合并，指的是可用性检查不过的颗；那种颗照样有 F_product 和 HANDED。')

add(at('parent41', 167),
    reached='after_open', kind='BOTH',
    condition='sys.exit(rc)：0 全做完；10 起步前拒绝；其余是停下的那一步自己的退出码',
    meaning='任何一步不是 0，父进程就停，后面的颗和合并都不起。',
    source=LOCK + ':11 “有一项不过就停下报负责人”；parent41.py:14 “A step that does not end with 0 stops the run”',
    stops='这一颗的交接 / 合并', main_state='已封存',
    main_depends='不依赖：只管先后，不碰已封存的记录',
    way_on='看 EXIT_<步>.json 的 rc 处理后，同一行命令再起；做完的步会跳过',
    label_free='部分：随各步而定',
    checked='没有（ran_in = -）；按 CONTEXT 第 25 行，正在跑的 chain48 走正式入口',
    ties=False,
    note='登记要求 06 的可用性检查和验收都过才起 07、08。程序的 all 不看可用性检查，人 accept 过的验收也算交接，照样往下起；WALK 第 20 行写明“这一条靠看守说明，不靠程序”。要守这一条，就只点 20261006，不点 all。')

add(at('parent41', 155),
    reached='after_open', kind='SELF',
    condition="need(done(r, rel, name), 'step_left_no_receipt')",
    meaning='一步退出码是 0，就必须留下它的回执（PRELABEL、HANDED 或 JOINT_step）。',
    source='程序自设；parent41.py:14 “A step that does not end with 0 stops the run”，这一行没有单独说明',
    stops='合并', main_state='已封存',
    main_depends='不依赖：只核回执在不在',
    way_on='看 admin 里的回执；同一行再起',
    label_free='能：各步都是先写回执再返回 0',
    checked='按构造：seed41.py:331、prelabel41.py:120、joint41.py:45 都先写回执再返回',
    ties=False, note='')

# ---------------------------------------------------------------------------------------------- 3. closing a seed whose process is gone
add(at('seed41', 441),
    reached='after_open', kind='BOTH',
    condition="need(found, 'spare_disk_absent' if away else 'nothing_to_close')，found = 有 F_product 的那几次 stage",
    meaning='补交接时，至少一次 stage 的文件夹里要有封存过的 F_product。',
    source='程序自设；seed41.py:26 “F_product must be among them, whole”',
    stops='这一颗的主结果 / 这一颗的交接 / 合并', main_state='没封存',
    main_depends='依赖：F_product 就是主表要的那份记录',
    way_on='spare_disk_absent：接回备用盘再起。nothing_to_close：没有路，重复也一样',
    label_free='部分：是前面拒绝的后果；F_product 写得成，这里就不会触发',
    checked='没有（ran_in = -）；按构造，F_product 封存过就不触发',
    ties=False,
    note='F 流水封存了、F_product 没有，也算救不回来：没有程序从 F 流水接着算（CONTEXT 第 18 行）。')

add(at('seed41', 479),
    reached='after_open', kind='ENV',
    condition="need(staged.kept(got, 'F_product') not in changed, 'records_changed')",
    meaning='补交接时，F_product 的字节要和封存时记下的摘要一致。',
    source='程序自设；seed41.py:418 “Only F_product has to be whole”',
    stops='这一颗的主结果 / 这一颗的交接 / 合并', main_state='已封存',
    main_depends='依赖：这份记录就是主结果',
    way_on='盘上读不出就修好盘再起；字节真的变了，这一颗没有第二份，交接做不成',
    label_free='不能：只看盘上的字节有没有变',
    checked='没有（ran_in = -）',
    ties=False, note='别的记录变了不拒，记在 changed 里，要人回 accept。')

add(at('seed41', 435, 437, 466),
    reached='after_open', kind='SELF',
    condition="number(where) / number_of_stage(f)：文件夹名要能取出次序号；need(p.name not in at, 'records_changed')",
    meaning='补交接时，文件夹名要是程序自己起的样子，同一次 stage 的几个文件夹里不能有两份同名记录。',
    source='程序自设；seed41.py:165 “last_state() must know which stage it completes”',
    stops='这一颗的交接 / 合并', main_state='已封存',
    main_depends='不依赖：只核摆放，不看内容',
    way_on='有人动过文件夹才会这样：恢复原样再起',
    label_free='能：名字都由程序起，不看数据',
    checked='按构造：名字由 seed41.py:165 生成，补写用没用过的名字（staged_r11.py:160）；走查没有走过（-）',
    ties=False, note='435、466 两行不是拒绝，是对 number() 的调用；文件夹名不成样子时会抛 ValueError。')

add(at('seed41', 531),
    reached='after_open', kind='ENV',
    condition="need(rc != -1, 'acceptance_gave_no_verdict')",
    meaning='补交接时，验收程序必须给出结论；中途被杀或断掉不算数。',
    source='程序自设；seed41.py:531 “killed or broken off: the same line may be given again”',
    stops='这一颗的交接 / 合并', main_state='已封存',
    main_depends='不依赖：记录已封存，这里只是没人验过',
    way_on='同一行再起一次；如果是确定性的，就一直交不出去，因为没有结论时活着的进程只给 check、end（321 行），补交接也不收 accept',
    label_free='能：把同一个验收程序在免标签的记录上跑一遍，就知道它会不会断',
    checked='按构造：check_records42.verdict() 接住所有 Exception 并给出 REFUSED 的结论，只有被杀、启动失败才没有结论；自造数据走过验收（S）',
    ties=False, note='内存不够被系统杀掉时最可能遇到：验收是另起的进程，这时种子进程还占着内存。')

add(at('seed41', 540),
    reached='after_open', kind='BOTH',
    condition="need(right, 'acceptance_refused')，right = orders/ORDER_<颗>_close.json 的 seed、hold、action=accept、by 都对",
    meaning='补交接时，验收拒了，或者有东西开着、变过、没有日志行、换过 STATE、F 说得不一样：要有人写下 accept。',
    source=LOCK + ':66 “accept 和 end 只由负责人回”；seed41.py:26-27',
    stops='这一颗的交接 / 验收 / 合并', main_state='已封存',
    main_depends='不依赖：主结果已封存，等的是人的判断',
    way_on='负责人写 ORDER_<颗>_close.json（hold 用程序说出来的那个摘要），同一行再起就过；不写，每次起都停在这里',
    label_free='部分：验收会不会拒取决于记录的内容，见验收程序那一区',
    checked='没有（ran_in = -）',
    ties=False, note='C 断了的颗在这里一定要人回：open 里有 C。')

add(at('seed41', 516),
    reached='after_open', kind='SELF',
    condition="staged.restore(x['handed'], read, x['handed']['index']) 出任何异常 -> raise Refused('joint_step_would_refuse')",
    meaning='补交接之前先试一遍合并那一步怎么打开这一颗，打不开就不写 HANDED。',
    source='程序自设；seed41.py:508 “What the joint step will do with this hand-over, tried before it is final”',
    stops='这一颗的交接 / 合并', main_state='已封存',
    main_depends='依赖：合并要靠 F_product 能打开；别的记录打不开只记名，不拒（staged_r11.py:371-372）',
    way_on='看 where；确定性的话再起还是一样，要改程序。这一步不碰标签',
    label_free='能：自造记录走一遍恢复就知道',
    checked='恢复本身在自造数据的合并里走过（J）；close 这一路没有走过（-）',
    ties=False,
    note='只有补交接会先试。正常交接（seed41.py:327-338）不试就写 HANDED，真打不开要到 joint41.py:34 才知道，那时退出码 10、没有主表。')

add(at('seed41', 522, 524, 532),
    reached='after_open', kind='SELF',
    condition="need(ACCESS 在 and HANDED 不在, 'nothing_to_close'); need(x['release'] == rel.sha and x['seed'] == seed, 'nothing_to_close'); need(staged.kept(x['handed']['receipts'], 'F_product'), 'acceptance_refused')",
    meaning='补交接只对开过标签、还没交接、属于同一份放行件、有 F_product 的颗。',
    source='程序自设；seed41.py:23-27',
    stops='这一颗的交接 / 合并', main_state='已封存',
    main_depends='不依赖：核的是身份',
    way_on='已经交接过就不用做；别的情形是记录被动过',
    label_free='能：父进程只在 ACCESS 在、HANDED 不在时才给 close（parent41.py:130-135）',
    checked='按构造：441 行已经要求 F_product，532 行走不到',
    ties=False, note='')

add(at('seed41', 547),
    reached='after_open', kind='ENV',
    condition="except OSError: if not HANDED.exists(): raise",
    meaning='补交接时 HANDED 要能写到盘上。',
    source='程序自设；seed41.py:546 “in place, only the folder could not be synced: done”',
    stops='这一颗的交接 / 合并', main_state='已封存',
    main_depends='不依赖：只是一张回执',
    way_on='腾出空间，同一行再起', label_free='不能：盘的状态',
    checked='没有（-）', ties=False, note='活着的进程写不成 HANDED 时停在 receipt_not_written，只给 finish（336 行）。')

add(at('seed41', 368),
    reached='after_open', kind='ENV',
    condition='with opened(p) as f:（store41.opened 会拒）；except (OSError, Refused): return None, None, None',
    meaning='比对两次 stage 封存的记录时，每份记录要读得出来。',
    source='程序自设；seed41.py:365-366 “Three times None if it cannot be read”',
    stops='这一颗的交接 / 合并', main_state='已封存',
    main_depends='不依赖：读不出只算作“说得不一样”',
    way_on='当场接住，不停。读不出的 F 记录算不同，于是停在 F_differs，负责人回 accept 或 end',
    label_free='不能：盘的状态', checked='没有（-）', ties=False,
    note='只在回过 stage 或走 close 时才用到。')

# ---------------------------------------------------------------------------------------------- 4. the seed process before its own ACCESS
add(at('seed41', 72, 140),
    reached='not_after_open', kind='ENV',
    condition="need(not r.path('ACCESS', seed).exists(), 'attempt_consumed'); except FileExistsError: raise Refused('attempt_consumed')",
    meaning='一颗的访问记录已经在了，就不许再起一次读取。',
    source=LOCK + ':10 “每颗读一次评测标签”；' + WALK + ':15 “拒绝，不重复花”',
    stops='这一颗的主结果 / 合并', main_state='没封存',
    main_depends='依赖：保护每颗只读一次',
    way_on='这一次起步什么也没花，退出码 10；前一次留下的记录走 close',
    label_free='能：看 ACCESS 文件在不在',
    checked='72 的判定行走过（b），140 没有（-）；没有触发过', ties=False,
    note='两行都在这一次自己的 ACCESS 写成之前。')

add(at('seed41', 63),
    reached='not_after_open', kind='ENV',
    condition="need(self.seed != c.SEEDS[0] or time.time_ns() < doc['expires_ns'], 'not_valid_now')",
    meaning='第一颗开标签的时刻要在放行期内。',
    source=LOCK + ':65 “它只管到 06 开标签”',
    stops='这一颗的主结果 / 合并', main_state='没封存',
    main_depends='不依赖：批准的期限',
    way_on='没花标签；重签放行件，免标签那一遍要重跑（WALK 第 14 行）',
    label_free='能：看时钟', checked='走过（b）', ties=False,
    note='在写 ACCESS 之前。开了标签之后，过期不会再停任何一步（release41.py:311-312 同一道理）。')

add(at('seed41', 58),
    reached='not_after_open', kind='SELF',
    condition="need(not self.opened, 'label_source_consumed')",
    meaning='同一个进程里标签源只开一次。',
    source=LOCK + ':10 “每颗读一次评测标签”；seed41.py:22 “The label source is never scanned a second time”',
    stops='这一颗的主结果', main_state='没封存',
    main_depends='依赖：保护每颗只读一次',
    way_on='走不到', label_free='能：读代码',
    checked='按构造：没扫完就不给 stage（266 行），扫完了 read() 不再进 open()（95 行）；前半段走过（b）',
    ties=False, note='')

add(at('seed41', 143, 150),
    reached='not_after_open', kind='LEDGER',
    condition="need(p['release'] == rel.sha and p['seed'] == s, 'prelabel_receipt'); need(src.index == p['index'] == PRELABEL(seed)['index'], 'roster_changed')",
    meaning='三颗都要有这份放行件下的免标签回执，窗口名单和那时一样。',
    source=LOCK + ':37 “真账本免标签预跑”；seed41.py:2 “prelabel receipts of all three seeds”；名单一致见 ' + PAGE + ':108 “One ordered roster is required”',
    stops='这一颗的主结果 / 合并', main_state='没封存',
    main_depends='依赖：名单就是样本',
    way_on='没花标签；补跑免标签那一遍再起', label_free='能：全在开标签之前',
    checked='150 走过（b），143 没有（-）；按构造，名单文件由放行件的摘要钉住，变不了',
    ties=False, note='回执认的是放行件摘要：12 月 24 日那次用的是免标签放行件，正式放行件要把免标签那一遍重跑一次，所以 prelabel41 各条在开标签前都会再核一遍。')

add(at('seed41', 145),
    reached='not_after_open', kind='SELF',
    condition="need(read_json(r.path('HANDED', s))['release'] == rel.sha, 'order_of_seeds')，对每个更早的颗",
    meaning='前面的颗都交接了，这一颗才许起。',
    source=LOCK + ':11 “06 的可用性检查和验收都过了，才起 07、08”',
    stops='这一颗的主结果 / 合并', main_state='没封存',
    main_depends='不依赖：先后次序；各颗的主结果互不相干',
    way_on='没花这一颗的标签；先把前一颗交接好。前一颗花掉了又交不出来，07、08 就起不了，要改程序或另批',
    label_free='能：看 HANDED 在不在',
    checked='没有（-）',
    ties=False,
    note='HANDED 不在时先在 read_json 里拒，说的词是 file（store41.py:138），不是 order_of_seeds。这一行只看交接，不看可用性检查，也不看验收是 0 还是人 accept 的。跑 07、08 时 06 的标签早已打开。')

add(at('seed41', 146, 147) + at('common41', 218),
    reached='not_after_open', kind='ENV',
    condition="need(c.free_gb(r.root) >= ROOM_GB, 'room_on_disk'); need(c.available_gb() >= MEMORY_GB or rel.mode == 'made-up', 'memory'); raise Refused('memory_unknown')",
    meaning='开标签之前，盘上至少有 5 GB、内存至少有 16 GB 可用。',
    source='程序自设；seed41.py:2-3 “A refusal there spends nothing”',
    stops='这一颗的主结果 / 合并', main_state='没封存', main_depends='不依赖：资源',
    way_on='腾出来再起', label_free='能：起步时就查', checked='没有（-）', ties=False,
    note='只在起步时查一次；开标签之后盘满另有处理：HOLD 每六十秒再写一次，不结束进程。')

add(at('seed41', 264, 570),
    reached='not_after_open', kind='ENV',
    condition='if not self.truth.opened: raise；随后 sys.exit(10)',
    meaning='标签还没开就出错：原样抛出，退出码 10，什么也没花。',
    source='程序自设；seed41.py:28 “10 refused with nothing spent by this start”',
    stops='这一颗的主结果 / 合并', main_state='没封存', main_depends='不依赖：没有开始读',
    way_on='改正后重起', label_free='能：免标签预跑走的是同一段 stage', checked='264 的判定行走过（b），没有触发过；570 没有（-）', ties=False,
    note='close 里的拒绝也从 570 行出去，退出码同样是 10；那时标签是更早一次起步开的，说的话是 “an earlier start opened the labels of this seed”。')

add(at('seed41', 555, 557),
    reached='not_after_open', kind='SELF',
    condition="need(seed in c.SEEDS and sys.argv[4:] in ([], ['close']), 'seed'); need(not rel.free, 'label_free_release')",
    meaning='命令行要对，免标签的放行件不能拿来读标签。',
    source=PAGE + ':9 “the first-read release and label access keep their separate approvals”',
    stops='这一颗的主结果 / 合并', main_state='没封存', main_depends='不依赖：用法',
    way_on='改命令或换放行件', label_free='能', checked='没有触发过（-）', ties=False, note='')

# ---------------------------------------------------------------------------------------------- 5. the parent
add(at('parent41', 33, 36, 52),
    reached='after_open', kind='ENV',
    condition="need(sha(data) == rel.sha, 'release_changed'); need(not os.path.lexists(mark), 'root_was_made_before'); need(RELEASE.json == data, 'root_of_another_release')",
    meaning='运行根目录只由这份放行件造一次；放行件不能中途换。',
    source='程序自设；parent41.py:11-12 “a root that belongs to another release is refused”、34 “this release makes its root once”',
    stops='这一颗的交接 / 合并', main_state='已封存',
    main_depends='不依赖：防止换个根目录再读一次',
    way_on='把根目录放回原处，或接回盘，同一行再起', label_free='能：看目录和文件',
    checked='没有（-）', ties=False, note='每次起父进程都查，所以开标签之后再起也会遇到；正在跑的种子进程不受影响。')

add(at('parent41', 125),
    reached='not_after_open', kind='ENV',
    condition="need(rel.mode == 'made-up' or c.available_gb() >= 6 * len(todo) + 4, 'memory')",
    meaning='三颗免标签预跑并排跑，内存要够。', source='程序自设；parent41.py:125 “one pass took 5.9 GB”',
    stops='这一颗的主结果 / 合并', main_state='没封存', main_depends='不依赖：资源', way_on='等内存够了再起',
    label_free='能', checked=DRESS, ties=False, note='只在免标签那一步。')

add(at('parent41', 139, 145),
    reached='not_after_open', kind='SELF',
    condition="need(what in STEPS + ('check', 'all'), 'step'); need(not rel.free or what == 'prelabel', 'label_free_release')",
    meaning='步骤名要对；免标签放行件只许跑免标签那一遍。',
    source=PAGE + ':9 “the first-read release and label access keep their separate approvals”',
    stops='这一颗的主结果 / 合并', main_state='没封存', main_depends='不依赖：用法', way_on='改命令', label_free='能',
    checked='没有触发过（-）', ties=False, note='')

add(at('common41', 168),
    reached='after_open', kind='ENV',
    condition="except OSError: f.close(); raise Refused(word)，word = seed_is_running / another_parent_is_running",
    meaning='一颗只有一个进程在跑，父进程也只有一个。',
    source='程序自设；parent41.py:9-10 “its process is still at work, nothing is lost”',
    stops='这一颗的交接 / 合并', main_state='没封存',
    main_depends='不依赖：防止同时起两份；正在跑的那一份照常',
    way_on='等它的 HANDED 写好，同一行再起', label_free='能：看进程', checked='没有（-）', ties=False,
    note='说的是另一份还在跑，不是出错；这时 F_product 封没封都可能。')

# ---------------------------------------------------------------------------------------------- 6. the joint step
add(at('joint41', 24),
    reached='joint', kind='SELF',
    condition="need(all(x['release'] == rel.sha and x['seed'] == s and (x['acceptance'] in (0, 3) or x['judged'] != 'none') for s, x in states.items()), 'handed_state')",
    meaning='三颗都交接了，而且每一颗要么验收通过，要么有人 accept 过。',
    source='release41.py:57 条件第 3 条 “结束这一颗的进程之前，先跑 check_records42.py”（说明写的来源是交付 c29eb015 第三节，原件不在可读清单里）',
    stops='合并 / 主表的写出', main_state='主表没写出',
    main_depends='不依赖：核的是交接状态',
    way_on='缺哪一颗就先交接哪一颗，再起合并；合并不花标签。条件本身在完好的 HANDED 上不会不成立',
    label_free='能：HANDED 只在验收 0、3 或有 accept 时才写（seed41.py:319-326、529-541）',
    checked='按构造；走查标记里没有（-），正在跑的 chain48 会走到合并（CONTEXT 第 25 行）', ties=False,
    note='紧挨着的隐含停处机器表没有列：23 行缺一份 HANDED，拒绝词是 file；31 行同名记录不是正好一份，ValueError；34、35、37 行恢复、合并、F 对 C 的拒绝属于 staged_r11 那一区。都在写主表之前，退出码 10。缺一颗就没有任何合并表，程序没有两颗的路；可用性检查没过的颗照样有 HANDED，不在此列。')

add(at('joint41', 59),
    reached='joint', kind='BOTH',
    condition='sys.exit(rc)：0 = check_extra42 给 0、2、3；1 = 它拒了；10 = 停在写盘之前',
    meaning='合并这一步要过合并后的验收才算完成。',
    source='release41.py:58-60 条件第 4 条 “合并后跑 check_extra42.py：0 和 2 是全收”；CONTEXT 第 21-23 行',
    stops='合并 / 主表的写出 / 验收', main_state='主表没写出',
    main_depends='不依赖：退出码 1 时八个成员已经写在 joint/aNN，数不变',
    way_on='没有 accept 这个词。不花标签，可以再起，写新的 joint/aNN；确定性的拒绝再起还是 1，运行到不了 complete，要改验收程序，或由人另行收下已写的文件',
    label_free='部分：在免标签记录上合并并验收一遍，可以看出一部分',
    checked='退出这一行有标记（J），run() 开头的几行没有（-）；正在跑的 chain48 会走到合并和它的验收（CONTEXT 第 25 行）', ties=False,
    note='退出码 1 不等于主表一定在：main_table 自己拒了，mtr_sink40.py:108-109 接住，状态 6，照样往下写别的成员，最后还是 1。看 JOINT_step 里的 status：0 或 5 主表在，3 是没有一颗过检查，4、6 没有主表。item 12a 没有值那条在 check_extra42.py 的 contents() 里也有一份：种子那边由人 accept 之后，合并验收还会再拒一次，而这里没有 accept。')

# ---------------------------------------------------------------------------------------------- 7. the release, asked again by every process
add(at('common41', 72),
    reached='joint', kind='ENV',
    condition='return release41.check(Path(path), expected, now_ns=time.time_ns(), code_root=HERE, host=..., uid=..., interpreter=...)',
    meaning='每个进程起步都把放行件从头核一遍，包括 07、08、补交接、合并和重起的父进程。',
    source='程序自设；release41.py:1 “checked before anything else happens”',
    stops='这一颗的交接 / 合并', main_state='主表没写出',
    main_depends='不依赖：核的是件和环境，不看结果',
    way_on='退出码 10，什么也没多花；把文件、盘、环境恢复原样再起', label_free='能：一次 check 就知道',
    checked='走查标记里没有（-）；免标签预跑（12 月 24 日）按 prelabel41.py:127 必经 check，但用的是免标签放行件', ties=False, note='具体哪一条拒，见后面 release41 各条。')

add(at('release41', 77, 84, 86, 89, 93, 95, 96, 98, 102, 180, 181, 182, 238, 240, 245, 246, 247, 248, 249, 251, 254, 262, 263, 264, 269, 272, 279),
    reached='joint', kind='SELF',
    condition="keys(d, KEYS...); filled(d); need(same([d['kind'], d['version']], ...), 'kind'); need(d['counts'] == COUNTS, 'counts'); need(all(x[k] == v for k, v in FIXED.items()), 'science') 等",
    meaning='放行件的栏目、格式和固定取值（颗、窗数、匀速取法、没有标注不出标签行、容差是两个非负数）都要齐，没有空格。',
    source=LOCK + ':10 “种子 20261006、20261007、20261008”、32 “没有标注的窗不出标签行”、47 “两格填 1e-7 和 1e-10”',
    stops='这一颗的主结果 / 合并', main_state='主表没写出', main_depends='依赖：容差、匀速取法、窗数都在这里定下',
    way_on='第一次 check 就会拒，那时什么也没花；开标签之后同一份件（摘要相同）不会变',
    label_free='能：check 一步就知道',
    checked='按构造：结论只由放行件的字节决定，06 起步时过了，后面每次都过', ties=False,
    note='它只核容差是两个有限的非负数，不核是不是 1e-7 和 1e-10；这两个数要由人对着签字件看。')

add(at('release41', 257, 258, 259),
    reached='joint', kind='SELF',
    condition="need(same(d['order_control'], ORDER_CONTROL), 'order_control'); need(same(d['conditions'], CONDITIONS), 'conditions'); need(same(d['disclosures'], DISCLOSURES), 'disclosures')",
    meaning='顺序对照那一段、父进程的五条条件、07 和 08 的两处披露，要和程序里存的逐字相同。',
    source='release41.py:47-51 “RULING_CL1177, line 31”、“Delivery c29eb015, section three”（原件不在可读清单里，引的是程序里的说明）',
    stops='这一颗的主结果 / 合并', main_state='主表没写出', main_depends='不依赖：披露文字，随合并记录写出，不进计算',
    way_on='第一次 check 就会拒；同一份件不会后来才拒', label_free='能', checked='按构造（只看放行件的字节）', ties=False, note='')

add(at('release41', 230, 326),
    reached='joint', kind='SELF',
    condition="need(d['labels']['kind'] in ATTACHED, 'label_source_not_attached'); need(FIRST_READ 三个摘要 and PLACES 四个路径都相符, 'labels')",
    meaning='真读只许用 Wayformer 首读那一份标签源，路径和摘要都相同。',
    source='程序自设；release41.py:1-3 “the only label source it accepts is the one of the Wayformer first read”',
    stops='这一颗的主结果 / 合并', main_state='主表没写出', main_depends='依赖：定的是用哪份真值',
    way_on='第一次 check 就会拒；同一份件不会后来才拒', label_free='能：只看栏目，不打开文件', checked='按构造（只看放行件的字节）', ties=False,
    note='标签文件本身的摘要，到开标签时才核（ledger41.Files.get）。')

add(at('release41', 323, 324),
    reached='joint', kind='SELF',
    condition="need(all(k in d['code'] and d['code'][k].encode() in page for k in BOUND), 'registration_page'); need(x['page']['sha256'].encode() in signature, 'registration_signature')",
    meaning='登记页里写着 projection39.py、endpoint40.py 的摘要，签字件里写着登记页的摘要。',
    source=PAGE + ':243 “projection39.py | 416ae808…”、268 “endpoint40.py | 9d1a7dc5…”',
    stops='这一颗的主结果 / 合并', main_state='主表没写出', main_depends='不依赖：这两个程序只出投影和终点误差两份补充',
    way_on='第一次 check 就会拒；几份文件都由摘要钉住，不会后来才拒', label_free='能', checked='没有走过登记这几栏（WALK 第 12 行也这样写）；在开标签之前必经', ties=False, note='')

add(at('release41', 250, 253, 256, 298, 315),
    reached='joint', kind='ENV',
    condition="need(d['host'] == host and same(d['uid'], uid), 'host'); need([interpreter path, python, numpy] == ..., 'interpreter'); need(base == Path(code_root), 'code_root'); need(hashed(exe) == ..., 'interpreter')",
    meaning='每一步都要在 241 上、同一个用户、同一个解释器和版本、同一个程序目录下跑。',
    source='release41.py:61 条件第 5 条 “验收和合并用同一个解释器”',
    stops='这一颗的交接 / 合并', main_state='主表没写出', main_depends='依赖：换解释器会改求和末位，逐字节的验收就不过',
    way_on='恢复环境再起，不花标签', label_free='能', checked='没有（-）', ties=False,
    note='两颗之间有人升级环境，07、08、补交接、合并都会拒。')

add(at('release41', 118, 120, 124, 148, 152, 154, 306, 307, 309, 310, 314, 322),
    reached='joint', kind='ENV',
    condition="need(there(p) and p.is_file(), 'file_absent'); need(hashed(p) == pin, 'file_digest'); need(tree(base) == set(d['code']), 'code_files'); need(k != '__pycache__', 'code_files'); need(hashed(root/'admin'/'RELEASE.json') == expected, 'root_in_use')",
    meaning='放行件点名的文件和目录都在、摘要都对，程序目录里一个文件不多不少。',
    source='程序自设；release41.py:9-10 “every file it names with a digest is there and has that digest”、“a __pycache__ or an empty folder too many refuses”；清单 ' + LOCK + ':23 “程序清单（80 个文件）”',
    stops='这一颗的交接 / 合并', main_state='主表没写出', main_depends='依赖：程序和输入都由它钉住',
    way_on='恢复文件或接回盘再起，不花标签；活着的种子进程不受影响', label_free='能：check 一步就知道，开标签之后也可以随时再跑 check',
    checked='没有（-）', ties=False,
    note='最容易踩到的是 __pycache__：有人在两颗之间手工起过程序目录里的脚本又没带 -B，目录里多出 __pycache__，之后 07、08、补交接、合并全拒，直到去掉它。')

add(at('release41', 312),
    reached='joint', kind='ENV',
    condition="need(begun or type(now_ns) is int and d['valid_from_ns'] <= now_ns < d['expires_ns'], 'not_valid_now')，begun = ACCESS_20261006.jsonl 已在",
    meaning='还没开第一颗标签时，要在放行期内。',
    source=LOCK + ':65 “它只管到 06 开标签”',
    stops='这一颗的主结果 / 合并', main_state='主表没写出', main_depends='不依赖：批准的期限',
    way_on='开标签之前过期：重签；开标签之后不会触发', label_free='能：看时钟',
    checked='按构造：06 的 ACCESS 在，begun 为真，这一行恒成立', ties=False, note='后面的步会执行这一行，但拒不了。')

add(at('release41', 193, 283, 285, 287, 290, 294, 296) + at('common41', 97, 99),
    reached='not_after_open', kind='SELF',
    condition="need(t['kind'] == 'made-up', 'tables'); need(... , 'input_below_a_closed_place'); need(... , 'rehearsal'); need(... , 'outside_rehearsal'); need(rel.mode == 'made-up', 'rehearsal_module')",
    meaning='只管自造数据的放行件和免标签放行件：标签文件的地方不许碰，自造的东西都放在自己的目录下。',
    source='程序自设；release41.py:14-17',
    stops='这一颗的主结果', main_state='没封存', main_depends='不依赖：真读的放行件不经过这几行',
    way_on='与真读无关', label_free='能', checked='按构造：真读的件 mode=real、labels.kind 不是 none，没有 rehearsal 一栏', ties=False, note='')

add(at('release41', 359),
    reached='not_after_open', kind='SELF',
    condition="sys.exit('usage: release41.py template [label-free]')",
    meaning='单独起这个文件只能打印空白放行件。', source='程序自设；release41.py:24-25',
    stops='这一颗的主结果', main_state='没封存', main_depends='不依赖：不在读取路上', way_on='改命令', label_free='能', checked='没有（-）', ties=False, note='')

# ---------------------------------------------------------------------------------------------- 8. the private store
add(at('store41', 38),
    reached='after_open', kind='SELF',
    condition='def need(ok, category): if not ok: raise Refused(category)',
    meaning='这是所有 need 共用的那一句，自己没有规则；该看的是调用它的那一行。',
    source='程序自设；store41.py:15 “Every refusal is Refused(word)”',
    stops='这一颗的主结果 / 这一颗的交接 / 合并 / 主表的写出', main_state='没封存', main_depends='不依赖：它只负责抛出',
    way_on='见各调用处', label_free='部分：随调用处', checked='不适用', ties=False,
    note='seed41、common41、labels41、ledger41、release41、parent41、joint41、prelabel41 都用它；staged_r11 和 fit29 用自己的 need，抛的是没有词的 ValueError。Refused 也是 ValueError，不是 OSError。')

add(at('store41', 66, 67, 68),
    reached='after_open', kind='ENV',
    condition="need(same and stat.S_ISDIR(st.st_mode), 'folder'); need(owned(st, 0o700), 'folder_rights'); except OSError: raise Refused('folder')",
    meaning='私有目录要在、不经过链接、属于自己、权限 0700。',
    source=PAGE + ':129 “kept where the per-action losses are kept, in the seed\'s private record”；store41.py:4',
    stops='这一颗的交接 / 合并 / 主表的写出', main_state='没封存', main_depends='不依赖：存放的地方',
    way_on='种子进程里：新建 finish 或 stage 文件夹失败都被接住（seed41.py:241、262、288），接回盘后回 finish 或 stage；合并里：恢复后再起',
    label_free='不能：盘和权限的状态', checked='自造数据走过（J、b）', ties=False,
    note='第一次 stage 的文件夹在开标签之前建，那时拒了不花。没封存是指第一次 stage 已失败、再起 stage 建不出文件夹这一种；补写时多半已封存。')

add(at('store41', 83, 116),
    reached='after_open', kind='SELF',
    condition="need(type(name) is str and re.fullmatch('[A-Za-z0-9][A-Za-z0-9._-]*', name), 'name'); need(type(data) is bytes and data, 'bytes')",
    meaning='文件夹名要合规矩，写出去的东西不能是空的。',
    source='程序自设；store41.py:2-6',
    stops='这一颗的交接 / 合并', main_state='已封存', main_depends='不依赖：名字和空文件', way_on='走不到', label_free='能：名字和内容都由程序生成',
    checked='按构造；自造数据走过（J、P、S、b）', ties=False, note='')

add(at('store41', 100, 126),
    reached='after_open', kind='ENV',
    condition="need(k, 'written')；put() 里 except BaseException: aside(p); raise",
    meaning='每个字节都要写到盘上，写不完就把半截挪开再报。',
    source='程序自设；store41.py:3 “all bytes are written and synced before a digest is returned”',
    stops='这一颗的主结果 / 这一颗的交接 / 主表的写出', main_state='没封存', main_depends='不依赖：盘',
    way_on='F 流水写不下去：stage_failed，腾出盘后回 stage，重算同样的字节。F_product 等记录：自己再试一次，再补写，仍不成停在 records_open，回 finish。HOLD、STATE 每六十秒再写。CHECK 写不成算验收没有结论。合并里主表写不成：状态 6，再起',
    label_free='不能：盘的状态', checked='写成的一路自造数据走过；免标签预跑不经过这里（prelabel41.py:38-45 什么都不存）', ties=False,
    note='全规模的写盘在 12 月 24 日的预跑里没有走过，正在跑的 chain48 才走。')

add(at('store41', 134, 135, 138, 141),
    reached='after_open', kind='ENV',
    condition="need(stat.S_ISREG(st.st_mode) and st.st_nlink == 1, 'file'); need(owned(st, 0o600), 'file_rights'); except OSError: raise Refused('file'); if not samestat: raise Refused('file')",
    meaning='读自己存的文件时，要是普通文件、只有一个名字、权限 0600、打开前后是同一个。',
    source='程序自设；store41.py:4 “a file is 0600, regular, with one link”',
    stops='这一颗的主结果 / 这一颗的交接 / 合并', main_state='没封存', main_depends='不依赖：盘和权限',
    way_on='封存时读不回：F 流水 -> stage_failed，回 stage；别的记录 -> 程序自己再试，再停在 records_open。读 HANDED、PRELABEL 时：退出码 10，恢复后再起',
    label_free='不能：盘的状态；文件不在也是这个词', checked='自造数据走过（J、S、b）', ties=False,
    note='缺文件时说的也是 file：缺 HANDED_06 时，07 和合并停在这里。拷贝、硬链接、改权限都会让它拒，封存的文件夹不要动。')

add(at('store41', 146, 147, 149),
    reached='joint', kind='ENV',
    condition="need(digest(pin), 'digest'); with opened(path) as f; need(sha(data) == pin, 'digest')",
    meaning='合并写出的每个成员要读回来，摘要相同才算数；放行件也这样读。',
    source='程序自设；mtr_sink40.py:52-53 “A table counts as received only after the authenticated origin has bound the bytes that were read back”',
    stops='主表的写出 / 补充表 / 合并', main_state='主表没写出', main_depends='不依赖：盘',
    way_on='主表：mtr_sink40.py:108 接住，状态 6，主表不绑定，别的成员照写，验收拒，退出码 1；再起写新文件夹。补充和其余成员：各自记名（mtr_parent29.py:88、mtr_sink40.py:117、129），主表已在。退出记录：抛出，退出码 10，主表已写出',
    label_free='不能：盘的状态', checked='自造数据走过（J）', ties=False, note='')

add(at('store41', 155, 164),
    reached='after_open', kind='SELF',
    condition="with opened(path) as f; need(same, 'canonical')，same = wire(json.loads(data)) == data",
    meaning='程序自己写的 JSON（放行件、PRELABEL、STATE、HANDED、JOINT）要能原样读回，手改过就拒。',
    source='程序自设；release41.py:5 “canonical JSON with exactly the keys below”',
    stops='这一颗的交接 / 合并', main_state='已封存', main_depends='不依赖：回执',
    way_on='恢复原来的字节再起；坏的 STATE 会被跳过，改用上一份或从文件重做（seed41.py:451-463）', label_free='能：都是程序自己写的',
    checked='按构造；自造数据走过（b）', ties=False, note='ORDER 文件不经过这里，手写的格式不必规范。')

add(at('store41', 177, 178, 184, 185, 202),
    reached='after_open', kind='SELF',
    condition="need(self.state == 'open', 'closed'); need(type(b) is bytes, 'bytes'); need(digest(token), 'digest'); need(not os.path.lexists(to), 'name_taken')",
    meaning='一份记录只能在打开时写、只封一次，封存的名字没有被占。',
    source='程序自设；store41.py:3 “a name is created once and never written over”',
    stops='这一颗的主结果 / 这一颗的交接', main_state='没封存', main_depends='不依赖：存盘的规矩',
    way_on='走不到；真触发在 F 流水就是 stage_failed，在别的记录就由 keep() 接住换名再写', label_free='能：调用次序写死，不看数据',
    checked='按构造；自造数据走过（S、b）', ties=False,
    note='候选外没有对象的窗写的是空块，177-181 行接受长度 0，不会拒。')

add(at('store41', 190, 194),
    reached='after_open', kind='ENV',
    condition="with opened(self.path) as f; need((d.hexdigest(), n) == (token, self.n), 'sealed_bytes')",
    meaning='一份记录写完后要从盘上整份读回，摘要和长度都对才给它正式的名字。',
    source='程序自设；store41.py:5 “a record stands under its own name only after it was read back whole”',
    stops='这一颗的主结果 / 这一颗的交接 / 补充表', main_state='没封存', main_depends='不依赖：盘',
    way_on='F 流水：stage_failed，回 stage。F_product 和其余：keep() 接住，当场换名再写一次，再由 finish() 补，仍不成停在 records_open。C：只算 C_failed，F 不动，回 stage 或 accept',
    label_free='不能：盘的状态', checked='自造数据走过（S），没有触发过拒绝', ties=False,
    note='没封存说的是 F 流水和 F_product 自己；F_product 一直封不成时，能回的只有 finish、end，没有 accept。')

add(at('store41', 223, 224, 228, 229, 230, 246),
    reached='after_open', kind='SELF',
    condition="need(callable(log), 'log'); need(not os.listdir(self.folder), 'not_empty'); need(named(arm), 'arm'); need(arm not in self.begun, 'begun'); need(type(seed) is int and self.seed in (None, seed), 'seed'); need(h is None or seed == self.seed, 'seed')",
    meaning='一个存盘口只装一颗的记录，名字要在册，同名只开一次。',
    source='程序自设；store41.py:9 “one sink holds one seed”',
    stops='这一颗的主结果 / 这一颗的交接', main_state='没封存', main_depends='不依赖：存盘的规矩', way_on='走不到', label_free='能：名字和次序写死，不看数据',
    checked='按构造：keep() 只取没用过的名字（staged_r11.py:160）；自造数据走过（S、b）', ties=False, note='F 流水那一次在开标签之前就开好了。')

add(at('store41', 245),
    reached='after_open', kind='ENV',
    condition='except Exception: if h: raise（记失败那一行日志写不进去）',
    meaning='一份记录失败时，失败这件事也要写进日志。',
    source='程序自设；store41.py:236 “no exception even if the log fails”（只对没有打开过的名字）',
    stops='这一颗的主结果', main_state='没封存', main_depends='不依赖：日志',
    way_on='F 流水失败时本来就要停在 stage_failed，这里只是把原来的异常换成日志的异常；keep() 和 C 那两处都接住（staged_r11.py:168、487）',
    label_free='不能：盘的状态', checked='没有（-）', ties=False, note='停在 stage_failed 时，HOLD 里写的可能是盘的错，不是最初的原因。')

add(at('store41', 260, 267, 274),
    reached='joint', kind='SELF',
    condition="need(p.parent == self.root and p.name in MEMBERS, 'member'); need(Path(folder) == self.root, 'folder'); need(name in MEMBERS and name not in [...], 'member')",
    meaning='合并的文件夹里只许有登记的八个成员，各写一次。',
    source='程序自设；store41.py:10 “an aggregate member is one of the eight registered names, bound once”',
    stops='主表的写出 / 补充表', main_state='主表没写出', main_depends='不依赖：名字', way_on='走不到', label_free='能：名字写死',
    checked='按构造：store41.py:28 与 mtr_sink40.py:31 的八个名字相同；自造数据走过（J）', ties=False, note='')

add(at('common41', 49),
    reached='after_open', kind='ENV',
    condition='if os.path.lexists(path): raise FileExistsError(path.name)',
    meaning='STATE、HANDED、PRELABEL、JOINT 这些回执各写一次，不覆盖。',
    source='程序自设；common41.py:44 “the name appears only when every byte is on the disk”',
    stops='这一颗的交接 / 合并', main_state='已封存', main_depends='不依赖：回执',
    way_on='FileExistsError 属于 OSError：STATE 接住，等人时再写（seed41.py:189）；HANDED 已在就当写成（334 行）；JOINT_step 重名则合并退出码 10，那时主表已写出，再起会用新的编号',
    label_free='能：编号由程序数出来', checked='按构造编号不重；自造数据走过（J、P、S）', ties=False, note='')

# ---------------------------------------------------------------------------------------------- 9. the label-free pass
add(at('prelabel41', 69),
    reached='not_after_open', kind='LEDGER',
    condition="need(n == doc['counts'][0] and (rel.mode == 'made-up' or src.scenes == SCENES), 'roster')",
    meaning='窗数等于放行件里的数，阶段名单的场景总数等于程序里写死的那个数。', source='程序自设；prelabel41.py:29 “the lexical ranks are those of the whole stage list”',
    stops='这一颗的主结果 / 合并', main_state='没封存', main_depends='依赖：样本和抽样种子都由名单定', way_on='没花标签；查名单', label_free='能',
    checked=DRESS, ties=False, note='')

add(at('prelabel41', 71),
    reached='not_after_open', kind='LEDGER',
    condition="need(cuts.shape == (9,) and values.shape == (10, 30, 2) and np.all(np.diff(cuts) >= 0) and np.isfinite(values).all(), 'correction_table')",
    meaning='校正表的速度分档和取值形状要对，分档不倒序。', source='程序自设；prelabel41.py:3 “the correction table ... loaded once”',
    stops='这一颗的主结果 / 合并', main_state='没封存', main_depends='依赖：W3 用这张表', way_on='没花标签；查表', label_free='能', checked=DRESS, ties=False,
    note='同样的形状检查在 ledger41.table() 和 staged_r11.py:404-405 还有。')

add(at('prelabel41', 73),
    reached='not_after_open', kind='SELF',
    condition='independent.compare_indices(draws, n)', meaning='共用的抽样矩阵要和按登记的种子重新抽出来的逐个相同。',
    source=R3 + ':60 “PCG64 seed 20261115”', stops='这一颗的主结果 / 合并', main_state='没封存', main_depends='依赖：带子用这些抽样',
    way_on='没花标签；查 numpy 版本', label_free='能', checked=DRESS, ties=False, note='同一条检查在拟合前和合并时各再做一次，抽样只由窗数和 numpy 决定，这里过了那边也过。')

add(at('prelabel41', 96, 99),
    reached='not_after_open', kind='LEDGER',
    condition="need(sid == m.sid and len(around) == len(xy), 'order_rows'); need(next(orders, None) is None, 'order_rows')",
    meaning='C 的顺序对照行要和 C 的窗一一对上，不多不少。', source='程序自设；prelabel41.py:2 “counts, identities and digests must agree”',
    stops='这一颗的主结果 / 合并', main_state='没封存', main_depends='不依赖：只关系到 C 的顺序对照', way_on='没花标签；查账本', label_free='能', checked=DRESS, ties=False, note='')

add(at('prelabel41', 101),
    reached='not_after_open', kind='LEDGER',
    condition="need(worst <= tol[1] and unequal == 0, 'second_context')",
    meaning='另写的一套上下文特征要和主程序的在容差内相同，当前速度逐位相同。', source=LOCK + ':50 “第二格 1e-10 管特征”',
    stops='这一颗的主结果 / 合并', main_state='没封存', main_depends='依赖：特征进拟合', way_on='没花标签；重定容差要另签', label_free='能',
    checked=DRESS + '；差多少见 SCIENCE_LOCK 第 39-43 行', ties=False, note='特征不含标签，这里过了，开标签后同一项也过。')

add(at('prelabel41', 102),
    reached='not_after_open', kind='LEDGER',
    condition="need(f['S0_replaceable_outside'] == 0, 'N4_definition')",
    meaning='凡是有对象可换的窗，S0 的赢家都要在它自己留下的六条里，否则 N4 没有定义。',
    source='程序自设；fit29/native.py:142 “N4 basis outside offered set: hold affected joint fit, preserve support”',
    stops='这一颗的主结果 / 合并', main_state='没封存', main_depends='不依赖：只有 N4 这一臂用它，但它停的是整个拟合', way_on='没花标签；报主线总表', label_free='能：只看账本',
    checked=DRESS, ties=True, note='开标签后 fit29/native.py:141 有同一条拒绝；只看账本，这里过了那边也过。会受并列影响：S0 概率有并列最大时，赢家取编号最小的那条，留下的六条里可能只有并列的另一条，于是拒。真账本三颗没有触发。')

add(at('prelabel41', 104),
    reached='not_after_open', kind='LEDGER',
    condition="need(f['actions'] == k['actions'] == doc['counts'][1], 'counts')", meaning='F 和 C 的动作总数都等于登记的数。',
    source='程序自设；release41.py:38 COUNTS，prelabel41.py:2 “counts, identities and digests must agree”',
    stops='这一颗的主结果 / 合并', main_state='没封存', main_depends='依赖：账本要完整', way_on='没花标签；查账本', label_free='能', checked=DRESS, ties=False, note='')

add(at('prelabel41', 111, 112, 113, 114),
    reached='not_after_open', kind='LEDGER',
    condition="raise（替身真值上的整段 stage 拒了）; need(z.failure is None and 'C' in z.receipts and not staged.unfinished(z), 'stage_on_the_stand_in'); need(apart.windows == n and apart.mm and apart.unequal == 0, 'distances_not_measured')",
    meaning='用替身真值、十分之一的容差把整段读取跑通，连 C 在内；两套拟合的设置、出手和选择一个不差。',
    source=LOCK + ':56 “预跑另按第一格的十分之一试过”；prelabel41.py:4-6 “what would refuse only once the labels are open ... refuses here”',
    stops='这一颗的主结果 / 合并', main_state='没封存', main_depends='依赖：走的就是主结果那条路',
    way_on='没花标签；先告诉主线总表', label_free='能：它就是免标签的预演，但只对一种替身真值', checked=DRESS, ties=True,
    note='两套拟合选得一不一样，会受并列和重复预测影响：替身真值上没有差，不等于真标签上没有。预跑让匀速预测远离真值，可用性检查必过，所以检查不过那一路没有走。111、112 行只是说出差距再原样抛出。')

add(at('prelabel41', 119) + at('measure41', 111),
    reached='not_after_open', kind='LEDGER',
    condition="if not self.mm or len(self.mm) != len(self.first) or not np.isfinite(self.mm).all(): raise ValueError('S0 of the two ledgers')",
    meaning='F 和 C 两本账的 S0 要逐窗都量得出差距。', source='程序自设；prelabel41.py:7-8 “the distance between S0 of F and S0 of C, as aggregates”',
    stops='这一颗的主结果 / 合并', main_state='没封存', main_depends='不依赖：只报两本账差多少', way_on='没花标签；查账本', label_free='能', checked=DRESS, ties=False, note='')

add(at('prelabel41', 35),
    reached='not_after_open', kind='SELF',
    condition="need('m.has_annotation is (m.selected_ids is not None)' in inspect.getsource(main.summarize_one), 'reader_needs_a_set_per_window')",
    meaning='拟合程序里那一句“有没有标注要和手里的集合一致”还在。', source=LOCK + ':32 “没有标注的窗不出标签行”',
    stops='这一颗的主结果 / 合并', main_state='没封存', main_depends='不依赖：只关系到标注行', way_on='程序由摘要钉住，变不了', label_free='能', checked=DRESS, ties=False, note='')

add(at('prelabel41', 130, 133),
    reached='not_after_open', kind='ENV',
    condition='except Exception: sys.exit(10); except labels41.Called: sys.exit(11)', meaning='免标签那一遍出错退 10；有人去要标签，立刻停，退 11。',
    source='程序自设；prelabel41.py:9-10 “whatever asks for a label from then on stops this process at once, exit 11”',
    stops='这一颗的主结果 / 合并', main_state='没封存', main_depends='不依赖：退出码', way_on='没花标签；看 where', label_free='能', checked=DRESS, ties=False,
    note='11 只在免标签放行件下才可能，正式放行件不关这扇门。')


# ---------------------------------------------------------------------------------------------- write and check
def check(entries):
    want = {}
    for line in TSV.read_bytes().decode('utf-8').splitlines()[1:]:
        f, k = line.split('\t')[:2]
        if f in FILES:
            want['%s:%s' % (f, k)] = want.get('%s:%s' % (f, k), 0) + 1
    seen = {}
    for e in entries:
        for m in e['members']:
            seen.setdefault(m, []).append(e['id'])
    missing, extra = sorted(set(want) - set(seen)), sorted(set(seen) - set(want))
    twice = {m: v for m, v in seen.items() if len(v) > 1}
    allowed = dict(reached={'after_open', 'joint', 'acceptance', 'not_after_open'}, kind={'LABEL', 'LEDGER', 'BOTH', 'ENV', 'SELF'},
                   main_state={'已封存', '没封存', '主表已写出', '主表没写出'})
    stops = {'只这一项分析', '这一颗的主结果', '这一颗的交接', '合并', '主表的写出', '补充表', '验收'}
    bad = [(e['id'], k) for e in entries for k, v in allowed.items() if e[k] not in v]
    bad += [(e['id'], 'stops') for e in entries if not set(e['stops'].split(' / ')) <= stops]
    bad += [(e['id'], 'main_depends') for e in entries if not e['main_depends'].startswith(('依赖', '不依赖'))]
    bad += [(e['id'], 'label_free') for e in entries if not e['label_free'].startswith(('能', '部分', '不能'))]
    print('entries', len(entries), 'places', len(want), 'machine rows', sum(want.values()), 'covered rows', sum(n for m, n in want.items() if m in seen))
    print('missing', missing, 'extra', extra, 'twice', twice, 'bad', bad)
    for k in ('reached', 'kind'):
        count = {}
        for e in entries:
            count[e[k]] = count.get(e[k], 0) + 1
        print(k, count)
    return not (missing or extra or twice or bad)


if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.write_bytes((json.dumps(ENTRIES, ensure_ascii=False, indent=1) + '\n').encode('utf-8'))
    sys.exit(0 if check(json.loads(out.read_bytes().decode('utf-8'))) else 1)
