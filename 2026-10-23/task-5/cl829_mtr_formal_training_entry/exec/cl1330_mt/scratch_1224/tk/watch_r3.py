"""The watch page r3 out of r2: the twelve corrections of the final-form delivery (section six, part 2) and what the change of 2026-12-25 brings. Every place is found exactly once or nothing is written. Usage: watch_r3.py <new body.md>"""
import sys
from pathlib import Path
M = Path(__file__).resolve().parents[2]
t = (M / 'first_read_two_kept/WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md').read_text('utf-8').split('\n```claims')[0]
TAGS = {
    'C01': '{{S cl1341_mtr_first_read_prep/DISPATCH_MTR_FIRST_READ_PREP_20261223.md}}', 'C02': '{{S cl1341_mtr_first_read_prep/SUPP01_MTR_FIRST_READ_PREP_20261223.md}}',
    'C03': '{{E cl1341_mtr_first_read_prep/SUPP01_MTR_FIRST_READ_PREP_20261223.md | 第一次不许直接给}}', 'C04': '{{E ledger41.py | FIRST_READ_PACE ## 2}}',
    'C05': '{{S watch/look41.py}}', 'C06': '{{E cl1341_mtr_first_read_prep/SUPP01_MTR_FIRST_READ_PREP_20261223.md | 退出码 0 不等于过了可用性检查}}',
    'C07': '{{S watch/answer41.py}}', 'C08': '{{E cl1341_mtr_first_read_prep/DISPATCH_MTR_FIRST_READ_PREP_20261223.md | 由你的会话写，不由程序写}}',
    'C09': '{{E first_read_final/records/RULING_20261224_0108.txt | 算同一次访问}}', 'C10': '{{S seed41.py}}', 'C11': '{{S parent41.py}}', 'C14': '{{S joint41.py}}',
    'N01': '{{N 分级说明}}', 'N02': '{{N 共用访问日志不经闸打开；行号是 12-24 08:34 在本机看的，那两行的 purpose 是 CL1005-WOMD-multi-object-single-read}}'}
for k, v in TAGS.items():
    t = t.replace('[' + k + ']', v)
