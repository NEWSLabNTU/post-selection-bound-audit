# NDPNet T1 首读放行件（定稿）

Tier 3 - 若有错，T1 的一次性真值读取可能在花掉之后失败，或读完才发现缺一项；起跑之前都能改正 [N01]。
Action: truth-read

科研（11），Claude Code，写于 2026-12-24 16:26，台北时间。照负责人 12-24 首读批示 [C142] 和统筹 12-24 起跑前六件第 5 条 [C143]。**负责人已批首读：一次，三颗，不重试；含 S5 正控那一句限定例外** [C142][C144]。本稿填齐〔批〕各格；起跑还要过统筹第 6 件：正式空跑一次，再只读核 MTR 各进程不在这 8 个核上 [C145]。本稿取代定稿候选 02（RELEASE_NDP_T1_FINAL02_20261224.md，见 [C146]）；定稿候选 02 是照统筹 12-24 验收第 1、2 条 [C84][C85] 和安排第 1–3 条 [C109] 出的，取代过定稿候选 01（见 [C110]）和草稿 01（见 [C86]）。比定稿候选 02 多了：〔批〕四格（最晚起跑时间、clearance、首读批示、起止时间）；第五节写进统筹 16:07 起跑前六件的结果；第六节加四条（dev35.tar.sha256 怎么核、S5 构造没做过泄漏复核、K6_pass 这个名字、跨家族复核各条的去向）。

## 一　放行的是什么

- NDPNet T1 首读，一次，不重试 [C02]。尝试号 `NDPNet-CL1330-T1-a01`，目录 `/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01`，主机 241 [C03][C04]。12-24 11:48 第 10a 步、16:18 第 2e 步检查结束时，这个目录都不存在 [C87][C147]。
- 三颗依次 20261006、20261007、20261008；第一颗的 reserve 记录写下，这一颗就算用过 [C05]。
- 解释器 `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`，摘要 181f1035… [C06]。不换 Torch、NumPy、解释器或数值构建。

## 二　钉住的文件

| 件 | SHA-256 | 依据 |
|---|---|---|
| p01 读本包清单 FILES.json | 4ec1182a… | [C07] |
| T1 工具包 kit05 的清单 FILES.json（会话里的 kit_sha256） | ad788ba1… | [C08] |
| kit05 打包件 t1.tgz | ae411dcf… | [C09] |
| 入口 entry37.py（先封从这里进） | 280a2cce… | [C10] |
| 先封 seal37.py | c96bcfd6… | [C11] |
| 原端 t1_run.py（r7，FORMAL_BYTES 已写 32 GiB） | f7dc4997… | [C12] |
| 原端 t1_site.py、t1_outer.py、t1_prog36.py | 5e1ee5e0…、6606e5bc…、2b5e553a… | [C13][C14][C15] |
| 逐窗的量 win35.py、终点误差 fde33.py、出手标志 flags31.py、收件 accept30.py | b400a7d5…、cb929328…、4e81e2c8…、dceb6085… | [C16][C17][C18][C19] |
| 判读 t1_judge_r2.py | 14dc5f63… | [C20] |
| 导出程序 ndpx3.py（原样，不改） | 0a90b843… | [C21] |
| 终点误差登记页（负责人 12-23 11:33 已签） | 69467957… | [C22] |
| S5 投影回执 S5_PROJECTION.json（起跑时原样放进 launch/） | 25ddde0a… | [C88] |

工具包里其余各件（bind_pc、env_link_pc、training30 和三份 records）照 kit05 清单，不另列 [C08]。kit05 与 r07 用的 kit04 只差三件：entry37 替 entry36，seal37 替 seal36，t1_run r7 替 r6；原因是 r07 在 241 上三颗的先封都被 seal36 拒掉（见第六节第 2 条）。统筹 12-24 已批准这一换 [C77]。

## 三　运行设置（负责人签）

| 项 | 值 | 代码 | 依据 |
|---|---|---|---|
| 读本的拟合内存上限 | 34,359,738,368 字节（32 GiB） | t1_run.py 66、170 行 [C23][C24] | 补充三第一节第 1 条 [C25] |
| 策略训练线程 | 8 | t1_run.py 68 行 [C26] | 补充一第二节第 1 条 [C27] |
| 核 | 写死 r07 用过的 8 个：[8, 11, 15, 16, 17, 18, 21, 22]（不含 0、1、3） | t1_run.py 65、166 行 [C28][C29] | 统筹 12-24 批复第 2 条 [C68]；r07 [C59] |
| 策略步数、计时步数 | 正式：null、0 | t1_run.py 170 行 [C24] | 计时只在演练里 |
| 主表两次拟合 | 单线程（BLAS 环境变量 1，torch 线程 1） | t1_run.py 262–263 行 [C30] | 照 S5 |
| 先封 | 每颗策略训练之前写 `restricted/early_seal/<颗>/` 五个文件并比对；写之前查不含坐标和逐帧误差，只有每行的物体编号列表 `slots`、`outside` 全是整数时放过 | seal37.py 17、46、123、136 行 [C31][C61][C63][C32] | 补充二、补充三 |
| 最晚起跑时间（会话 end_ns） | 1798171200000000000，即 2026-12-25 12:00:00 台北时间（04:00:00 UTC）的纳秒数；过了这个时刻，原端在会话检查就停，不起跑 | t1_run.py 176 行 [C33] | 负责人首读批示 [C148] |

