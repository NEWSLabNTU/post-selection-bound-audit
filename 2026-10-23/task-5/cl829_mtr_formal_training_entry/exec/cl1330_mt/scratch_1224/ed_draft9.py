"""The 15 findings of the second look at the delivery, all of which hold."""
from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
p=R/'DRAFT_DELIVERY_20261224.md'; t=p.read_text('utf-8')
def put(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
# 15 words, 14 places
put('等这份过闸、有了摘要就写。','等这份核对通过、有了摘要就写。')
put('签过的登记页、签字件和放行件由我的会话在起跑前放到 241，次序写在看守说明里 [C20]。','签过的登记页、签字件、解除科学锁的文件、首读批示、放行件和两个看守脚本，由我的会话在起跑前放到 241，次序写在看守说明里 [C20]。')
put('## 二、真账本上的免标签预跑\n','''文中的几个词：

- **F** 是正式账本那一支，主结果出自它；**C** 是单动作证书账本那一支，做敏感性。
- **N6、S** 是两种决定换不换输入的规则。**可替换的窗**，是有别的输入可换的窗，3,247 个。
- 停下来等人时回的词：**`stage`**，用内存里的标签把这一颗整段重算；**`finish`**，把缺的记录补上；**`check`**，再验收一次；**`accept`**，由您放行；**`end`**，结束这一颗的进程，还缺的就没有了。

## 二、真账本上的免标签预跑
''')
# 11
put('C 坏一字节、C 写不进去、','C 坏一字节 [C09]、C 写不进去、')
# 1
put('要的话，只需看一眼里面 `counts` 和 `validity` 两栏；程序自己也会逐窗核，不对就拒 [C18]。','文件在，就说明 5,867 窗都有效：那边有一窗无效，就写不出这份文件 [C18]。要核得更实，`counts` 应是 5867、9、5858，`validity` 应是 `71b0dcbc…`，全值写在 [C08]。程序自己也会逐窗核，**但那时标签已经打开，有一窗不过，那一颗就花掉。**')
put('- **场景文件里有一个摘要不对，或者连读十次都读不出，那一颗就花掉了。**','- **场景文件里有一个摘要不对，连读十次都读不出，或者有一窗的时间、坐标、有效位对不上，那一颗就花掉了。**')
# 3
put('- **摘要被拒以后，只有您能回 `stage`。** 回了等于把那个文件再读一遍，','- **标注文件的摘要被拒以后，只有您能回 `stage`**（这一条是我加的）。回了等于把那个文件再读一遍，')
put('回话脚本也不让 [C21]。','回话脚本也不让 [C21]。场景文件的摘要被拒，程序只给 `end`，见上。')
# 4
put('从 06 一直走到合并，25 项都对 [C47]。','从 06 一直走到合并，25 项都对 [C47]。其中有两份记录是故意补不成、由 `accept` 放行的，所以合并那一步按预期以 1 结束：表照样写出，验收点名那两份。真读时放行过缺项，也会这样。')
# 9
put('- 标签源和旧的表格来源，两种走法的 38 份记录逐字节相同；','- 标签源和旧的表格来源，两种走法各 38 份文件，37 份逐字节相同，只有合并的 `MTR_F_EXIT.json` 差在写进去的时间；')
# 5
put('|误差半径|不进放行件','|放行期|照您同意的做了：只管到 06 开标签。`check`、免标签那一遍和 06 开标签都要在期内；06 开过以后，07、08 不受它限制 [C07]。过期还没有开，程序拒绝，不花标签|\n|误差半径|不进放行件')
# 8
put('没有您原话的 `accept`、`end` 会被拒 [C20][C21]|','没有您原话的 `accept`、`end` 会被拒 [C20][C21]。您的回话要写完整种子号加英文词，例如“20261006 accept”；要回的那句我报停时会写好，请照发。每停一次要另说一句|')
# 7
put('它在 01:04 就掉到 5%，','01:04:43 到 01:14:45 平均只有 5%。01:04 到 01:16 谁在用那块盘，没有当场看；')
put('**但 01:16 到 01:37 我自己的一趟 60 窗测试也在那块盘上写东西**，不能说后半段与我无关。','**这段时间里我的搬运也在写那块盘，01:16 到 01:37 还有我自己的一趟 60 窗测试**，所以不能说与我无关。')
put('  - **另有一部分不是我。** 241','  - **另有一部分多半不是我。** 241')
# 2
put('从 `check_records40.py`、`check_extra40.py` 换成了 `42`。新的两份调用旧的两份，再多核 `F_decision` 和标注的取法。','从 `check_records40.py`、`check_extra40.py` 换成了 `42`。这两条说的是验收和合并的验收由哪个程序做。新的两份取代旧的两份，旧的检查都原样留在里面 [C06]；`check_records42.py` 多核一份 `F_decision`，`check_extra42.py` 只换了引用的文件名。没有标注的窗怎么取，不在验收里，由读取程序当场核。')
put('其中 C1 那一行写错了停住时的名字和给的词；程序按补充一第二节做，名字是 `C_failed`，只给 `stage` 和 `accept`。C4、D3 两行是我加的。','其中 C1 那一行（C 算错时停下等人）写错了停住时的名字和给的词；程序按补充一第二节做，名字是 `C_failed`，只给 `stage` 和 `accept`。有两行是我加的：C4（等人时进程死掉怎么收尾），D3（`F_decision` 写不出时只记一笔）。')
# 13
put('- 今晚新加的检查里，','- 昨晚新加的检查里，')
# 12
put('没有一个指进要删的条目。','没有一个指进要删的条目；当时的输出没有存，脚本起跑时会自己再核这一条，不合就停。')
put('我在后台运行一次，约五分钟，','我在后台运行一次，估计约五分钟（没有在 C 盘上量过），')
# the second look
put('{{REVIEW3}}','**改过的两个脚本和两份文字，今早又请人看了一遍。** 43 条发现，反驳后 39 条成立 [N02]。没有一条会丢掉读取。要紧的是脚本在几种少见情形里报得不对：前一次起跑被拒、后一次走完时，会短暂地误报没过；合并被拒而父进程又没了时，会说没事；那块备用盘读不出时，它自己先断掉。都已改，加了 17 条用例，改之前的脚本在其中 8 条上不过、到第 9 条断掉 [C05]。说明里补了合并那一步、父进程没了怎么办、同一件事不重复报。')
p.write_text(t,'utf-8',newline='\n')
q=R/'INTERFACE_r2.md'; i=q.read_text('utf-8')
a='They call the 40 ones and add F_decision and the way of the annotations.'; assert i.count(a)==1
q.write_text(i.replace(a,'They replace the 40 ones and do not call them: every check of the 40 ones stands in them unchanged; check_records42 adds F_decision and SHAPES42, check_extra42 only names the new file. How a window without annotations is fed is checked in the read (fit29/main.py), not here.'),'utf-8',newline='\n')
q=R/'make_delivery42.py'; m=q.read_text('utf-8')
def putm(a,b):
    global m
    assert m.count(a)==1,(m.count(a),a[:70]); m=m.replace(a,b)
putm("records/watch33/test_watch41.txt', 'failed=0')","records/watch42/test_watch41.txt', 'failed=0')")
putm("        C10=f32('run41_C_again'","        C05=('line', R / 'records/watch42/old_tools_new_cases.txt', 'made up: the disk does not answer'), C06=('sha', R / 'code/check_records42.py'), C07=('line', R / 'code/seed41.py', 'expires_ns'),\n        C08=('line', R / 'records/VALIDITY_DIGEST.txt', '71b0dcbc'), C09=f32('run41_no_C', 'the damaged shard was refused by its digest'),\n        C10=f32('run41_C_again'")
putm("回报在 records/reviews_1224 和 from_c_1224')","回报在 records/reviews_1224、from_c_1224 和 from_c_1224_b')")
putm("SITE / 'b09_watch.txt'","SITE / 'b10_watch.txt'")
q.write_text(m,'utf-8',newline='\n'); print('ok')
