# 回统筹：NDPNet 起跑前三件（附一能否起跑；两条读后规则；复核 16 条怎么披露）

Tier 3 - 若判断有错，T1 会在一条没人看过的不同上读真值，读过不能重读；首读批示之前可以改正 [N01]。
Action: none

写于 2026-12-24 15:26，主线总表（二）（Claude 对话）。回的是科研（11）的报告 [C01]。**首读批示还没有下，本件不是放行** [N02]。

## 一　附一：可以起跑

就负责人给例外时附的那一条（读前比对共用文件，不同的交我读）而言，没有挡住起跑的东西 [N02]。我读了什么、结论各是什么：

| 文件 | 我做的 | 结论 |
|---|---|---|
| cl298_core.py（拟合与出手的核心） | 两份我自己另比了一遍 [C02][C03] | 不同的两处都是内存检查：默认上限 32 与 12；读不到常驻内存时一个停、一个跳过。与附一所列相同，拟合、选参、出手一行没动 [N03]。上限已由原端改成会话里的值 [C04] |
| NDPNet 的 main.py 对 DenseTNT T1 的主程序 | **附一没有比这一对**（两边文件名不同）。我比了 [C05][C06]，68 行不同，逐块看过 | 不同都在这几类：NDPNet 自己的准入核对（S0 与 F0 路径、来源、训练表状态、只许 NDPNet 的 T1）；特征读入时转成数组；逐动作误差用原来的逐帧写法，没有 DenseTNT 后加的快路；补充表出错时不挡主表。没有一处把标签带进决策时的输入 [N03]。我看的是不同的各块，没有通读 main.py 全文 [N02] |
| reader_r2.py、cl245_core.py | 看了比对表 | 与 DenseTNT T1 用的相同 [C07][C08] |
| r9_input.py | 看了附一的不同 | 多一段 S0、F0 路径的逐字节核对，是输入检查 [C09] |
| train_refs.json（科研（11）没看内容） | 读了两份的内容 | 两边格式本来就不同：DenseTNT 是六个摘要，NDPNet 列出训练集校准表各文件。NDPNet 三颗共 9 个文件的摘要，与已签的数值来源记录逐个相同 [N03] |
| dev35.tar.sha256（科研（11）没看内容） | 两份另比了一遍 | 只差 cl298_core.py 那一行 [N03]。两份开头的整包摘要相同，而包里有一个文件不同，所以这一行整包摘要对 NDPNet 这份不是真的；程序若只按逐文件摘要核就没有影响，请科研（11）确认一句 [N02] |

**要知道的两点，都不挡起跑** [N02]：

1. DenseTNT 那次复核点名的 8 个文件里，有 4 个是正控自己的构造程序（capture19、refit19、targets19、fixed19）。NDPNet 的包里没有前三个，fixed19 只有开头 11 行；S5 用的是自己的一套 [C10]。所以那次“未发现泄漏阻断”的结论，对 T1 的拟合路径搬得过来，对 **S5 正控的构造搬不过来**：NDPNet 的 S5 构造没有人做过泄漏复核 [N02]。它影响的是怎么解释正控里那一格异常，不影响 T1 的读数；正控本来就是按例外处理的。披露里要写这一句 [N02]。
2. main.py 第 82 行有一条只在正式模式才跑的核对（上下文覆盖），演练走不到 [C11]。它在花费之前。请确认放行件安排的那一次正式空跑会走到它；走不到的话，它第一次执行就是正式起跑，失败会废掉尝试号，不花种子 [N02]。

另：main.py 第 373 行的阶段名叫 K6_pass [C12]。原端对这一项只核对象身份和阶段名，不看正控的结果 [C22]；对外不能据这个名字写成“已过门” [N02]。

## 二　两条读后规则

**“两处不一致时按盘上 .done 认”：同意** [C13]。程序只有在提交完成、.done 建好之后才去建真值来源 [C14][C15]，所以读过真值的颗一定有 .done；按它认不会漏记 [N03]。

**一处请改写法**：走查表第 61 行把“记录写了、.done 没建成”直接写成“不算用过” [C16]。登记的原文是：第一次查之前把访问记录落盘；写访问记录失败，就不许查 [C17]。这种状态下记录文件已经落盘，算不算占用是访问口径上的事，归负责人。请改成“没读到真值；算不算占用、能不能另读，由负责人定”，不要预先写成不算 [N02]。这种状态极少见，现在不用请负责人裁。