END = '**`F_product` 没有封存，而 `HOLD` 给了 `stage` 或 `finish` 时，谁都不回 `end`。** 一回，进程就退出，标签只在它的内存里，这一颗就花掉 {{L seed41.py | x = self.wait(\'stage_failed\', (\'stage\', \'end\')}}。'
R = [
    ('写于 2026-12-24 12:38，MTR WOMD（241）。', '写于 {{NOW}}，MTR WOMD（241）。第三版，代替 12-24 的第二版 {{S first_read_final/WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md}}。改了两类：12-24 晚交付第六节乙列过的 12 处 {{S first_read_final/DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md}}；12-25 换程序带来的几处（合并那一步、三份不进表的记录、程序文件夹）。'),
    ('解除科学锁的文件、首读批示；', '解除科学锁的文件、更正件、首读批示；'),
    ('- `watch` 文件夹：`look41.py` 和 `answer41.py`。', '- 程序文件夹 `/home/thsxw/mtr_womd_first_read_5/code`；\n- `watch` 文件夹：`look41.py` 和 `answer41.py`。'),
    ('都在 `/home/thsxw/mtr_womd_first_read_run1/` 下，目录权限 0700', '除写明路径的以外都在 `/home/thsxw/mtr_womd_first_read_run1/` 下，目录权限 0700'),
    ('起 `20261006` 之前先看六件事：', '起 `20261006` 之前先看七件事：'),
    ('- 241 上还有没有别人在大量读 `/home` 那块盘。标签开着的那一段越短越好，读盘慢就会拖长。那块盘上有 S5 这类任务时，先问负责人',
     '- 241 上还有没有别人在大量读写 `/mnt/evo` 或 `/home` 那两块盘。场景文件、标注文件和解释器在 `/mnt/evo`，开标签以后先读它；账本在 `/home`，接着读。标签开着的那一段越短越好，读盘慢就会拖长。有别人在大量读写时，先问负责人'),
    ('- 环境里没有 `FIRST_READ_PACE` 这个名字。', '- 账本分片还在：看一次各账本分片的个数和总大小，跟上一次记下的比。程序每次起跑只核清单，**不核分片**；分片被清掉，要到标签打开以后才停 {{L release41.py | whether every shard is there}}。给 `P all` 之前再看一次。\n- 环境里没有 `FIRST_READ_PACE` 这个名字。'),
    ('|0|没有要报的事|', '|0|脚本没有看到要报的事。**不等于程序在往前走**，见下面|'),
    ('**已经报过、还在的事，不重报。**', '**退出码 0 时也要看两样。** 主盘写不进而空间看着够时，`HOLD` 写不出来，脚本照样给 0 {{S watch/look41.py}}。所以 `sealed:` 里 `F_product` 后面带 3 或更大的号，或者进程还在而一小时没有新封存的，马上报。报了不等于出错，不给任何命令。主盘能写以后约一分钟 `HOLD` 才出来，照它给的词回。\n\n**已经报过、还在的事，不重报。**'),
    ('每颗开过标签以后，脚本多印两行：标签文件读完没有、又要过几次；锚点以后时间不在格子上的窗有几个。',
     '每颗开过标签以后，脚本多印一行：标签文件读完没有、又要过几次。标注文件没读成时，这一行也写“没有读完”，所以**标签读全没有，看 `HOLD` 给不给 `stage`**。场景文件全部读完，再多印一行：锚点以后时间不在格子上的窗有几个。'),
    ('文件的摘要不对，程序当场拒绝，不重试。', '场景文件的摘要不对，那一窗不再试，其余各窗看完才拒绝；标注文件的摘要不对，当场拒绝。每个文件最多读 10 次，整颗合起来最多重试 60 次 {{L labels41.py | self.wrong, self.pauses = {}, 60}}。'),
    ('**06 有一处不是，就停下报负责人。**', '**另有三份记录不进这四处：`F_decision`、`F_gain`、`F_pick`。** 它们不进任何一张表。`F_gain`、`F_pick` 缺了、坏了都不拦这一颗 {{L check_records42.py | beside everything: they refuse nothing}}；`F_decision` 缺了不拦，在而不对，照别的记录一样拒收。查看脚本印这三种情形：缺了（`is absent`）、不能用（`is NOT TO BE USED`）、整段重算以后与先前的不同（`came out otherwise`），都带着 `TELL THE OWNER, no reason to stop`。它们不算有事，不停，但在起下一颗之前报给负责人。只印名字，不印原因，因为原因可能说出标签的事；原因写在 `CHECK` 里，三颗都读完以前不去翻 {{S watch/look41.py}}。\n\n**06 有一处不是，就停下报负责人。**'),
    ('- `rc` 是 1：表已经写好，验收点名缺了什么。负责人放行过缺项的那一颗就会这样，再给一次也一样。照报，不是新故障。',
     '- `rc` 是 1：合并验收没有收下。先看最后一份 `JOINT_step_` 里的 `status`、`note`、`supplement` 和 `out`，照下面分，都马上报 {{L joint41.py | return 0 if p.returncode in (0, 2, 3) else 1}}：\n  - 点名的都是负责人放行过的那几份：再给一次也一样，不是新故障。只放行过不带 C 的，合并应该是 0。\n  - 写着 `supplement`：补充表没有算成，主表已经写好，`out` 只点名补充表。`supplement` 那一栏写着错在哪个文件、哪一行 {{L joint41.py | lost = {} if result.supplement_fault is None}}。原因是盘或内存的，去掉以后再给一次 `P joint`；由数据引起的，再给也一样，由负责人写一句收下主表。\n  - `status` 是 4 或 6：主表没有写出来 {{S mtr_sink40.py}}。去掉盘或内存的原因，再给一次 `P joint`。\n  - 别的，或者三颗都没有放行过：新故障。'),
    ('|`stage`|我的会话|立即回，事后报。**同一处只回一次**，再停就报负责人，不回 `end`。',
     '|`stage`|我的会话|先看 `fault`，原因去掉了就回，事后报。标注文件、读账本、拟合停下来都叫 `stage_failed`，**合起来只能回一次** {{L watch/answer41.py | second_time_at_the_same_place_ask_the_owner}}，再停就报负责人，不回 `end`。'),
    ('立即回，事后报。同一处回过两次还缺，就先报负责人，不再接着回（后半句是我加的：有分析要重算时，每回一次要再读一遍账本）',
     '先看 `unrecorded`，盘和内存好了就回，事后报。还缺就再回一次：第一次写原来那块盘，第二次才写备用盘。两次以后还缺，先报负责人（后半句是我加的：有分析要重算时，每回一次要再读一遍账本）'),
    ('|`end`|负责人本人|包括只给 `end` 一个词的那种停法|', '|`end`|负责人本人|包括只给 `end` 一个词的那种停法。' + END + '我的会话不写请负责人回 `end` 的句子，只报断在哪里、能不能修，进程留着，等负责人定|'),
    ('说明标注文件的字节不对：回 `stage` 等于把它再读一遍，只有负责人能回|',
     '说明标注文件的字节不对：回 `stage` 等于把它再读一遍，只有负责人能回。<br>其余照 `fault`：<br>`file_unreadable`、`OSError`、`MemoryError`：等盘或内存好了，我的会话回。<br>`file_digest`、`file_changed`，`where` 里没有 `labels41.py`：是账本分片，先报，放回原样的分片再回。<br>`ResourceStop`：拟合超过自己 12 GB 的上限，回一次，再停就报。<br>`annotation_record`、`label_order`，或者 `category` 是 `none` 而 `kind` 是 `ValueError`、`AssertionError`：标注格式读不通，或两套拟合对不上，不回，先报|'),
    ('`open` 写着缺哪几份。没有 `accept`，说明缺的是 `F_product`，不能放行。',
     '`open` 写着缺哪几份。没有 `accept`，说明缺的是 `F_product`，不能放行。<br>`unrecorded` 记着每次没写成的原因，看缺的那一份号最大的那个词：`OSError`、`PermissionError`、`FileNotFoundError`、`TimeoutError`、`Refused` 是盘，`MemoryError` 是内存，好了以后回 `finish` 有用；`ValueError` 一类，再回也没有用，先报。缺的那一份不在 `unrecorded` 里，是那项分析没有算成，回一次，还缺就报。<br>`F_decision`、`F_gain`、`F_pick` 不在 `open` 里，也不会单独停下来等人。停在这里时顺便看最后一份 `STATE_` 的 `handed.receipts` 里有没有它们，后面带号的也算；没有，原因又是盘或内存，回 `finish` 时程序会跟着再试，这是惟一能补的机会。<br>'),
    ('重算出来的 F 和先前封存的不同。这一种我的会话一个字也不回，',
     '重算出来的 F 和先前封存的不同，或者封存的那份当时读不出来，写出来一样。报之前先看 `STORE_` 文件里 `differs` 点名的那一份，比两次封存的摘要，备用盘上另有一份 `STORE_`，一起看：同名而摘要相同，是当时读错；同名而摘要不同，是真的不同；两次名字不一样的比不出来，照实报。只有 `F_decision`、`F_gain`、`F_pick` 不同时，程序不停在这里，名字只写进 `differs` {{L seed41.py | def weighs(}}。停在这里时，我的会话一个字也不回，'),
    ('- 重算 C 的那一遍要把 F 和 C 的账本再读一次，每颗约 170 GB。', '- 回 `stage` 是把整段从头算一遍，不只是重算 C：F 的账本读两遍，C 和两本顺序对照各一遍，合起来每颗约 170 GB。标签从内存里拿，不再打开文件。'),
    ('- **开始前一条，三颗共用：** 时间、用途、主机、运行目录、窗数、放行件的摘要、程序清单的摘要、负责人批示的摘要、允许开标签的次数。',
     '- **开始前一条，三颗共用：** 时间、用途、主机、运行目录、窗数、放行件的摘要、程序清单的摘要、负责人批示的摘要、允许开标签的次数；另加主机的换页开没开、负载、剩余空间、空着的内存。'),
    ('- **每颗结束后一条：** 时间、', '- **每颗结束后一条，花掉或停了的也写：** 时间、'),
    ('时间从时钟读，摘要从刚返回的输出里抄。', '时间从时钟读，摘要从刚返回的输出里抄。`ACCESS` 和 `HANDED` 的摘要没有程序印，进程结束以后自己算一次再抄 {{S watch/look41.py}}；没有 `HANDED` 就写“没有”。`ACCESS` 最后一行和 `.out` 里的次数对不上，或者盘满过，又要过几次写“至少”。'),
    ('`CHECK` 说没有 `F_decision` 时也一样：它只影响读后那张按投影分档的表，等三颗都读完再找',
     '`CHECK` 说没有 `F_decision`、`F_gain` 或 `F_pick`，就是没有写成，不是放在别处；那时已经补不了，照记这一颗缺这一份。`F_gain` 和 `F_pick` 由标签算出来，保护级别与标签相同，不出 241'),
    ('放行件里写到的文件夹，合并做完以前都不能挪、不能清，每次起跑都要重核 {{S parent41.py}}，名字像用完了的也在内：`mtr_womd_first_read_4`、`mtr_womd_label_free_4`、`cl1341_mtr_ledgers_from139_20261223`。',
     '放行件里写到的文件夹，合并做完以前都不能挪、不能清，名字像用完了的也在内，一共 12 个 {{L release41.py | whether every shard is there}}。`/home/thsxw` 下九个：`mtr_womd_first_read_5`、`mtr_womd_label_free_4`、`cl1341_mtr_ledgers_from139_20261223`、`cl1284_mtr06_gpu0`、`cl1286_mtr06_gpu0`、`MT_CL1330_ORDER_HIGH_06`、`mtr_formal_241`、`cl436_womd_reader`、`cl131`。`/mnt/evo/thsxw` 下三个：`womd_eval`、`womd_probe`、`unitraj_av2_v1`。'),
]
wrong = [(t.count(a), a[:60]) for a, b in R if t.count(a) != 1]
for x in wrong:
    print('WRONG', *x)
if wrong:
    sys.exit(1)
for a, b in R:
    t = t.replace(a, b)
Path(sys.argv[1]).write_text(t.rstrip() + '\n', 'utf-8', newline='\n')
print('places', len(R), 'length', len(t))
