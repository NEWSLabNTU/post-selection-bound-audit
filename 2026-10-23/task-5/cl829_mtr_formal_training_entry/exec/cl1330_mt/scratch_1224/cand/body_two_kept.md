# MTR WOMD：合并那一处改好，多留两份记录；新程序清单和首读最早时间

Tier 1 - 若有错，更正件会钉住错的程序，或两份补充记录存成别的量；首读批示以前都能改正 {{N 分级与范围说明}}。
Action: none

写于 {{NOW}}，MTR WOMD（241）。答的是主线总表（二）12-25 14:42 的说明 {{S cl_mainline_round_20261225_pm/NOTE_TO_MTR_SESSION_JOINT_AND_TWO_RETAINED_20261225.md}}，负责人已同意 {{E first_read_two_kept/records/RULING_20261225_JOINT_AND_TWO.txt | 我已同意}}；和统筹 14:57 转来的话 {{E first_read_two_kept/records/RULING_20261225_WF_READ_THROUGH.txt | 统筹答你问的那一句}}。**这份不是放行，首读没有批。** 没有打开标签和标注，不报账本里的任何读数。

## 一、结论

@@CONCLUSION@@

## 二、主线要的三件事实

都是读程序得来的。

1. **逐动作损失的账留着。** F 日志每个动作存六列：最高概率那一条的平均误差、64 条加权的、六条里最小的，各带一列相对 S0 的收益 {{L staged_r11.py | columns=['ADE','weighted64','min6','gain_ADE','gain_weighted64','gain_min6']}}；顺序对照存平均误差和它的收益两列。终点误差不逐动作存。三颗各一份，封存在 241 的私有记录文件夹里，程序里没有删它的地方，首读以后仍在。
2. **第 12a 项的赢家编号原来哪里都没有。** 算这一格的函数里有每个替换的收益矩阵，马上被取成最大值的平均，离开函数就没了 {{L fit29/native.py | cells['swap',name][i]=np.mean(c.window_hw(d,a.kind,a.L)[0])}}；留下来的只有每窗抽到哪些供体和这个平均。
3. **C-eval 的平移量只在内存里。** 各外折的平移按“留出哪一折”放在一张表里，每窗取自己那一折的一份，30 帧二维 {{L fit29/cl298_core.py | Etil = np.stack([tables[frozenset({int(fold[k])})][k] for k in range(n)])}}；它随拟合结果留在进程里 {{L fit29/cl298_core.py | calibration=Etil, n6_fixed=c6_out)}}，不写进任何一份记录，进程结束就没了。

## 三、两份新记录存的是什么

**都没有动 `fit29`。** 新文件 `kept43.py` 在拟合时留下菜单和误差的引用，主结果封存以后再算这两份 {{L staged_r11.py | with decision42.watch() as scored,kept43.watch() as menus:}}。所以第二节第 2 样不用先报代价再定。

