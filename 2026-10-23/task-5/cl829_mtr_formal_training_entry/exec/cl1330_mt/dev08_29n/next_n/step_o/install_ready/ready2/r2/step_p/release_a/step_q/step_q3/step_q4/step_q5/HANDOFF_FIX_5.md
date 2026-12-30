# P06 第二阶段导入候选　保留原字节的本机修订交接 [C740][C741]
Tier 1 - 版本关联错误可能造成误收。新旧程序和证据分存，可退回原件 [C7012][C740]。
Action: none

## 0　第零步与原错 [C740][C741][C743][C747]
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。按 v4 先核本单、相邻回执、末行、填时后摘要和所列原件。原第一阶段软件与安装单保持，第二阶段仅本机另版。未见与处置理由相矛盾的原证 [C7012][C7014][C742][C743][C744][C747][C7708][C7709][C7730][C7731]。
原计划和回执保持。原输出 records/verifyentry4.txt 第八十至九十九行 3f76664e8339407ba841a54788f3e6d642dc2fbeed5ba6daf4d40c8cc0b2419e [C7725] 保持失败。原程序把审核过的 gate_source 原始字节放进 bound，原测试第两百一十四行触发构造，在软件第两百六十四行先于目标检查遇到 JSON 类型错误。原停报和回执留在上级，未重跑、未改判。新目录 records/reason5.txt 先定处置，records/base5.txt 保留原始观察，差异见 records/software_4_5.diff 与 records/verify_4_5.diff [C708][C709][C721][C722][C745][C747][C751][C752][C7725][C7726][C7727]。

## 1　验收计划、差异与结果 [C740][C754][C755]
- PLAN_ENTRY5.md fe6e18f856b4645962ccbaf59f17addf9f9696bf365dd90bb09209a2abbb7961 [C754] 在运行前通过原门，四十八项无延后。原六行与新增两行逐项载明脚本、来源、正例和单改反例。程序 verify_entry5.py 8d3fdacd15c525824bf8bf1ad22c02763932f1a789a48fbdf1aa58895d237e54 [C749] 只验新版一次。底单第十七至二十二项对应计划落地、摘要、门、回执、验收和后核。实际退出为零，脚本和候选运行前后摘要一致 [C755][C756][C757][C761][C763]。
- 新候选 software_5.py b135741a0619cf0420f81050aa7308a40f4f7c4942621723c605c54c24b3d203 [C748]。第两百四十五至两百五十五行只对 bound.gate_source 要求内置 bytes，另存不可变原字节，核其摘要与已审映射一致，将明确的类型、长度和摘要放入副本。其余字段仍按原 canon 严格编码，构造与写回前各取一次快照，完整比较。未宽泛转型或修改原键值。差异程序逐字核回仅此函数及两处调用，原用例区段逐字不变。相对早期基础版本另留 records/entry5.diff [C570][C748][C749][C750][C751][C752][C753][C759][C7726][C7727]。
- 原始输出 records/verify5.txt d6a5346af00091c2cf4e48c2acc8a989d06a02143623f8e328cde37b6c8b0d12 [C757]。五项正向检查、二十三项单改预期拒绝均相符。原导入前改件按 before bytes 拒，正常路径先补后原，原记录逐字返回。新增等内容独立字节和快照两项正向检查。新增六处单改分为初始和提交前同长改字节、截短、两个时点的同内容 bytearray 及提交前文本替换。前三处为 gate source digest，后三处为 gate source type，全部在写回前拒。正反对照以原计划及新单为限 [C708][C740][C749][C754][C757][C763]。

