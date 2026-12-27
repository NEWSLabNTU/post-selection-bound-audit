# Wayformer nuPlan 7b　历史交接程序的本机联测

Tier 3 - 原交接时序意见的验证记录，研究规范见 [C23]。只核本机候选，维持原投影终收及未发状态〔[C01]–[C08][C20]–[C24]〕。
Action: none
Kind: supplement

## 复核决定

本机候选 PC04 已在原 PC03 外分开待接、已连接和允许交出数据句柄三个时点。两条传输作业必须对应同一份运行登记。两端各自先核本段批准范围、许可和完整参数，再进行原有公件发布和本端确认。电脑端在开作业前再次核对，两项作业都提交后才等候双方接入。原程序检查两个实际作业对象的身份后，持有人在登记锁内决定能否放行。该步骤沿用原两份 GO〔[C01]–[C03] 20–43、92–151、162–242 [C08] 232–256、339–353、454–470、526–541 [C09]–[C14][C20] 25–39〕。

**放行记录可能早于电脑端收到回执。** 只要无法排除放行已经生效，就保留本次占用、各端核销、收发访问、容量留额和已经生成的记录，按原异常规则停下。禁止根据电脑端没有收到回执推定本次未被使用，禁止重发、补发或换号续发。独立采纳仍要求原运行身份、各方真实退出、流尾与对账均已核实，最终写入时仍无停止标记〔[C03] 122–150、162–181 [C06] 88–112、136–156 [C07] 6、10 [C08] 473–510、543–639 [C14] 168–203 [C20] 41–46、61 [C21] 82〕。

## 本机证据

协调岗的边界检验在交出句柄处停止。正常例取得两个模拟句柄，十六个异常例均未交出句柄。主线另将相同适配接入原端侧入口、转发和独立采纳流程，使用模拟容量、监督、作业、分段读写、退出及认证。以下各行分别按 241 先连接和 142 先连接检查，专项和联测不合并计数〔[C03]–[C19]〕。

|情形|访问记录|电脑端结果|
|---|---|---|
|正常完成|两端都有|两次均核完对账与独立采纳〔[C06] 115–156 [C07] 3、7〕|
|第二端未接入|仅 142 已有|未放行、无对账暂件、未采纳〔[C03] 122–150 [C06] 74–87、136–156 [C07] 4、8〕|
|在登记锁内撤回|仅 142 已有|未放行、无对账暂件、未采纳〔[C04] 154–167 [C06] 88–97、136–156 [C07] 5、9〕|
|放行生效后回执丢失|两端都有|两次均无对账暂件，未采纳〔[C04] 154–167 [C06] 88–112、136–156 [C07] 6、10〕|

最后一行特意等到模拟发送端出现访问标记才让回执丢失，证明这种时序可以发生，不估计发生概率。上述所有访问标记只存在于内存替身。没有连接现场、生成实际密钥、读取研究输入或发起前向〔[C04][C06][C07][C15]–[C19]〕。

## 仍未满足的现场条件

原持有人仍需提供真实的分段许可、两端独立管理与认证、卷账和即时容量、专用二进制作业、锁内放行及原连接绑定、超时中断、外部核退和独立采纳能力。本机没有验证这些真实条件。原投影的发送许可与标签许可均为关闭。此次联测不改变签署的科学范围或授权时点〔[C01][C03] 1–7、20–43、147–150、175–188 [C08][C20] 48–63 [C21] 80–83 [C22] 19–24 [C24]〕。

```claims
C01 | sha | T5\cl_mainline_operations_20261222\WF7B_HISTORY_ORDERING_20261222_r2.md | 196a66f27f69f88dfb599538e0278badc106d0dc80f6e27980717de5209274f3
C02 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF7B_HISTORY_ORDERING_20261222_r2.txt | 234acea03220a106ebf28e88c305db41967f34b04ee2446a2b3b73703a374636
C03 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc04\handoff.py | 774d5746e3c022130358ccca53056f6d3d86cde941e6a2f2cc48fef1296b6af2
C04 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc04\check_handoff.py | cb7084ee0222adb2b160c69aa689e7da4485d50a9efe129bcfbed37a19462fd8
C05 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc04\check_handoff01.txt | ea9a75e438881555890b11420373ce1a1f71fe399e15e5408a676efc9ae15ac2
C06 | sha | T5\cl_mainline_operations_20261222\wf_history_pc04_joint01.py | 276efb030b4166016966025879b59aaffc40047e64351d76d4ebc3cd508c4ad5
C07 | sha | T5\cl_mainline_operations_20261222\records\wf_history_pc04_joint01.txt | d78b5531bad05b6d907c199ef1e849545b4956f42e8d36a0b99647c90f5c9d4f
C08 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc03\history.py | 50eb8c00ad3675ae3224beaaffa4aa5b9ce1fb4507fb05f95073aed6b5d668b4
C09 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\bindings.py | 6dd04a52f8e9fe031da34228ab0bc59a73c09dd7f49f2bf9d30549cdbc7db121
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\pc13\join142_pc.py | 24ae4cbdb2013cb857d643024af3c1229c25e4b01b1c5e1e21412cb2a496dd19
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\pc13\ends13.py | b60b7738e569c36b2556caa9027e3d67926785c808099f155599ff1ce6719fa6
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\pc13\wire13.py | 7f3681a5be15d8a41793d9bd4fa5266becb0701e3e524068b880f9a75112be67
C13 | sha | T5\cl1330_keyan10\wf\approval22\service_pc01\custody.py | 78bafd20279b5064ce31dc734cd7a5a6dafb9c25f9d0c14ed0390f738b37a932
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\relay30.py | 93ce833f7f938b47ee699fc11580038ab18ded9b82fcda7338c8689749f6286e
C15 | sha | T5\cl_mainline_operations_20261222\wf_history_accept_pc03_01.py | 7ae98d3bff471fd77cf95fc0bc995b014762f743c1f31ec552b5835cc7dbe8fa
C16 | sha | T5\cl_mainline_operations_20261222\wf_history_integrated01.py | 6002a38a3c77a5bfa0d996983811e5098609112c700e92b65d88c3a4de0880a7
C17 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\synthetic.py | a625a7f3e7f8fb11f706319fee44e9a7a343a340a910bdd690e7882343920eaa
C18 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\binding_flow.py | 5cf63eeb87db515c0ea13d88a5c3721fe4ecabaceb233b513eda0a0ed134117a
C19 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc02\capacity_delta.py | bae2a91acf944ab21cb9c8e6d51a51e8284837568bcf230a4e98b155c80f0fa4
C20 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc03\IMPLEMENTATION_PC.md | edabe509869c1400fc4df253705e08448de7ed790f821e1fcac03786cb55218b
C21 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031
C22 | sha | T5\cl_mainline_operations_20261222\WF7B241_PROJECT_RECEIPT_20261222_r2.md | 93b5fddbf874f9eafaab4017615186d0459e84eb3b6bf3fa8d5e934fb887ab87
C23 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C24 | sha | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md | f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6
```