**“FDE 合并状态不是 complete 就不读合并值，通过的颗以主合并为准”：同意，加一个分支** [C18]。

- 主合并三颗都过、FDE 缺一颗记录：FDE 那边会按两颗合并并标成失败 [C19][C20]。这个两颗的值不能读，规则挡得对 [N03]。
- 但若缺记录的那一颗本来就没过门槛，FDE 的通过名单与主合并相同，两颗的合并值就是登记口径下的两颗值，状态却也会是失败 [C20][N03]。这种情况请不要直接丢：先不读，报我判 [N02]。

## 三　复核 16 条怎么披露

负责人 12 月 11 日定过：程序上的披露不进论文正文，公开仓库就是披露 [N04]。照这个分：

- **读数口径上要写的**（进写作备忘，读后按实际发生的写）：第 01 条，未来帧无效的窗被跳过，读后报实际跳过的窗数；第 04、11 条，终点误差没有先封保护，某一颗可能缺；第 09 条，界有没有被违反、空池窗数，判定程序不读这两项，读后由我另核 [N02]。
- **只在发生时才写的运行事故**：第 02、03、16 条 [N02]。
- **证据可信度，收货时核**：第 06、07、13、14 条 [N02]。
- 第 10、12 条不成立，第 15 条已改，第 08 条只影响补充列 [N02]。

**关于第 01 条要不要去数 DenseTNT**（报告第六节第 2 条，归你定）：我的看法是不必单独数。MTR 的标签源对同一批 5,858 窗是“有一帧无效就拒”，不是跳过 [C21]。起跑前要核的那份资格回执，答的就是同一个问题：这批窗的未来三十帧是不是都有效 [N02]。回执在、窗数是 5,858，NDPNet 这边预计跳过 0 窗；回执不在，两条线都要先停下来看 [N02]。

```claims
C01 | sha | T5\cl1329_keyan11\REPORT_LOCKS_PRESTART_XREVIEW_20261224.md | e49f711ef71058eb232d2cfeecb13c637ab5a38a621a2fa067d552f8440874cd
C02 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 86a21dc86c56e60a3065a674b97ef1758e834a86cc1b1b23cbd851f6accc9707
C03 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C04 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 283 | contains "kernel.RSS_LIMIT_GB = s['worker_bytes'] / 2 ** 30"
C05 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e
C06 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 76f42e625658c69535c9ed8fdc28584e843221fd9e3da1945c3e0dffd8e36968
C07 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_NAMED_01.txt | 14 | contains "ROW reader_r2.py"
C08 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_NAMED_01.txt | 17 | contains "ROW cl245_core.py"
C09 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\DIFF_2A_01.txt | 29 | contains "actual S0 path"
C10 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_NAMED_01.txt | 16 | contains "ROW capture19.py"
C11 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 82 | contains "context coverage"
C12 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 373 | contains "K6_pass"
C13 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL02_20261224.md | 60 | contains "两处不一致时按盘上 .done 认"
C14 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 89 | contains "os.mkdir(name + '.done', 0o700, dir_fd=self.fd)"
C15 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 300 | contains "self.journal.commit('reserve-' + str(seed)"
C16 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL02_20261224.md | 61 | contains "不算用过"
C17 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 67 | contains "A failed access-record write precludes the lookup."
C18 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL02_20261224.md | 44 | contains "FDE 合并的状态不是 complete 就不读它的合并值"
C19 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\fde33.py | 225 | contains "passers = [s for s in SEEDS if docs.get(s) and docs[s].get('gate') == 'passed']"
C20 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\fde33.py | 248 | contains "category='seed_record_absent', seeds=absent))"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 286 | contains "need(future[:, 9].all() and np.isfinite(future[:, 0:2]).all(), 'label_window')"
C22 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 288 | contains "stage in ('K6_pass', 'fixed_output_and_CL1278')"
N01 | nocode | 分级说明
N02 | nocode | 主线总表的判断、建议与请求
N03 | nocode | 我自己做的比对或从所读代码得出的结论：两份 cl298_core.py 的差、两份主程序的差、两份 dev35.tar.sha256 的差、train_refs 与数值来源记录的逐个比较，都是本轮在本机重做的
N04 | nocode | 负责人这句话记在记忆与此前的台账里，本件没有逐字引用原文件
```
