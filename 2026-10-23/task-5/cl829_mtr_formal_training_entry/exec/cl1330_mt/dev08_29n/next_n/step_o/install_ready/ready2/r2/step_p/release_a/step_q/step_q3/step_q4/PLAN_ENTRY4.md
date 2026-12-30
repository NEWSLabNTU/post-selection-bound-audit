# P06 独立八件　第二阶段导入前审核及装载复核增量计划 [C680][C681]
Tier 1 - 把候选位置当作进程实装会错误放行。保持原程序和旧拒，新接口可退回 [C680][C7607]。
Action: none

## 0　第零步 [C680][C681]
同一任务原第零步及安装先交回执沿用。原单、相邻回执、填时后摘要和本岗原证一致，首个长度拒绝保留，不再碰现场。原 29P 固定位置与本单授权独立位置的差异由另版处理。未见影响本阶段的相反证据。使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。不复测安装，不给第二岗改原件 [C683][C686][C7012][C703][C704][C7175][C7176][C7607][C7608]。

## 1　验收计划 [C680][C707]
另版 software_4.py 5461156c59b6ac73c4a34ddd2806826e3b8aa93d991e2002effee73457daa316 [C706]。模拟只调用本岗接口，八份普通源码只编译不执行，外包门、发行记录、身份、进程、环境岗审查结果与事件用虚构替身。原程序作为文本和格式依据。仅限 06 首步。现行 118 入口和上轮安装均不执行 [C275][C5046][C570][C680][C703][C706][C707][C8517]。

|性质与脚本 [C707]|判据与源 [C680]|正例 [C706]|单改失败 [C707]|
|---|---|---|---|
|位置和版本 verify_entry4.py 4550d4a9a432d1a020c47eda3e436d7b921db7001a100732de0be903ec170e79 [C707]|原方法主体仅差新目录和 06 限定，原三摘要保持，另版三个位置更新，余五分立 [C275][C570][C5832][C696][C697]|包和三件投影回原八件版本 [C706]|单独改发布表一字节或仅给旧三件输入，各拒 [C707]|
|发行与范围 verify_entry4.py 4550d4a9a432d1a020c47eda3e436d7b921db7001a100732de0be903ec170e79 [C707]|发行及部署来源分立，原九件位置和导入审核均符 [C570][C696][C706]|同一 06 批次的独立发布与映射通过 [C706]|分别只改种子、先审标识、单个模块映射之一，各拒 [C707]|
|环境岗接口 verify_entry4.py 4550d4a9a432d1a020c47eda3e436d7b921db7001a100732de0be903ec170e79 [C707]|核部署和导入文件、原环境引用及绑定 [C275][C5046][C706]|同一审核结论与接入记录通过 [C706]|分别仅改导入记录、核准摘要、绑定之一，各拒 [C707]|
|导入前 verify_entry4.py 4550d4a9a432d1a020c47eda3e436d7b921db7001a100732de0be903ec170e79 [C707]|固定新根、先读版本、原键集不叠加五件 [C570][C706][C8517]|原八件版本在新位置的替身就绪 [C706]|单换回旧根或只改导入前一件字节，各拒 [C707]|
|同进程装载 verify_entry4.py 4550d4a9a432d1a020c47eda3e436d7b921db7001a100732de0be903ec170e79 [C707]|九件事件齐全，编译版本、模块来源、别名、进程和事后字节相符 [C570][C706][C8517]|完整模拟到达原写回前，原记录字节不变 [C706]|分别仅改代码、漏一事件、换一个来源、换一别名、改一件后读、换进程之一，各拒且原写回未调用 [C707]|
|补充凭据 verify_entry4.py 4550d4a9a432d1a020c47eda3e436d7b921db7001a100732de0be903ec170e79 [C707]|原岗保管先核补充读回，后交原入口写回，绝不授予权限 [C570][C706][C8517]|两次原样回读，先补后原 [C706]|仅使补充读回不等，原写回未调用 [C707]|

## 2　前提与扫描 [C680][C7012]
只取已核同版普通程序与第一阶段本机候选。版本差异写 records/entry4.diff，原始输出写 records，提交 ENTRY_CONTACT_4.json 作为环境岗可用的新位置对应。先固化本计划并取原门回执，新增核验只运行一次。前提文件逐行分类和 Codex 命令扫描随本轮合交 [C05][C687][C696][C697][C698][C703][C704][C706][C707]。

