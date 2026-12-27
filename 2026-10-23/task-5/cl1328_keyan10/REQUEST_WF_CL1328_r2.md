# CL1328 · Wayformer WOMD 本号收货、冻结和正式首读合并申请 [C001][C002]
Tier 3 - One authorized read per seed. Preserve all production evidence.
Action: none

科研（10） · 2026-12-18 17:50 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

**请一次裁定以下甲、乙、丙，依次生效。** 本件尚未签发首读。O 在 17:01:47 交还，三颗各 5,858 窗、148,468 动作，六路退出、shell 及生产外层均为 0，39 项绑定一致。17:42:54 核唯一完成行的订单、正文及交还三项摘要一致。17:47:39 原端复查，%3 死亡，退出与信号栏仍空，身份符合，无失败锁。不再生产 O。[C005][C006][C007][C008][C009]

## 甲　只在缺一项行政凭据时生效 [C001]

仅 WF-O-CL1307-a01 的 C2，窗格 %3、进程 3289404、出生标记 16066735。原收货末项及首读预记前 settled() 均要求本进程实见 0。申请只在原身份、原六路与外层、原 39 项、唯一完成行及交还记录全部再次核符，且仅此退出栏空白时，依据整套凭据确认行政收货。**永久保留 C2 退出码未知，无法证明其在输出完成行后也正常退出。** 不取备用进程或内核旁证补零。若已得真实 0，走原规则。真实非零、信号、身份冲突、观测失败或其他异常均停本号。[C010][C005][C006][C011][C012][C008]

[两处最小差异](D:/Codex/2026-10-23/task-5/cl1328_keyan10/wf/delta_r2.diff)以同一裁定原文摘要绑定收货和首读。差异静审结论见回执。生产和旧记录不改。[C013][C014][C015][C016]

## 乙　甲收齐后，先冻结再落实时间戳 [C001][C017]

沿用 v0.6 三读方法及判句冻结范围，本次执行仅限丙。精确采用 CL1327 [81 件计算包](D:/Codex/2026-10-23/task-5/cl1327_keyan10/cpu/wf24/WF_AB_DRAFT.json) 的 A 项，代码清单 以附件 WF21.json 的 code 全部条目为准 [C018]。绝对容差按原损失与 S 比较 1e−7、特征 1e−10、抽样前缀 1e−9，零相对容差、离散选择严格一致。保留 N6 原生投影单位。P7、WF9、训练私表、人工正控与 O 全部复用。[C019][C020][C021][C017]

行政层仅换入本件收货模板及 control24.py，并同步其目录、清单、准备、父端与接收端绑定。实装逐件核回及受影响绑定独审通过才生效。按真实交还、冻结、时间戳、许可生效顺序留证。[C015][C014][C022][C023][C024][C016]

## 丙　乙生效且原条件全齐才准一次首读并交论文汇总 [C001]

限 241 原域 CPU，WF-MAIN-CL1313 三颗 06、07、08 各 a01 一次，原不需噪声的第 1–8、11–15 项。独立受理，原排他登记，三颗封签齐全后逐颗预记。原端一次认证并在内存核 5,867 件资格，九例外仅核身份和第 21–50 帧有效位，5,858 成功窗同流主算与独算。各颗原生减 CV 配对带上端严格小于零才用对应训练表及 12b。零颗留门及缺格，一颗单报，至少两颗按原规合并。真实现场保留 12 GiB 进程检查，至少 20＋4 GiB 与其他未计承诺，资源足即接，不等 MTR 空卡或 K6 科学结论。[C022][C023][C025][C017][C019]

申请同次完成预处理、三颗及合并共五路提交，真实退出和摘要核清后，仅将已提交的资格和标注计数、过门量、阈值、同颗同窗同折同支持的 B、W3、B−W3、W4、B＋W4、W2、W1、B＋W1 及原带和原判、原生 S0 与既选 S 的六路最小 ADE、首选及最小 FDE、空菜单／非空弃权／执行、正负部分解四量、两项净收益和反向代价、事后二选一 R、阶段峰值交负责人。O 对 F 同输入三颗首选变化均为零，只并列两臂环境和偏差，不扣底、不筛窗。[C010][C006][C023][C026]

保持 downstream_release=False。仅授权上述汇总从原域交负责人，原始键、逐窗、私表和掩码留域。收表异常保全已提交结果，不重读、不重试，不含后续读数、噪声实验或新增用途。[C001][C023][C017]


