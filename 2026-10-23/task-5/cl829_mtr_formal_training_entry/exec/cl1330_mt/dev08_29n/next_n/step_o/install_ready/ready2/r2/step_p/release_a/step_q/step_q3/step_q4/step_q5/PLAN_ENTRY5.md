# P06 导入修复与独立本机验收计划 [C740][C741]
Tier 1 - 错收外部门的身份将影响版本结论。旧件保留，修订件可退回 [C740][C7012]。
Action: none

## 0　第零步 [C740][C741]
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。回执末行、填时摘要和点名件已逐项核符。原拒仍为失败。原输出第八十至九十九行与原程序第二百六十四行、验收脚本第二百一十四行印证 gate_source 原字节进入 JSON 时被拒。原始输入和验收用例均保留，未见与本次处置矛盾的文证。安装独立，不执行安装或读取现场材料 [C7012][C742][C743][C744][C747][C7725][C7726][C7727][C721][C722][C7730][C7731]。

## 1　验收计划 [C740][C708][C709]
按新单另版 software_5.py b135741a0619cf0420f81050aa7308a40f4f7c4942621723c605c54c24b3d203 [C748]。仅导入上下文前后两处改用同一不可变快照。原字节另存比较，明确只认 bytes，投影固定类型、长度、摘要且对照已核发布。不对别的字段开放类型转换。旧对照和新差异各留原件。模拟只用原八件版本编译和合成事件，不执行八件、实门或原环境入口，不出许可 [C745][C750][C751][C752][C753][C570][C748][C749][C8517][C7708]。

|性质与脚本 [C749]|判据与源 [C708]|正例 [C748]|单改失败 [C749]|
|---|---|---|---|
|位置和版本 verify_entry5.py 8d3fdacd15c525824bf8bf1ad22c02763932f1a789a48fbdf1aa58895d237e54 [C749]|原方法主体仅差新目录和 06 限定，原三摘要保持，另版三个位置更新，余五分立 [C275][C570][C5832][C696][C697]|包和三件投影回原八件版本 [C748]|单独改发布表一字节或仅给旧三件输入，各拒 [C749]|
|发行与范围 verify_entry5.py 8d3fdacd15c525824bf8bf1ad22c02763932f1a789a48fbdf1aa58895d237e54 [C749]|发行及部署来源分立，原九件位置和导入审核均符 [C570][C696][C748]|同一 06 批次的独立发布与映射通过 [C748]|分别只改种子、先审标识、单个模块映射之一，各拒 [C749]|
|环境岗接口 verify_entry5.py 8d3fdacd15c525824bf8bf1ad22c02763932f1a789a48fbdf1aa58895d237e54 [C749]|核部署和导入文件、原环境引用及绑定 [C275][C5046][C748]|同一审核结论与接入记录通过 [C748]|分别仅改导入记录、核准摘要、绑定之一，各拒 [C749]|
|导入前 verify_entry5.py 8d3fdacd15c525824bf8bf1ad22c02763932f1a789a48fbdf1aa58895d237e54 [C749]|固定新根、先读版本、原键集不叠加五件 [C570][C748][C8517]|原八件版本在新位置的替身就绪 [C748]|单换回旧根或只改导入前一件字节，各拒 [C749]|
|同进程装载 verify_entry5.py 8d3fdacd15c525824bf8bf1ad22c02763932f1a789a48fbdf1aa58895d237e54 [C749]|九件事件齐全，编译版本、模块来源、别名、进程和事后字节相符 [C570][C748][C8517]|完整模拟到达原写回前，原记录字节不变 [C748]|分别仅改代码、漏一事件、换一个来源、换一别名、改一件后读、换进程之一，各拒且原写回未调用 [C749]|
|补充凭据 verify_entry5.py 8d3fdacd15c525824bf8bf1ad22c02763932f1a789a48fbdf1aa58895d237e54 [C749]|原岗保管先核补充读回，后交原入口写回，绝不授予权限 [C570][C748][C8517]|两次原样回读，先补后原 [C748]|仅使补充读回不等，原写回未调用 [C749]|
|字节身份 verify_entry5.py 8d3fdacd15c525824bf8bf1ad22c02763932f1a789a48fbdf1aa58895d237e54 [C749]|前后均核独立版本中的字节摘要，保持原字节和投影类型、长度、摘要 [C740][C748]|内容相同的独立 bytes 正常返回原记录，原样例未动 [C749]|分别仅改初始一字节、交接前同长一字节、交接前截短一字节，均在两次写回前拒 gate source digest [C748][C749]|
|严格类型 verify_entry5.py 8d3fdacd15c525824bf8bf1ad22c02763932f1a789a48fbdf1aa58895d237e54 [C749]|仅内置 bytes，保持原 canon，防止同内容异型串入凭据 [C740][C748]|原 bytes 快照可复核 [C749]|初始或交接前仅替换等值 bytearray、交接前仅替换文本，各拒 gate source type，两次写回均未调用 [C748][C749]|

