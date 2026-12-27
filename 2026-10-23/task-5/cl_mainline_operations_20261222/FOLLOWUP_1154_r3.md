# 八格复查后续　实际执行与原拟合核对

Tier 2 - 核对单次许可的程序、装载和启动，防止把启动、模拟或退出混作论文结果。
Action: none
Kind: supplement

2026 年 12 月 22 日，台北。补充[五模型八格复查](EIGHT_REVIEW_1136_r2.md)，不改原表和既有授权。下列为各自观测时点。[独立复核输出](ADMIN_1154_OUTPUT.txt)由同目录两份本机复核程序产生。〔[C01][C02][C03][C04]〕

## MTR nuPlan 07

- 只对 07 开发集的七项无标签核对、四项比较签发 MT07NU118_20261222_A01。完整接收路径以模拟件检验，并另作六个错配反例。现场安装与数值比较的真实证据另计。〔[C05][C23][C24]〕
- 原岗在本机按清单补核 43 项。118 的 GPU1 在 11:52:07 余 19058 MiB。已核原单、程序包、安装入口和角色表的对应。安装于 11:52:28 交回正常退出，框架为 PyTorch 2.11.0+cu128 [C08][N01]。〔[C02][C04] 6 [C06][C07][C08]〕
- 先起第 3 项。11:52:58 有开始标记，11:54:28 可核到本项工作与控制目录，当时未见退出、完成或停止标记。仍缺数值比较与接收，未获正式生产或评分许可。〔[C03][C04] 17 [C05][C09] 5–12〕

## Wayformer nuPlan

原盲拟合三颗均从当时的实际签发件和审查包核对。43 项程序的摘要与三份首个成功回执一致，三个不同的交接摘要各自对应本颗。核到首锁及退出的三对原日志。对内部数值的原核验由当时的拟合进程完成，本次只核程序和成功记录。历史归档只有声明与对账，未独立证明归档不可改写。〔[C02][C04] 1–5 [C15][C19][C20][C21]〕

[范围 r3](../cl1330_keyan10/wf/approval22/issue13_r3/SCOPE13.md)、[清单](../cl1330_keyan10/wf/approval22/issue13_r3/INDEX13.json)及[核验时点](../cl1330_keyan10/wf/approval22/service_pc01/FIT_TIMING.md)须合看。签后、首次接触确认输入前核三颗原记录和 33 件参照。到套用时才按颗取一次原封存件。三类接口现有合成证据不能证明真实服务或实物流转。本次候选不加两项配对带，不含单行证书或接标签。仅负责人可签第 13 项，之后仍需实际核对窗口和掩码。〔[C15][C16] 22–30、38、50、64、80–93 [C17][C18][C22] 14–16 [C25] 17〕

## 三条 WOMD 在运行的实验

| 项目 | 本轮可确认的进展 |
|---|---|
| DenseTNT | 11:53:06，正式首读 06、07 已闭合，08 已预约未闭合。原进程到 11:54 仍有 CPU 增量。未收主表。〔[C03][C04] 7–14 [C10][C11][C12]〕 |
| NDPNet | 至 11:54:11，三路均有 CPU 增量。按各自进入的下一组推断，至少越过 6、4、4 组，共 14 组。未见整桶退出。〔[C03][C04] 8–15 [C10][C12]〕 |
| MTR | 139 机时 11:49:28，08 单动作证书已提交 3428 窗，1920789 / 3150786 个动作，按动作数相除约 60.96% [C04][C26]。区间约每秒 30.64 个动作 [C04][C27]，不能外推为完成时点。原 07 问题保留。〔[C01][C03][C04] 16 [C13][C14]〕 |

