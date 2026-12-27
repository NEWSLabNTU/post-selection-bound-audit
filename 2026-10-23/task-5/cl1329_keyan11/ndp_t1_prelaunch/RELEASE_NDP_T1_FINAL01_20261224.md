# NDPNet T1 首读放行件（定稿候选 01）

Tier 3 - 若有错，T1 的一次性真值读取可能在花掉之后失败，或读完才发现缺一项；签发之前都能改正 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-24 13:34，台北时间。照统筹 12-24 验收第 1、2 条 [C84][C85]。**这是定稿候选，不是放行，也不是首读批准。** 本稿取代草稿 01（RELEASE_NDP_T1_DRAFT01_20261224.md，见 [C86]）。比草稿 01 多了三样：〔S5〕三格已填；第三节核清单的摘要由 r10 实测；第五节写进第 10a 步的检查结果。空格只剩两类：〔锁〕科学锁；〔批〕负责人的批示和起止时间。哪个字段归哪一类是我按代码里的用途分的，统筹可以改。

## 一　放行的是什么

- NDPNet T1 首读，一次，不重试 [C02]。尝试号 `NDPNet-CL1330-T1-a01`，目录 `/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01`，主机 241 [C03][C04]。12-24 11:48 第 10a 步检查结束时这个目录仍不存在 [C87]。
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
| 最晚起跑时间（会话 end_ns） | 〔批〕 | t1_run.py 176 行 [C33] | — |

**核清单为什么写死。** 环境记录里写着这 8 个核的编号 [C34]，数值清单把环境记录的摘要收进去 [C35]，正式会话的数值清单摘要必须等于当场算出来的值，不等就停 [C36]；数值清单的复核要钉住这个摘要 [C37]。所以换一组核，数值清单摘要就变，复核也得重做。统筹 12-24 批定：写死 r07 用过的 8 个核和它在 241 上算出的数值清单摘要 aad37f41… [C68][C59][C60]。

**kit05 下这组核的摘要已实测。** 12-24 11:46 在 241 上用演练号 r10、kit05、32 GiB、写死的这 8 个核只空跑一次，退出码 0，打印的数值清单摘要等于 aad37f41… [C89][C90][C91]。环境记录里没有模式一项 [C92]，所以正式模式算出的也应是它；正式起跑前的 --dry 再算一次，不同就停（第五节第 2 条）。

## 四　会话里的外部字段

| 字段 | 填什么 | 类 |
|---|---|---|
| positive_control | `25ddde0ac7de052a4a004077337cd9fbbb50a3da6b76d7016185798fc2f86471`：S5 投影回执文件的摘要 [C88][C106]（代码里当作 k6_receipt 用 [C38]，见下面的说明） | 〔S5〕已填 |
| projection.closed | `736dfa05751b06dec976f6c88384154369c749bed7c64fab1853f517a23b19e2`：S5 收货记录 #11449 的输出摘要 [C93][C107] | 〔S5〕已填 |
| projection.restricted | `ac384d0f8e68f6bbb7967d5a69d80fcbb456c1e8a99b4f6e44a2970a31073c27`：S5 的 E9.json 摘要 [C94][C108] | 〔S5〕已填 |
| launch/S5_PROJECTION.json | 本机受限目录那一份原样放进正式根 launch/：18,890 字节、一行，107 行、24 个事件，两个摘要与上两行相同，本机已核 [C88][C95][C39][C40][C41] | 〔S5〕已填 |
| source | T1 所用来源的记录摘要；DenseTNT T1 填的是它的启用记录 [C42] | 〔锁〕 |
| fixed_decision_sha256 | 固定决定的记录摘要 [C43] | 〔锁〕 |
| inventory_review_sha256 | 数值清单复核的摘要，复核须钉住下一行 [C37] | 〔锁〕 |
| numeric_inventory_sha256 | aad37f41…（全长见 C60；r07 算出，r10 在 kit05 下复算相同；统筹 12-24 批定）[C60][C68][C89] | 已定（随核清单） |
| clearance | 负责人首读批示的摘要；DenseTNT T1 填的是负责人的裁定 [C42] | 〔批〕 |
| release_sha256 | 本放行件定稿后的摘要，写进会话；原端核这一份 [C44] | 定稿时算 |

**正控这一格为什么填投影回执。** 代码对这一格只核 64 位十六进制的格式，并核 proof 里的 k6_receipt 与它相等；而 proof 里的值就是从这一格取的 [C96][C38][C97][C98]。所以填什么由记录的含义定，代码不分。DenseTNT T1 填的是它的 K6 验收件的摘要 [C99][C100]。NDPNet 的正控是 S5；统筹 12-24 验收的是 S5 收货，内容核在验收之后由 receipt_p01 做，结果就是这份投影回执 [C84]。我填投影回执，因为它是 T1 真正读进去的那份文件；统筹若要照 DenseTNT 填验收件的摘要，改这一格即可，不影响别的格。

