# 科研（11）总报（二）第 2 版｜12 月 22 日 17 时接续以来的全部任务，合成这一份
Tier 1 - 本件报告已经做完的事，并附一份等统筹核收的移植；写错会让统筹按错的材料放行，恢复途径是照所附记录更正重发。本件不发令、不启动，不读受限读数；只读了只含状态的 statx.json。
Action: none

科研（11），Claude Code。2026-12-22 20:47，台北时间。给负责人，由负责人转主线总表和统筹。范围是 12 月 22 日约 17 时接续科研（10）以来的四件事：08 C 看守、NDPNet S5 提速移植、DenseTNT T1 只读汇总导出、DenseTNT T1 只读状态导出。12 月 21 日那份总报不动。

**本版取代 19:17 那一版**（REPORT_TOTAL_KEYAN11_20261222.md），只在前面加了 20:41 的状态导出和由此查到的原因，其余照旧。旧版文件不动；今天的事只看这一份。[C60]

## 一、新的正式结果

本件没有写入新的正式数字。DenseTNT-CL1330-T1-a01 的只读汇总已导出一次，收进原受限账户。数值只在那份受限文件里，本件不引用，我也没有打开。[C03][C04][C05]

## 一之续、投影与符号一项失败的原因（强推断，未在 241 上直接证实）

状态导出（20:41，见下节第 0 条）读到：[C63][C64]

- **三颗各自的投影都完成了。** 状态 complete，没有失败记录；供体序列一致（equal 为 true），抽数各 117,160，即 5,858 窗 × 20 [C77]。
- **失败在三颗合并那一步。** joint.json 的 extension.projection 状态为 failed，没有 analysis_status；失败阶段 reading，类别 unexpected_FileNotFoundError。[C64]

这条记录出自 projected.site() 的兜底分支：合并读取时抛了异常，就只留阶段 reading 和异常类名。[C65]

合并读取这一步，比各颗多读一个文件：projection_sign_joint.wording() 要打开 dev35/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md，并核其摘要 3c21d155…。[C66][C67][C68] 其余几步要么各颗已经成功走过（核心模块、绑定摘要），要么不读文件。

**DenseTNT T1 正式部署的代码树里没有这份文件。** 许可件和 241 落地记录绑定的树清单是 c1a7f7cf…，96 个文件，其中没有 governing 目录下的任何文件。[C69][C70] 这份增补在原 cl436 树的原位置是在的，摘要正是 3c21d155…；只是没有打进 T1 的包。[C71]

所以我的判断是：合并读取找不到这份增补，抛出 FileNotFoundError，投影与符号一项因此判为失败。各颗的计算本身没有问题。

**还没直接证实的一点：** 我没有在 241 上看该路径是否存在，因为负责人的令只准读 joint.json 和三份 seed.json。要直接证实，可以批一条只读的 `test -e`。[N01]

**对其他线的影响：**

- **NDPNet S5：** 不受影响。S5 包 nl04 的清单里有这份增补。[C72]
- **NDPNet T1：** 包里必须带上这份增补（摘要 3c21d155…），否则合并的投影会同样失败。已补进附录己的缺口清单。

## 二、实际开始或结束的

0. **DenseTNT 状态导出，一次，已结束。** 编号 DenseTNT-CL1330-T1-a01-statx-r1，ssh_log #10505。20:41:35 开始，20:41:36 结束，退出 0，错误输出为空，没有触发停止字段。[C62]
   - 请求 de2a26ae…，返回 255ed721…；收下的 statx.json 是 2bfef042…，589 字节。行政核对 12 项全对。[C61][C62][C73]
   - 只读了 joint.json 和三份 seed.json，只取状态。内容见上节；只有状态词、有界标签、真假标志和抽数，没有读数。[C63][C73]

1. **DenseTNT 汇总导出，一次，已结束。** 编号 DenseTNT-CL1330-T1-a01-sumx-r1，ssh_log #10485。19:06:42 开始，19:06:43 结束，退出 0，错误输出为空，没有触发任何停止字段。[C04]
   - 请求 277e5c4c…，16,924 字节。返回 e88a791a…。收下的 sumx.json 是 544b6fcd…，17,837 字节。绑定摘要 b1e49fee…。[C04][C06]
   - 存放在 `T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-sumx-r1\sumx.json`，只有原受限账户能读。事后行政核对 12 项全部相符，只比摘要和文件，不读内容。[C05][C06]
2. **NDPNet S5 提速移植，本机验收已结束。** 24 项全部符合预期，RESULT: PASS。只在本机、只用自造数据。[C12][C13]
3. **241 只读预检 #10486，19:08。** 只看状态，没有写入，也没有启动任何东西。新号根目录不存在，十个输入都在，属主 thsxw，权限 600，只看了元数据。[C20][C44][C45]
4. **08 C 仍在跑，没有退出。** 20:02 读数 4,342/5,858 窗；19:02 是 4,213 窗。父进程 4021607 和 certificate_produce 3217429 都在。我没有签，也没有收。[C28][C30][C74]