**核清单为什么写死。** 环境记录里写着这 8 个核的编号 [C34]，数值清单把环境记录的摘要收进去 [C35]，正式会话的数值清单摘要必须等于当场算出来的值，不等就停 [C36]；数值清单的复核要钉住这个摘要 [C37]。所以换一组核，数值清单摘要就变，复核也得重做。统筹 12-24 批定：写死 r07 用过的 8 个核和它在 241 上算出的数值清单摘要 aad37f41… [C68][C59][C60]。

**kit05 下这组核的摘要已实测。** 12-24 11:46 在 241 上用演练号 r10、kit05、32 GiB、写死的这 8 个核只空跑一次，退出码 0，打印的数值清单摘要等于 aad37f41… [C89][C90][C91]。环境记录里没有模式一项 [C92]，所以正式模式算出的也应是它；正式起跑前的 --dry 再算一次，不同就停（第五节第 2 条）。

## 四　会话里的外部字段

| 字段 | 填什么 | 类 |
|---|---|---|
| positive_control | `25ddde0ac7de052a4a004077337cd9fbbb50a3da6b76d7016185798fc2f86471`：S5 投影回执文件的摘要 [C88][C106]（代码里当作 k6_receipt 用 [C38]，见下面的说明） | 〔S5〕已填 |
| projection.closed | `736dfa05751b06dec976f6c88384154369c749bed7c64fab1853f517a23b19e2`：S5 收货记录 #11449 的输出摘要 [C93][C107] | 〔S5〕已填 |
| projection.restricted | `ac384d0f8e68f6bbb7967d5a69d80fcbb456c1e8a99b4f6e44a2970a31073c27`：S5 的 E9.json 摘要 [C94][C108] | 〔S5〕已填 |
| launch/S5_PROJECTION.json | 本机受限目录那一份原样放进正式根 launch/：18,890 字节、一行，107 行、24 个事件，两个摘要与上两行相同，本机已核 [C88][C95][C39][C40][C41] | 〔S5〕已填 |
| source | `4fc43facd86ccaf254f996ba5ca559e2b838c9a11869507079736939150c954c`：来源启用记录 SOURCE_NDP_T1_20261224.md [C111][C112]；DenseTNT T1 这一格填的也是它的启用记录 [C42] | 〔锁〕已填 |
| fixed_decision_sha256 | `5c130ccefe86a9d27f23c82d064d4850509aad7b59de1a89b4ea0c07e845b393`：固定决定记录 FIXED_DECISION_NDP_T1_20261224.md [C113][C114]；代码要这一格 [C43] | 〔锁〕已填 |
| inventory_review_sha256 | `9212ea3e8c0f77c2c6cc3ca848681dc06d7cbe4f40fe7abface1bbaaf9cde860`：数值清单复核 INVENTORY_REVIEW_NDP_T1_20261224.md [C115][C116]；它钉的是 aad37f41…，等于下一行 [C117][C37] | 〔锁〕已填 |
| numeric_inventory_sha256 | aad37f41…（全长见 C60；r07 算出，r10 在 kit05 下复算相同；统筹 12-24 批定）[C60][C68][C89] | 已定（随核清单） |
| clearance | `440c056d9ba155eab8ed8e4a4e55ec84c9fd8b535593561846a7b37df51bb915`：负责人首读批示原文记录 CLEARANCE_OWNER_NDP_T1_FIRST_READ_20261224.md [C149]，三行与收到的原文逐字相同 [C142][C144][C148]；DenseTNT T1 填的是负责人的裁定 [C42] | 〔批〕已填 |
| release_sha256 | 本放行件（定稿，过闸填好时间之后）的摘要，写进会话；原端核 launch/RELEASE.md 是不是这一份 [C44] | 起跑脚本带上 |

**〔锁〕三格怎么填的。** 照统筹安排第 1 条 [C109]：脚本 fill_locks_01.py 从签字记录的声明块读出三个摘要，不手抄；三个都等于 cl_mainline_ndp_lock_20261224 下那三份文件的实际摘要；说明里写的三个摘要也相同；数值清单复核钉的是 aad37f41…，等于 r10 空跑算出的那个；结果 PASS [C118][C119]。签字记录、说明本身的摘要也核过 [C120][C121]。

**正控这一格为什么填投影回执。** 代码对这一格只核 64 位十六进制的格式，并核 proof 里的 k6_receipt 与它相等；而 proof 里的值就是从这一格取的 [C96][C38][C97][C98]。所以填什么由记录的含义定，代码不分。DenseTNT T1 填的是它的 K6 验收件的摘要 [C99][C100]。NDPNet 的正控是 S5；统筹 12-24 验收的是 S5 收货，内容核在验收之后由 receipt_p01 做，结果就是这份投影回执 [C84]。我填投影回执，因为它是 T1 真正读进去的那份文件；统筹若要照 DenseTNT 填验收件的摘要，改这一格即可，不影响别的格。

正式会话里这些字段都不得是演练用的假值，absent 和 fake 都必须是空表 [C45]。读本自己在花费前再核 source、clearance、positive_control 三格的格式 [C46]。

## 五　起跑