## 2　独立调用和接点 [C748][C757][C758]
- 新版 ENTRY_CONTACT_5.json 223b7ed0ed8fbdeb3d75be138ea6573ff5ac6e076a1fe930cf810ac5e1d34137 [C758] 与本版程序配套，仅取代上级失败候选的本机接点。原八件、发行表、请求及三件投影不改。环境岗如另版接入，原 current_o 的 FIXED 仅 three 对应 THREE_4.txt 1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0 [C697]，其他键保留。三件核心和外部门仍在原审核域，另五件作为补充凭据，不扩原 runtime.modules 的键 [C275][C5046][C5832][C696][C697][C698][C748][C758][C7708]。
- 仅限 06 首步。在内存用 anchor_4 核两份原始投影，approved_4 接收原发行与站点两对独立原文和可信摘要、原门源码、审核文书、原环境引用及完整审核结果。Entry4 在被核导入前构造，同一原进程观察器将 exec 事件交 on_event。在原参数解析前以 before_write(raw, keep_companion, write_original) 包住原写回，先核九件与进程，再单独保管补充件并读回，后交原写回。接口定位为本版第两百零七、两百二十一、两百五十八、两百八十一和两百八十五行。原入口对应行一百三十三、一百三十七至一百三十八、一百五十四。原入口本轮未改动 [C275][C748][C749][C757][C758][C763][C8517]。
- 本次只执行本机候选与合成检查，八件普通源码仅编译以造事件。外部门发行与部署、真实环境和同一进程事件、原保管写回仍需各自真实来源。合成件不能提供这些凭据，不能证明首次历史安装。授权始终为假。本修订单不涉及原口实发、现场实装、研究输入、权限办理或任何实验结果 [C740][C748][C749][C754][C757][C758][C763]。

## 3　前提文件与破坏性命令扫描 [C7012][C760][C761][C762][C763]
原样附 records/calls_5.json、records/premises_5.tsv、records/scan_5.txt。来源为本岗 Codex 自本修订单第零步至运行后摘要的二十二项命令与新增记录。按脚本固定依赖补输入输出，底单五十四行按前提节号、背景或工具分类。没有未落入底单的前提或本次应有未见件。原失败的候选接点和旧差异只作背景。五处外壳提示为本机 Tee-Object 留证，程序内为排他新件、文证门、仅本岗候选的内存执行、字节替换比较和编译，未见站点命令或破坏性操作 [C714][C715][C744][C746][C748][C749][C750][C760][C761][C762][C763]。
扫描未跟踪系统库、内存编辑和已绑定程序内部读取。尾项手补为本次扫描脚本、原门与门入口作工具，底单和原扫描输出为本节前提，扫后读取底单和扫描摘要，新增本交接、核摘要、经原门出相邻回执及 records/handoff_fix_gate.txt，读回行政摘要。本机修订无现场读数。交还后的静态收件依另一原单分开记录 [C05][C746][C760][C761][C762][C763][C7730][C7731]。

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
C754 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\PLAN_ENTRY5.md | fe6e18f856b4645962ccbaf59f17addf9f9696bf365dd90bb09209a2abbb7961
C755 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\CLAIMS_PLAN_ENTRY5.txt | b65219d5be5fa66aef5be3e60f5c38c72064360784571d2c1ef2c3675d1416ae
C756 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\records\plan_ticket_5.txt | 174e66fdb6ce05248fc8ec787690cef9ad49e307a82ddc114fb5934ee65714ec
C757 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\records\verify5.txt | d6a5346af00091c2cf4e48c2acc8a989d06a02143623f8e328cde37b6c8b0d12
C758 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\ENTRY_CONTACT_5.json | 223b7ed0ed8fbdeb3d75be138ea6573ff5ac6e076a1fe930cf810ac5e1d34137
C759 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\records\entry5.diff | 73125d45fb6070cda900d2839b1d8d12242fb03d18315fc72f873940bce48e71
C760 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\scan_5.py | 315e5fb3d2f2acb511ffbc5852b27d230a5caf8c282b129030ed07103a42a6ce
C761 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\records\calls_5.json | 6c369039c4b573d394a3f9ed49be32434aa6e5ba34a5ed49e8226938d631e5a0
C762 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\records\premises_5.tsv | 89b6754c8913a11829c188f570b98a8c8c0cdfe61da24097caa5f3f2fc69124c
C763 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\records\scan_5.txt | 3b05b1bdae24f0c57adfc544a762fca24ff3226640a61b8ba602a790ccb8708c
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