SUPERSEDED-OK gate_all.py 核对工具按原安装接点已绑版本 [C05]。
SUPERSEDED-OK current_o.py 按原独立当前基准的输入形状 [C275]。
SUPERSEDED-OK native_rows.py 原清单对应的普通源码 [C411]。
SUPERSEDED-OK ledger.py 原清单对应的普通源码 [C412]。
SUPERSEDED-OK semantics.py 原清单对应的普通源码 [C413]。
SUPERSEDED-OK model_adapter.py 原清单对应的普通源码 [C414]。
SUPERSEDED-OK software_p.py 已接收的软件原件与装载接口 [C570]。
SUPERSEDED-OK P06_RELEASE_ISOLATED_29Q4.md 仅本次第一项和共用条款 [C680]。
SUPERSEDED-OK CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt 本次派发相邻回执 [C681]。
SUPERSEDED-OK intake_29q4.py 本岗最近交接处的接单脚本 [C682]。
SUPERSEDED-OK intake_29q4.txt 本轮原第零步输出 [C683]。
SUPERSEDED-OK admin_link.py 原既定模块表不改 [C5046]。
SUPERSEDED-OK SHA256SUMS_CL131_A.txt 原 CL131 A 发布表，限定核本次导入关系 [C5820]。
SUPERSEDED-OK __init__.py 同一 A 表的原包入口 [C5821]。
SUPERSEDED-OK common.py 同一 A 表的 common [C5822]。
SUPERSEDED-OK scoring.py 同一 A 表的 scoring [C5823]。
SUPERSEDED-OK bind131_29n.txt 复用独核三个位置及版本 [C5832]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 原第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 第七版发行依据 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 沿本单指定的工程协调分工 [C7014]。
SUPERSEDED-OK cache_build.py 只用原 A 表对应的指定单件，先前异版仍拒 [C7165]。
SUPERSEDED-OK MTR_CL131_A_RELEASE_29P.md 统筹指定 A 版原字节出处 [C7169]。
SUPERSEDED-OK CLAIMS_MTR_CL131_A_RELEASE_29P.txt 指定原版的发行依据回执 [C7170]。
SUPERSEDED-OK HANDOFF_29P.md 沿本岗已验版接 29Q，不替换旧拒或重作验收 [C7175]。
SUPERSEDED-OK CLAIMS_HANDOFF_29P.txt 本岗已验相邻回执 [C7176]。
SUPERSEDED-OK HANDOFF_Q3.md 上件定位和独立目录建议，旧目录不再检 [C7607]。
SUPERSEDED-OK CLAIMS_HANDOFF_Q3.txt 上一件行政回执 [C7608]。
SUPERSEDED-OK entry_current_o.py 只定位同进程观察接点 [C8517]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C275 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\current_o.py | 99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc
C411 | sha | T5\cl131_post_seed2_tools\tools\cl131\native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C412 | sha | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C413 | sha | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C414 | sha | T5\cl131_post_seed2_tools\tools\cl131\model_adapter.py | 24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb
C570 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\software_p.py | 35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883
C680 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_RELEASE_ISOLATED_29Q4.md | b32a1c18171232d85de1908313a1e15434505debc62b0e7a8a8d749476bd9b38
C681 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt | 2c72a77cc789c52c1d2ca6c175279ba2ec45ad92bb64eb949e24a8b86c93d9d2
C682 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\intake_29q4.py | 2d526bf169c3be5965918fa6d62d995e810fde7ce57d51abb13e3c7ddd33c2d8
C683 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\intake_29q4.txt | 121f8a3da7cf37d149105187d3e2eb29f56ebf0466041278b230c2967c33dd42
C684 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\prior_4.py | d2526c842b0244e14a0587382616e1e35cb6abcb8e9fa74b241b5043a6c0b353
C685 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\scope.txt | 4174066cf1ebd25e2cf44b4d7a555fde00d21bfcf9b773e356050986a6d65446
C686 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\prior_4.txt | 26fb75d04891b7633eccd5b94de9bb313e56097c251f4ca1704e7e47c1961444
C687 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\ticket_4.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C696 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\RELEASE_4.json | 06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8
C697 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\THREE_4.txt | 1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0
C698 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\INSTALL_CL131_29Q4.sh | e71a41d0580a722937fe457a60af5e02c5af38e156e304f9a84dff211eae38a1
C703 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\PACK_READY_4.md | 1fef9fa2a2d1796c5fea841215cd4d1208aeb04ea87e4cf172b77ba817132408
C704 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CLAIMS_PACK_READY_4.txt | b032d85af2db12743f248c8e837e5ff893d998e28717a5d90f4015ff2ede6e2e
C706 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\software_4.py | 5461156c59b6ac73c4a34ddd2806826e3b8aa93d991e2002effee73457daa316
C707 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\verify_entry4.py | 4550d4a9a432d1a020c47eda3e436d7b921db7001a100732de0be903ec170e79
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C5820 | sha | T5\cl131_post_seed2_tools\SHA256SUMS_CL131_A.txt | ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd
C5821 | sha | T5\cl131_post_seed2_tools\tools\cl131\__init__.py | 989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126
C5822 | sha | T5\cl131_post_seed2_tools\tools\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C5823 | sha | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C5832 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\bind131_29n.txt | 6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7165 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\release131_29p_source\cache_build.py | fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2
C7169 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_CL131_A_RELEASE_29P.md | de0f4911799e67446ac6143d9c76421b49ca302d44b14e7ec6ae56d6fb00aa1e
C7170 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_CL131_A_RELEASE_29P.txt | 625485d96521c56289be37b3c9da9803e1c02f33dc2dde5bc73bc55d710d0313
C7175 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\HANDOFF_29P.md | b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f
C7176 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\CLAIMS_HANDOFF_29P.txt | a7f598247c876870d5589dcf3bd2065377c3a8920caa5c63d36bfc0b502724b3
C7607 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\HANDOFF_Q3.md | 178d1aec4fcda2b08bcc2bd80d99afa1cdb4cb22952e666412adede5ec41b6f1
C7608 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\CLAIMS_HANDOFF_Q3.txt | cea602fd942dea16548f5cc73970df8660d38ec6b2998c11905ab0dc46b5d51f
C8517 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\entry_current_o.py | f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3
```
