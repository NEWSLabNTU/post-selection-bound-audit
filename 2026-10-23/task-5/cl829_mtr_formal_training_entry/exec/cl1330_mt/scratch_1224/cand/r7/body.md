# MTR WOMD：合并那一处改好，多留两份记录；新程序清单和首读最早时间

Tier 1 - 若有错，更正件会钉住错的程序，或两份补充记录存成别的量；首读批示以前都能改正 {{N 分级与范围说明}}。
Action: none

写于 {{NOW}}，MTR WOMD（241）。答的是主线总表（二）12-25 14:42 的说明 {{S cl_mainline_round_20261225_pm/NOTE_TO_MTR_SESSION_JOINT_AND_TWO_RETAINED_20261225.md}}，负责人已同意 {{E first_read_two_kept/records/RULING_20261225_JOINT_AND_TWO.txt | 我已同意}}；和统筹 14:57 转来的话 {{E first_read_two_kept/records/RULING_20261225_WF_READ_THROUGH.txt | 统筹答你问的那一句}}。**这份不是放行，首读没有批。** 没有打开标签和标注，不报账本里的任何读数。

## 一、结论

@@CONCLUSION@@

## 二、主线要的三件事实

都是读程序得来的。

1. **逐动作损失留着，读完以后仍在。** 你们件里说的“F 账本”，程序里叫 F 日志，是开标签以后写的那份私有记录，名字就是 `F`。程序里另有“F 账本”，是预先存好的预测，不含误差；更正件里请写“F 日志”。它每个动作存六列：最高概率那一条的平均误差、64 条加权的、六条里最小的，各带一列相对 S0 的收益 {{L staged_r11.py | columns=['ADE','weighted64','min6','gain_ADE','gain_weighted64','gain_min6']}}；顺序对照存平均误差和它的收益两列。终点误差不逐动作存。三颗各一份，封存在 241 的私有记录文件夹里，程序里没有删它的地方。
2. **第 12a 项的赢家编号原来哪里都没有。** 算这一格的函数里有每个替换的收益矩阵，马上被取成最大值的平均 {{L fit29/native.py | cells['swap',name][i]=np.mean(c.window_hw(d,a.kind,a.L)[0])}}。离开函数以后，进程内存里只剩每窗抽到哪些供体和这个平均；写进记录的只有第 12a 项的比值和供体次序的摘要。
3. **C-eval 的平移量只在内存里。** 各外折的平移按“留出哪一折”放在一张表里，每窗取自己那一折的一份，30 帧二维 {{L fit29/cl298_core.py | Etil = np.stack([tables[frozenset({int(fold[k])})][k] for k in range(n)])}}；它随拟合结果留在进程里 {{L fit29/cl298_core.py | calibration=Etil, n6_fixed=c6_out)}}，进程结束就没了。新的 `F_gain` 记录头里只有它的一个汇总：全部窗里最大的平移有几毫米。

## 三、两份新记录存的是什么

