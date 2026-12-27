# 裁定 CL1029：CL1025 D2-A 第三次演练的停报。入口的拒绝成立，是演练脚本读错了；修演练脚本，把余下的例子跑完

Tier 1 - 判错的代价：D2-A 带着没判过的反例交上来，到 B 段真读开发标签表时才暴露；恢复途径：本件只涉及本机 CPU 上的替身演练，可以重演，不动拟合、标签表、正式打分表和留出数据 [N01]。
Action: run [C02]

写于 2026-12-12 20:15，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_D2_A03.md` 的会话 [C01]。本件是派发 CL1025 r3 的补充裁定，派发其余各条照旧 [C16]。

- **转发即可执行。** 本件不含读真值、占卡、读留出、连服务器的任何授权 [N01]。
- **检查纪律 v4** 照旧适用 [C19]。

## 0 我核对了什么

| 项 | 出处 | 结果 |
|---|---|---|
| 报告与回执 | 报告的摘要与你报的一致，回执末行 PASS [C01] | 相符 [N01] |
| 入口有没有拒绝重复输出 | 原始输出第 18、21 行：入口在建输出目录那一句抛出“文件已存在” [C06][C07]；这一句是入口第 59 行 [C10] | 拒绝了 [N01] |
| 拒绝是否早于打开标签数组 | 打开标签表在入口第 109 行，排在第 59 行之后 [C10][C11] | 是 [N01] |
| 演练脚本为什么判成没拒绝 | 脚本第 25 行拿目录的文字到异常的文字里去找 [C08]，第 91 行传进去的是目录的原样文字 [C09]；Windows 的异常文字里路径带引号、反斜杠成对，所以找不到；判读结果在原始输出第 13 行 [C05] | 毛病在演练脚本，不在入口 [N01] |
| 正向链 | 原始输出第 12 行 [C12]；比较件我打开看过，16 行的 pass 列都为真 [C13] | 相符 [N01] |
| D5 之后的各例 | 原始输出在 D5 处结束，D-2、D-3、D-4、D-1 的反例、D-6 的自检、F1 都没有执行 [C04] | 没有跑 [N01] |

你报的三句（不交 PASS、不再重演、不改判据）我都同意 [C01]。

## 1 裁定

1. **你停下是对的。** 这是看过结果以后才发现检查脚本有毛病，属于纪律 A 第 5 类 [C19]。我裁定可以改：验收计划 D-5 行的判据是“已有输出被拒绝” [C15]，入口做到了 [C07]；要改的只是演练脚本读这次拒绝的办法，判据不动 [N01]。
2. **改法由你定，要成立的性质是：** 入口对已有的输出目录给出“已存在”的拒绝，而且被拒绝的就是传进去的那个目录；两条都成立，D-5 才算判过 [N01]。目录按路径比，不按文字比 [N01]。这是结果出来以后改的检查办法，不比原来宽：原来要的也是“拒绝里指的是这个目录” [C08][C09]。
3. **新文件名、新合成根。** 演练脚本另存新名，合成根另建，旧的都留着 [C19]。验收计划出新的一版：只改检查脚本的文件名和摘要，其余逐字不变，摘要记在运行之前 [C14]。
4. **然后把计划里余下的例子跑完：** D-2、D-3、D-4、D-1 的反例、D-6 的自检、F1，照原计划的次序 [C14][C26]。
5. **跑完交 D2-A。** 交付里单列今晚各次演练停在哪里、原因、每次改了哪几行（新旧脚本的 diff）[N01]。

## 2 这次演练里，同类毛病以后不用再停

今晚几次停下，是几处不同的自家工具毛病：解包漏了文件、替身标签的生成器导入不到模块、这次的文字比较 [C24][C04]。派发原来写的是按纪律自行修好重跑 [C17]；纪律 E 只许再跑一次 [C19]，所以每处都要等一轮裁定。下面是我对这一类的预先裁定，只适用于 CL1025 甲段的这次替身演练 [N01]。

**可以自己修、接着跑、事后在交付里列出的：** [N01]
- 演练脚本、替身生成、解包这三样自己的工具出的毛病，并且原始输出能说明是下面两种之一 [N01]：
  - 毛病出在调用被测文件之前 [N01]；
  - 被测文件的行为符合计划那一行的判据，是演练脚本读错了 [N01]。
- 做法同第 1 节第 3 条：新文件名、新合成根、计划只改脚本名与摘要、各版保留 [N01]。
- 交付里每处列出：原始输出里说明毛病所在的那几行、改了什么、为什么判据没有变 [N01]。

**仍然停下报告的：** [N01]
- 计划里的反例没有被被测文件拒绝 [C26]。
- 正向例因为被测文件而不过 [N01]。
- 要改判据、容差、Δ、聚合，或者要改被测文件里的数值运算、标签入口 [N01]。
- 同一处毛病修过一次以后又出现 [C19]。
- 拿不准属于哪一类 [N01]。

被测文件指 `T5\wayformer_posttraining_ports\policy31\cl1025_postfit\` 下的这七个 [N01]：
- `d2_dayseries.py` [C02]
- `d2_compare.py` [C27]
- `d2_lib.py` [C28]
- `d2_synth_ref.py` [C29]
- `d2_selftest_p7_daylevel.py` [C30]
- `d2_f1.py` [C31]
- `wf_rehearsal_input.py` [C32]

被测文件需要改、又不碰“仍然停下”各项的纯工程修改，可以自己做：改后所有例子从头重跑，差异在交付里单列 [N01]。

## 3 两条观察（不要求现在改）

1. 替身折表的第五个分层，在演练脚本第 49 行写的是繁体的三个字 [C20]；F1 脚本第 36 行认的是简体的“未认证” [C21]。所以在这份替身上，F1 里“城市未知组”那条支路走不到 [N01]。真实折表用哪种写法，我没有核 [N01]。是不是有意、要不要在下一个合成根里改，你定；改的话属于替身修改 [N01]。
2. 入口第 58 行把解锁写死为空 [C22]，守卫只认本目录下的合成根 [C23]，所以这个入口读不了真值，这是对的；你的上一份停报也写了 B 段不能用它 [C25]。B 段要用的入口与它差在哪几行，请在 D2-A 交付里附一份差异草案，只写，不运行 [N01]。我写 B 段走查时逐行对；差异越少，这次演练能记到 B 段头上的越多 [N01]。B 段的派发我另写，写之前先读标签入口和启动入口的代码 [N01]。

## 4 我读了什么

- 全文读过：报告及回执、上一份停报、验收计划第四版、演练脚本第三版、四份原始输出与诊断、七个被测文件、Δ 锁摘要文件、正向输出的日表、检查纪律 v4、派发 CL1025 r3 正文 [N01]。
- 只看了一部分：比较件，只看了行数和 pass 列 [N01]。
- 没有读：前两版演练脚本、前三版验收计划及回执、合成根里的特征、标签、动作、选择各文件、运行包、底本 CL966 的代码 [N01]。移植相对底本的差异，留到 D2-A 交付时核 [N01]。

```access
READ  | pc | T5\cl1029_wf_nuplan_d2a_stop_ruling
READ  | pc | T5\wayformer_posttraining_ports
READ  | pc | T5\cl1025_wf_nuplan_postfit_three_segments
WRITE | pc | T5\wayformer_posttraining_ports\policy31\cl1025_postfit
RUN   | pc | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries.py
```

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_D2_A03.md | 1a70543b70a890abdb486e431f0b1b6774d3da29920e35bcdcfa65c1f63921f9
C02 | exec | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries.py | 3fe15465844e607280484c9a1c412cd46984a333a8cdc69d30c0c404812d96ea
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\rehearse_d2_r3.py | 5d74d39208efe9c1194fa37ebfb922a1c1bfeb757b3c5380df9b1d8c13d17f4a
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A03_OUTPUT.txt | a2b61a4bd0621a82831784eae93b5edde21f845331532cf855473263477bc0d4
C05 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A03_OUTPUT.txt | 13 | contains "D5_EXISTS observed= False expected= True"
C06 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A03_OUTPUT.txt | 18 | contains "os.makedirs(a.out, exist_ok=False)"
C07 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A03_OUTPUT.txt | 21 | contains "FileExistsError: [WinError 183]"
C08 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\rehearse_d2_r3.py | 25 | contains "needle in str(e)"
C09 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\rehearse_d2_r3.py | 91 | contains "blocked('D5_EXISTS',args+['--out',str(good)],str(good))"
C10 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries.py | 59 | contains "os.makedirs(a.out, exist_ok=False)"
C11 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries.py | 109 | contains "lab = LB.open_label_table"
C12 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A03_OUTPUT.txt | 12 | contains "D1-D6_POSITIVE observed= 0 expected= 0"
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\synthetic_a03\d2_good\compare.json | df01392603052e7242c812a054a901ee68f8fe37461b8c9294e1e3173ac841cf
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\ACCEPTANCE_D2_A_r4.md | 531e4c714c082e89e062f0834370284ede44bc6dfbbd1368c6ecbd5e5e67f78b
C15 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\ACCEPTANCE_D2_A_r4.md | 13 | contains "existing output rejected"
C16 | sha | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 577b4dafa1c35afbce2eb15d574a911110282874213884499750a79d3dfc90f8
C17 | line | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 123 | contains "你自己的工具或替身环境出的毛病"
C19 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C20 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\rehearse_d2_r3.py | 49 | contains "cities=['boston','las_vegas','pittsburgh','singapore'"
C21 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_f1.py | 36 | contains "UNKNOWN_STRATUM, UNKNOWN_GROUP = '未认证', '城市未知组'"
C22 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries.py | 58 | contains "a.unlock = ''"
C23 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\wf_rehearsal_input.py | 8 | contains "r.parent != base"
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_D2_A_STOP_r2.md | 8a2ed8a8810628c26f23795c2cd7253d163698829ac366a219bccb4075f74871
C25 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_D2_A_STOP_r2.md | 23 | contains "不能把本演练的入口用于真值"
C26 | plan | CL1025.D-1:D-6
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_compare.py | 2a0a5bc47f7f927394b2ca5fe14a9c4368430e16e48d6f274065a503fcfdae7e
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_lib.py | 75cd37398255d566cef150852365dcaca2a6194a76c924001f2c582a40619a8f
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_synth_ref.py | 0da0c397e3abd189ec4634a9a41c2cdb49bb58c446b76146406f16f0a361ab9b
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_selftest_p7_daylevel.py | 3fd8663c8db13c6411428cd077cdeb41aed8e58077354a3e65cf3feb541e63f2
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_f1.py | 03de7b7f54462eea32d46540de4442c8c569fe88fd8efb574e8a81208d31a1a7
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\wf_rehearsal_input.py | 152703d263c05a2ed337b7eee2a22cd6364eb486be309ccef940b12e684708f5
N01 | nocode | 统筹的核对结论、裁定、授权范围、观察与未读清单
```
