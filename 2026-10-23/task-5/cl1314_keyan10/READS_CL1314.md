# CL1314 · Wayformer 三读冻结候选与现场差额 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-17 00:19 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

## 本轮可供复审的确切范围

本件是标签前的三读合并候选。v0.6 第 164–170 行规定先锁全部程序与判句，噪声和曲线无需先出数。主读申请沿用 CL1313 第 21–29 行拟定的三颗各一次，尚未生效。现阶段仍有与 O 无关的现场工作，不能登记为只差 O。[C001][C005][C006]

以 READS.tsv 的相对路径和摘要为唯一选件，合计 67 行。TEXT.tsv 第 2–14 行按文件原始字节及行片段分别核对口径和逐字句，片段仅用 UTF-8、LF、行末一个换行。主句状态依本模型签署稿第 4 节与原 W 第 413–485 行。辅助判句用 W 第 238–303 行，唯第 244、248 行分别映射到本模块第 182、184 行的 31L 与 √31。门未通过、区间缺失及先后顺序均保留，不用另一模型的答案。[C007][C008][C009][C005][C010]

原 FIRST_READ 第 1–42 行只作对照。把 r2/main.py 与原端 proposed/items18_k31.py 装入原读者包相应位置。训练侧仅替换使用端 r2/use.py，保管根及原摘要不动。独算用 r2/paired_r3.py。以 wf/site.py、wf/contrast.py、r2/parent.py、r2/item7.py、r3/receipt.py、r3/pair_store.py、r4/later.py 同包解析相对导入。禁止按目录通配拷贝，因为保留了多版旧件。[C007][C011][C012][C013][C014][C015][C016]

## 第一读怎样保护分母及结论

1. 将 O 与 F 原件身份、三颗回读与实际外层退出绑定后，先在所有种子上完成非标签核验。过滤前 5,867 窗按 UTF-8 场景号排列，九项原生例外逐条对照，最终 5,858 窗按原存储序号递增。保留原全集序号、最终序号和存储索引。九项输入异常核验不能代替现场对过滤前全体第 21–50 帧的有效性核验。[C005][C015][C017][C018][C006]
2. 每颗独立预记，一次标签流供主算和镜像，36 列与菜单、折、供体和置换同源。明确未标注和已标注空集的区别。未通过可用性门的种子不开训练件。通过后才用本颗 C-train 与第 12b 项，完整剖面留种子域。训练私件已在 241 收齐，本轮无重传。[C005][C019][C020][C014][C013][C012][C021]
3. 第 7 项先 CL168 后 CL176。两方向保留逐抽分子、分母和比值，第 1–8 项仅用原 2,000 行，最后一块取零基 1984–1999。主带与名义旁带沿原口径。逐窗用真实第 4 项原始 R² 或未定义状态作参照，核模式身份、动作 ADE、加权和最小 ADE。正最大值并列在 CL176 停止，L 为 1 时迁移收益落第五项。[C014][C022][C021][C023][C024]
4. 三颗均闭合后只接收规定的汇总输入。阈值 m 用合格的 07，否则取最小合格号，全未过门则用 07 作存档参照且不判读。Δ 独算。合格配对保留五项差值、原历史十项对照与方向别支持。分解在同次汇总完成，合格种子先窗内平均，再按共享场景重抽，补充项共 20,000 行。[C014][C025][C005][C026]
5. 每组两阶段各自只建一次。受限出口先验字段、校验表与证据摘要，最后写 COMPLETE。前序通过并复核后才允许后序。第 1–8 项按原规则，其余小格遵 W 第 409 行。先保留与故障无关的核心分量，明细、单窗键、逐抽组件、私表、剖面和真值均不进入外发总表。[C014][C016][C027][C009][C026]

## 第二、三读的固定边界

第二读独立处理 N1 和 N1b 的 100 mm、N2 的 10 与 100 mm。各自事先核零幅 R 和 V、扰动身份及支持。缺一侧时仍核已到件的次序、重数和绑定。结构错误优先停止，同一赢家两侧重复只计一次赢家失败。仅扰动目标账缺失时，用原已核传递分量保留可算的 T。真实完整性故障先锁号，再依来源和独立核准保留不受影响的量。第三读逐颗只处理两个方向的 300、1,000、3,000 mm 六套，接第二读已核 100 mm 摘要，无重复读取。[C028][C010][C005][C029][C030]

## 真实调用尚缺什么

PORTS.tsv 按静态调用位置列候选与父端的接口，包含内部转发。真实准入还要把原环境、原始根清单、用途签发、种子级入账、退出、受限字段投影和独立凭据接到这些位置。尤其要核实 pair_store 的逐字段投影及逐表对账，故障时的独立放行与未签发留证，辅助读者的真实受限入口及前序映射。仅有摘要和本机静态检查不能证明真实父端已经提供这些能力。[C031][C016][C028][C014][C015][C005]

独审按更改范围核对了 r4 选件的全部 67 个摘要。重复计数、缺值、前序重验和单次转段通过静态检查。本轮未运行读者或读取评估真值。[C032][C007]

## 现在需要负责人决定的事项

本件无新增请签。WF9 已批准，首读仍分项另签。原端补齐真实依赖和对应核验后提交三读冻结包与第一读操作单。禁止把本候选用作启动令。[C018][C006][C005][C001]