```claims
C001 | sha | T5\cl_mainline_next_after1327_20261218\NEXT_KEYAN10_AFTER_CL1327.md | feebbc708148b71600cda9e39ad79acef692a1885104bbed8a8fa742fc25b8d2
C002 | sha | T5\cl_mainline_next_after1327_20261218\CLAIMS_NEXT_KEYAN10_AFTER_CL1327.txt | 897344189f1680e9dc6cc192930e1b86cfce535fa347ed83e4b5f0f4b170d935
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl_mainline_next_after1327_20261218\C2_ORIGINAL.txt | 5c521498aea0c4f92e66cb498b5b7fed683245fc8935c93b1297a9affdaad212
C006 | sha | T5\cl_mainline_next_after1327_20261218\C2_CHAIN.txt | 7cde68815ddd7548b925cc45dc12e2c5c827857320f80eec5f80b5edf92de526
C007 | sha | T5\cl_mainline_next_after1327_20261218\RESOURCE241.txt | d82237e68e3274711932d826dc92ec972115eff3af386c3eb8d6bd6f2ba40238
C008 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9766_10.4.42.241\stdout.txt | 440945b171c400cddd8b4ea6c27ca4fde13c310815191984b1cb14e96bf03dce
C009 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9766_10.4.42.241\meta.json | 4f58d0d4ca7a2bfbd6cdd6d38daba3246ba46897be551a89be85c5ae98a8269a
C010 | sha | T5\cl_mainline_review_1327_20261218\REVIEW_CL1327_r2.md | afd0034235eef7092f036fa16da377bd7026b750eb2ca317488b8995acc99289
C011 | sha | T5\cl1327_wf_origin\r3\receipt26.src | 5ac82c20cc5911030588228acbe22b21b86388786da1e7c76e76e2bd80a35083
C012 | sha | T5\cl1327_keyan10\cpu\wf24\control24.py | a1d90fb22dd4cda9920303fa29064243bca2ca7da77881f5b2bad3c5266b23e9
C013 | sha | T5\cl1328_keyan10\wf\delta_r2.diff | 63f97e3551f1ef8c1f9b0b6a133c767b5251c1e6146f093c694aa80c67c88b29
C014 | sha | T5\cl1328_keyan10\wf\final28_r2.src | 973b2549c9786ea94ff9610310bb54667f608cff23d9db90f8eb5a9a8f384d72
C015 | sha | T5\cl1328_keyan10\wf\control24.py | d7407056757e17068142eef4dbed3a611fe42f824e8b22ed128c54e34997a8a5
C016 | sha | T5\cl1328_keyan10\work\review.txt | 5f2be658254e12861340b77a05db53bfab153c2c9ae0391b5aae71f9333cde98
C017 | sha | T5\cl1315_keyan10\REQUEST_WF_CL1315_r2.md | 257401b2a6a4c477f7d6653f986a06ec34686d1eac9d9071d3020970c2f78684
C018 | sha | T5\cl1327_keyan10\cpu\wf24\WF21.json | 1dfd48f660043d1cb5282581df3054f836c4e4704557e1c7980eb44e6e128fe1
C019 | sha | T5\cl1327_keyan10\cpu\wf24\WF_AB_DRAFT.json | 2065b3e99ebca190ac392f43fb5e6eb88f3388a19de2ec54231bacf7d355cce7
C020 | sha | T5\cl1327_keyan10\cpu\MANIFEST.json | fdb2170a523ddc22dd1e39cefb5443a7e1097f1e1a28708202142feeb66ceb28
C021 | sha | T5\cl1327_keyan10\work\cpupass.txt | bc0790691c3ec9810318dfa29653d7cbb2f1e384a84ee3e4605ee1477953fa78
C022 | sha | T5\cl1327_keyan10\cpu_parent\issuer27.py | b3291ad6930a5ae550e24fc272318cae5c2bd2b7ba237dd7336f4b7a7889d8fd
C023 | sha | T5\cl1327_keyan10\cpu_parent\receive27.py | daf9396f6141134b5a74795f5c02eb495b3288c6c518def28e727e551018f35d
C024 | sha | T5\cl1327_keyan10\work\issuerpass.txt | 8b30bf8b75f939962062335351493db88407de6ccb919a0817181529f5c5fa5f
C025 | sha | T5\cl1327_keyan10\cpu\wf24\site24.py | bb420669e8c73832cf98d89de10b6ab68b891aab0184779fb87c5fa18963cec8
C026 | sha | T5\cl1327_keyan10\work\recpass.txt | 67de00e5c951a7802ce8f9e50a2e8547a4a74447b37eb4028ec049ed609dc5b7
```
