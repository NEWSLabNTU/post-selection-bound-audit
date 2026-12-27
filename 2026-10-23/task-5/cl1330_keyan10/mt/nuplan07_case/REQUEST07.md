# MTR nuPlan 07 单号核对整案

Tier 3 - 错误的配置或重复发单会消耗唯一机会。保留原记录，发现不一致即停在原号，交原负责人处置。[C08][C14][C31]
Action: none
Kind: supplement

**只供审查，尚无新号。** 范围限 118 GPU1 上的 07 开发集无标签核对，使用本页及所引的固定文件。主线核定范围并给出新号和授权原件，科研（10）与 118 原岗分别核实原文、编号、期限、整案摘要和角色，原岗独占传送和执行。文件摘要只核原件一致，不能自行赋权。禁止借用 06 的生产令、沿用旧 07 整包或创建 08 参照。无生产、真值、留出或论文出表权限。[C08][C09][C14][C31][C32][C33]

## 可用件

本机目录为 T5\cl1330_keyan10\mt\nuplan07_case。以 CASE07.pyz、CASE.json 和 desk07.py 实施。包内 ENTRY07_r4.txt 为命令参数表，ROLES07.sha256 列定原文件，均可直接审阅。prepare_case.py 仅用于打包核对，不参与现场调度。静核检查了 19 个成员，13 个部署文件，41 个已有代码摘要，18 个原角色。七条命令及四个比较与受理参数逐项核同。13 种文本只在内存生成，未接站或运行现场入口。[C01][C02][C03][C04][C05][C06][C07][C08][C09]

A1_DERIVED_FROM_06_SEED07.json 由 06 原件仅改顶层 seed，限 20261007。WEIGHTS_07_E40.json 绑定该派生件、原第 40 轮副本和训练号。原 06 文件不改。该参照是派生件，未取得 07 的独立实物配置。已有五次配置解析和覆盖字段比较，保留现场原模型解析、五项数据字段例外、全张量严格载入、权重及意向点核对。原模型说明中的默认种子文案不决定实际模型身份。[C13][C14][C15][C17][C18][C19][C24][C25][C34]

## 授权后怎样执行

1. 协调岗和原岗核同一份批准原文。先核外层总清单和相邻文证，核实批准的卡、11 个任务与 7 个估量、有效时间、核销和同号接收范围。原岗只用固定的 run118.py 及原 transport.py。原通道核站点密钥，保留原脚本及每次输出、退出和时刻。各阶段只接受同一个号和同一个批准摘要。PC 复核命令为 python -IBS -X utf8 desk07.py verify。[C01][C02][C04][C08][C27][C28]
2. 在整案目录按下列格式逐次使用。RUN118_PATH 指 C27，SCRIPT_PATH 与 RECORD_NAME 取本次 prepare 输出。ID 由原岗领用，GRANT 为实际授权原文文件，SHA 为独立获准摘要。下列变量均由原岗替换，命令不含实际批准。仅 GPU 作业带最后一项整数，表示本次仍未反映在空闲显存的其他承诺 MiB。输出的脚本路径、摘要及收据名由原岗复核，再由原岗用同一通道单发，TIMEOUT 取许可内足够覆盖该单项的秒数。禁止空白许可、复用编号和二次发送。[C03][C04][C08][C27][C28]

```text
python -IBS -X utf8 desk07.py prepare ID GRANT SHA STAGE [UNREFLECTED_MIB]
python -B -X utf8 RUN118_PATH SCRIPT_PATH RECORD_NAME --timeout TIMEOUT
python -IBS -X utf8 desk07.py accept ID GRANT SHA
```