## 三、真实卡点

NDPNet S5 新号只差一步：统筹核收移植并出具放行件。负责人已经授权三项，原话见 [C01]。我不核收自己的移植。

NDPNet T1 正式首读：负责人已定，原因查明之前不放行。[C61] 原因见上一节，等主线和统筹确认。

## 四、剩余时间及依据

- **08 C（外推）。** 17:00:57 读到 4,029 窗，19:02:01 读到 4,213 窗。两小时零一分钟走了 184 窗，约 91 窗/时。还剩 1,645 窗，照此外推约 18 小时，即 12 月 23 日 13 时前后。各窗难度不均，三次读数之间的速度在 82 到 157 窗/时之间跳动，所以这只是外推。[C28][C29][C47]
  - 20:02 又读到 4,342 窗，这一小时走了 129 窗。剩 1,516 窗，按每小时 91 到 129 窗算，约在 12 月 23 日 8 时到 13 时之间做完窗。[C74]
- **S5（推断，首组之后才有实测）。** 主线推断换代码后每组约 2,000 到 3,300 秒 [C02]。代码里的估时式是 I + G + 1.25·G·(n−1) + 7,200 秒，单路最多 36 组；照这个区间算得 26.9 到 43.0 小时，在 64 小时以内。
  - 首组上限：A、B 两路约 4,987.7 秒，C 路约 5,131.0 秒，再各减去本路初始化时间的一小份（A、B 为 I/44.75，C 为 I/43.5）。[C18][C19]
  - 原 S5 的首组是 6,833 秒，超过这个上限。所以提速是能跑完的前提。[C02]
  - 三路同时跑会争内存带宽，单组可能比串行慢，以首组实测为准。

## 五、下一步

- **S5：** 放行件一到就直接启动，不再请示负责人。顺序见附录戊：建根目录，传包核摘要，写授权件，三路空跑，正式起三路，读回进程号和首行。首组跑完后由代码判定。任何一路推算超过 64 小时，三路都停，由我报告。本机的 budget 用例已验证三路都会停。[C01][C12]
- **08 C：** 继续每小时只读看一次，由看守 bubvn6uh9 负责，下一次约 21:02。看到退出就报，不签也不收。
- **NDPNet T1 首读：** 用同一份字段清单（sumx2.py），与主表一次交回。要等 NDPNet T1 的结果在原端存在之后才能做。届时改模型标识、根目录和 NDPNet 主表指纹，照这次的办法先在本机走一遍合成数据，再执行。

- **投影与符号：** 我不改 DenseTNT T1，也不重跑任何一步。补件和重跑合并读取都是新的一步，要主线和统筹定、负责人批。

## 六、真正需要裁定的

**负责人：没有。**

**统筹：**

1. 核收移植，材料见附录甲至丁。
2. 出具放行件。请在件中写明或认可以下各项：
   - 新号 E9-S5-125705-p01
   - 根目录 /home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01
   - 包摘要 4ec1182a…
   - 三路分桶如附录戊
   - 64 小时
   - 每进程 20 GiB

   授权件里的 owner_sha256，我拟填放行件本身的 SHA-256。CPU 号在启动时按只读复查结果选三个空闲核。

**主线和统筹：投影与符号一项。**

1. 是否认可上面的原因。要直接证实，可以批一条 241 上的只读 `test -e`，查部署树里有没有这份增补。[N01]
2. DenseTNT T1 这一项怎么补。例如：只补进这份增补，按原产物重跑合并读取这一步。这是新的一步，要另批。
3. NDPNet T1 首读何时放行。它的包须带上这份增补。

**请主线知悉一处理解。** B 令写“两份先验的 C_eval 彼此全精度相等”。我理解为 F0-29 与 F0-36-weight6 两个视图的 C_eval 逐组全精度相等，因为 C_eval 只取决于基线，与设计矩阵无关 [C50]。导出按这个理解逐组比了 float.hex，通过了。若原意不同，请指出。改这一项再导一次需要另批。

---

## 附录甲　S5 差异清单（原 S5 代码 old01 → 241 候选包 nl04）

旧包 FILES.json 为 b6dfe63e…，99 个文件；新包为 4ec1182a…，103 个文件；88 个文件未变。[C16][C17]