正式会话里这些字段都不得是演练用的假值，absent 和 fake 都必须是空表 [C45]。读本自己在花费前再核 source、clearance、positive_control 三格的格式 [C46]。

## 五　起跑

1. 起跑条件（统筹 12-24 批复第 3 条）：S5 已收货并经统筹验收；MTR 已让出这 8 个核；内存和磁盘够 [C71]。不再要求这 8 个核都空闲 [C71]。内存和磁盘照守候用的门槛：起跑前读 /home 剩余空间和可用内存，低于 20 GiB、40 GiB 就等 [C47]。“MTR 已让出”我起跑前只读核一次：MTR 各进程允许用的核（/proc 里的 Cpus_allowed_list）与这 8 个核没有交集；这是我提的核法，统筹已照办 [C101]。S5 收货已经统筹验收 [C84]。
2. 只空跑一次（--dry，用正式会话，日志不写一个字，不花费）：正式模式下算出的数值清单摘要与会话里写的 aad37f41… 不同，t1_run 当场停，退出不为 0 [C36][C68]；空跑那一行还打印核清单、算出的摘要、已编译、9 个训练文件、10 个绑定输入 [C48]，都须与本放行件相同，不同就停，不起正式。这一次空跑也是正式分支（正式号、放行件摘要、正式外部字段、S5 投影回执、数值清单比对）在 241 上的第一次实跑 [C102]。
3. 首读仍要负责人批（第七节）[C71]。由外层启动方起，只起一次，不重试 [C49]。
4. 跑完：在 241 上跑 t1_judge_r2，只出状态行；用 ndpx3 导出；访问日志照登记补记。
5. 时长：演练里计时项外推的总时长受负载影响太大，不作依据；参考值是 DenseTNT 实测 14.2 小时；不再加测；正式跑起来后，按第一颗已完成的拟合推算 [C72]。
6. 第 10a 步（正式真值来源的计划）：12-24 在 241 上用 kit05 原样的代码、真实名册和缓存走过，12 个必须不通过的改动都停在预定那一行 [C103]；**只剩 t1_site.py 165、181–185 行没走过** [C104]。那次定位文件换成了替身，159 行没打开真文件，162–164 行解析的是替身 [C105]。这几行与 DenseTNT 首读的对应行逐字相同，定位文件、名册、缓存的摘要也相同，DenseTNT 在 241 上用同一个解释器走过（旁证，详见走查表定稿候选第 10a 行）。
7. 花费之后、NDPNet 没走过的两步：逐窗读场景、全步数 8 线程的策略训练。都只有 DenseTNT 的旁证（同一份代码、同一解释器、同一批场景）；详见走查表定稿候选第 16、19 行。

## 六　要披露的

1. 策略训练 8 个线程，与 DenseTNT T1 相同；S5 正控是 1 个线程 [C50][C51]。只影响策略对照，不影响主表。
2. 先封：每颗在策略训练之前把本颗三件写一份到 early_seal 下，并与正式写出的比对。r07 上三颗的先封都被我自己的 seal36 拒掉（每行的物体编号列表恰好 30 个，被当成了坐标），正式写出不受影响，六个文件与 r03 逐字节相同 [C65][C66]；改成 seal37 后在 r08 上重验：三颗都在策略训练之前封上，比对都相同 [C78][C79]，先封件里查不到坐标和逐帧误差 [C80]。导出程序取回的东西里没有先封件，塞进一件都被拒 [C81][C82]。
3. 内存上限 32 GiB；带先封整链在 241 上的总峰值：r07 为 16,586,728 KiB，但那次先封没写出 [C67]；r08 为 16,577,036 KiB，先封写了盘 [C83]；底是 22,372,084 KiB [C52]。
4. 终点误差五项照已签的登记页算；W4_FDE、W2_FDE 只算主先验视图 F0-29 [C22][C53]。
5. 输入里的 speed 是第 20 帧的速度；读后按窗号补这一列 [C54]。
6. 坐标：增补要求各站的放行件确认用的是目标在预测时刻的朝向对齐坐标系 [C55]。NDPNet 走 sqlite 这一路 [C58]，读本把每个动作的轨迹减去目标原点、再乘以按目标朝向建的旋转矩阵 [C56][C57]，本放行件据此确认。
7. 正控一格填的是 S5 投影回执的摘要，不是验收件的摘要；理由见第四节。

## 七　负责人

- 首读批示：〔批〕
- 起止时间：〔批〕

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
N01 | nocode | 分级说明，不断言代码
```
