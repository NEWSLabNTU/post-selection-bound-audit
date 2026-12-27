# Wayformer nuPlan 7b 第 3、4 项核验时间说明

Tier 3 - 提早打开原拟合物会违反封存界限。〔[C01] 330、337、351〕
Action: none
Kind: supplement

本说明限 2026-12-22 的 issue13_r3 候选。与 [C02]、[C03] 同时交审，明确 [C02] 第 22–30 行所称读前核验的证据和时点。原件不改。尚未签发，不含任何实物操作或接标签权限。〔[C01] 331–351 [C02] 8、22–30、91–93 [C03]〕

**首次拟合时已核。** 2026-12-20 三颗分别为 wf20261006_a01、wf20261007_a01、wf20261008_a01，按各自原绑定、同一份 CODE43、首锁、原公开回执、实际退出与两端对账确认。系统、绑定、回执、交接、首锁、终态、前件、时间及原日志摘要逐颗采用 [C04] 的 systems 原序，逐一对 [C05] 和 [C06]。06 早先未调用的中断仍保留。证据仅为 ACCOUNTED_DECLARATION_ONLY，不据此声称有独立不可改写的归档。〔[C04] [C05] 7–21 [C06] [C07] 67–111〕

原包 [C08] 内 review/CODE43.projected.sha256 对应 [C06] 的 manifest_sha256。按 draft/code/cl449 下 worker.py.review 第 337–373 行，拟合进程已写入、实际读回、逐字节比较，并在去掉读权限后才交出成功记录。seal.py.review 第 189–258 行把解释元数据与全部数组、独立 N6 和 S 的参数及选中行、数值阈值与原格号、继承项、N6-1se 的 m 与 SE 或空字段和原因、P_diff 的状态与标准化逐一对原拟合值。完整摘要同时覆盖元数据与数值。此处依原运行证据和入口程序核实，未重新解码。〔[C01] 337、351 [C04] [C05] [C06] [C08]〕

**签后、读取确认输入前。** 独立受托端核上述三份原记录、被验证的入口版本、整体成功状态、首份成功顺序以及绑定和完整交接摘要。对 [C02] 第 26 行列出的盲拟合内部字段，依据上述拟合时检查及原成功链核验，不开封，不另读私件。最终分析程序、参数所属拟合物、适用的合成回执和实际封存时刻须据实绑定。另按原授权独立核首轮参照 MANIFEST.json 及九组 33 件，三份历史锚与其余 30 件的当次核验分列。缺证停在相应阶段，不补拟合或倒填时间。〔[C01] 330、337、351 [C02] 22–30 [C04] [C06] [C08] [C09]〕

**获准无标签套用时。** 受托端先独占核销并核同号访问记录，确认三颗各自的原身份和独立凭据，齐备后逐颗只取一次不可变交接字节。以同一对象核完整摘要、解码、核模型及列身份并套用对应参数。P_diff 也仅在该颗此时消费，不重开开发输出。共同键、各动作、参照选择、难度分与切点和格号、供体图、名额缺口、暴露标志与两档命中键在任何后续标签连接前私封。原行政凭据不能代独立受托确认，程序合成不能代实际服务。〔[C01] 330–331、351 [C02] 24–30 [C10] 20–38 [C11] 23–81、132–179 [C12]〕

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C02 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031
C03 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\INDEX13.json | 383a1e872d3d0aa5c5cb60f206d934bd9754723b835e3414ca52342dab294af4
C04 | sha | T5\cl1330_keyan10\wf\approval22\desk22.json | 9b0b270a050f58c2661561e05f91bc2640b0341303feacbe1229fefe4a024b48
C05 | sha | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\REVIEW.tsv | 3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0
C07 | sha | T5\cl1330_keyan10\wf\approval22\desk22.py | 31e4f2e08a92452fcaf07f1c9958ed3f8d00c6e5453cb6ac2c11b86b321cce8c
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\WF241_B_REVIEW.zip | c601fb9c5dcf85c6235d70315e2e77e0591afdefa5a7a67711d08792311d361a
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\WF241_OWN_BASE_CATALOG.json | c5f56c9bc4e241d1d71f334624e3a61cdcb2a13b63b1678bd470c786e90f4fb4
C10 | sha | T5\cl1330_keyan10\wf\approval22\archive22.py | 38f7449df427e3e95233a755171937ebb8e469b8ef077361bf4d5d33f45ffa7a
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\verify22\apply_session.py | add107d48f49895f2cf86690686b52ad4e27435b3698f58aa25ae27d44309297
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\result.json | e1d23dc64aa9a1a17b6751091c7a4bd325854838e504513370e7fca5a61ae32f
```