|类别|文件|旧 → 新|
|---|---|---|
|提速，四处|cl240_core.py|00ddbf73 → beca066f|
||menu28.c / menu28.so|无 → 395f4d80 / ac6ce012|
||draws.py|526e1b3d → edc4aee1|
||reader_r2.py|1201d3d0 → 520f92d4（DenseTNT 正式 T1 那一版）|
|随提速必须改的绑定|womdr/projection_bindings.py|411072d5 → 385440dc（第 19 行 cl240_core 摘要）[C51]|
||cl1257_main/main.py|1a9be9f7 → 267040b9（code() 文件清单加 menu28.c/.so）|
||dev35.tar.sha256|09dfa22b → 9b72cc4d|
||code.json、FILES.json|随之重算|
|调度，按“做法从简”|删 parent.py、lane.py、admission.py|入口拒绝它们出现|
||加 lanes5.py、rec5.py、bridge5.py、entry5.py、outer5.py|146a4f23 / d1514b9d / e56636a7 / 569874b5 / 3f9f711c|

科学部分保持不变：107 组及其顺序、随机流 125705、三颗、两视图、每次干预重拟合、固定策略换目标、七项对照、1e-6 容差。独立复算模块原字节不动。解释器、NumPy、Torch 版本不动，每进程 20 GiB 检查线也不动。三路分桶是事先固定的，桶内顺序不变，没有动态放行，也没有续跑和重试。

## 附录乙　验收表（本机，自造数据，pcl04 包）

全套由 check/collect5b.py（3f185d1d…）一次跑完，回执是 runs/RECEIPT_PC_BATTERY_f4.txt。[C12][C38]

|性质|检查脚本|必过情形|必败情形|结果|
|---|---|---|---|---|
|1 移植前后结果相同|compare5.py 7b4461fc…|旧码串行对新码串行：107/107 组逐行、七项对照相等，归约摘要两边都是 7a5a473b…；旧码串行对新码三路：归约相同|A 路第 1 桶第 2 组换用第 3 组的目标：独立复算在 reference 阶段拒收，不写结果|符合 [C14][C15]|
|2 独立复算不用编译函数|p2_compiled5.py 48560931…|第 0 桶 7 组：编译函数被调 14,175 次，其中来自独立复算 0 次；独立复算字节与旧码相同，只引入 hashlib、math、numpy|第 4 桶把编译函数强行接入独立复算：705,036 次中有 696,648 次来自独立复算，判 FAIL|符合 [C31][C48]|
|3 20 个桶各跑一次|p3_buckets5b.py 2ee3ad0e…|三路计划与串行计划通过，19 个真实包全收|计划缺桶 7、重复桶 7、桶 0 不在最后、桶 0 进两路，都拒收；包缺一个、重一个、多一个、改一字节、标错、来自别的运行，都拒收；已跑完的根目录再领号，也拒收|符合 [C52]|
|4 首次异常留得下|p4_fault5.py 254dd1f8…|B 路在 bind、series、reference、seed、fit_F0-29、fit_F0-36-weight6、policies、joint、group_end、packet 十处人为抛错；C 路在 wait_peers、verify_peers、reduce、sink 四处抛错；B 路从外部杀掉；首组超预算|无。每个例子都核：只有一条异常记录，阶段、类型、时刻都在，且不写归约|符合 [C53][C56]|
|静态|static5.py 40eb760b…|nl04、pcl04 两包的 241 侧文件静态与局部检查|—|符合|

## 附录丙　比对回执

- 旧码串行参考 REF_old01_serial_b.json（e1db2fd5…，2,379.1 秒）与新码串行参考 REF_pc02_serial_b.json（52c507b8…，2,020.0 秒）逐组比较：107/107 组相等，归约摘要两边都是 7a5a473b…（全文见 [C15]）。[C14][C15][C36][C37]
- 新码三路全程：A、B、C 三路都退出 0，共 107 组，归约与上面相同。[C15]
- 这些秒数是本机自造数据上的用时，不能拿来推 241 的真实用时。

## 附录丁　工程事项、事故与限度

1. **第五处文件。** projection_bindings.py 第 19 行写死了 cl240_core 的摘要，main.py 的 code() 清单要列入 menu28.c 和 menu28.so，dev35.tar.sha256 和 code.json 也要随之改 [C16][C51]。没有这些改动，入口会拒收。负责人授权的“四处文件”要靠这几处绑定才能生效。
2. **PC 内存事故，18:41。** 我同时开了约 26 个测试进程，把本机提交内存用尽了。
   - 后果一：一条 P2 检查死于 MemoryError。[C33]
   - 后果二：faultC_wait_peers 例子的 B 路在投影阶段出了一次非注入异常，位置在 s5_timing.require。[C32]
   - 这是环境原因。我加记录钩子重跑了该例（faultC_wait_peers_r2），没有再现投影失败；P2 重跑也通过了。[C31]
   - 原记录都保留，汇总回执里也列为事故。