1. 起跑条件（统筹 12-24 批复第 3 条）：S5 已收货并经统筹验收；MTR 已让出这 8 个核；内存和磁盘够 [C71]。不再要求这 8 个核都空闲 [C71]。内存和磁盘照守候用的门槛：起跑前读 /home 剩余空间和可用内存，低于 20 GiB、40 GiB 就等 [C47]。“MTR 已让出”我起跑前只读核一次：MTR 各进程允许用的核（/proc 里的 Cpus_allowed_list）与这 8 个核没有交集；这是我提的核法，统筹已照办 [C101]。S5 收货已经统筹验收 [C84]。统筹 16:07 第 6 条要求正式空跑之后再只读核一次 [C145]。241 上 MTR WOMD 首读可能同时跑，用 9、10、12、13、14、19、20、23 号核，与这 8 个核没有交集，统筹写明不用避让 [C122]。
2. 只空跑一次（--dry，用正式会话，日志不写一个字，不花费）：正式模式下算出的数值清单摘要与会话里写的 aad37f41… 不同，t1_run 当场停，退出不为 0 [C36][C68]；空跑那一行还打印核清单、算出的摘要、已编译、9 个训练文件、10 个绑定输入 [C48]，都须与本放行件相同，不同就停，不起正式。这一次空跑也是正式分支（正式号、放行件摘要、正式外部字段、S5 投影回执、数值清单比对）在 241 上的第一次实跑 [C102]。
3. 负责人已批首读（第七节）[C142]；须在 2026-12-25 12:00（台北时间）前起跑，过时未起跑重新请批 [C148]。由外层启动方 t1_outer.py 起 [C175]，只起一次，不重试 [C49]。原来的条件“首读仍要负责人批”见 [C71]。
4. 跑完：在 241 上跑 t1_judge_r2，只出状态行；用 ndpx3 导出；访问日志照登记补记。
5. 时长：演练里计时项外推的总时长受负载影响太大，不作依据；参考值是 DenseTNT 实测 14.2 小时；不再加测；正式跑起来后，按第一颗已完成的拟合推算 [C72]。
6. 第 10a 步（正式真值来源的计划）：**已在 241 上走全**。11:48 用 kit05 原样的代码、真实名册和缓存走过，12 个必须不通过的改动都停在预定那一行 [C103]；那次定位文件换成了替身 [C105]，所以当时只剩 t1_site.py 165、181–185 行没走过 [C104]。14:12 第 2b 步补上：kit05 原样的 plan 打开真实的定位文件、名册、缓存，5,858 窗，顺序和折号摘要与配置相同，包外只开这三份，场景根下 0 次，两个必须不通过的改动停在预定那一行 [C123][C124]。详见走查表定稿候选 02 第 10a 行。
7. 花费之后、NDPNet 没走过的两步：逐窗读场景、全步数 8 线程的策略训练。都只有 DenseTNT 的旁证（同一份代码、同一解释器、同一批场景）；详见走查表定稿第 16、19 行。跨家族复核另找出几处花费之后才会出错的分支（走查表定稿第 14b、22b、24、25b 行和第二节）；统筹 15:20 定了不改正式程序，照披露和读后规则办 [C150]；正式程序一字未改。
8. 起跑前三件（统筹安排第 2 条）都做了、都相符：2a 摘要比对，不同的列在第六节第 8 条；2b 见上面第 6 条；2c 在 r08 受限件里数四栏逐窗的量，三颗的正式件和先封件都是各 3,247 行有值、2,611 行为空，与有无替换菜单一一对应，不合 0 行 [C125]。
9. 起跑前六件（统筹 16:07）[C151]：
   - 第 1 件：正式空跑在 t1_run.py 352 行就返回，走不到 M bind [C152]；包外两步都通过：82 行的条件在 5,858 窗上逐窗核过，三个必须不通过的改动都被拒 [C153][C154]；真的 M bind 用正式配置走完正式分支，用时 271.3 秒 [C155][C156]。
   - 第 2 件：走查表定稿第 61 行、第 25b 行已照改 [C157][C173][C159]。
   - 第 3 件：答话见第六节第 10 条。
   - 第 4 件：资格回执已核，窗数 5,858（241 记录 #11465）[C158]，写进走查表定稿第 17 行和第四节第 8 条 [C159]。
   - 第 5 件：本稿和走查表、证据清单的定稿 [C159][C160]。
   - 第 6 件：起跑前的两段脚本做，结果写进起跑报告。

## 六　要披露的

