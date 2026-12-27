A, B, E = 'walk_body_1.md', 'walk_body_2.md', 'evi_body_2.md'
R = {A: [
 # 29
 ('**不要回 `end`**。前三种能救：先把登记时的那个文件放回、摘要对上，或等盘和内存好了，再由负责人回 `stage`，程序会从盘上重读标注文件',
  '**不要回 `end`**。前三种能救：读不出、内存不够，等盘和内存好了，我的会话马上回 `stage`，同一处只回一次；摘要不对，先把登记时的那个文件放回，再由负责人本人回 `stage`。程序会从盘上重读标注文件'),
 # 30
 ('替身真值下三颗全过；**打开后** |', '替身真值下三颗全过，**真不过就和第 31 步的核对不过一样，回 `stage` 没有用**；**打开后** |'),
 # 31
 ('停下都写 `stage_failed`，看 `fault` 分两种。**两套对不上**（位置在 `independent.py`、`main.py`、`dual.py`，或 `staged_r11.py` 比 S0 的那一行）：等于丢 06，回 `stage` 同样的数再算还是同样的结果，F 已封存也没有程序能从它接着算。**读不出、内存不够**（`file_unreadable`、`OSError`、`MemoryError`）：回 `stage` 从内存里的标签整段重来，能救',
  '停下都写 `stage_failed`。**看 `fault` 里的 `category` 和 `kind`，不要看 `where` 里有哪个文件名**：`where` 是整条调用链 {{L common41.py | where=where[-12:])}}，读 F 时出的任何事都带着 `main.py`，第二遍还带着 `independent.py`。（1）`file_unreadable`、`OSError`、`MemoryError`：能救，回 `stage` 从内存里的标签整段重来。（2）`file_digest`、`file_changed`：先把原样的分片放回，再回 `stage`，能救。（3）`ResourceStop`：过了 12 GB，可以回一次 `stage`，同一处再停就报。（4）`category` 是 `none` 而 `kind` 是 `ValueError`、`AssertionError` 一类：核对不过，同样的数再算还是同样的结果，F 已封存也没有程序能从它接着算，**等于丢 06**。分清以前谁都不要回 `end`'),
 # 32
 ('停住时只能回 `finish` 或 `end`，**回 `finish`** |',
  '停住时只能回 `finish` 或 `end`，**回 `finish`**。先看 `HOLD` 的 `unrecorded`：是 `OSError`，就是盘的事，**人回的第一个 `finish` 还写在原来那块盘，第二个才写到备用盘**，第一个又停下不等于没救；是别的名字，就是这份记录算不出来，再回也没有用，报负责人 |'),
 ], B: [
 # 33
 ('缺了只在 `HOLD` 的 `unrecorded` 和 `CHECK` 里看得见；', '缺了在 `STATE_`、`HANDED_` 的 `unrecorded` 和 `CHECK_` 里看得见；'),
 # 38
 ('不同；或隔 1 秒试了三次都没比成，停法一样，`fault` 写 `F_not_compared`，**意思是没比成，不是真的不同**；**打开后** |',
  '不同；**封存的记录当时偶然读不出，也算成“不同”，不重试，`HOLD` 上写的一样** {{L seed41.py | return None, None, None}}；连文件夹都列不出来，隔 1 秒试三次，才写 `F_not_compared`；**打开后** |'),
 ('| 要负责人回话 | 241 的 60 窗；全规模没跑过（二-15） |',
  '| 要负责人回话。**先别回**：把 `differs` 点名的那份在两个文件夹里各读一遍，除去记录自己的名字再比摘要，分清是真不同还是读错 | 241 的 60 窗；全规模没跑过（二-15）；读错被当成不同的那一支，哪里都没跑过（二-15） |'),
 # 39
 ('| 重算又断、F 不同；**打开后** | 只丢 C |', '| 重算又断、F 不同，或比的时候读错（同第 38 步，这时只剩 `accept` 和 `end`）；**打开后** | 只丢 C |'),
 # 40
 ('| 241 的 60 窗；全规模只有第一版；**真记录：没跑过**（二-18） |', '| 收下、不符：241 的 60 窗。没跑出结论：定稿只在本机，第一版在 241 上。全规模只有第一版；**真记录：没跑过**（二-18） |'),
 # 41
 ('写不成就停在 `receipt_not_written` 一直等 {{L', '写不成就停在 `receipt_not_written`，**等人回 `finish` 才再写一次，自己不会重试** {{L'),
 # 47
 ('交接的状态不对、同一份记录不是恰好一份、`HANDED` 或 `F_product` 打不开：退出 10，没有表；', '交接的状态不对、`HANDED` 打不开、`F_product` 打不开或不是恰好一份：退出 10，没有表；'),
 # 53b
 ('父进程拒绝再起 {{L parent41.py | \'spare_disk_absent\' if r.spare and not r.records(int(name), True).is_dir() else \'attempt_consumed\')}} | **这一颗**；',
  '再给命令也不开标签：没有 `STATE` 的，父进程拒绝，写 `attempt_consumed` {{L parent41.py | \'spare_disk_absent\' if r.spare and not r.records(int(name), True).is_dir() else \'attempt_consumed\')}}；有 `STATE` 的，收尾程序拒绝，写 `nothing_to_close`。意思一样 | **这一颗**；'),
 # 53c
 ('| 同一条命令只收尾，不开标签，也不重算。什么都不缺：',
  '| **只给这一颗自己的命令，例如 `P 20261007`，不给 `P all`**：`P all` 收完这一颗会接着起下一颗，打开它的标签 {{L parent41.py | for name in STEPS if what == \'all\' else (what,):}}。这一颗自己的命令只收尾，不开标签，也不重算。什么都不缺：'),
 # 二-10
 ('另加全部拟合、重抽和另写的那一套，所以不止 10 分钟；第一版全规模整颗 1,550 秒，可当上限看 |',
  '另加全部拟合、重抽和另写的那一套。第一版全规模整颗 1,550 秒，但那次账本现造在内存里，不含等盘；加上光读的时间，**盘闲时最多约 36 分钟，盘上有别人就没有上限** |'),
 # 二-15
 ('**内存没退下来而超过上限：回几次 `stage` 都会再停**。', '`F_differs` 有一支从没跑过：封存的记录当时读错，会被当成两套 F 不同（第 38 步）。**内存没退下来而超过上限：回几次 `stage` 都会再停**。'),
 # 二-20
 ('这些文件散在四个别的目录里 |', '这些文件散在十几个目录里，名单见第五节 |'),
 # 三
 ('|同一批文件，再被拒只可能是盘、内存不够，或文件变了；这时标签已开，**这一颗就花掉**|',
  '|同一批文件，再被拒只可能是盘、内存不够，或文件变了；这时标签已开。场景文件被拒：**这一颗花掉**。标注文件被拒：停在 `stage_failed`，修好后回 `stage` 还能救，不要回 `end` {{L seed41.py | (\'stage\', \'end\') if self.truth.scanned is not None else (\'end\',)}}|'),
 ('会让整串停下的规矩只有一条，在程序里：一颗没了，后面的不起，等负责人定。',
  '会让整串停下的规矩在程序里：**哪一步没有正常结束，后面的就不起**。一颗花掉了会停；一颗在打开标签以前被拒，也会停，这种没有花掉，修好再起。停了先看有没有这一颗的 `ACCESS`。'),
 # 五
 ('|241 `/home` 那块盘|S5、NDPNet|', '|241 `/home` 那块盘|NDPNet；S5 在 12-24 11:37 以后已经不在 {{E records/final_numbers/time_numbers.txt | 11:37:40}}|'),
 ('起跑前看读盘和空间；备用盘；5 GB 和 1 GB 两条提醒 {{L parent41.py | if not full and c.free_gb(r.root) < 1:}}。空间没有人替我留|',
  '起跑前看读盘和空间；备用盘；不到 1 GB 时父进程自己说一句 {{L parent41.py | if not full and c.free_gb(r.root) < 1:}}，不到 5 GB 的提醒只在查看脚本里，会话在看的时候才有。空间没有人替我留|'),
 ('|处理器|S5 在 0、1、3；NDPNet 在 8、11、15、16、17、18、21、22|慢；', '|处理器|NDPNet 在 8、11、15、16、17、18、21、22|慢；'),
 ('各用各的核；S5 的编译会占满全机，起跑前看|', '各用各的核；起跑前再看一眼有没有别人的编译或大活|'),
 ('|别的目录里的输入：`mtr_womd_label_free_4`、`mtr_womd_first_read_4`、`cl1341_mtr_ledgers_from139_20261223`、06 的两处旧目录 {{E RELEASE_DRAFT_MTR_WOMD_20261224.json | "root":"/home/thsxw/cl1284_mtr06_gpu0/formal"}}|没有人在用，但名字像用完了的|被清掉：没起的那几颗和合并都拒|看守说明第七节写了不能清；**别的会话不一定知道，请统筹转一句**|',
  '|别的目录里的输入。`/home/thsxw` 下九个：`mtr_womd_first_read_4`、`mtr_womd_label_free_4`、`cl1341_mtr_ledgers_from139_20261223`、06 的三处旧账本 `cl1284_mtr06_gpu0`、`cl1286_mtr06_gpu0`、`MT_CL1330_ORDER_HIGH_06` {{E RELEASE_DRAFT_MTR_WOMD_20261224.json | "root":"/home/thsxw/cl1284_mtr06_gpu0/formal"}}、`mtr_formal_241`、`cl436_womd_reader`、`cl131`。`/mnt/evo/thsxw` 下三个：`womd_eval`、`womd_probe`、`unitraj_av2_v1`|没有人在用，但有几个名字像用完了的|没开标签时被清掉：没起的那几颗和合并都拒，不花。**正开着标签时 F、O 的分片没了：这一颗就没了**|看守说明第七节写了不能清；**别的会话不一定知道，请统筹照这份名单转一句：合并做完以前都不挪、不清**|'),
 # 六
 ('|签得太紧，先在第 12 步被拒，不花，要重签；第 31 步才拒，只有真值下的差比替身真值下大十倍以上时才会|',
  '|毫米那一格：第 12 步按签的十分之一先试，太紧就在那里被拒，不花，要重签；第 31 步才拒，只有真值下的差比替身真值下大十倍以上时才会；合并时还要再用一次，免标签那一遍走不到。特征那一格：第 11 步按签的原值核，不花|'),
 # 七
 ('|标签读全了的，修好原因回 `stage` 还能保住；**不要关进程，不要重启机器**|',
  '|先看停在哪里。`stage_failed` 而且给了 `stage` 的：修好原因回 `stage`。`records_open` 的：腾出盘回 `finish`。两种都还能保住；只给 `end` 的已经没了。**不要关进程，不要重启机器**|'),
 ('|06，主结果在|进程没了以后，同一条命令只收尾；有没封存、缺或变了的，还要负责人的 `accept`。进程还在时这条命令会被拒，等它自己走|',
  '|06，主结果在|进程没了以后，只给这一颗自己的命令，它只收尾；不给 `P all`。有没封存、缺或变了的，还要负责人的 `accept`。进程还在时这条命令会被拒，等它自己走|'),
 ], E: [
 ('**看守时多看一眼**：停在 `records_open` 时，先看这份 `HOLD_` 的 `unrecorded`；里面有 `F_decision` 而没有写成的，就回 `finish`，它会跟着再试，**一旦回了 `accept` 就不再补**。等 `CHECK` 说没有它时已经补不了。',
  '**看守时多看一眼**：停在 `records_open` 时，看**最后一份 `STATE_`** 的 `handed.receipts` 里有没有 `F_decision`。没有，再看 `unrecorded` 记的词：是读写盘的错，就回 `finish`，它会跟着再试；每次都是 `ValueError`，是拟合当时没取到 {{L decision42.py | box[\'fault\'] = type(e).__name__}}，再回也补不出，照记缺一份。**一旦回了 `accept` 就不再补**，等 `CHECK` 说没有它时已经补不了。'),
 ('拿不到。以后对 12a、12b、投影换水平或换分层，或者加新的臂，要再用一次标签。W1 到 W4 和各臂增益换水平、换分层不用；每个动作的 D 就是 F 日志里的两列增益，留着|',
  '拿不到。要再用一次标签的是：12a、12b 换水平或换分层，投影换分层，加新的臂。**换水平时投影和五个终点汇总不用**，每颗的重抽值都封存着 {{L projection39.py | doc.update(point=point, companion=companion, intervals=intervals, replicates=replicates,}}；W1 到 W4 和各臂增益换水平、换分层都不用；每个动作的 D 就是 F 日志里的两列增益，留着|'),
 ('|甲9|两套统计的**阈值和特征**在真值上差多少|没有|拿不到，只在真账本预跑里量过。C、W1 到 W4 的差能算：',
  '|甲9|两套统计的**阈值**在真值上差多少|没有|拿不到，只在真账本预跑里量过。特征不用真值，免标签回执里的就是这次的差；C、W1 到 W4 的差能算：'),
 ('|甲9|两套统计', '|甲9|两套统计'),
 ('\n## 二　登记和计划要的，程序会留下的',
  '|甲10|C 一侧靠标注算的 38 行描述（`label_in_*`、`label_out_*`） {{L fit29/items18_k31.py | if selected_ids is not None:}}|计划把 CausalAgents 列为探索性读数 {{E cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | CausalAgents remains exploratory}}；登记页 C1 说描述读数两本账本都算，列“C 一侧不算”的清单时没有提到它们|F 一侧有。C 一侧拿不到：C 那一遍不带标注，每窗的标注编号也没有留下|**请主线确认一句**：不要这 38 行的 C 值，论文写“拿不到”|\n\n## 二　登记和计划要的，程序会留下的'),
 ('|合并时|合并程序自己核一次；`check_extra42.py`|', '|合并时，至少两颗过；否则是空|合并程序自己核一次；`check_extra42.py`|'),
 ('|合并以后|`check_extra42.py`|留；真记录没跑过|\n|乙5|', '|合并以后；至少一颗过才有这份文件，至少两颗过才有合并行和状态|`check_extra42.py`|留；真记录没跑过|\n|乙5|'),
 ('**六个比值没有第二套算法核过，只核了抽签** {{L projection39.py | seq[\'equal\'] = seq[\'hook_sha256\'] == seq[\'item12_sha256\']}}；',
  '**六个比值没有第二套算法核过，只核了抽签** {{L fit29/independent.py | check(list(donor_draws(keys,lex,j0,speeds,seed))==result.placebo[1])}}；'),
 ('四个都看重抽的均值和散布；没有人从原数重算|', '过了的五个、没过的三个，都看重抽的均值和散布；没有人从原数重算|'),
 ('只能新建一次，每行有又要过几次|', '只能新建一次。第一行是开标签的记录；后面补的行才有又要过几次，以最后一行为准，补行写不进时不停，要看 `.out`|'),
 ('|`F_projection` 里（只有过了的颗）|{{L projection39.py | S0_top1_outside_its_six=dict(windows=sum(bool(r.top_outside[0]) for r in rows)))}}|封存以后|人|留；句子由人写|',
  '|免标签回执 `PRELABEL_<颗>.json` 的 `F`、`C` 两段，三颗都有 {{L fit29/main.py | return dict(zip((\'actions\',\'tied\',\'outside\',\'S0_outside\'}}；过了的颗在 `F_projection` 里再有一份|{{L prelabel41.py | context_difference_within_tolerance=True}}；{{L projection39.py | S0_top1_outside_its_six=dict(windows=sum(bool(r.top_outside[0]) for r in rows)))}}|**首读前就有**|人，读完两处互相对一下|留；句子由人写|'),
 ('|程序每次都核，不等就停|{{L common41.py | def registered(}}|起跑时|程序|留|',
  '|程序每次照登记的种子另生成一遍，逐个比，不等就停。**它没有打开冻结的那一份**|{{L fit29/independent.py | check(np.array_equal(rows[start:start+100],rng.integers(0,n,size=(100,n))))}}|起跑时|“照这个种子生成的”由程序核；“和冻结版相同”要人把 `F_statistics` 里 `resampling` 的摘要和冻结记录对一次，**首读前就能对**|留|'),
 ('|F、C 两本账本，加 `F_statistics` 的选择；S_donor 见甲1|', '|F、C 两本账本，加 `F_statistics` 的选择。S_donor 另要无标签的历史输入（算车速，定供体是哪一窗）、`F_acted`，和甲1 那一列|'),
 ('|丁7|计划：C 一侧的 H、Hdel、可加性、theta、其余描述行、排名、转移、64 加权、minADE；坐标差的处置|汇总|`C` 日志|',
  '|丁7|计划：C 一侧的 H、Hdel、可加性、theta、不靠标注的描述行、排名、转移、64 加权、minADE；坐标差的处置|汇总。靠标注的 38 行拿不到，见甲10|`C` 日志；`boundary` 另要无标签的场景清单|'),
 ('代价：重跑本机的测试和 241 的 60 窗，草稿换三个程序摘要；免标签那一遍本来就要在正式目录里重做。',
  '新列的名字不能带数字，表头 `arms` 那句说明一个字不能动，否则同样被拒。代价：重跑本机的测试和 241 的 60 窗，草稿换三个程序摘要；出草稿的脚本现在要求程序和真账本预跑那一次完全相同 {{E first_read_final/make_draft42.py | the_pass_ran_with_other_programs}}，要跟着改，并在放行件里写明预跑用的是上一版。新程序在真账本上的那一遍不用另跑：正式的 `prelabel` 本来就要在开标签之前把它跑完。'),
 ('2. **甲3、甲4 各确认一句**：论文不印 minFDE@6；“进出六个”只要个数。', '2. **甲3、甲4、甲10 各确认一句**：论文不印 minFDE@6；“进出六个”只要个数；C 一侧不要靠标注的那 38 行。'),
 ('5. 丁1、丁2、丁3、丁5 建议在首读前写好；其余读完再写。', '5. 丁1、丁2、丁3、丁5 建议在首读前写好；其余读完再写。乙23 的摘要在首读前对一次。'),
 ]}
for k in R:
    R[k] = [x for x in R[k] if x[0] != x[1]]
