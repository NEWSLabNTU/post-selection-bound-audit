"""The findings of the second look at the watch instruction (13, all hold) and what the changed tools do."""
from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
p=R/'WATCH_MTR_WOMD_FIRST_READ_20261224.md'; t=p.read_text('utf-8')
def put(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
# 7 the places
put('- 签过的放行件，权限 0600；','- 签过的放行件 `RELEASE.json`，权限 0600；')
put('命令都在 241 的 tmux 里起，解释器用放行件写明的那一个。','命令都在 241 的 tmux 里起。`<python>` 是放行件里的 `interpreter`，`<程序目录>` 是 `code_root`，`<运行目录>` 是 `root`，也就是 `/home/thsxw/mtr_womd_first_read_1/root`；它由 `P prelabel` 建，之前没有。')
# 4 a line that is refused
put('起 `20261006` 之前先看五件事：','**每给一条，先看 `parent.txt` 的末尾** [C11]。写着这一步 `started`，才算起来了；写着 `refused`，或者 `rc` 不是 0，就是有事，马上报。给了一分钟以后，查看脚本仍说 `no step is running`，也是有事，哪怕它的退出码是 0。\n\n起 `20261006` 之前先看五件事：')
# 1 a rhythm for what stays
put('负责人没说话之前不加 [C05]。','负责人没说话之前不加 [C05]。\n\n**已经报过、还在的事，不重报。** 7、等负责人的 3、8、结束了的 4，在处理完之前，脚本每次都会立刻带着它们回来。这时把停留秒数改成 0，每分钟看一次，只报新出来的。新的停点（3）排在最前，不会被盖住。这样一直看到正在跑的那一颗 `F_product` 封存，之后每半小时看一次 [C05]。')
# 13 finish, 11 whose rule
put('（后半句是我加的，每回一次都要再读一遍账本）|','（后半句是我加的：有分析要重算时，每回一次要再读一遍账本）|')
put('等负责人本人定|\n|`finish`','等负责人本人定（这一条是我加的，派发和补充一里没有）|\n|`finish`')
put('**剩余空间不到 5 GB 时，哪个词都不回，先报负责人。** 盘满时','**剩余空间不到 5 GB 时，哪个词都不回，先报负责人**（也是我加的）。盘满时')
# 9, 10
put('因为验收会点名缺的那份；那一次要负责人另说一句|','因为验收会点名缺的那份。那一次照 `acceptance_refused` 那一行先回一次 `check`，它一定还会再停；再停时请负责人另说一句|')
put('C 有没有要接着看，没有的话后面会再停在 `C_failed`。','C 有没有要接着看：C 断了，后面会再停在 `C_failed`；可用性检查没过，本来就不跑 C，不会再停，四处会显示没过。')
# 8, 14 of the tools
put('空间不到 5 GB 时，我的会话回 `stage` 或 `finish`；没有负责人原话的 `accept` 和 `end`；同一份原话用第二次 [C07]：','空间不到 5 GB 时，我的会话回任何一个词；没有负责人原话的 `accept` 和 `end`；原话里有“不、别、先”，或者有两个英文词；同一份原话用第二次 [C07]。**放之前先不带秒数看一次，那份 `HOLD` 还印着才放。** 它报 `FileExistsError`，说明那里已经有一份回话，不改它，报负责人。')
# 5 the parent is gone, the seed lives
put('没有先问就放，回话脚本会拒绝 [C07]。','没有先问就放，回话脚本会拒绝 [C07]。\n\n**父进程没了，而这一颗的进程还在**（查看脚本写 `the parent: not there`，那一步写 `there`）：不给任何命令，接着看，停住照样回话 [C10]。等它自己走完，再看第三节。\n\n**收尾以后接着起：** 四处都过了，或者负责人已经放行这一颗，而父进程不在，就再给一次 `P all`。做过的会跳过，接着起下一颗和合并 [C11]。查看脚本后面带上 `all` 和已经裁定的种子号。')
# 3 the words of a closing
put('|`attempt_consumed`|`F_product` 没有封存，','|`attempt_consumed` 或 `nothing_to_close`|`F_product` 没有封存，')
put('|备用盘不在|封存的几份可能在那块盘上|报负责人，等盘回来再给同一条命令|','|`spare_disk_absent`、`folder_absent`，或 `the spare disk is not there`|备用盘不在，封存的几份可能在那块盘上。解释器也在那块盘上，所以更可能是三个脚本都起不来|报负责人，等盘回来再给同一条命令|\n|别的任何一句，例如 `records_changed`|没有补上|报负责人，附原句，不再给|')
# 6 the joint step
put('其余三处都过的话，算不算过，请负责人说一句 [C05]。','其余三处都过的话，算不算过，请负责人说一句 [C05]。\n\n**合并：** 08 之后，`P all` 自己做合并（`joint`）。它不读标签，失败了什么也没有花掉，不照第五节办 [C14]。查看脚本会印出它的验收结果。\n\n- `rc` 是 0：全部走完，看守结束。\n- `rc` 是 1：表已经写好，验收点名缺了什么。负责人放行过缺项的那一颗就会这样，再给一次也一样。照报，不是新故障。\n- `rc` 是 10：没有写成。先报，查明以后可以再给 `P joint`。')
put('（`admin\\ACCESS_<种子>.jsonl` 最后一行的 `read_again`，回 `stage` 引起的重读也算在内）、','（`admin\\ACCESS_<种子>.jsonl` 最后一行的 `read_again`，回 `stage` 引起的重读也算在内）、锚点以后时间不在格子上的窗数（查看脚本印的那个数，标签没有读全就写没有）、')
p.write_text(t,'utf-8',newline='\n')
q=R/'make_delivery42.py'; m=q.read_text('utf-8')
a="C11=('sha', R / 'code/parent41.py'),\n        N02"; assert m.count(a)==1
q.write_text(m.replace(a,"C11=('sha', R / 'code/parent41.py'), C14=('sha', R / 'code/joint41.py'),\n        N02"),'utf-8',newline='\n'); print('ok')