1. 策略训练 8 个线程，与 DenseTNT T1 相同；S5 正控是 1 个线程 [C50][C51]。只影响策略对照，不影响主表。
2. 先封：每颗在策略训练之前把本颗三件写一份到 early_seal 下，并与正式写出的比对。r07 上三颗的先封都被我自己的 seal36 拒掉（每行的物体编号列表恰好 30 个，被当成了坐标），正式写出不受影响，六个文件与 r03 逐字节相同 [C65][C66]；改成 seal37 后在 r08 上重验：三颗都在策略训练之前封上，比对都相同 [C78][C79]，先封件里查不到坐标和逐帧误差 [C80]。导出程序取回的东西里没有先封件，塞进一件都被拒 [C81][C82]。
3. 内存上限 32 GiB；带先封整链在 241 上的总峰值：r07 为 16,586,728 KiB，但那次先封没写出 [C67]；r08 为 16,577,036 KiB，先封写了盘 [C83]；底是 22,372,084 KiB [C52]。
4. 终点误差五项照已签的登记页算；W4_FDE、W2_FDE 只算主先验视图 F0-29 [C22][C53]。
5. 输入里的 speed 是第 20 帧的速度；读后按窗号补这一列 [C54]。
6. 坐标：增补要求各站的放行件确认用的是目标在预测时刻的朝向对齐坐标系 [C55]。NDPNet 走 sqlite 这一路 [C58]，读本把每个动作的轨迹减去目标原点、再乘以按目标朝向建的旋转矩阵 [C56][C57]，本放行件据此确认。
7. 正控一格填的是 S5 投影回执的摘要，不是验收件的摘要；理由见第四节。
8. 与 DenseTNT 受托验收点名的 8 个文件比对摘要（第 2a 步）[C126]。NDPNet 读本包就是 S5 的代码（同一份清单 4ec1182a… [C07]），其中有同名文件的 4 个，3 个与 DenseTNT 不同：
   - cl298_core.py：两边不同 [C127]。只差两处：拟合内存上限的默认值，NDPNet 12、DenseTNT 32；读不到常驻内存时，DenseTNT 停，NDPNet 跳过这一次检查 [C128][C129][C130]。正式运行里这个默认值由 t1_run 改成会话里的 32 GiB [C131]，所以真正不同的只有读不到常驻内存那一支。
   - reader_r2.py：NDPNet 与 DenseTNT T1 那份相同，与 DenseTNT K6 a03 那份不同 [C132]；差的是 T1 才有的连续存储快路 [C133]；受托验收写明复核过两版的差异 [C134]。
   - fixed19.py：NDPNet 的那份只有 11 行（两个核对函数），与 DenseTNT K6 那份的前 11 行相同；验收点名的 67–90 行在 NDPNet 里没有 [C135]。
   - cl245_core.py 三份相同 [C136]；main_candidate_CL1318、capture19、refit19、targets19 在 NDPNet 里没有同名文件 [C137]。
   - 附：DenseTNT T1 代码与 NDPNet 包同一相对路径的文件 52 个，48 个相同，4 个不同：cl298_core.py、r9_input.py、train_refs.json、dev35.tar.sha256 [C138]。
9. 首读批示里要有例外那一句：S5 正控照登记口径没有通过，负责人已同意这一次首读的限定例外，说明写明例外要写进首读批示，统筹来请 [C139][C140][C141]。批示第二行就是这一句 [C144]。
10. dev35.tar.sha256（统筹第 3 条，主线总表 2a 问的一句）[C161]：读它的是 main.py 33 行，把每一行读成“文件名到摘要”的表 [C162]（我在 p01 包和 kit05 的 .py 里搜过，别处没有读它的）；36 行对 34 行点名的各件逐个比摘要 [C163]；首行整包 dev35.tar 那一行也在表里，但没有哪一行去查它，所以只按逐文件摘要核。NDPNet 那份里 cl298_core.py 一行的摘要与包里的文件相同（a197e7db…）[C164][C165]；这一核在 version() 里每次都走，r10 空跑也过了 [C89]。
11. S5 的构造没做过泄漏复核：DenseTNT 那次复核“未发现泄漏阻断”的结论管不到 S5 自己的构造程序；解读正控时要写明 [C166]。
12. main.py 373 行的阶段名叫 K6_pass [C167]；原端对这一项只核对象身份和阶段名（t1_site.py 288 行）[C176]，不看正控的结果；对外不能据这个名字写成“已过门” [C168]。
13. 跨家族复核 16 条的去向（主线总表分的类）：读数口径上要写的，第 01、04、11、09 条 [C169]；只在发生时才写的运行事故，第 02、03、16 条 [C170]；收货时核的，第 06、07、13、14 条 [C171]；第 10、12 条不成立，第 15 条已改，第 08 条只影响补充列 [C174]。第 01 条读后报实际跳过的窗数，NDPNet 预计跳过 0 窗 [C172]。FDE 读后规则加了分支：缺记录的那一颗在主 joint 里本来没过门槛时，FDE 合并值先不读，报主线总表判 [C173]。

## 七　负责人

- 首读批示：负责人 2026-12-24 批，本会话 16:07:08 收到；原文三行见 CLEARANCE_OWNER_NDP_T1_FIRST_READ_20261224.md [C149]；第一行“批准 NDPNet WOMD T1 首读，一次，三颗，不重试。”[C142]；第二行就是例外那一句 [C144]。
- 起止时间：自发出时起生效；须在 2026-12-25 12:00（台北时间）前起跑；过时未起跑，重新请批 [C148]。