**都没有动 `fit29`**，所以编号那一份不用先报代价再定。新文件 `kept43.py` 在拟合时留下菜单和误差的引用 {{L staged_r11.py | with decision42.watch() as scored,kept43.watch() as menus:}}，主结果和登记要的另外几份都写过以后，再算这两份 {{L staged_r11.py | loose(out,private,z,menus) ## 2}}。

|名字|件里的哪一样|存什么|
|---|---|---|
|`F_gain`|第 1 样|每窗的替换个数；每个合法替换相对 C-eval 的增量，毫米，双精度，逐窗按菜单顺序接着放 {{S SHAPES42.txt}}|
|`F_pick`|第 2 样|每窗抽了几个供体，20 或 0；每窗每抽的赢家编号，从 0 数，没有赢过基线记 −1 {{S SHAPES42.txt}}|

- **`F_gain` 的实际公式**：J(S0, y+c) − J(V_a, y+c)，用的就是程序算 S 实现收益的那个函数 {{L kept43.py | parts.append(cl259_core.window_realized(}}。c 是本窗外折的 C-eval 平移，C-eval 的首选轨迹是 C = S0 − c，你们写的 P 就是 S0。所以它等于 J_y(C) − J_y(C + (V_a − P))，只有末位可能因运算次序不同。正数表示这个替换比 C-eval 好。
- **`F_pick` 的赢家**：对每个供体伪目标，菜单里收益最大的那个替换，并列取第一个；最大收益不大于 0 时记 −1 {{L kept43.py | k = D.argmax(1)}}。记 −1 有三种情形：没有替换赢过 S0；这一窗没有抽到供体（抽数那一列是 0）；这一窗没有可换的对象（`F_gain` 的个数那一列是 0）。
- **编号怎么用**：一窗有 m 个近邻、q 个外侧对象时，F 日志的行是 S0 一行、删除 m 行、替换 m×q 行。编号 k 就是第 1+m+k 行（从 0 数），意思是第 ⌊k/q⌋ 个近邻槽换成第 k mod q 个外侧对象，都从 0 数，两份名单都在那一窗的行头里 {{S SHAPES42.txt}}。相对 S0 的收益看 F 日志，相对 C-eval 的增量看 `F_gain` 同一窗的第 k 个。`S_choice` 也是这个数法。
- **`F_pick` 不存抽到的是哪些供体**。拿供体伪目标选出的动作去看本窗的真实误差，用不着供体的名字；要用名字的分析，这份记录不够。
- **范围**：过了可用性检查的每一颗。`F_gain` 是每个有替换的窗、全部合法替换，S 没有出手的窗也在内；`F_pick` 是每窗。没过检查的那一颗，两份只有记录头 {{S kept43.py}}。
- **对上存下的数**：`F_gain` 在 S 选中的位置（`F_statistics` 的 `S_choice`），和 `F_product` 里逐窗的 W1 相比，相差不超过 1e-7 毫米，就是两套算法比对的那个容差 {{S check_records42.py}}；`F_pick` 的赢家收益取平均，在写的时候和内存里第 12a 项那一格逐位相比，记录头里写着几窗相同。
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
|B-08，标注文件一条条拆开|{{L cl1316_wf_main/bound.py | n,=struct.unpack_from('<Q',data,i)}}|{{L labels41.py | n, = struct.unpack_from('<Q', data, i)}}|同一条规则。它读完了，我们就拆得开|
|B-07 里标注那一半：解码、认编号、去重|{{L cl1315_wf_first/native_provider.py | if re.fullmatch('[0-9]+',raw.strip()):parseable.add(str(int(raw.strip())))}}|{{L labels41.py | good.add(str(int(s.strip()))) if re.fullmatch('[0-9]+', s.strip()) else bad.add(s)}}|同上|
|B-12 里标注那一半：文件的摘要|{{L cl1316_wf_main/bound.py | data=read(Path(ANN),ann['sha256'])}}|{{L labels41.py | for data in framed(self.again(self.files.get, a['path'], a['sha256'])):}}|两边都先核摘要再读|
|B-01，未来三十帧全部有效、坐标有限|{{L cl1315_wf_first/native_provider.py | need(valid.all())}}|{{L labels41.py | need(future[:, 9].all() and np.isfinite(future[:, 0:2]).all(), 'label_window')}}|它对这 5,858 窗也这样要求，真值不分颗|
|B-06，场景名、自车名、有效标志|{{L cl1315_wf_first/native_provider.py | need(scene['id']==sid and str(scene['metadata']['sdc_id'])==ego)}}|{{L labels41.py | need(scene['id'] == meta['scenario_id'] == sid and str(meta['sdc_id']) == ego and ego in tracks, 'label_scene')}}|它有同样的检查，没有停|

- 对的是冻结记录点名的那几份 {{S cl1328_keyan10/wf/freeze28.json}}：`adapter.py`、`native_provider.py`、`bound.py`，本机文件的摘要都与记录相同 {{S cl1315_wf_first/adapter.py}}{{S cl1315_wf_first/native_provider.py}}{{S cl1316_wf_main/bound.py}}。它读的场景文件和我们的是不是同一个文件夹，我没有核。
- **盖不住的都在场景扫描那一步**：B-03（自车第 20 帧状态和过去的有效位逐位相同，过去的位置和朝向相差不超过 1e-4），B-04（至少 51 个时刻，过去的时刻逐位相同），B-05（每条轨迹至少 81 帧），还有 B-07、B-12 里场景文件那一半（解得开、摘要没变）。Wayformer 只有较弱的同类检查：自车第 20 帧的时刻、自车至少 51 帧。
- 这几条不分颗：三颗读的是同一批场景文件，06 停在这里，07、08 也会停在这里，06 就花掉了。12-24 只读看过转换程序，没有发现会触发它们的；没有开过真文件。
- 所以上一份交付第二节第 2 条的“改为建议隔开标注”不用了。

## 九、给更正件的话

1. **两份新记录，建议这样写**：“过了可用性检查的每一颗，另存两份私有记录。`F_gain`：每个合法替换相对 C-eval 的增量 J_y(C) − J_y(C + (V_a − P))，毫米。`F_pick`：第 12a 项替换菜单配供体伪目标那一格，每窗每抽的赢家编号，没有赢过基线记 −1。两份在主结果封存以后、标签仍在内存时算，不另开标签；不进主表、补充表和合并；登记终点、容差、随机流、分母都不动；算不成记缺，不停、不重读；保护级别与标签相同，不出 241。” {{N 建议的措辞}}
2. **退出码 0 的意思要补一句。** 放行件里写着验收退出码“0 是全收” {{L release41.py | 退出码 0 是全收}}。以后 0 只说登记要的那些齐了；`F_gain`、`F_pick` 缺了或坏了、`F_decision` 缺了，验收另写一行，退出码不变 {{L check_records42.py | beside everything: they refuse nothing}}。
3. **补充表算不出时怎么收。** 主表照写，合并验收退出码是 1，点名补充表；`JOINT` 回执里写着断在哪个文件、哪一行。上次第 9 条请负责人先写好的那句话，把补充表也写进去：“这种情形主表有效，缺的那一项另记，由我写一句收下。”
4. **上一份交付的附表写的是上一版程序，逐行核时请对着 `first_read_s_donor/code`。** 换版以后变的只有 D-11、D-12、D-15 那一行：由庚改成“程序接住，主表照写，合并验收拒（辛）”；第二节第 2 条“主表用不着的有三行”也就剩两行，B-29 和 E-33。各行的条件一个字没改，只有行号往后移，对照在这里 {{S first_read_two_kept/records/LINES_OLD_NEW_20261225.txt}}。
5. **上次第五节的十条**，第 1 至 4、8、9 条照旧（第 9 条加上面第 3 条那一句），改四条：
   - **第 5 条**：更正件改的是 12-24 签的那一版。从那一版算起，是改 6 个文件、新增 1 个，其余 74 个没动，新旧摘要都在这里 {{S first_read_two_kept/records/CANDIDATE_20261225_r3.txt}}。“三个文件各一行”“八处”“行号多 1”都作废。
   - **第 6 条**：值守页的 12 处更正已经合进看守说明的新一版，更正件只钉新的这一版：@@WATCH@@。禁挪的 12 个文件夹也在里面。
   - **第 7 条**：真账本从正式入口走的那一遍，@@CHAIN@@
   - **第 10 条**：旁证有了，就是第八节 B-01 那一行。

## 十、次序那两问（统筹 18:29 转来的 {{S cl_mainline_mtr_nuplan_dev_20261225/JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md}} 第一节第 4 条）

1. **没有“换周围对象次序须过 1 毫米线才放行”这一条，不挡首读。** 四处都对过：
   - 首读入口关于次序只核一段文字，就是负责人 12-13 定的“顺序对照按双算处理” {{L release41.py | need(same(d['order_control'], ORDER_CONTROL), 'order_control')}}；
   - 免标签那一遍设了线的，是两套独立计算之间的差 {{L prelabel41.py | need(worst <= tol[1] and unequal == 0, 'second_context')}}；S0 在正式账和证书账之间的位移只记录，不设线，那是分批的差 {{L prelabel41.py | S0_F_to_C_mm=shift.document()}}；
   - 两份顺序对照账的验收核送进模型的次序、分批、键和字段，不比预测移动了多少 {{L tail08/ocert07_r4/verify_order.py | O-5  shard fields, dtypes and shapes as in the formal shard}}；
   - WOMD 登记只要求报告顺序对照 {{E cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 6. 顺序对照（CL197 第 3 节 A）。}}。开标签以后也只算平均收益、平均绝对收益、每窗最大值的平均，没有门槛 {{L fit29/items18_k31.py | order_max=float(oj.max()) if n_occ else None}}。
2. **所以真账本上没有结果可报**：超线次数、最大差、首选换了几次，都没有量过。WOMD 上有没有等距地图折线的并列，也没有查过。
3. 要量，不需要标签：顺序对照账里每个周围对象都有一条“移到最后一个槽位、内容不变”的预测，和 S0 相比就得到。它和 nuPlan 的打乱次序不是同一种换法，数字不能直接对比。不用改首读程序，可以和模型响应表一起出，标签读过以后也能补。主线要的话说一声。

## 十一、放行件候选

@@CANDIDATE@@