3. **汇总脚本自身的错。** collect5.py 读到空的 P2 文件就崩了。我复制出 collect5b.py，只改输出目录和 P2 文件路径，全套重跑一次。原文件不动。
4. **验收计划的摘要没有在第一次运行前单独登记。** 各检查脚本的摘要以回执所列为准。
5. **限度。** 本机是 Windows，Python 3.9.13、NumPy 2.0.2，数据是自造的。241 那一侧只做了静态检查，没有在 241 实跑，包括 Linux 隔离、平台守卫、真实输入、.so 在 Linux 下加载。启动前的三路空跑会是这些路径在 241 上第一次走通。

## 附录戊　拟用启动（尚未执行，等放行件）

241 只读预检 #10486 的结果：[C20]–[C24][C43]

- 24 核，负载 3.8 到 6.3。内存 125 GiB，可用 107 GiB。
- /home 余 919 G。/mnt/evo 余 66 G，S5 不往那里写。
- GPU0 被别的账户占着（1,363 MiB，94%），S5 不用 GPU。
- a02 仍占一个核，已跑 1 天 09:18:16。我不碰它，也不碰原 S5 目录 /home/thsxw/cl1330_ndp_s5。

每一步都经 ssh_log.py 留记录。PY 是 unitraj_cu128 的解释器，路径见 site_entry.py [C55]。

1. 复查同上；内存可用须不少于 60 GiB。
2. 建根目录 `/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01`（0700）和 `admin/`。把 nl04/code 打包传入 `code/`，核 FILES.json 等于 4ec1182a…。entry5 启动时还会逐文件再核一次。
3. 用 `set -C` 写 grant5.json，然后 chmod 400。字段如下：
   - attempt：E9-S5-125705-p01
   - root：上述根目录
   - package_sha256：4ec1182a…
   - owner_sha256：放行件的 SHA-256
   - lanes：A=[1,4,5,6,7,8,9]，B=[2,10,11,12,13,14,15]，C=[3,16,17,18,19,0]
   - cpus：三个空闲核
   - limit_s：230400；tail_s：7200；factor_permille：1250
   - end_ns：启动时刻加 64 小时
   - worker_bytes：21474836480；eps：1e-6
4. 三路空跑，A、B、C 各一次，不写根目录：
   `nice -n 19 ionice -c3 env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 $PY -I -B code/entry5.py $ROOT $GRANT_SHA $PKG_SHA <路> --dry`
   要求每路都输出 dry=ok，configs 依次为 36、36、35，compiled=true。
5. 正式起三路：
   `nohup setsid nice -n 19 ionice -c3 env CUDA_VISIBLE_DEVICES= $PY -I -B code/outer5.py $ROOT $GRANT_SHA $PKG_SHA <路> </dev/null >/dev/null 2>&1 &`
   每路的外层把退出码、起止时刻、峰值内存和 CPU 秒写进 admin/<路>.exit.json。
6. 读回三个进程号和各路日志首行。之后按约定只读看状态。

- 路数：3 个计算进程，各有 1 个只等待的外层。
- 首组上限：A、B 约 4,987.7 秒，C 约 5,131.0 秒，各减初始化份额。
- 总上限：64 小时。

## 附录己　T1 入口还缺的绑定与 NDPNet T1 估时

**缺的绑定。** T1 入口若也换用这批提速文件，要按这次 S5 的差异同样改这些地方：

- 包清单加入五个文件：cl240_core、menu28.c、menu28.so、draws、reader_r2。menu28.so 用 241 本机所建的那份，按摘要绑定。
- projection_bindings.py 第 19 行 [C51]。
- dev35.tar.sha256 的对应行。
- main.py 的 code() 清单。
- code.json 和授权件里的身份。
- T1 入口自己的固定摘要。
- 另外，s5_source_pins.json 第 45 行仍固定 T1 的 reader_r2 为旧的 1201d3d0；T1 改用 520f92d4 时，这一行也要改。[C49]
- **新增：** 包里必须有 dev35/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md（3c21d155…）。合并的投影读取要用它，DenseTNT T1 就是缺了它才失败的。[C66][C69]

**估时（推断）。** 依据是 DenseTNT T1 的实测 [C25][C26][C27]：历时 14.21 小时，CPU 合计 62.66 核时，平均 4.41 核，峰值内存 21.3 GiB。NDPNet 的 a02 到 19:08 已单核跑了 33.3 小时，还没完 [C24]，所以只有下限：

- 单算策略训练这一段，照 4.41 核计算，至少约 7.5 小时。
- 如果 T1 其余部分按 DenseTNT 整个 T1 的 62.66 核时保守计入，总历时至少约 21.7 小时。
- 准确数字要等 a02 结束才有。

## 附录庚　DenseTNT 汇总导出细节

