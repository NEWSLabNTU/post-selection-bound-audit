# 把关与派发 CL1039：Wayformer nuPlan 的 D2-A 接受；现在做 B 段入口的候选和演练（不读真实标签），真读另等放行和负责人签字

Tier 1 - 判错的代价：B 段入口带着没演练过的入口行去读开发标签表，那一次读作废或要重读；恢复途径：本件只放行写候选、PC 上的合成演练，和拟合退出后 241 CPU 上配合成标签的演练，都可以重做，不打开真实标签表 [N01]。
Action: run [C02]

写于 2026-12-12 21:21，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1029_D2_A04_r2.md` 的会话 [C01]。本件接在派发 CL1025 r3 和裁定 CL1029 之后，两件其余各条照旧 [C03][C04]。

- **转发即可执行。** 本件不含读真实标签、占卡、读留出的任何授权 [N01]。
- **支撑的论文句：** Wayformer 次要复现在留出集上的那一次读；D2 要在训练后、7b 前完成并审定 [C03]。
- **允许用子代理和工作流：** 代理的结论要由保存下来的脚本重新推出，才能写进交付；交付附代理工具调用的范围记录 [N01]。
- **检查纪律 v4** 照旧 [C05]。

## 1 D2-A：接受

| 项 | 出处 | 结果 |
|---|---|---|
| 报告、差异草案的摘要与回执 | 两份摘要与来信一致 [C01][C06]；两份回执末行都是 PASS [C07][C08] | 相符 [N01] |
| 七个被测文件没有动 | 摘要与裁定 CL1029 绑定的相同 [C02][C09][C10][C11][C12][C13][C14] | 相符 [N01] |
| 计划先于运行 | 计划第五版绑定演练脚本第四版 [C15][C16]；计划的回执文件写在原始输出第 7 行的时刻之前，我看的是文件修改时刻 [C17][C18] | 是 [N01] |
| D-5 | 演练脚本第 96 行比的是错误号和解析后的目录 [C19]；原始输出第 13、14 行 [C20][C21] | 按路径比，判过 [N01] |
| D-2、D-3、D-4 | 原始输出第 15、16、19 行 [C22][C23][C24] | 三个反例都被拒 [N01] |
| D-1 | 原始输出第 25、26 行：比较器以返回码 3 停，没有日表 [C25][C26] | 判过 [N01] |
| D-6、F1、总结果 | 原始输出第 42、48 行 [C27][C28] | 通过，退出码 0 [N01] |
| 换根没有改变正向结果 | 第三次与第四次的日表摘要相同 [C29][C30] | 相同 [N01] |

两条说明 [N01]：
- D-1 的反例改的是参照件里的一个点（把一个车日多算一次），不是改重算那一侧。比较器比的是两侧之差，所以这个反例能说明比较器会判出不同，我接受 [C25]。
- 你报的 F1 在合成分层名上走不到“城市未知组”那条支路，我记下了，放在第 3 节一并解决 [C31]。

## 2 B 段差异草案：方向接受，再加一条

草案三条我都同意：入口行以外不动；真实表只凭新批准、摘要锁定的显式解锁打开，环境变量不作回退；参照点取正式 own 的点值，不沿用拟合那次的授权 [C06]。

我读入口时看到一处草案没有写到的 [N01]：
- 参照件是在标签表打开之后才解析的：打开在第 109 行，解析在第 164 行 [C32][C33]。参照件缺点或格式不对，会在那一次读已经用掉之后才失败 [N01]。所以 B 段要在打开之前先把参照件解析一遍（见 B-5）[N01]。

AutoBot 那次的做法供参考：A、B 两段用同一个启动脚本，输出目录已存在就拒绝 [C34][C35]。Wayformer 这条线拟合时已经有授权与预留的包装 [C36][C37]。用哪一种由你定；不要为 D2 新造一套超出下面性质所需的机制 [N01]。

## 3 现在做：B 段入口候选与演练

期望值由你的验收计划从代码或演练的原始输出读出，我不写具体输出 [N02]。

| 编号 | 性质 | 它保护什么 | 检查要能判为不过的情形 |
|---|---|---|---|
| B-1 | 入口行以外，B 入口与 A 段测过的入口逐语句相同；其余六个被测文件字节不变 [C40] | A 段的演练可以记到 B 段头上 [C02] | 入口行之外多改一行 [C40] |
| B-2 | 真实表只在显式传入的解锁文件点名这张表时打开；环境变量设了就拒绝；拒绝发生在任何标签数组打开之前 [C40] | 标签入口的既有规则 [C38][C39] | 解锁文件点的是另一张表的头摘要 [C40] |
| B-3 | 输出目录已存在就拒绝，拒绝早于打开标签表；打开之后的任何停止都留下记录，不自动再跑 [C40] | 这一次读不会悄悄变成两次 [C41] | 对已有目录再起一次 [C40] |
| B-4 | 打开之前，全部输入按摘要核对：特征清单、六份动作、六份选择、参照件、统计模块、Δ 锁、标签表头、解锁文件、被导入的模块文件；路径都在 Wayformer 拟合的目录下 [C40] | 读到的是 Wayformer 自己那次拟合的东西 [N02] | 任一份摘要不符；动作目录指向 AutoBot [C40] |
| B-5 | 不需要标签的检查全部排在打开之前，包括把参照件解析出全部点值、重建动作并核对摘要 [C40] | 可预见的失败不花掉这一次读 [C32][C33] | 参照件缺一个点 [C40] |
| B-6 | 访问记录在打开之前写好，照这条线拟合时的做法；记录的文字在通过、停止、没跑成三种结局下都是真的 [C40] | 访问日志如实 [N02] | 无 [N02] |
| B-7 | 日表在比较器通过之后才写；后一步（F1）失败可以单独续做，不再打开标签表 [C40] | 不为后处理重读 [C34] | 比较器不过而日表存在 [C40] |
| B-8 | CPU，nice 19，不超过 4 线程，不设可见显卡 [C40] | 241 上别的作业 [C03] | 无 [N02] |

- **F1 的分层名：** 合成根里的分层名集合，取成与真实折表（无标签输入）里出现的写法一致，让“城市未知组”那条支路走到 [C31]。真实折表的写法你从本线已有记录或 241 的运行包里读出，报路径与行 [N01]。
- **真实分支的行：** 标签入口里只有真实表才走的那几行，拟合那次已经在真实表上走过 [N01]。请给出证据：拟合当时载入的标签模块文件的摘要，等于 D2 载入的这一份 [C42][C43]。给不出就写“没有找到”，那几行我在走查里记为未演练 [N01]。
- **第一步，PC：** 写候选，用合成根演练上面各条；候选在 PC 上不接触任何真实路径 [N01]。
- **第二步，241 CPU，拟合的 EXIT.json 返回码为 0 之后，可以不等我：** [N01]
  - 用 B 的启动脚本整链跑一遍：真实的无标签输入（特征、own 的动作与选择），配由真实特征生成的合成标签和合成参照件，写在一次性的新目录里 [N01]。
  - 不传任何解锁文件；标签路径指向合成表；`labels` 目录不读、不列 [N01]。
  - 开跑前读一次负载、可用内存和 /home 的可用空间记下 [N01]。
  - 这一步是为了在真读之前把三颗的真实无标签输入都走一遍 [N01]。
- **不做：** 不打开真实标签表；不写解锁或授权文件；不写访问日志；不起占卡的进程；不动 Wayformer WOMD 那条线的任何东西 [N01]。

## 4 要交的

第一步的交付最好在 12-13 08:00 前，最晚 12:00；第二步跑完另交一份 [N01]。主聊天转述拟合最早 12-13 07:30 退出，我没有核 [N01]。

1. 验收计划：每条性质一行，写检查脚本（路径、摘要）、期望值及出处、一个通过情形、一个只改一处的不过情形；摘要记在第一次运行之前 [C40]。
2. B 候选的全部文件，与 A 入口的逐行差异，演练的原始输出 [N01]。
3. B 段输入清单：每项写 241 上的路径和摘要；拟合退出后才有的，写“待拟合退出”和写出它的代码行 [N01]。
4. 真读那一次的启动命令草稿（不运行），和它要的签字文件有哪几项字段 [N01]。
5. 三个回答，各带文件与行；答不了写“没有找到”和找过的目录 [N01]：
   - 这条线拟合时访问记录是谁写、写在哪个文件、什么时刻写的。
   - 真读一次在 241 CPU 上大约多久，依据是什么。
   - F1 要的分层与车辆对应表，Wayformer 这边从哪个无标签文件来。

交付后停下。真读要等我的走查、证据清单、设计页，和负责人签字 [N01]。

## 5 照旧的规矩

- 本件旁边要有 CLAIMS 文件，末行是 RESULT: PASS，记录的摘要等于你收到的字节；否则停下。第 1、2 节哪一条与文件或原始输出矛盾，指出文件与行，那一条先不做，其余照做 [N01]。
- 裁定 CL1029 第 2 节对自家工具毛病的预先裁定，对本件的两步演练同样适用 [C04]。
- 交付末尾附 claims 块并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 先看 nvidia-smi；不动别人的进程；不用 sudo；拿不准是否碰到停止类，就停下来问 [N01]。
- 我读了：报告与差异草案及回执、计划第五版、演练脚本第四版全文、三份差异、第四次原始输出全文、入口与合成根守卫全文、公共库的载入函数、标签入口与启动入口全文、AutoBot 的 D2 启动脚本全文 [C01][C06][C15][C16][C17][C02][C44][C42][C38][C36][C34]。
- 没读：第一至第三次的原始输出（裁定 CL1029 时读过，字节没变）、比较件与 F1 结果的全部行、运行包里的其他模块、AutoBot B 段的走查与证据清单（我写 B 段走查时读）[N01]。
- 服务器状态我没有连，未核实 [N01]。

SUPERSEDED-OK ssh_log.py 本线服务器的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```access
READ   | pc  | T5\cl1039_gate_cl1029_d2a_and_d2b_entry_build
READ   | pc  | T5\cl1029_wf_nuplan_d2a_stop_ruling
READ   | pc  | T5\cl1025_wf_nuplan_postfit_three_segments
READ   | pc  | T5\cl966_heldout7b_d2_dev_dependence
READ   | pc  | T5\cl1001_wayformer_s07_s08_f3_scoring_prep
READ   | pc  | T5\cl1019_wf31_fit_release
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\wayformer_posttraining_ports
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1025_postfit
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015
READ   | 241 | /home/thsxw/cl788/full01_20261130_s05/full/cache
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01
CHECK  | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base
WRITE  | 241 | /home/thsxw/cl788/wayformer_nuplan_postfit_cl1025
FORBID | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/labels
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1029_D2_A04_r2.md | f8090d47402446885e8505b81077964a1aedab62f1e8689a621ec4b84ebc1261
C02 | exec | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries.py | 3fe15465844e607280484c9a1c412cd46984a333a8cdc69d30c0c404812d96ea
C03 | sha | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 577b4dafa1c35afbce2eb15d574a911110282874213884499750a79d3dfc90f8
C04 | sha | T5\cl1029_wf_nuplan_d2a_stop_ruling\RULING_CL1029_WF_NUPLAN_D2A_A03_STOP.md | 835abb384e5e0b341faf93a15db7878a77b459bb1da47c44579df0fb6d774695
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\D2_B_ENTRY_DIFF_CL1029_DRAFT.md | 56493b4fbae310f1bd65e0fd8363e923555f6bf32ebf419b69e8cebea5194dfe
C07 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CLAIMS_REPORT_CL1029_D2_A04_r2.txt | regex ^RESULT: PASS$ | exactly 1
C08 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CLAIMS_D2_B_ENTRY_DIFF_CL1029_DRAFT.txt | regex ^RESULT: PASS$ | exactly 1
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_compare.py | 2a0a5bc47f7f927394b2ca5fe14a9c4368430e16e48d6f274065a503fcfdae7e
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_lib.py | 75cd37398255d566cef150852365dcaca2a6194a76c924001f2c582a40619a8f
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_synth_ref.py | 0da0c397e3abd189ec4634a9a41c2cdb49bb58c446b76146406f16f0a361ab9b
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_selftest_p7_daylevel.py | 3fd8663c8db13c6411428cd077cdeb41aed8e58077354a3e65cf3feb541e63f2
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_f1.py | 03de7b7f54462eea32d46540de4442c8c569fe88fd8efb574e8a81208d31a1a7
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\wf_rehearsal_input.py | 152703d263c05a2ed337b7eee2a22cd6364eb486be309ccef940b12e684708f5
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\ACCEPTANCE_D2_A_r5.md | 098ef5d0380580cc87db72afef23d4ad044ab00a57e93f9489627a8ca52f8242
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\rehearse_d2_r4.py | 89c636701003b3edffca9954ddc5bb49073dd72b6c254c679ce2efaec88c75ec
C17 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CLAIMS_ACCEPTANCE_D2_A_r5.txt | regex ^RESULT: PASS$ | exactly 1
C18 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A04_OUTPUT.txt | 7 | contains "2026-12-12T20:49:14+0800 features verified: 25 windows, 5 days"
C19 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\rehearse_d2_r4.py | 96 | contains "exc.errno==errno.EEXIST and reported==good.resolve()"
C20 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A04_OUTPUT.txt | 13 | contains "D5_OS_REFUSAL FileExistsError 17"
C21 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A04_OUTPUT.txt | 14 | contains "D5_EXISTS observed= True expected= True"
C22 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A04_OUTPUT.txt | 15 | contains "D2_WRONG_DELTA observed= True expected= True"
C23 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A04_OUTPUT.txt | 16 | contains "D3_OTHER_ROOT observed= True expected= True"
C24 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A04_OUTPUT.txt | 19 | contains "D4_CHANGED_SLOT observed= 4 expected= 4"
C25 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A04_OUTPUT.txt | 25 | contains "D1_ONE_DAY_WEIGHT observed= 3 expected= 3"
C26 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A04_OUTPUT.txt | 26 | contains "D1_NO_DAY_OUTPUT observed= False expected= False"
C27 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A04_OUTPUT.txt | 42 | contains "FAIL count: 0"
C28 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A04_OUTPUT.txt | 48 | contains "CL1029_WITNESS_EXIT=0"
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\synthetic_a03\d2_good\day_table.csv | dd1de1dfbdc4ea0d9a4d55fb5f0897a3d922f05fcd9149aa9de9d1265a0f26f5
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\synthetic_a04\d2_good\day_table.csv | dd1de1dfbdc4ea0d9a4d55fb5f0897a3d922f05fcd9149aa9de9d1265a0f26f5
C31 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\rehearse_d2_r4.py | 49 | contains "cities=['boston','las_vegas','pittsburgh','singapore',"
C32 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries.py | 109 | contains "lab = LB.open_label_table(a.labels, a.features, real_unlock=(a.unlock or None))"
C33 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries.py | 164 | contains "ref = CMP.reference_points(load_json(a.reference))"
C34 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\run_d2.sh | 2 | contains "the same file for segment A (rehearsal) and segment B (the one real read)"
C35 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\run_d2.sh | 32 | contains "refused: $OUT exists"
C36 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | 98 | contains "formal stage requires separate owner-bound authority bytes"
C37 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | 119 | contains "official pre-open reservation differs"
C38 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\labels_r4.py | 84 | contains "if u.get('label_header_sha256') != header_sha256:"
C39 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries.py | 70 | contains "if os.environ.get('CL162_REAL_LABEL_UNLOCK'):"
C40 | plan | CL1039.B-1:B-8
C41 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries.py | 59 | contains "os.makedirs(a.out, exist_ok=False)"
C42 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_lib.py | 44 | contains "LB = importlib.import_module('policy31.cl1012_r1.labels_r4')"
C43 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\labels_r4.py | e0e2a60345a9d0ffc332d466ad117d8cf0039a1b48fd0ede6e87aae633add9be
C44 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\wf_rehearsal_input.py | 8 | contains "if r.parent != base or not r.name.startswith("
N01 | nocode | 统筹的决定、要求、范围、观察与阅读说明
N02 | nonacceptance | 此句说明性质的用途或分工，不是验收条目
```