```claims
C01 | sha | T5\cl_mainline_operations_20261222\EIGHT_REVIEW_1136_r2.md | 1d65f1b0a66db6d95eb785af57d59a641713b6beabc6068b6e7e82574418a9ba
C02 | sha | T5\cl_mainline_operations_20261222\check_deployed_1153.py | f2aff02a5ae2dfa6175e2027a6286ad9959564b219531eec150f844f0cb50ad9
C03 | sha | T5\cl_mainline_operations_20261222\check_admin_1154.py | 71deb9290ab3fad24466ce846f783584afac73e9b2ce258aaf6563022a4a0baa
C04 | sha | T5\cl_mainline_operations_20261222\ADMIN_1154_OUTPUT.txt | 0a4b1ef646b4eecb711351d443b306a31ba170ca701acaaced091d6d124e9b41
C05 | sha | T5\cl_mainline_operations_20261222\MTR07_DEV_CHECK_A01_r2.md | 4be8622918b785073b5d5c4c6e38ca20a7997949f3b60ad0272d484a0737a3b5
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_manifest02.txt | cfe2da4982247325985a1cd849aade313b266c018b5cad86a93a96ff8df18965
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_admin01.txt | 19559ccd09388c1c22a202fcf579c58cbc7c9815bc29c629be14576bd2716558
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_S000.txt | 21788788c52e72dfe16d23c9c9d31a3c2066de805006519eaf7a262342b9a3f9
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_admin02.txt | d3538eee54acddb5bf15233864acca224ff3ac59a3052c0e042d96bd517a0354
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10440_10.4.42.241\stdout.txt | 6c39c59b7bba2600d327f3fda0c3f7a86be9d017fbaaf5c52802ee704d1c8687
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10441_10.4.42.241\stdout.txt | f0d99bd418e2c49f44b424ecffac9f77ba0a54395f3ef959d503835fa42fef7f
C12 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10442_10.4.42.241\stdout.txt | 3a4eac7411cea1a34d968b6fed1773e91dd25907275ff4ec0974d6027be44065
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\phaseC08_1118.out | 862c8951846432eef65ff8c66dbb062b85a5b251260b145bbfe391a83892a590
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\phaseC08_1153.out | 656a00256300e64ac43fdf7fd32800d5d2a69c8b94d2602a5b5ce72207552744
C15 | sha | T5\cl1330_keyan10\wf\approval22\service_pc01\FIT_TIMING.md | 2a459db1c05b29ff690bbf361e63849abc5a954337f685168d3af25ef7b86b51
C16 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031
C17 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\INDEX13.json | 383a1e872d3d0aa5c5cb60f206d934bd9754723b835e3414ca52342dab294af4
C18 | sha | T5\cl1330_keyan10\wf\approval22\service_pc01\records\hooks02.txt | 956c9c53aa45586a72dc25e0ca667bd86e511ad9db12ee3d725e9784dc4d37b3
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\WF241_B_REVIEW.zip | c601fb9c5dcf85c6235d70315e2e77e0591afdefa5a7a67711d08792311d361a
C20 | sha | T5\cl1330_wf241_cuda_issuer\ISSUED_CL1330.tsv | 302d7cc582baf6870077938dc077ec60a84c2f2579f52478cc16ae1bd1e1b436
C21 | sha | T5\cl1330_keyan10\wf\approval22\desk22.json | 9b0b270a050f58c2661561e05f91bc2640b0341303feacbe1229fefe4a024b48
C22 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40
C23 | sha | T5\cl_mainline_operations_20261222\CHECK07_REPLAY.txt | 96e9b3f80188adba116399756eb57bbb9707221b8dcdb0ec48264826d2656ce0
C24 | sha | T5\cl_mainline_operations_20261222\CHECK07_INTEGRATION.py | ffef8d59555d065ada02257d6f80368f739cea33c0462d16ac271f87c67a795c
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\RECEIPT_PC22.md | 75bb12d2bf8d553b5833ea1924ef2b8084c491c0960cca4edefb47238a43fbb4
N01 | nonvalue | 2.11,.0 | PyTorch 版本字符串的两段，完整身份见安装回执 C08
C26 | value | T5\cl_mainline_operations_20261222\ADMIN_1154_OUTPUT.txt | 16 | ^3428 1920789 ([0-9.]+)  | 60.96% | point | single
C27 | value | T5\cl_mainline_operations_20261222\ADMIN_1154_OUTPUT.txt | 16 | ^3428 1920789 [0-9.]+ ([0-9.]+)$ | 30.64 | point | single
```