- **办法。** 沿用 12 月 22 日四组导出那支程序：服务器端 four.py（024a49ef…），收件端 receive.py（32154fe8…）。只换字段清单，成为 sumx2.py（85056621…）和 receive_sum2.py（97ad3e84…），格式另由 validate_sum2.py（bce15945…）核。[C09][C10][C11][C39][C40]
- **读的文件。** 只读 restricted_summary.json、joint.json 和三份 seed.json，共五份。不打开 actions.jsonl、components.npz、私表和标签。服务器端只用标准库，不做前向。
- **取的字段。** 正好是 B 令四条：
  - gates
  - F0-36-weight6 的逐颗与合并各行、delta_mm
  - 三份 seed.json 的 summary 各项和 top_5pct_H_share
  - controls 的 first、K2、K7
  - joint.json 的投影 site；状态不完整时只报状态
- **小格。** 小格抑制原样保留，缺项留空。
- **核对。**
  - F0-29 的 C_eval、N6、S、W1、W2、W4，按三颗加合并共 24 个指纹，对已收主表的 DENSE_FOUR_POINTS24_01.json（2b6e2977…）全精度核对。restricted_summary.json 和 joint.json 各核一遍。[C41]
  - 两视图的 C_eval 逐组比 float.hex。
  - 两份文件里 weight6 各行、gates、delta_mm 要一致。
  - 每颗的身份和回执也要对上。
  - 任何一项不符就只回报字段名，不出数。
- **本机走通。**
  - 自造数据：171 个反例全部拦下，涉及 80 种停止字段。actions.jsonl 放在那里，从未被打开。哨兵值没有漏进任何输出。[C08]
  - 实际调用链：调真实的 receive_once，真实的专属权限，真实落盘，重复调用被锁挡住；只有传输一段在内存里跑。[C07]
- **第一版的错。** 第一版 sumx.py 的行键判断有错，在自造数据的基本例子上就被拦下了。第一版保留不动，换成第二版。
- **资源。** 只用 CPU，单进程，用时 1 秒，没有占用 MTR 和 NDPNet 正在用的卡和进程名额。

**状态导出（20:41）。** 负责人令见 [C61]。

- **程序。** 由 19:06 那支派生：服务器端 statx.py（373f438c…），收件端 receive_stat.py（ede16d0c…），格式核对 validate_stat.py（9562cd64…）。
- **保留的核对。** 主机、目录和文件检查，joint.json 的 24 个 F0-29 指纹，三颗的回执摘要、身份和门，都与 19:06 相同；这些只用来认证文件，不输出。
- **读的文件。** 只读 joint.json 和三份 seed.json，共四份。restricted_summary.json 这次也不读。
- **取的字段。** 只取负责人列的两条：
  - joint 的 status、analysis_status 下三颗的 status 和 category，以及 failure 的 stage 和 category
  - 三颗 projection 的 status、failure 的 stage 和 category，以及 donor_sequence 的 equal 和 draws
- **只放有界的值。** 状态只认 complete、failed；类别和阶段只认产出程序自己的有界标签格式；抽数只认非负整数。其余任何文字或数字都按字段名停下。
- **本机走通。**
  - 自造数据：131 个反例全部拦下，涉及 60 种停止字段。restricted_summary.json、actions.jsonl、components.npz 放在那里，从未被打开。哨兵值没有漏出。[C75]
  - 实际调用链：真实专属权限，真实落盘，重复调用被锁挡住。[C76]
- **实发时机。** 实发前，另一会话正在每隔十几秒用同一套记录编号连发请求，最后一条在 20:38:52。我等它停了两分多钟才发，避免编号相撞。

## 附录辛　文件清单（本机完整路径，SHA-256）

受限的 sumx.json 不列在表里，它的完整摘要见行政核对记录第 4 行 [C54]。