|名字|存什么|实际公式|
|---|---|---|
|`F_gain`|每窗的替换个数；每个合法替换相对 C-eval 的增量，毫米，双精度，逐窗按菜单顺序接着放|程序算 S 实现收益用的同一个函数 {{L kept43.py | parts.append(cl259_core.window_realized(}}：J(S0, S0−R) − J(V_a, S0−R)，其中 R=(S0−y)−c，c 是本窗外折的 C-eval 平移。S0−R 就是 y+c，所以它等于你们写的 J_y(C) − J_y(C+(V_a−P))；只是运算次序照程序，不照这个式子|
|`F_pick`|每窗抽了几个供体（20 或 0）；每窗每抽的赢家编号|对每个供体伪目标，菜单里收益最大的替换排第几，从 0 数；并列取第一个；最大收益不大于 0 时记 −1 {{L kept43.py | k = D.argmax(1)}}|

- **范围**：过了可用性检查的每一颗；`F_gain` 是每个有替换的窗、全部合法替换，S 没有出手的窗也在内；`F_pick` 是每窗。没过检查的那一颗，两份只有记录头 {{S kept43.py}}。
- **编号数的是替换在菜单里的位置**，跟 `S_choice` 一个数法。没有可换对象的窗，`F_pick` 也记 −1；窗里有没有替换，看 `F_gain` 的个数那一列 {{S SHAPES42.txt}}。
- **对上存下的数**：`F_gain` 在 S 选中的位置，和 `F_statistics` 里逐窗的 W1（总收益减去 C-eval 那一份）相比；`F_pick` 的赢家收益取平均，和第 12a 项那一格逐位相比，记录头里写着几窗相同。
- **保护级别**：两份都不含真值坐标、误差向量或逐帧误差。但 `F_gain` 和 F 日志一样多地说出了标签；`F_pick` 每个编号说出供体那一窗的误差大致朝哪边，连 F 日志推不出方向的窗也在内。所以都照标签保护，不出 241 {{S kept43.py}}。

## 四、程序改了什么

@@CHANGES@@

## 五、验收

@@TESTS@@

## 六、代价

@@COST@@

## 七、首读最早什么时候能起

@@START@@

## 八、Wayformer 那一句，核对完了

**标注和三十帧这两样，不用再加隔离。** 统筹说三颗都读完了，没有停；我逐行对了读法 {{N Wayformer 三颗读完这一句是统筹 14:57 转来的，依据它写的是台账，我没有核台账}}。

|停止清单里的号|Wayformer 冻结的程序|我们的程序|结论|
|---|---|---|---|
|B-08，标注文件一条条拆开|{{L cl1316_wf_main/bound.py | n,=struct.unpack_from('<Q',data,i)}}|{{L labels41.py | n, = struct.unpack_from('<Q', data, i)}}|同一条规则，同一份文件。它读完了，我们就拆得开|
|B-07 里标注那一半：解码、认编号、去重|{{L cl1315_wf_first/native_provider.py | if re.fullmatch('[0-9]+',raw.strip()):parseable.add(str(int(raw.strip())))}}|{{L labels41.py | good.add(str(int(s.strip()))) if re.fullmatch('[0-9]+', s.strip()) else bad.add(s)}}|同上|
|B-01，未来三十帧全部有效、坐标有限|{{L cl1315_wf_first/native_provider.py | need(valid.all())}}|{{L labels41.py | need(future[:, 9].all() and np.isfinite(future[:, 0:2]).all(), 'label_window')}}|它对 5,858 窗也这样要求，真值不分颗|

- 对的是冻结记录点名的那几份 {{S cl1328_keyan10/wf/freeze28.json}}：`adapter.py`、`native_provider.py`、`bound.py`，本机文件的摘要都与记录相同 {{S cl1315_wf_first/adapter.py}}{{S cl1315_wf_first/native_provider.py}}{{S cl1316_wf_main/bound.py}}。
- **盖不住的有三条**，Wayformer 没有同样的检查：B-03（自车第 20 帧状态、过去各帧和模型吃进去的相同），B-04（过去的时刻逐位相同），B-05（每条轨迹至少 81 帧）。它们停在场景扫描那一步，停了这一颗就花掉。12-24 只读看过转换程序，没有发现会触发它们的；没有开过真文件。
- 所以上一份交付第二节第 2 条的“改为建议隔开标注”不用了。

## 九、给更正件的话，比上次多的

1. **`F_gain`、`F_pick` 不影响收不收，`F_decision` 缺了也不影响。** 登记页和放行件里写着验收退出码“0 是全收” {{L release41.py | 退出码 0 是全收}}。以后 0 只说登记要的那些齐了；那两份缺了或坏了、`F_decision` 缺了，验收另写一行，退出码不变 {{L check_records42.py | beside everything: they refuse nothing}}。`F_decision` 在而不对，照旧拒收。建议更正件写明。
2. **`F_decision` 的那一处放宽，要裁一句**（第四节）{{L seed41.py | def weighs(arms):}}。留着就写进更正件：整段重算以后，如果只有这三份与先前封存的不同，不停下来等负责人，记下名字接着走。不留就退回，清单摘要会再变一次。
3. **补充表算不出时怎么收。** 主表照写，合并验收退出码是 1，点名缺的那一项；`JOINT` 回执里写着断在哪个文件、哪一行。上次第 9 条请负责人先写好的那句话，把补充表也写进去：“这种情形主表有效，缺的那一项另记，由我写一句收下。”
4. **看守说明出了第三版** @@WATCH@@，代替草稿里钉的第二版。合进了 12-24 列过的 12 处和这次的几处。
5. 上次第五节的十条照旧。第 6 条里的新程序文件夹还是 `/home/thsxw/mtr_womd_first_read_5/code`；禁挪的一共 12 个，都写在第三版里。

## 十、放行件候选

@@CANDIDATE@@