```claims
C02 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 363 | contains "No retries."
C03 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 62 | contains "FORMAL = re.compile(r'NDPNet-CL1330-T1-a[0-9]{2}')"
C04 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 143 | contains "root = HOME / ('cl1330_ndp_t1_' + att)"
C05 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 13 | contains "that mark dies with the process and is never a record."
C06 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 60 | contains "PY_SHA = '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'"
C07 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 64 | contains "P01 = '4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952'"
C08 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\FILES.json | ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6
C09 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1.tgz | ae411dcf1cb14fd26d13a003be674733e6b5f04f33efb26c3205e3c36b3d4294
C10 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 280a2ccec76f71aad25d3ca86fccba68759261c29819193a5221246d283f3ce1
C11 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | c96bcfd6f0475c7cdc9a0cd0db8c1addd3d49eb55955de2ee3166659150ce01a
C12 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | f7dc4997500222aeab05f7dd12fa00f9a0d4e3e4b4fac815f02d54ae7e462806
C13 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 5e1ee5e0fc25201fdeb60917b8c156e11014ab1186b57c624ff1f51522390b0b
C14 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 6606e5bc1412be38597699aca1f451be346485fd6963727d6aadafe546572602
C15 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_prog36.py | 2b5e553a99077ea0d06ee38bd4ad30a385eb9942e932782a3a8aa6aaf737c1f1
C16 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | b400a7d51a23ca9b94b06b5f7efb0d1962d2e2a758c47e3b9778649d13673356
C17 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\fde33.py | cb9293281c3e3270f6d00cdaeaa3485ae65e76924a0f78d9f3d36fa54a18a1a4
C18 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\flags31.py | 4e81e2c8d75bafb70e73661377b347e3d754111d1e32b509156ec930abaea2bc
C19 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\accept30.py | dceb60852eff04090313f82cbc21ce4b03e1e8c0246a77d2e8f2f115f630f65d
C20 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_judge_r2.py | 14dc5f634e53f464cdd05e38d68cbe7e2ecf16f62f01afe5d9780a0f0d639484
C21 | sha | T5\cl1329_keyan11\ndp_t1\r4\export\ndpx3.py | 0a90b8439bfdb07ea6f4aeaff4413654319e65f8262d4a8b0a758f5b7960b84f
C22 | line | T5\cl1329_keyan11\ORDER_OWNER_FDE_REG_SIGNED_20261223.md | 5 | contains "69467957e9a2f6f94063384e8cbda8bc203d3ee906207cff0cbde4263a3c71c4"
C23 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 66 | contains "FORMAL_BYTES = 34359738368"
C24 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 170 | contains "need(s['worker_bytes'] == FORMAL_BYTES and s['policy_steps'] is None and s['timing_steps'] == 0,"
C25 | line | T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md | 12 | contains "内存上限定 32 GiB（34,359,738,368 字节）"
C26 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 68 | contains "POLICY_THREADS = 8"
C27 | line | T5\cl1338_ndp_t1_prep\SUPP01_NDP_T1_RUNTIME_20261223.md | 22 | contains "策略训练改回代码默认的 8 个线程"
C28 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 65 | contains "S5_CPUS = (0, 1, 3)"
C29 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 166 | contains "and c == sorted(set(c)) and not set(c) & set(S5_CPUS), 'cpus')"
C30 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 262 | contains "torch.set_num_threads(1)"
C31 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 17 | contains "(the three files' digests and the stage 'before policy training');"
C32 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 136 | contains "stage='before policy training', files=files"
C33 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 176 | contains "need(type(s['end_ns']) is int and s['end_ns'] > time.time_ns(), 'end')"
C34 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 305 | contains "cpus=s['cpus'], kernel_memory_bytes=s['worker_bytes'], device='cpu')"
C35 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 311 | contains "record_sha256=sha(envbytes)"
C36 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 314 | contains "need(sha(inv) == s['numeric_inventory_sha256'], 'numeric inventory')"
C37 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\env_link_pc.py | 4 | contains "The official review must bind the completed inventory hash."
C38 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 324 | contains "k6_receipt=links['positive_control']"
C39 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 72 | contains "PROJECTION = ('closed', 'restricted')"
C40 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 335 | contains "'S5 receipt')"
C41 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\bind_pc.py | 103 | contains "need(len(projection['rows'])==107 and len(projection['events'])==24,'scope')"
C42 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\pair24.py | 137 | contains "source=ACTIVE_T1,clearance=approval['ruling']"
C43 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\env_link_pc.py | 73 | contains "need_keys = ('fixed_decision_sha256','numeric_inventory_sha256','inventory_review_sha256')"
C44 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 233 | contains "need(sha((root / 'launch/RELEASE.md').read_bytes()) == s['release_sha256'], 'release file')"
C45 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 149 | contains "need(s['absent'] == [] and s['fake'] == [], 'formal: nothing absent, nothing fake')"
C46 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 110 | contains "for k in ("source","clearance","positive_control"):"
C47 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\sup_t1s8_01.sh | 85 | contains "MemAvailable"
C48 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 353 | contains "line = dict(dry='ok', attempt=s['attempt'], mode=s['mode'], cpus=s['cpus'], pin=pin, numeric_inventory=sha(inv),"
C49 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 20 | contains "p = subprocess.Popen([sys.executable, '-I', '-B', str(root / 't1/t1_run.py'), session, digest],"
C50 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 26 | contains "DenseTNT T1 的策略训练用的是代码默认值，读本里默认是 8"
C51 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 22 | contains "S5 在进程里设成 1"
C52 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10457_10.4.42.241\stdout.txt | 1 | contains "22372084"
C53 | line | T5\cl1329_keyan11\ORDER_OWNER_FDE_REG_SIGNED_20261223.md | 6 | contains "W4_FDE、W2_FDE 只算主先验视图 F0-29"
C54 | line | T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md | 16 | contains "输入里的 `speed` 就是第 20 帧的速度"
C55 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 66 | contains "Each site's release record confirms this."
C56 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 205 | contains "(p-o)@rot"
C57 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 99 | contains "angle = meta["heading"] if model.adapter == "sqlite" else 0."
C58 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 33 | contains ""NDPNet": Model(31,"sqlite",6,"S5",("geometry","sigmoid"),True)}"
C59 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_admin_01_call01.txt | 13 | contains "F cpus [8, 11, 15, 16, 17, 18, 21, 22]"
C60 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s7_admin_01_call01.txt | 44 | contains "aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880"
C61 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 46 | contains "ID_FIELDS = ('slots', 'outside')"
C63 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 123 | contains "if not (all(clean_row(s) for s in scenes) and clean(rest)"
C65 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\seal_why_01_call01.txt | 2 | contains "SEAL 20261006 seal ValueError \| truth coordinates or per-frame errors in an item"
C66 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s7_01_call01.txt | 19 | contains "ROW E2 PASS"
C67 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s7_01_call01.txt | 27 | contains "maxrss_kib 16586728 limit_kib 22372084"
C68 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 5 | contains "放行件写死 r07 的 8 个核（8、11、15、16、17、18、21、22）和清单摘要 aad37f41…。正式起跑前的 --dry 必须算出同一个摘要，不同就停。"
C71 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 6 | contains "起跑条件改成：S5 已收货并经我验收，MTR 已让出这 8 个核，内存和磁盘够。不再要求 8 个核都空闲。首读仍要负责人批。"
C72 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 7 | contains "写明这个算法受负载影响太大，参考值是 DenseTNT 实测 14.2 小时。不用再加测；正式跑起来后，按第一颗已完成的拟合推算。"
C77 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 4 | contains "seal36/entry36 换成 seal37/entry37、kit05，批准，写进报告的偏离一节。"
C78 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 14 | contains "ROW E1 PASS"
C79 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 9 | contains "s_before_first_policy_start 65.3"
C80 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 51 | contains "ROW E7 PASS"
C81 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 27 | contains "E4 rc 0 opened_files 10 names ['journal/primary', 'restricted/20261006/seed.json'"
C82 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 32 | contains "ROW E4 PASS"
C83 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 33 | contains "E5 exit_rc 0 maxrss_kib 16577036 limit_kib 22372084"
C84 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 4 | contains "照你 12-22 的计划用 receipt_p01.py 核 S5 内容，出投影回执，填放行件〔S5〕三格。"
C85 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 5 | contains "走查表、证据清单、放行件各出定稿候选（新文件）：并进 r10 实测和 10a 的结果"
C86 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_DRAFT01_20261224.md | 59c5b9f7dd3e3772f65c7eebf2a824676bde91d59b26816de0520fa35f01635e
C87 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 30 | contains "AFTER real_root=ABSENT restricted=ABSENT journal=0 admin=0"
C88 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 2 | contains "S5_PROJECTION.json bytes 18890 sha256 25ddde0ac7de052a4a004077337cd9fbbb50a3da6b76d7016185798fc2f86471 lines 1"
C89 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 13 | contains "INVENTORY_MATCH yes aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880"
C90 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 9 | contains "11:46:13 DRY rc=0 seconds=2"
C91 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 8 | contains ""cpus": [8, 11, 15, 16, 17, 18, 21, 22]"
C92 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 302 | contains "envdoc = dict(host='241', python=sys.version.split()[0], numpy=np.__version__, torch=torch.__version__,"
C93 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 1 | contains "record 11449 closed 736dfa05751b06dec976f6c88384154369c749bed7c64fab1853f517a23b19e2"
C94 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 1 | contains "restricted ac384d0f8e68f6bbb7967d5a69d80fcbb456c1e8a99b4f6e44a2970a31073c27"
C95 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 4 | contains "T1_FIELDS match=True rows_107=True events_24=True closed=True restricted=True flags_false=True hex=True"
C96 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 111 | contains "need(re.fullmatch("[0-9a-f]{64}",cfg[k]) is not None,k)"
C97 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\bind_pc.py | 108 | contains "need(evidence['k6_receipt']==cfg['positive_control'] and evidence['method']=='S5','independent acceptance')"
C98 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\adapter_r3.py | 24 | contains "need(digest(e['k6_receipt'])==config['positive_control'])"
C99 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\pair24.py | 138 | contains "positive_control=approval['accepted_K6']"
C100 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\worker24.py | 125 | contains "need(sha(k6)==u['accepted_K6'] and sha(private)==u['T1_private'] and k6 and private)"
C101 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_DRY_10A_20261224.md | 4 | contains "MTR 已让出"
C102 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 5 | contains "A real run is started only by <root>/t1/t1_outer.py.  --dry runs every step before the journal (platform, session,"
C103 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 29 | contains "CHK10A_RESULT PASS base True mustfail 12 of 12 dense True deny_opened 0 standin_calls 13"
C104 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 5 | contains "写明 10a 只剩 t1_site.py 165、181–185 行没走过"
C105 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\chk10a_01.py | 5 | contains "t1_site's module-level bound_bytes is wrapped so that the locator file is never opened"
C106 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\restricted_pc\S5_PROJECTION.json | 25ddde0ac7de052a4a004077337cd9fbbb50a3da6b76d7016185798fc2f86471
C107 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\11449_10.4.42.241\stdout.txt | 736dfa05751b06dec976f6c88384154369c749bed7c64fab1853f517a23b19e2
C108 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\restricted_pc\E9.json | ac384d0f8e68f6bbb7967d5a69d80fcbb456c1e8a99b4f6e44a2970a31073c27
C109 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md | 7 | contains "三个摘要用脚本从签字记录"
C110 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_FINAL01_20261224.md | 9740b590b08882e5aa02f41c59fc60420fbcd405a08ff8dbb5a8f125d54657df
C111 | sha | T5\cl_mainline_ndp_lock_20261224\SOURCE_NDP_T1_20261224.md | 4fc43facd86ccaf254f996ba5ca559e2b838c9a11869507079736939150c954c
C112 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\LOCKS_01.txt | 21 | contains "CELL source 4fc43facd86ccaf254f996ba5ca559e2b838c9a11869507079736939150c954c"
C113 | sha | T5\cl_mainline_ndp_lock_20261224\FIXED_DECISION_NDP_T1_20261224.md | 5c130ccefe86a9d27f23c82d064d4850509aad7b59de1a89b4ea0c07e845b393
C114 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\LOCKS_01.txt | 22 | contains "CELL fixed_decision_sha256 5c130ccefe86a9d27f23c82d064d4850509aad7b59de1a89b4ea0c07e845b393"
C115 | sha | T5\cl_mainline_ndp_lock_20261224\INVENTORY_REVIEW_NDP_T1_20261224.md | 9212ea3e8c0f77c2c6cc3ca848681dc06d7cbe4f40fe7abface1bbaaf9cde860
C116 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\LOCKS_01.txt | 23 | contains "CELL inventory_review_sha256 9212ea3e8c0f77c2c6cc3ca848681dc06d7cbe4f40fe7abface1bbaaf9cde860"
C117 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\LOCKS_01.txt | 18 | contains "inventory review pins the r10 dry digest \| observed aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880"
C118 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\LOCKS_01.txt | 20 | contains "RESULT PASS"
C119 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\fill_locks_01.py | 722648d39e59c9e85ed3db0cb5aa642c461ed5129f22a8f9ca89926f653993af
C120 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\LOCKS_01.txt | 2 | contains "sha256 538f6ef60fd8dabf084c0d9297e042c804b04de715dd01427f5322a4ed4e7d5f"
C121 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\LOCKS_01.txt | 1 | contains "note digest \| observed 39ed4367e60888d03531fbe7d28f8e21d7a9bc8bf4876d8364119ec3f3799e90"
C122 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md | 15 | contains "用 9、10、12、13、14、19、20、23 号核，不用避让。"
C123 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 35 | contains "CHK10B_RESULT PASS probes True base True mustfail 2 of 2 guard_outside True locator_opens 3"
C124 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 27 | contains "BASE opens_under_truth_root 0"
C125 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_count2c_01_call01.txt | 13 | contains "COUNT early_seal 20261008 rows=5858 empty_menu=2611 N6_projection:value=3247"
C126 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_NAMED_01.txt | 2 | contains "named in prompt (8): reader_r2, main_candidate_CL1318, capture19, cl245_core, cl298_core, refit19, targets19, fixed19"
C127 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_NAMED_01.txt | 18 | contains "ROW cl298_core.py \| 86a21dc86c56 \| 86a21dc86c56 \| a197e7db61ed \| DIFFERENT \| DIFFERENT"
C128 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 36 | contains "RSS_LIMIT_GB = 12.0"
C129 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 36 | contains "RSS_LIMIT_GB = 32.0  # CL1324 E9 a02 only"
C130 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 64 | contains "if g is not None and g > RSS_LIMIT_GB:"
C131 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 283 | contains "kernel.RSS_LIMIT_GB = s['worker_bytes'] / 2 ** 30"
C132 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_NAMED_01.txt | 14 | contains "ROW reader_r2.py \| 54ec7b5fbdca \| 520f92d4f31b \| 520f92d4f31b \| DIFFERENT \| EQUAL"
C133 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 133 | contains "# T1 only. A dtype conversion with copy=True can preserve Fortran order."
C134 | line | T5\cl1330_keyan10\t1\DELEGATED_T1_K6_ACCEPTANCE.json | 1 | contains "fixed19:67–90 和两版本差异"
C135 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_NAMED_01.txt | 21 | contains "ROW fixed19.py \| b177bca95ed7 \| - \| d0cf2aff6e82 \| DIFFERENT \| no T1 file"
C136 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_NAMED_01.txt | 17 | contains "ROW cl245_core.py \| d41f915f55ff \| d41f915f55ff \| d41f915f55ff \| EQUAL \| EQUAL"
C137 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_NAMED_01.txt | 16 | contains "ROW capture19.py \| fa7260915feb \| - \| - \| no NDPNet file \| no NDPNet file"
C138 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\locks\COMPARE_SHARED_01.txt | 2 | contains "SHARED paths 52 \| equal 48 \| different 4"
C139 | line | T5\cl_mainline_signatures_20261224\NOTE_TO_COORDINATOR_LOCKS_SIGNED_20261224.md | 19 | contains "照登记口径正控没有通过。负责人已同意给这一次首读限定例外"
C140 | line | T5\cl_mainline_signatures_20261224\NOTE_TO_COORDINATOR_LOCKS_SIGNED_20261224.md | 20 | contains "例外要写进首读批示。"
C141 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md | 14 | contains "首读没有批。批示里要有例外那一句，我来请。"
C142 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 3 | contains "批准 NDPNet WOMD T1 首读，一次，三颗，不重试。"
C143 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 16 | contains "出走查表、证据清单、放行件定稿，填〔批〕各格，过闸。"
C144 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 4 | contains "批准 NDPNet WOMD 这一次首读的限定例外：S5 正控照登记口径未通过，按主线总表的判读与建议，一次读取并披露全部局限；原指标、阈值和一次性范围不变。"
C145 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 17 | contains "正式空跑一次：摘要须是 aad37f41…，其余各项与放行件相同；再只读核 MTR 各进程不在这 8 个核上。都过才起，只起一次。"
C146 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_FINAL02_20261224.md | c4355b2269949f57b00d3219ea28be8cbe330d4e75d0ab6a49d4a1a6037668f2
C147 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82b_01_call01.txt | 36 | contains "AFTER real_root=ABSENT restricted=ABSENT"
C148 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 5 | contains "本批示自发出时起生效，须在 2026-12-25 12:00（台北时间）前起跑；过时未起跑，重新请批。"
C149 | sha | T5\cl1329_keyan11\CLEARANCE_OWNER_NDP_T1_FIRST_READ_20261224.md | 440c056d9ba155eab8ed8e4a4e55ec84c9fd8b535593561846a7b37df51bb915
C150 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_E49F_GRANK_20261224.md | 4 | contains "第 02、05 条不改正式程序，照你写的披露和读后规则办。"
C151 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 11 | contains "起跑前做完，都不碰标签："
C152 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 352 | contains "if dry:"
C153 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82_01_call01.txt | 12 | contains "BASE windows 5858 history_ok 5858 context_ok 5858 with_menu 3247 failures 0"
C154 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82_01_call01.txt | 17 | contains "CHK82_RESULT PASS base True mustfail 3 of 3"
C155 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82b_01_call01.txt | 35 | contains "CHK82B_RESULT PASS"
C156 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82b_01_call01.txt | 33 | contains "SECONDS 271.3 PEAK_KIB 2468368"
C157 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 13 | contains "走查表第 61 行改成“没读到真值；算不算占用由负责人定”"
C158 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 15 | contains "资格回执已核：文件在，窗数 5858（241 记录 #11465）。"
C159 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL03_20261224.md | 155bc797088d0283d014b1cc55493e8660e2ac01e9ef9065b6d0d90af6a610f9
C160 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_FINAL03_20261224.md | 952364883a93bc1f81c382131a735aa9e17b893541cce2b13676c93231623c7b
C161 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 14 | contains "回主线总表一句：dev35.tar.sha256 程序是不是只按逐文件摘要核。"
C162 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 33 | contains "members={line[66:]:line[:64]"
C163 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 36 | contains "need(l.digest(p)==members[k]"
C164 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35.tar.sha256 | 30 | contains "a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6  cl298/cl298_core.py"
C165 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C166 | line | T5\cl_mainline_ndp_prestart_20261224\REPLY_TO_COORDINATOR_NDP_PRESTART_20261224.md | 23 | contains "所以那次“未发现泄漏阻断”的结论"
C167 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 373 | contains "K6_pass"
C168 | line | T5\cl_mainline_ndp_prestart_20261224\REPLY_TO_COORDINATOR_NDP_PRESTART_20261224.md | 26 | contains "对外不能据这个名字写成“已过门”"
C169 | line | T5\cl_mainline_ndp_prestart_20261224\REPLY_TO_COORDINATOR_NDP_PRESTART_20261224.md | 43 | contains "第 01 条，未来帧无效的窗被跳过，读后报实际跳过的窗数；第 04、11 条"
C170 | line | T5\cl_mainline_ndp_prestart_20261224\REPLY_TO_COORDINATOR_NDP_PRESTART_20261224.md | 44 | contains "只在发生时才写的运行事故**：第 02、03、16 条"
C171 | line | T5\cl_mainline_ndp_prestart_20261224\REPLY_TO_COORDINATOR_NDP_PRESTART_20261224.md | 45 | contains "证据可信度，收货时核**：第 06、07、13、14 条"
C172 | line | T5\cl_mainline_ndp_prestart_20261224\REPLY_TO_COORDINATOR_NDP_PRESTART_20261224.md | 48 | contains "回执在、窗数是 5,858，NDPNet 这边预计跳过 0 窗"
C173 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 13 | contains "缺记录的那一颗本来没过门槛时，先不读，报主线总表判"
C174 | line | T5\cl_mainline_ndp_prestart_20261224\REPLY_TO_COORDINATOR_NDP_PRESTART_20261224.md | 46 | contains "第 10、12 条不成立，第 15 条已改，第 08 条只影响补充列"
C175 | exec | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 6606e5bc1412be38597699aca1f451be346485fd6963727d6aadafe546572602
C176 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 288 | contains "stage in ('K6_pass', 'fixed_output_and_CL1278')"
N01 | nocode | 分级说明，不断言代码
```