## 2　前提与扫描 [C740][C7012]
前六行沿用原定样例与判据，后两行为获批的单改边界。检查程序、差异和原计划均留档。先固化本计划与回执，再一次运行新版。新产出 ENTRY_CONTACT_5.json 和 records 内原始输出、差异、底单、命令扫描随交接，旧输出与失败的候选仅作证据。第一阶段的原请求、发行表、三件投影和位置保持 [C05][C746][C696][C697][C698][C7708][C7709][C714][C715][C749][C753]。

SUPERSEDED-OK gate_all.py 核对工具按原安装接点已绑版本 [C05]。
SUPERSEDED-OK current_o.py 按原独立当前基准的输入形状 [C275]。
SUPERSEDED-OK native_rows.py 原清单对应的普通源码 [C411]。
SUPERSEDED-OK ledger.py 原清单对应的普通源码 [C412]。
SUPERSEDED-OK semantics.py 原清单对应的普通源码 [C413]。
SUPERSEDED-OK model_adapter.py 原清单对应的普通源码 [C414]。
SUPERSEDED-OK software_p.py 已接收的软件原件与装载接口 [C570]。
SUPERSEDED-OK ticket_4.py 原发布与已验流程只作接收前提，未重做 [C687]。
SUPERSEDED-OK RELEASE_4.json 仅限原发布清单列出的同版软件，以原导入源码为据 [C696]。
SUPERSEDED-OK THREE_4.txt 仅限原发布清单列出的同版软件，以原导入源码为据 [C697]。
SUPERSEDED-OK INSTALL_CL131_29Q4.sh 仅限原发布清单列出的同版软件，以原导入源码为据 [C698]。
SUPERSEDED-OK PLAN_ENTRY4.md 原拒、原计划与首错定位，维持原结论 [C708]。
SUPERSEDED-OK CLAIMS_PLAN_ENTRY4.txt 原拒、原计划与首错定位，维持原结论 [C709]。
SUPERSEDED-OK entry4.diff 原拒、原计划与首错定位，维持原结论 [C714]。
SUPERSEDED-OK ENTRY_CONTACT_4.json 原拒、原计划与首错定位，维持原结论 [C715]。
SUPERSEDED-OK HANDOFF_STOP_4.md 原拒、原计划与首错定位，维持原结论 [C721]。
SUPERSEDED-OK CLAIMS_HANDOFF_STOP_4.txt 原拒、原计划与首错定位，维持原结论 [C722]。
SUPERSEDED-OK P06_ENTRY_FIX_29Q5.md 本次修订与安装分工，均仅本机 [C740]。
SUPERSEDED-OK CLAIMS_P06_ENTRY_FIX_29Q5.txt 本次修订与安装分工，均仅本机 [C741]。
SUPERSEDED-OK intake_fix5.py 本次修订与安装分工，均仅本机 [C742]。
SUPERSEDED-OK intake_fix5.txt 本次修订与安装分工，均仅本机 [C743]。
SUPERSEDED-OK admin_link.py 原既定模块表不改 [C5046]。
SUPERSEDED-OK __init__.py 同一 A 表的原包入口 [C5821]。
SUPERSEDED-OK common.py 同一 A 表的 common [C5822]。
SUPERSEDED-OK scoring.py 同一 A 表的 scoring [C5823]。
SUPERSEDED-OK bind131_29n.txt 复用独核三个位置及版本 [C5832]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 原第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 第七版发行依据 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 原令及第零步，以交还后版本岗独核范围为限 [C7014]。
SUPERSEDED-OK cache_build.py 只用原 A 表对应的指定单件，先前异版仍拒 [C7165]。
SUPERSEDED-OK PACK_READY_4.md 原发布与已验流程只作接收前提，未重做 [C7708]。
SUPERSEDED-OK CLAIMS_PACK_READY_4.txt 原发布与已验流程只作接收前提，未重做 [C7709]。
SUPERSEDED-OK verifyentry4.txt 原拒、原计划与首错定位，维持原结论 [C7725]。
SUPERSEDED-OK software_4.py 原拒、原计划与首错定位，维持原结论 [C7726]。
SUPERSEDED-OK verify_entry4.py 原拒、原计划与首错定位，维持原结论 [C7727]。
SUPERSEDED-OK P06_8_INSTALL_29Q5_r3.md 本次修订与安装分工，均仅本机 [C7730]。
SUPERSEDED-OK CLAIMS_P06_8_INSTALL_29Q5_r3.txt 本次修订与安装分工，均仅本机 [C7731]。
SUPERSEDED-OK entry_current_o.py 只定位同进程观察接点 [C8517]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C275 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\current_o.py | 99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc
C411 | sha | T5\cl131_post_seed2_tools\tools\cl131\native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C412 | sha | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C413 | sha | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C414 | sha | T5\cl131_post_seed2_tools\tools\cl131\model_adapter.py | 24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb
C570 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\software_p.py | 35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883
C687 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\ticket_4.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C696 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\RELEASE_4.json | 06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8
C697 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\THREE_4.txt | 1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0
C698 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\INSTALL_CL131_29Q4.sh | e71a41d0580a722937fe457a60af5e02c5af38e156e304f9a84dff211eae38a1
C708 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\PLAN_ENTRY4.md | f4dbee41dd3e0bbd52c2e0355ce92e77084ff055439c20a2de6fe978baa87a93
C709 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CLAIMS_PLAN_ENTRY4.txt | 9e97f42e34d73e90397c94eabe2fbf7191e7d6c992d1b6c56602bc030bd4bac9
C714 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\entry4.diff | 09ab90bdf5e50577da3c0af8a5f69b84641d3d0d99f20f101eb04576578d6443
C715 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\ENTRY_CONTACT_4.json | 33ccb250c8a6fe88dba4cedc5e77dc7f7beeac14e2ad805e472ef1d9d986f61b
C721 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\HANDOFF_STOP_4.md | aa61ceccf814b45172c194ef3e410afa8c2a422052853026c96fe012622cf846
C722 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CLAIMS_HANDOFF_STOP_4.txt | 43c9e5eeae643e27f19d6c6bae13bf30516377d0aa161996df5f52a3f5ef8652
C740 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_ENTRY_FIX_29Q5.md | 263c0758a79c20baa70d7f6c4ce6409cbf893f3dbe5d4a567f0ca9e58ca66ab2
C741 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_ENTRY_FIX_29Q5.txt | d2bb81bb4186a7a79408d639f9bc323d8c508cd86357143617157755aaa5db94
C742 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\intake_fix5.py | a05980ade37d247ce1e87cfabe0f717bfe14f940b4ce9547d1564f401748518e
C743 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\intake_fix5.txt | 92c2c8f65de9a367220cfc023d5ebe60a52dbde43a5507ddc08e100e8c0fa28b
C744 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\base5.py | f7b23ea5c1cd968b62a01bb8f5a774a55f503857a75c7021c161aec250571e8c
C745 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\records\reason5.txt | 97b3f4e81d67cb458a06159f9358ae761448cd4c15eea958be544f1f7fa5f2c6
C746 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\ticket_5.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C747 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\records\base5.txt | 60255d5aba477045d031701d86f7daf1d34fd35491079560a8b643bc4bc64a5f
C748 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\software_5.py | b135741a0619cf0420f81050aa7308a40f4f7c4942621723c605c54c24b3d203
C749 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\verify_entry5.py | 8d3fdacd15c525824bf8bf1ad22c02763932f1a789a48fbdf1aa58895d237e54
C750 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\diff5.py | f215b690106b6991560de4ae81740b971b734941db48d506f7f4e3c401279b13
C751 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\records\software_4_5.diff | 705cb142c019e547e393100c9b1f4634da43c0c67d9a1572c5aec453adf9877c
C752 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\records\verify_4_5.diff | d2dfb42917218c0a9e3b0eabbf2b8fdf47b6b396044443d5b21930dfb8d0095f
C753 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\records\diff5.txt | c64c5e597981ef8c16e0a791d3e7abebae4ff681ff281649c53bcdeac01dc8b5
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C5821 | sha | T5\cl131_post_seed2_tools\tools\cl131\__init__.py | 989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126
C5822 | sha | T5\cl131_post_seed2_tools\tools\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C5823 | sha | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C5832 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\bind131_29n.txt | 6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7165 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\release131_29p_source\cache_build.py | fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2
C7708 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\PACK_READY_4.md | 1fef9fa2a2d1796c5fea841215cd4d1208aeb04ea87e4cf172b77ba817132408
C7709 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CLAIMS_PACK_READY_4.txt | b032d85af2db12743f248c8e837e5ff893d998e28717a5d90f4015ff2ede6e2e
C7725 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\verifyentry4.txt | 3f76664e8339407ba841a54788f3e6d642dc2fbeed5ba6daf4d40c8cc0b2419e
C7726 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\software_4.py | 5461156c59b6ac73c4a34ddd2806826e3b8aa93d991e2002effee73457daa316
C7727 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\verify_entry4.py | 4550d4a9a432d1a020c47eda3e436d7b921db7001a100732de0be903ec170e79
C7730 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_8_INSTALL_29Q5_r3.md | 8dce800aa7736a1e5def2943051682ec0af73aa8317fe24c7777cb366bea4329
C7731 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_8_INSTALL_29Q5_r3.txt | c9cb2eb9f0fd4c1cb31f9ce9bfd757a1382b5f302b6db58c12528571abf51d2e
C8517 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\entry_current_o.py | f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3
```