|文件|SHA-256|
|---|---|
|T5\cl1329_keyan11\ndp_s5_port\ORDER_OWNER_NDP_S5_241_20261222.md|b821197412cfd26830277e8df5607dd09b2edb1352ad356f034b5a7db3bba6f5|
|T5\cl1329_keyan11\ndp_s5_port\runs\RECEIPT_PC_BATTERY_f4.txt|07496e54653a67adb1854baf68d5dcf2a0e8a25d1b31f2fa25a2d473561ad4ee|
|T5\cl1329_keyan11\ndp_s5_port\runs\diff\DIFF_old01_nl04.txt|192582950cfee7b13ce277977b53c5b278b05e262197223e4480bfe95d778c1d|
|T5\cl1329_keyan11\ndp_s5_port\nl04\code\FILES.json（241 候选包）[C17]|4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952|
|T5\cl1329_keyan11\ndp_s5_port\pcl04\code\FILES.json（本机测试包）[C57]|ec44d0a7e04bd11dbd2b3635437051a77244b4ba495fa89714c7be4326669048|
|T5\cl1329_keyan11\ndp_s5_port\check\collect5b.py|3f185d1d9755721d819bc89f0a5f0d2cbb67d7fdf74d0e13f6464b0546fb062d|
|T5\cl1329_keyan11\dense_t1_sum\ORDER_OWNER_DENSE_T1_SUM_20261222.md|380f5b6f84e5b4886ea01fe80a52be17ef53c47c573f56801cf138b7fd0ad12e|
|T5\cl1329_keyan11\dense_t1_sum\sumx2.py|850566214bef066563ac633e4ca6b9b74cc87d4a2dd4516e885e2aec5d7c9731|
|T5\cl1329_keyan11\dense_t1_sum\receive_sum2.py|97ad3e84ad7fdffd5cb7d2e27ec45872d9101dd6e427a189473c0153e1579d1d|
|T5\cl1329_keyan11\dense_t1_sum\validate_sum2.py|bce1594538ff16450c22d74a1874e09fcb4071dd7dafbc76b8c556c4054e45d4|
|T5\cl1329_keyan11\dense_t1_sum\go_sum2.py|c726dc0bb6811fbef82d2bc6e7947e6cdd3ab6a4dc0bd0e601130b122d05d3a9|
|T5\cl1329_keyan11\dense_t1_sum\admin_sum2_10485.txt|972aab5cdfdfc2f0964024bbcd3a4dc5312dc2ca06901f60273311a6b380a90f|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10485_10.4.42.241\meta.json|f5d0d24b631219d2628278b5121805d8e7b8decba593b03884d3b331ad43058a|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10486_10.4.42.241\stdout.txt|71fbe949ce4495576e0931dc83db4e6de206fea6f06d4079b6051f6d51466877|
|T5\cl1329_keyan11\status\MTR08C_LOOKS_COPY_20261222_1915.txt|b05eac1733dc5d8cb903788e1f8f701bc4e803cc72c9916bce456b164d44b2c3|

|T5\cl1329_keyan11\dense_t1_sum\ORDER_OWNER_DENSE_T1_STAT_20261222.md|7926a3886a61504f557e5be0b98f35d04b56352253185200b3ec390164ca9135|
|T5\cl1329_keyan11\dense_t1_sum\statx.py|373f438cf35f640dd46a4c0725d291cfa9ac10968ef72ddfb7d99ed619743062|
|T5\cl1329_keyan11\dense_t1_sum\receive_stat.py|ede16d0c6d3ce1dbea09635fd40f1a502705f7871fec61e4cde9157783ab31c4|
|T5\cl1329_keyan11\dense_t1_sum\validate_stat.py|9562cd64effad7e42a24960694376859485be09c54c99e46387a55f9200accbc|
|T5\cl1329_keyan11\dense_t1_sum\go_stat.py|fd596f5093e24267229bc0ec2553e762df4a30392f1dde90add184726fd14798|
|T5\cl1329_keyan11\dense_t1_sum\admin_stat_10505.txt|739a324226a29d2d4957bc012cfb6c0f6d9efc7009529a933ed53012c509ac51|
|T5\cl131_post_seed2_tools\phase_b\ssh_log\10505_10.4.42.241\meta.json|0ef75e7d598b1e58bdb72af9364c79ff544a44d62234c58aa5a914c3635887c8|
|T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-statx-r1\statx.json（只有状态）[C63]|2bfef042020f1ab7395995f6c193331943f0f5e0e6ab35ba601021929e7a2274|

SUPERSEDED-OK REPORT_TOTAL_KEYAN11_20261222.md 本件就是它的第 2 版，引用它只为写明被取代 [C60]

SUPERSEDED-OK P2_pass_b0.log 第一次 P2 运行 18:41 因本机内存耗尽死于 MemoryError，此处作为事故原记录引用；重跑结果见 P2_pass_b0_r2.json [C31]

