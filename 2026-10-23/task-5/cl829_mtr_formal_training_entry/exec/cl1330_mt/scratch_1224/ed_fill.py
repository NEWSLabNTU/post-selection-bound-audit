import json
from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final'); X=R/'dress/receipts_4'
S=(20261006,20261007,20261008); g={s:json.loads((X/('PRELABEL_%d.json'%s)).read_bytes()) for s in S}
e=lambda v:'%.1e'%v if v else '0'
def edit(n,*ps):
    p=R/n; t=p.read_text('utf-8')
    for a,b in ps:
        assert t.count(a)==1,(n,t.count(a),a[:70]); t=t.replace(a,b)
    p.write_text(t,'utf-8',newline='\n'); print('ok',n)
row=lambda f:'\n'.join('|%s|%s|'%(str(s)[-2:],f(g[s])) for s in S)
sp=lambda x:x['bytes']/1e6/x['read_seconds']
dress='''**三颗都通过，退出码都是 0** [C58]。12-24 02:23 到 11:39，241，只用 CPU，三颗同时跑，读的是真的十二本账本。标签源是关着的，哪一步去要标签都会当场停，没有停过。

|颗|窗数|用时|内存峰值|读了多少|读盘时的速度|
|---|---|---|---|---|---|
'''+row(lambda x:'%s|%.2f 小时|%d MB|%.1f GB|每秒 %.0f MB'%(format(x['windows'],','),x['seconds']/3600,x['peak_mb'],x['bytes']/1e9,sp(x)))+'''

- 三颗同时跑，一共 9.28 小时 [C75]，内存合计最多 16.3 GB，一共读了 892 GB。
- **用时长，是因为我让着 S5。** 小程序有 3.86 小时把我压在每秒 3 MB [C59]。
- 回执里还有几个计数。照派发，读数一个也不写在这里。

**两套拟合的最大差，和两份特征的最大差：**

|颗|N6 门槛（米）|S 门槛（毫米）|C 项（毫米）|W1（毫米）|W2（毫米）|W4（毫米）|特征|
|---|---|---|---|---|---|---|---|
'''+row(lambda x:'|'.join(e(x['apart_mm'][k]) for k in ('threshold_N6','threshold_S','C','W1','W2','W4'))+'|'+e(x['apart_feature']))+'''

- 三颗里最大的是 1.5e-11 毫米和 2.8e-14，都小于容差的百分之一（1e-9 毫米、1e-12）[C58]。所以放行草稿照派发写 1e-7 毫米和 1e-10。
- **这是用替身目标量的，不是真标签。** 真标签没有打开，拟合的目标由预测的路径造出来 [C78]。真标签下若差得超过容差，程序会停下，不会悄悄放过。
- 预跑里两套拟合按容差的十分之一（1e-8 毫米）试，通过。两份特征是按 1e-10 试的，没有收到十分之一；量到的 2.8e-14 比十分之一也小得多。
- 表里的“C 项”是只做固定校正、不换输入的那一项收益，和账本 C 只是同名。

**F 和 C 两本账本里，不换输入（S0）的预测差多远：** 每窗三十帧平均距离，毫米，各 5,858 窗 [C76]。

|颗|平均|中位|最大|
|---|---|---|---|
'''+row(lambda x:'|'.join('%.4f'%x['S0_F_to_C_mm'][k] for k in ('mean','median','largest')))+'''

**首读要多久：六个多小时，这是推算，没有试过** [C59]。

- 免标签那一遍约 3 小时，06、07、08 各约 1 小时，合并不到 1 分钟。06 的结果大约在起跑后 4 小时出来。
- 依据：每颗正式读取要读约 182 GB 账本，这是预跑实际读的量减去第一遍；盘上没有别人时每秒约 94 MB，见第三节；计算用时取 12-23 整套规模的试跑，免标签那一遍 41 分钟，每颗约 26 分钟 [C77]。
- 没有算进去的：读标签文件的时间，没有量过。盘上有别人时会长得多，这次就是例子。'''
move='''**八本都到了，都收下** [C74]。07、08 各四本，每本 5,858 窗，一共 46,966 个文件、230.6 GB。最后一本 12-24 02:22:58 收下。139 上的原件没有删，也没有动。

- 清单里有摘要的 46,899 个文件，搬到以后从 241 的盘上重读一遍，摘要都对。
- 其余 67 个是日志和状态标记，账本自己的清单里没有它们的摘要。只核了大小，以及落盘的字节和收到的一样，**没有和 139 的原件比过摘要**。读取程序用的文件都在前一类里。
- **241 那块盘的读取速度：平均每秒 94 MB。** 大账本 94 到 108，小账本 29 到 51；小账本文件数一样多，每个文件小得多，所以慢。量的时候 S5 也在读这块盘。'''
edit('DRAFT_DELIVERY_20261224.md',('{{DRESS}}',dress),('{{TRANSFER}}',move),
 ('{{DRESS_LINE}}','三颗都通过，退出码都是 0，用了 9.28 小时，单个进程内存最高 5.5 GB [C75]。'),
 ('{{APART_LINE}}','1.5e-11 毫米和 2.8e-14，都不到容差的百分之一 [C58]。容差照派发写进了放行草稿。这是用替身目标量的，不是真标签。'),
 ('{{S5}}','预跑那 9.24 小时里，它的三个进程平均有 84.4% 的时间没有在等 [C59]。我压在每秒 3 MB 的那 3.86 小时，它也只有 69.6%，那时多半另有原因。我放开读的时候它是 98.7%，但这不能说明我不影响它，因为小程序正是看它不等才放开的。11:37:40 起，它的三个进程都不在了。'),
 ('放行草稿里只剩这些空格 [C04]。','放行草稿里只剩这六个空格 [C04]，其余各栏和预跑用的那份逐栏比过 [C79]。'),
 ('走完以后，看守说明只加了绑核那几句，别的没有动。','走完以后，看守说明只加了绑核那几句，并把首读的目录改名为 `mtr_womd_first_read_run1`；用改后的说明在本机又走了一遍，也都对 [C80]。原来定的 `mtr_womd_first_read_1` 在 241 上已经放着第一版作废的程序，撞名容易起错。'),
 ('建目录之前就停了，什么也没有建。','建目录之前就停了，什么也没有建。中午出放行草稿时，同样的原因又把 `code_root` 写错一次，对照时发现，已重出；脚本现在会拒绝。'))
