# 28I　MTR nuPlan 开发 N10 本机验收计划 [C3111][C3112]

Tier 1 - 混入主账或把缺证写成签收会错报进度。凭独立派发和手例定位，保留原件 [C3111][C4]。
Action: none
台北 2026-12-28 22:26。第 07 版 research-core 和 research-analysis 摘要见第零步第 28、30 行，核对纪律 v4。局限本岗 aux_28i 目录，输入只含本计划、脚本、相邻文证与手造符号。首份输出写 records/accept_i.txt，仅供接收接口核对。不接站，不计算研究量，无外部花费 [C3111][C3113][C3114][C27][C1800]。

## 边界 [C3120][C4]

总表第 29 行 N07 至 N10 分颗列证。仅 06 沿用已列两件零幅和四件正幅的结构。07、08 样例故意给不同的虚构清单长度，真实清单须从各自适用登记取得。方法计划第 9、12–15 行只用于区分排序、抽次、尾批和两种原判，未授予正式用途 [C4][C3115][C3121][C3122][C3127][C3128]。

本机用 nm10_i.py 的 review_nm10 逐颗比对外部已认证的符号投影。以下每行均由同一检查脚本执行，SHA-256 732dc251196d3d1d66ff0fd7e3d5d21fb5d84edd54874a0f127eb36c4e26c484。完整样例只收 STRUCTURE_ONLY。所有样例逐项要求不可执行、调用前后输入一致。先核同版脚本、计划填时摘要及回执，结束复核，不复跑旧手例 [C3116][C3117][C3123][C3124][C3126][C1800]。

| 性质 | 检查脚本 | 正例 | 单字段反例及预期 [C4][C3117][C3120] | 依据 |
|---|---|---|---|---|
| P1 适用 | nm10_cases_i_r2.py [C3117] | 三颗各自分别声明评分或影响量 | 仅将适用改为未知，待补 PENDING_APPLICABILITY，显式不适用另列 | [C4][C3120] |
| P2 发令与收件 | nm10_cases_i_r2.py [C3117] | 独立同颗生产令、实退和回读齐 | 仅换为普通生产用途，拒收 BAD_ORDER | [C4][C3128] |
| P3 批次覆盖 | nm10_cases_i_r2.py [C3117] | 齐件可乱序到达，登记序和覆盖身份不动 | 仅改一件的覆盖标识，拒收 BAD_COVERAGE | [C3111][C3115][C4] |
| P4 零幅 | nm10_cases_i_r2.py [C3117] | N2 对 V，N1 对 R，同颗同批逐件取原判 | 仅将 V 改为 R，拒收 BAD_ZERO。原判未过保留 STOP_ZERO，缺判留待补 | [C3121][C3122][C3125] |
| P5 主账隔离 | nm10_cases_i_r2.py [C3117] | 仅把正式账作为零幅参照，噪声令与回执各自独立 | 仅把评分许可标识换成主账标识，拒收 NOT_SEPARATE | [C4][C3120] |
| P6 用途与终收 | nm10_cases_i_r2.py [C3117] | 噪声专用许可与同批影响量回执对应 | 只留评分许可却请求影响量，拒收 BAD_PERMIT。缺许可与缺回执分报 | [C4][C3120] |

逐例输入和预期均在 C3117 第 37–157 行。增列同性质的单错例，含布尔真与整数混用，先于首跑订正手例变更检查的类型区分。各令及签收标识均按独立事项编号，不能从这些样例认定现实来源、实测覆盖或获得权限 [C3117][C3118][C3125][C3126][C4]。

SUPERSEDED-OK AUX_BOARD_20261228_r11.html 此处只沿派发所点名的开工基线，不替换后续总表 [C3111][C4]。

```claims
C3111 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_28I.md | 545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7
C3112 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_28I.txt | 6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c
C4 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_BOARD_20261228_r11.html | 42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3113 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\step0_i.py | b7369d5b7df1dd6bacb16186a9e59cb0c49a78680558f14408c4c071c13b6111
C3114 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\step0_i.txt | a20bdb38360c3b5aa49a3d23ab32eaef36f6cb12fea5fc135e36acf95862bb10
C3115 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\ACCEPTANCE_PLAN_NOISE.md | 103e8fe8dc8fd0620f4786f42d0b1388071e790a05157d183ed9c24c6c590498
C3116 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_i.py | 0fb5976966db20030a2953913e57f3eb509f3f88ba02766249d66f6db61470b9
C3117 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_cases_i_r2.py | 732dc251196d3d1d66ff0fd7e3d5d21fb5d84edd54874a0f127eb36c4e26c484
C3118 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\cases_design_i.txt | 6246d468c32eae48400ee581d68c3f71b77e591a2fd37994d29a06a35b4c8955
C3120 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_28I.md | 11 | contains "N10 补按颗适用、零幅与主账隔离的本机接收校验"
C3121 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\ACCEPTANCE_PLAN_NOISE.md | 13 | contains "零幅 N2 等于正式账本"
C3122 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\ACCEPTANCE_PLAN_NOISE.md | 14 | contains "登记的 R 门"
C3123 | line | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_i.py | 145 | contains "def review_nm10("
C3124 | line | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_cases_i_r2.py | 68 | contains "v = m.review_nm10(**row)"
C3125 | line | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_cases_i_r2.py | 124 | contains "passed=1"
C3126 | line | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_i.py | 120 | contains "def may_execute(self):"
C3127 | line | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_i.py | 176 | contains "if seed =="
C3128 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\ACCEPTANCE_PLAN_NOISE.md | 3 | contains "正式噪声账本要另行放行"
```