3. STAGE 首次仅 install。由原岗在受理范围内对独占路径、主存、盘、挂载、环境及设备核现况。现场保留 E=/home/thsxw/mtr_eval_118_20261212 和 P=E/prod_r1。受控整包仅在 P/tools 下按摘要定名一次写入，旧 A1 不作目标。07 派生参照及新说明到 E/payload，07 配置、监督器、作业与顺序表到 P 下相应位置。本次台北时间 2026 年 12 月 22 日 11:09:34 原回执只证明当时 21 个作业落点、日志根、旧说明拟落点、监督器、评估配置及作业目录未占，未证明新增派生件或控制包路径未占。权重与输入仅有当时的文件状态。新装前逐处拒绝已占、旧续跑痕迹和程序漂移，核 16 个入口、原代码、已有解释器和包。原 118 记录为 Python 3.10.12、Torch 2.11.0+cu128、CUDA 12.8、cuDNN 91900。现场按本机实测核并记录 NumPy 和已绑定源码。未用其他 GPU、未加载模型的环境核验不替代实作业的版本与标志核对。[C02][C03][C05][C08][C16][C19][C24][C29][C30]
4. 逐项使用 1 到 7 中的原序号，串行不重叠。原岗选取按原顺序尚未执行且实余足够的独立项。按顺序预计新增 19307、19297、6949、19257、10985、2623、19001 MiB，包含原观测基数。实余只扣未兑现承诺。11:09:34 的 19058 MiB 仅支持当时 3、5、6、7 的各自估量。无需空卡。作业 3 为 8 个进程，其余各 3 个。六项固定 32 窗，作业 7 核全部 2915 窗。保持批、置换、输入、软件和检查阈值。原监督器先读窗口清单，禁止用来试空闲。仅当外层明确 NOT_ISSUED，尚未预约的项才可留待同号再核。任何已预约项，包括启动后拒绝、断链、超时、退出未知或非零，不再发送。按原号留证停报。[C02][C03][C04][C07][C08][C16][C20][C26][C29][C35][C36][C37][C38][C39][C40][C41]
5. CPU 项依赖明确。K6b 等 2 和 3，K5 等 2 和 4，K6a 等 2 和 5，K7 只等 7。K8 用 1 和 6 已有结果。原四个比较各一次，保留 1 mm 判据及超 0.1 mm 的逐项查因，含原始动作三种摆法，未裁定前不释放生产。K8 任一不符即停。原始结果、诊断、窗口身份和差异细节留原域，无逐窗或预测传出。[C03][C07][C08][C21][C22][C23][C31]
6. P/log/checks_gpu1_s07 独占，父进程锁覆盖每个阶段。按阶段写预约，等原进程真实退出，再核原件并出独立摘要回执。PC 脚本原件和接收文件独占，拒绝跳过未闭合项。每项核同号、固定路径、原程序、退出和对应文件摘要。头使用实测 flags.matmul_precision，禁止取手填精度。全部 11 项齐后只发一次 final，原端重核原件并作原判定，只回 7 份结果、7 份头和 4 份比较的行政投影。原域保留全部数值判定，超线处置另按原合同。身份合格本身不放行。[C03][C04][C08][C09][C10][C16][C21][C22][C23][C24][C25]
7. 原岗核对真实进程和通道事件后，在原独占交接中将上述同号证据交给协调岗。协调岗仅在 PC 运行一次 accept，取此前 11 份单项回执中的原件和投影摘要作外部比对，核同号、程序、权重、A1、装批、实测精度及比较来源。PC 持久保留本次 reserved 和终态。任何冲突均保存原证，禁止重建票据或用 judge07 独立收件。此前 22 条反例仅覆盖替身身份接口。现场鉴真、作业进程、实际版本、远端回读、锁和通道尚未实测。[C03][C04][C09][C10][C11][C12][C14][C15][C27][C28]