```claims
C001 | sha | T5\cl_mainline_next_after1313_20261216\NEXT_KEYAN10_AFTER_CL1313.md | 0d5a15541a8bedce5739d30757863549fe503123f07791b5d398e7d02dc204be
C002 | sha | T5\cl_mainline_next_after1313_20261216\CLAIMS_NEXT_KEYAN10_AFTER_CL1313.txt | b23601382495c2b6cf6492740991358c6b87d994a5060a88ae320f52b124dc4e
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C006 | sha | T5\cl1313_keyan10\REQUEST_WF_CL1313.md | 4e561176eb8240fd0c3ab438a10033db3c8c60522c21622b130afa0e281f4bfa
C007 | sha | T5\cl1314_keyan10\r4\READS.tsv | 299b71b5e64ee7fa46c7e23ffe38e986b5e323a643b1edcfbb110241690d2f9e
C008 | sha | T5\cl1314_keyan10\r4\TEXT.tsv | b8073ae56c2598a338f9e4dad6f61f5c988fed7c66bee667c37bd6fdbe461c73
C009 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C010 | sha | T5\cl1312_keyan10\wf\auxiliary.py | d05ef82ea53666db22f522e1c7fe1167148bed93134e44e948b50da910b258cb
C011 | sha | T5\cl1313_keyan10\wf\FIRST_READ.tsv | b915ebc39bcd4aeff11f5f81c603ae8745e57ac57d3fdf520a3eac836a3de18a
C012 | sha | T5\cl1314_keyan10\r2\use.py | 60ea454f243014f9ed7ac12da3493886773b768016de30e9f4cf289cf0c79a3d
C013 | sha | T5\cl1314_keyan10\r2\main.py | 5fdabb7bb3e884e54814bedd02541a13a48ba9e2e914a2771a4ae0d95920da5a
C014 | sha | T5\cl1314_keyan10\r2\parent.py | 63dd0e483258cddf71ec9dfe8aa0dfb14b0ec61d03c777554c18ea292fccd448
C015 | sha | T5\cl1314_keyan10\wf\site.py | a0c2f41d504729e34bd40205c12b393af48d5a3a7b58ada7c90932d2500cabb3
C016 | sha | T5\cl1314_keyan10\r3\pair_store.py | 49d925e58d2e68aadc97743988b7de2c727096305e25d3b2682f6f750292ed26
C017 | sha | T5\cl1314_keyan10\REQUEST_WF9_CL1314_r2.md | 2155f9d6c02a52fe668fd76f3f9d06e4837644cb07d98a7c40b3500e0229de10
C018 | sha | T5\cl1314_keyan10\OWNER_WF9.txt | 615cf94d39f93b05851593352552a2f884dae5e74f0aaffd715b7ee1b591813c
C019 | sha | T5\cl1313_keyan10\work\WF_RECEIVED.txt | aca1d24037e79b786fe40ec5311eae863fd6bb6b70b41fdbadf6396b8e1f0570
C020 | sha | T5\cl1312_keyan10\OWNER_WF_DT_CL1312.txt | 5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b
C021 | sha | T5\cl1314_keyan10\r2\paired_r3.py | 5f168bec65c039d82f2981c1445d0980ddfe68430c9332ae1c6b90ab4d8a0839
C022 | sha | T5\cl1314_keyan10\r2\item7.py | 096cafa0155d5977d27374671ca40dcee2d4454bc50891a711d758e038f17a3c
C023 | sha | T5\cl1314_keyan10\work\rv2.txt | fbcad7212d7da15659c780f6d0d626cfe5237dc3f56bf798de74e7d74d2a97f3
C024 | sha | T5\cl1314_keyan10\RECONCILE.txt | 404228558acd4ce91b7d9a98ec57f1d18c3fad8cc9e79adc9a9be04b08a638de
C025 | sha | T5\cl1314_keyan10\wf\contrast.py | 7b462db2d1cd86584907dd5156d002b0957fdd07e8db02d92787574567aee4f9
C026 | sha | T5\cl306_womd_wrapper_port_and_window_order\SPEC_CL306_v0_2.md | 0bc77729cd21eeb438cda8ba6f5c9e86e7cf022a91427f992a8d33b65e7bf863
C027 | sha | T5\cl1314_keyan10\r3\receipt.py | 9ca19af1671ad46bf9e49f60ebb3eea2c49491ab7fe7ce0f7d197d4c473cbfae
C028 | sha | T5\cl1314_keyan10\r4\later.py | b2102188d0ea1d07777844649d4f367cebe13913e511f1fdaf199b538d620000
C029 | sha | T5\cl418_execution_amendments_cl306_cl308\out\AMENDMENT_01_SPEC_CL306_v0_2.md | ae30fa22241124d7ca45517253cb4a0915619d06fb91c0f78e8d13b0937d7f6e
C030 | sha | T5\cl1314_keyan10\work\rv3.txt | f1c744434e1ca49aae2575aee08f0c5acbdc4cf205d51b2f73671be3ea692582
C031 | sha | T5\cl1314_keyan10\r4\PORTS.tsv | 4ce7863c66ba165087dca49a3b9b19174ec86b3b0fc1d7e5ea1e73322d0bd43e
C032 | sha | T5\cl1314_keyan10\work\rv4.txt | 55180202d12851afb39cde27f339317e5920f3e5fb715a737261c23951d7f819
```