```claims
C01 | sha | T5\cl1329_keyan11\ndp_s5_port\ORDER_OWNER_NDP_S5_241_20261222.md | b821197412cfd26830277e8df5607dd09b2edb1352ad356f034b5a7db3bba6f5
C02 | sha | T5\cl_mainline_claude_takeover_20261222\NDP_S5_FASTER_PATH_20261222.md | cb3f8133f75ead9cd1cef49862cd018eda27331c5fb5636138d743d0a4a2c68f
C03 | sha | T5\cl1329_keyan11\dense_t1_sum\ORDER_OWNER_DENSE_T1_SUM_20261222.md | 380f5b6f84e5b4886ea01fe80a52be17ef53c47c573f56801cf138b7fd0ad12e
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10485_10.4.42.241\meta.json | f5d0d24b631219d2628278b5121805d8e7b8decba593b03884d3b331ad43058a
C05 | line | T5\cl1329_keyan11\dense_t1_sum\admin_sum2_10485.txt | 14 | contains "RESULT: PASS"
C06 | sha | T5\cl1329_keyan11\dense_t1_sum\admin_sum2_10485.txt | 972aab5cdfdfc2f0964024bbcd3a4dc5312dc2ca06901f60273311a6b380a90f
C07 | line | T5\cl1329_keyan11\dense_t1_sum\chain_sum2_run01.txt | 7 | contains "RESULT: PASS"
C08 | line | T5\cl1329_keyan11\dense_t1_sum\synthetic_sum2_run01.txt | 2 | contains "rejected=171 distinct hold fields=80"
C09 | sha | T5\cl1329_keyan11\dense_t1_sum\sumx2.py | 850566214bef066563ac633e4ca6b9b74cc87d4a2dd4516e885e2aec5d7c9731
C10 | sha | T5\cl1329_keyan11\dense_t1_sum\receive_sum2.py | 97ad3e84ad7fdffd5cb7d2e27ec45872d9101dd6e427a189473c0153e1579d1d
C11 | sha | T5\cl1329_keyan11\dense_t1_sum\validate_sum2.py | bce1594538ff16450c22d74a1874e09fcb4071dd7dafbc76b8c556c4054e45d4
C12 | sha | T5\cl1329_keyan11\ndp_s5_port\runs\RECEIPT_PC_BATTERY_f4.txt | 07496e54653a67adb1854baf68d5dcf2a0e8a25d1b31f2fa25a2d473561ad4ee
C13 | line | T5\cl1329_keyan11\ndp_s5_port\runs\RECEIPT_PC_BATTERY_f4.txt | 26 | contains "checks: 24, as expected: 24"
C14 | line | T5\cl1329_keyan11\ndp_s5_port\runs\f4\checks_r2\P1_ref_old_vs_ref_new.txt | 3 | contains "equal rows: 107"
C15 | line | T5\cl1329_keyan11\ndp_s5_port\runs\f4\checks_r2\P1_ref_old_vs_L3.txt | 4 | contains "7a5a473bfb14ae3379a167cc461226db226c514f41f576c1fea440244ed47294"
C16 | sha | T5\cl1329_keyan11\ndp_s5_port\runs\diff\DIFF_old01_nl04.txt | 192582950cfee7b13ce277977b53c5b278b05e262197223e4480bfe95d778c1d
C17 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\FILES.json | 4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952
C18 | line | T5\cl1329_keyan11\ndp_s5_port\runs\f4\L3\admin\A.log.jsonl | 24 | contains "4987.709162011"
C19 | line | T5\cl1329_keyan11\ndp_s5_port\runs\f4\L3\admin\C.log.jsonl | 24 | contains "5131.034137931"
C20 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10486_10.4.42.241\stdout.txt | 8 | contains "ROOT ABSENT"
C21 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10486_10.4.42.241\stdout.txt | 5 | contains "107"
C22 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10486_10.4.42.241\stdout.txt | 2 | contains "NPROC 24"
C23 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10486_10.4.42.241\stdout.txt | 6 | contains "919G"
C24 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10486_10.4.42.241\stdout.txt | 21 | contains "1-09:18:16"
C25 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10457_10.4.42.241\stdout.txt | 1 | contains "51143879438474"
C26 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10457_10.4.42.241\stdout.txt | 1 | contains "197282.799292"
C27 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10457_10.4.42.241\stdout.txt | 1 | contains "28296.332931"
C28 | line | T5\cl1329_keyan11\status\link139\k11w1222190159_139.out | 4 | contains "COUNT certificate 4213"
C29 | line | T5\cl1329_keyan11\status\link139\k11d002_139.out | 4 | contains "COUNT certificate 4029"
C30 | line | T5\cl1329_keyan11\status\link139\k11w1222190159_139.out | 2 | contains "PARENT 4021607 True"
C31 | sha | T5\cl1329_keyan11\ndp_s5_port\runs\f4\P2_pass_b0_r2.json | 7aa413fff8b56466ac3c0a2aa9bd8bfa866fe4bbb68fb4f67a1bd81ed899a5e7
C32 | sha | T5\cl1329_keyan11\ndp_s5_port\runs\f4\faultC_wait_peers\admin\B.log.jsonl | 8a7383c9e38c588b22f9cf87f0d56850127069b60df1155166b2dedf005bfc40
C33 | sha | T5\cl1329_keyan11\ndp_s5_port\runs\f4\P2_pass_b0.log | 429b91543042bdc2d7c4b96ef1df35590c888514495b8b0129e8798c4115c869
C36 | sha | T5\cl1329_keyan11\ndp_s5_port\runs\REF_old01_serial_b.json | e1db2fd50eab5a179e96427554e26f3b0b401c5370ea5276b0fd449278e0f958
C37 | sha | T5\cl1329_keyan11\ndp_s5_port\runs\REF_pc02_serial_b.json | 52c507b84b1883f7141a976c262b6af18ce7f494a244b954166abe7b6626da2d
C38 | sha | T5\cl1329_keyan11\ndp_s5_port\check\collect5b.py | 3f185d1d9755721d819bc89f0a5f0d2cbb67d7fdf74d0e13f6464b0546fb062d
C39 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\four_pc01\four.py | 024a49efdc6b4673e15ff848066dfedeebc652692f4727950be290efdeec751a
C40 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\four_pc01\receive.py | 32154fe88653e3ad968acad03aaafba6ca7b9ff8008a9e57dbf70f5ff91305d5
C41 | sha | T5\cl_mainline_operations_20261222\records\DENSE_FOUR_POINTS24_01.json | 2b6e2977d6e643e00db2a450920e2a8f3d61c82bb186ba15b28ba32c52871489
C43 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10486_10.4.42.241\stdout.txt | 1 | contains "1363 MiB"
C44 | sha | T5\cl1329_keyan11\ndp_s5_port\pre241_s5_01.sh | 34be63af3c08068ee61c45f1195e95d3d4e7805948d2724d26132fbfc97a4a31
C45 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10486_10.4.42.241\stdout.txt | 71fbe949ce4495576e0931dc83db4e6de206fea6f06d4079b6051f6d51466877
C47 | line | T5\cl1329_keyan11\status\link139\k11m1222184755_139.out | 4 | contains "COUNT certificate 4176"
C48 | line | T5\cl1329_keyan11\ndp_s5_port\runs\f4\P2_force_b4.json | 5 | contains "696648"
C49 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\s5_source_pins.json | 45 | contains "1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb7"
C50 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 175 | contains "Gc = Q.corr_gain(E, Etil)"
C51 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_bindings.py | 19 | contains "beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138"
C52 | line | T5\cl1329_keyan11\ndp_s5_port\runs\f4\checks_r2\P3_L3.json | 21 | contains "bucket 7 missing"
C53 | line | T5\cl1329_keyan11\ndp_s5_port\runs\RECEIPT_PC_BATTERY_f4.txt | 11 | contains "error injected at seed in lane B"
C54 | line | T5\cl1329_keyan11\dense_t1_sum\admin_sum2_10485.txt | 4 | contains "544b6fcdca9b795c55a4774957fe2a7fb38463d6dcbfefe7ab44a3579a2f7a67"
C55 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\site_entry.py | 9 | contains "unitraj_cu128/bin/python"
C56 | line | T5\cl1329_keyan11\ndp_s5_port\runs\RECEIPT_PC_BATTERY_f4.txt | 22 | contains "lane B killed from outside"
C57 | sha | T5\cl1329_keyan11\ndp_s5_port\pcl04\code\FILES.json | ec44d0a7e04bd11dbd2b3635437051a77244b4ba495fa89714c7be4326669048
C60 | sha | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261222.md | dda2505da2df47ad67c4aaf5ecdd84df86e2d210bc6dce2ee0d219f77450107b
C61 | sha | T5\cl1329_keyan11\dense_t1_sum\ORDER_OWNER_DENSE_T1_STAT_20261222.md | 7926a3886a61504f557e5be0b98f35d04b56352253185200b3ec390164ca9135
C62 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10505_10.4.42.241\meta.json | 0ef75e7d598b1e58bdb72af9364c79ff544a44d62234c58aa5a914c3635887c8
C63 | sha | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-statx-r1\statx.json | 2bfef042020f1ab7395995f6c193331943f0f5e0e6ab35ba601021929e7a2274
C64 | line | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-statx-r1\statx.json | 1 | contains "unexpected_FileNotFoundError"
C77 | line | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-statx-r1\statx.json | 1 | contains "117160"
C65 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 150 | contains "category=PS.category_of(exc)))"
C66 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_bindings.py | 9 | contains "governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md"
C67 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_sign_joint.py | 35 | contains "check_sha(path, PB.DOCS['addendum'][1], 'projection-sign addendum')"
C68 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 138 | contains "words = PJ.wording()"
C69 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\FILES.json | c1a7f7cf6b420a92119493af257aa0a949d09959864068a48f62873d5f859fd5
C70 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\event30\permit.json | 1 | contains "c1a7f7cf6b420a92119493af257aa0a949d09959864068a48f62873d5f859fd5"
C71 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C72 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\FILES.json | 1 | contains "dev35/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md"
C73 | line | T5\cl1329_keyan11\dense_t1_sum\admin_stat_10505.txt | 14 | contains "RESULT: PASS"
C74 | line | T5\cl1329_keyan11\status\link139\k11w1222200201_139.out | 4 | contains "COUNT certificate 4342"
C75 | line | T5\cl1329_keyan11\dense_t1_sum\synthetic_stat_run01.txt | 2 | contains "rejected=131 distinct hold fields=60"
C76 | line | T5\cl1329_keyan11\dense_t1_sum\chain_stat_run01.txt | 7 | contains "RESULT: PASS"
N01 | nocode | test -e 是提请批准的一条只读命令，尚未执行，本句不断言任何代码行为
```