```claims
C01 | sha | T5\cl1330_keyan10\mt\nuplan07_case\CASE07.pyz | 4f9c5584420ee08bfed1e82c0b19a0e7ffc4dbe3f938a75b9b33198e96b13d95
C02 | sha | T5\cl1330_keyan10\mt\nuplan07_case\CASE.json | 963dac90cc47953f794adb5d5e970e34bd499da5daca29e4f515ace5cfa28fd9
C03 | sha | T5\cl1330_keyan10\mt\nuplan07_case\case07.py | 894f4ecff6c050a9ff1b861c11d79e986cbbf74b92302df26f9aef7c06ac9f71
C04 | sha | T5\cl1330_keyan10\mt\nuplan07_case\desk07.py | aca7d8cd6ad1748d8862aa3d947c4f8012b9816565241454f0120ab1236c13d5
C05 | sha | T5\cl1330_keyan10\mt\nuplan07_case\prepare_case.py | 17dcd934c4da5faf4174467feaf3a9ecdcfb2d373799d2b23bad28fb6f82a002
C06 | sha | T5\cl1330_keyan10\mt\nuplan07_case\static_check.py | 5edf776044b75a4a67e72f760c762f0360641f4bb15f732e0f5a42ab5a348778
C07 | sha | T5\cl1330_keyan10\mt\nuplan07_case\STATIC.txt | 4bf0cecf0e478dab4b795f16c75e65e6de017043c9bc6956cc2ad511a21f2ad9
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\ENTRY07_r4.txt | 5f3efa0197478d708a138b90fc9807712b5b605431921ff26ac6fdb17cb2c40b
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\ROLES07.sha256 | 89ceb92561d201e332fb3883c6d28591aa912344ad7044c82f0b0a452d9f1c97
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\receive07.py | c60ba79e7ffe6bb0692e2a5b948d8bb15bf9cc4b62d05cb7f1b6c9f173005a4d
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\PRE_RECEIVE.sha256 | d03374a2174fc54a45c5dffefb8ef3ed60bbc463ca723562e249c1d3023e4807
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\RUN_RECEIVE_01.txt | 71d9b61563feb0d79fcd2732b74bc4c84eeec0d0c57e1305c7be796fe80a8cce
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\RUN_RESOLVE_02.txt | 94374f97657e9cf761b5676c045a99a100fc063f5eb3a5805ec7fd6f78741a5e
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\REVIEW07_REBIND.md | 05cf1b394b2a0c6200b7ce9f2b814db9890f56c701517a6366335400d872e01f
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\CLAIMS_REVIEW07_REBIND.txt | 16968d3b992162eda31f5673b589c0ba46287e7ea9d0e2825c0d32d35c7feea5
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\replacement\payload\WEIGHTS_07_E40.json | 8814d9ceda863e6bce8ae9757c29e671e9d9df0dd879a4382967982e95c82fe7
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\replacement\payload\A1_DERIVED_FROM_06_SEED07.json | b45874cd1a51206ffdc769c25e7d46f7427597ebc25401da403c6c41581edffb
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\payload\EVAL_07_118_GPU1.json | 48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\ORDER.txt | 600a182cb6385ab4bbbd7cff81a892a32474edea7d7886eacc98b05ded4ec05a
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\PAIRS.txt | f29fb3058f7e4c4e5a2edb3352efe999b12381bcf174cc81808ea931ce661fa7
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\compare_ledgers.py | 8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\tools\judge07.py | c0620b9be9a33968ce01684b90b6f9a99a4bd0995774dc55d034d8b48cdba889
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\formal_model_118.py | 643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\mtr_adapter_tp.py | 6580fd95caaf7f216aa2072adae5050527f32f97f0fe9aa6505487ef7aab094d
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\admission07_01\REQUEST07_r2.tsv | 2146b9b6a7820df66fa8bd747b40769d6df41d324bb01439a390c818b19b7b18
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py | 93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6
C28 | sha | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\admin07_118_once_01.txt | 13461925e062a91dcc63083b571ef154db366cf28d31a984679062bb693ae63b
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\probe_118_02_out.txt | 19f9a223c36efb1234354bda1f3df0131d419e76b6a40d81931d146187b1110e
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md | 686611e57ed7168b177ff736f152e0ba97e05a42be0717f327ffd8dadc924846
C32 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_21_MTR_NUPLAN_4090_EVAL_AND_RESUME.md | aa6112f5b565a8c8ab63d6ec0cdf54217ead4e07ca3742673ca9a53d6e98c2f4
C33 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_21_S06_PRODUCTION.md | 5f4bbc7c3e8237d1bed07bce04c2fc4cc592dc727a4585bfbcd4d4f14222170b
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\payload\A1_EVAL_CONFIG.json | 2ffa4d2f987c1713d5ad314ff788716c6d494970f3d8b73d9d84dc6e1433591d
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_future128_s07.json | 782f1edd23193c371cd8c58c3f4fe1f20d4079cb3f59898b16d1ebcdcb71c81b
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_formal_off_s07.json | 9ab5d57b4d3d5a62e6d8ad0292aff9175e070f03b3faf44d63cda581e1f94a31
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_cert_off_s07.json | 25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_formal_perm_s07.json | 5096c913c825eb108e679a30767a3cf02bac0b8c4a8e4d074e076474097919d9
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_formal_batch64_s07.json | c1e65d2c7ac88c0fba6d6e018d7562a4e42c2e522ed6963a99e5f2853140f29f
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_future1_s07.json | b175f0a361464bd131935ec8fa7047641f0b60d21b6a40f33f38483d0d2fcc2b
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_originals_s07.json | 99c75e7e382741b6718cd7fd47abf2de53be105ea0b0dcb2030b1d6a68dcaeda
```