T="M_=R.parent;"
edit('make_delivery42.py',("C39=('line', T5 / 'cl1315_wf_first/adapter.py'","""C58=('line', R / 'records/final_numbers/dress_numbers.txt', 'fits and features below a hundredth, compared here: True'), C59=('line', R / 'records/final_numbers/time_numbers.txt', 'EXTRAPOLATED at 94 MB/s'),
        C74=('line', R / 'records/final_numbers/transfer_numbers.txt', 'all together 94 MB/s'), C75=('line', R / 'records/final_numbers/dress_numbers.txt', 'all three side by side'), C76=('line', R / 'records/final_numbers/time_numbers.txt', '20261008 S0 of F to S0 of C, mm, four places'),
        C77=('line', R.parent / 'first_read_parent/records/trial_numbers41.txt', 'total 7061 s = 1 h 58 min'), C78=('line', R / 'code/prelabel41.py', 'from the forecasts and the names of the objects alone'), C79=('line', R / 'records/final_numbers/draft_against_pass.txt', '/science_lock'),
        C80=('sha', R / 'records/watch42/walk_pc_run1.txt'), C39=('line', T5 / 'cl1315_wf_first/adapter.py'"""))
edit('make_page42.py',("'- N6 的投影和门槛是三十帧相加","'- 真标签没有打开，这是用预测造出来的替身目标量的。', '- N6 的投影和门槛是三十帧相加"))
