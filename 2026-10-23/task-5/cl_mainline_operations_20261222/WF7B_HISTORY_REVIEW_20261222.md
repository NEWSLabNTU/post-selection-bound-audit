# Wayformer nuPlan 7b　历史交接前复核

Tier 3 - 主线在本机复核既有行政件和程序，用合成数据检查一次性交接。研究规范版本见 [C05]。本件不签发许可，不读取研究输入，不启动传输、前向或标签连接〔[C01] 15–19 [C02] 80–83 [C03][C04][C06][C12][C18][C22]–[C29]〕。
Action: none
Kind: supplement

## 结论

历史投影的终收仍然有效。首段交接可继续准备，当前没有实发条件。原候选有两处缺口，分别会导致许可核销后才发现字段缺失、监督进程失败前电脑端已返回成功。两处均在本机复现。修订候选 PC03 将容量检查前移，并把端侧回执和电脑端对账保存为暂件。联合模拟覆盖两种正常完成和 33 种异常。两种正常情况通过，异常均未获采。尚无真实受托服务、端侧运行状态或跨机交接的实证〔[C02] 81–82 [C03] 19–24 [C06]–[C21][C22]–[C25][C28][C29]〕。

## 一次性许可与退出

- 初版模拟许可缺 required_free_bytes 和 required_inodes，能通过初版的许可检查。按原 241 调用次序，两个端点确认后，本端先留下 spent，再进入原阶段程序。主线单独取原容量判断式验证了两次缺字段，若沿该票形运行会在本端访问记录写入前失败。容量恰足可过，字节或文件数任一不足即拒。此处用模拟卷值，没有在现场消费许可〔[C08] 73–86、166–187、270–277 [C10] 156–164 [C11] 26–44 [C22][C23] 1–2 [C30] 15–21 [C35] 155–172、213–223 [C36] 60–78〕。
- 从 PC02 起，双方各自检查正整数门槛、独立预算、同卷其他未体现的承诺及根目录的即时容量。启动子进程前初核，双端确认后在本端核销前再核并留额。接收端在访问前再次查验，发送端仍执行原容量判断。容量不足时须按实际执行到的步骤保留记录，不能从本端尚未核销推断全段可复用〔[C12]–[C17][C18] 73–88、168–257、339–347、424–436 [C24][C25] 9–22 [C28][C29] 14–31 [C35] 155–156〕。
- 原替身中的传输作业只等待子端退出。监督端在自身退出检查之前已发布终件。主线分别让两端在发布之后失败，电脑端仍可先成功返回并写出对账。初版与只改容量的版本都能复现。测试中等待独立确认监督成功后再交终件，两个异常均被拦下。这里证明了该种退出顺序的风险，不推断任何真实进程曾发生相同故障〔[C08] 134–153、355–376、412–448 [C10] 115–128、200–211 [C14][C15][C22][C23] 4–10 [C24][C25] 2–8〕。
- PC03 监督端只写 terminal.pending。电脑端按同次运行身份核实作业、独立桥接进程如有、监督进程及终件，再写 reconciled.pending。外部受托方在电脑端真正退出后复核原证，最后在同一决定中检查停标并唯一采纳。接收角色独立性、退出凭据和最后一次采纳的真实性仍由受托服务保障。旧版的成功返回和任一份暂件都不能单独放行〔[C18] 424–510、521–579、599–639 [C19]–[C21][C30]–[C34]〕。
- 主线将原三处调用、容量替身和 PC03 放在同一测试中。直连和独立桥接都检查了两端晚失败。另覆盖作业退错、退出证据改变、预留失效、电脑端退出异常、自行采纳和最终停标。部分异常留下暂件，最终均未采纳。使用线程、内存对象和模拟退出，未创建实际进程间通道。协调岗另做的退出专项与本次有重叠，不相加〔[C09]–[C11][C16][C18][C20][C21][C24][C28][C29] 1–38〕。

## 交接前序与研究边界

核回原构建、实比及投影三份正式收件，原订单、许可、签署件和共同清单相符。历史交接标识据原完成摘要、七项投影字段、清单摘要及空交接前序独立重建。主线辅助比对拒绝 19 项字段替换。此检查只涉及前序，独立签发端仍须核准本段完整许可、角色、有效时段、程序、参数和双端确认。已有投影回执的 send_history_permit 与 truth_join 均为 false〔[C01] 15–19 [C03] 19–24 [C18] 38–88 [C26][C27][C34] 44–62 [C50]–[C56]〕。

4817 窗、144510 个掩码位来自已完成的实比。首段清单列索引和分片共 4818 件。4975485 是 241 投影给出的候选动作总数。142 的接收程序逐窗核占用和动作数量，并从投影凭据取回总数。主线在隔离函数中只改变传入的正总数，返回值随之变化。原程序仍有上游身份和清单检查。后续真实前向要逐颗按账本行累加并对照总数。本件不报告任何已前向动作或模型效果〔[C03] 9、21–28 [C12][C22][C23] 3 [C26][C27][C39] 58–76 [C40] 12–44 [C41][C42] 8–21 [C43] 191–204 [C44] 35–53、94–107 [C47] 80–92 [C52][C53]〕。

## 实发前仍需核清

原受托双方和电脑端须能实际提供同段认证、排他核销、真实退出见证、超时中断与故障保留。按原范围，电脑端仅转密文。发送端先核原链及成员，再按原序复核发送。接收端须在私域重建共同窗口和控制顺序，核实际读写范围、依赖、额度与时限。轻量导入和本次内存测试均未覆盖现场完整依赖与负载。未取得这些凭据，不签发下一段，原阶段不重做〔[C01][C02] 80–83 [C03] 24、35–37 [C06][C12][C18][C29] 38 [C34] 94–116、190–220 [C35]–[C42][C44]–[C49]〕。

```claims
C01 | sha | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md | f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6
C02 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031
C03 | sha | T5\cl_mainline_operations_20261222\WF7B241_PROJECT_RECEIPT_20261222_r2.md | 93b5fddbf874f9eafaab4017615186d0459e84eb3b6bf3fa8d5e934fb887ab87
C04 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF7B241_PROJECT_RECEIPT_20261222_r2.txt | 2714d0e27d664abc5e4c83824784bb6d6698b157be2505a76a04cade25f377b8
C05 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C06 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\HISTORY_PC_r3.md | 9be826fb51bd1104fede067ba10b7d074c84ae1229caf1cc26fc6bc3560ce2b6
C07 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\CLAIMS_HISTORY_PC_r3.txt | 36392694eb44eac5cc24cedb53d030d49921b712002bb52e3a5479074e6eb122
C08 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\history.py | 40d1ef120f9eb091c1c5582bf24de0158a403f08a1ce62256fb66b164684836a
C09 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\bindings.py | 6dd04a52f8e9fe031da34228ab0bc59a73c09dd7f49f2bf9d30549cdbc7db121
C10 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\synthetic.py | a625a7f3e7f8fb11f706319fee44e9a7a343a340a910bdd690e7882343920eaa
C11 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\binding_flow.py | 5cf63eeb87db515c0ea13d88a5c3721fe4ecabaceb233b513eda0a0ed134117a
C12 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc02\CAPACITY_PC.md | a39c1044b4890e6aa05a95a5d5c22e65a7912fb1204ffd003e8741ba97819c29
C13 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc02\CLAIMS_CAPACITY_PC.txt | 092c4d5d95df354eab0bcec9e05a625152d2455a067d054346e10fa904cbd2a2
C14 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc02\history.py | 14cdfc93fcaa760f746bd115f09a401543ff080c5f93f6431cd67fd5509ed960
C15 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc02\history.diff | e0588c2777771d793a504b81684997a550403451207323b79a487197ef1841e6
C16 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc02\capacity_delta.py | bae2a91acf944ab21cb9c8e6d51a51e8284837568bcf230a4e98b155c80f0fa4
C17 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc02\capacity_delta01.txt | 76899d64f4398dcee9dbbe875c3ba963c8ca77c40ce6f9c34f675f3a3ba3cb1b
C18 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc03\history.py | 50eb8c00ad3675ae3224beaaffa4aa5b9ce1fb4507fb05f95073aed6b5d668b4
C19 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc03\history.diff | 441b5e9fd0b419a4a50c4324e6e4fdbc6452c892feb907802f698ee5a08751e2
C20 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc03\lifecycle_delta.py | 35fa34564e6f9a4d3e9c5b520547a102df427299e3d7993e325a5accafb3a708
C21 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc03\lifecycle_delta01.txt | 815bdb8eac053cf674d4e915467a75cee1297b4f428edd713a7356c31dea75bc
C22 | sha | T5\cl_mainline_operations_20261222\wf_history_lifecycle01.py | cef4ce760c95a0970cab600cf1d49b48d1cb6634d7b53a87822baa08fa992b18
C23 | sha | T5\cl_mainline_operations_20261222\records\wf_history_lifecycle01.txt | db83c9673068da61f8da618cef3e09bee63576f050c7f231bd7d9da567cf2951
C24 | sha | T5\cl_mainline_operations_20261222\wf_history_integrated01.py | 6002a38a3c77a5bfa0d996983811e5098609112c700e92b65d88c3a4de0880a7
C25 | sha | T5\cl_mainline_operations_20261222\records\wf_history_integrated01.txt | 21c5596eb3e9eb5a419c63b7654ab90dd73f5a309356c62301c6254e26e50f8d
C26 | sha | T5\cl_mainline_operations_20261222\wf_history_prior01.py | 9b1df99372e08d193eee5a9a32a27d15be3dc713837d749f4041f781cea7df0b
C27 | sha | T5\cl_mainline_operations_20261222\records\wf_history_prior01.txt | a5a21f8049df56ecaf16b6ff1723a6c8c2b945722d24773e06a41ce0a516450b
C28 | sha | T5\cl_mainline_operations_20261222\wf_history_accept_pc03_01.py | 7ae98d3bff471fd77cf95fc0bc995b014762f743c1f31ec552b5835cc7dbe8fa
C29 | sha | T5\cl_mainline_operations_20261222\records\wf_history_accept_pc03_01.txt | 438a4d833c39977bd9cbe31f19766a37e1ddddc667b68b68fb503f621226f9bd
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\pc13\ends13.py | b60b7738e569c36b2556caa9027e3d67926785c808099f155599ff1ce6719fa6
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\pc13\join142_pc.py | 24ae4cbdb2013cb857d643024af3c1229c25e4b01b1c5e1e21412cb2a496dd19
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\pc13\wire13.py | 7f3681a5be15d8a41793d9bd4fa5266becb0701e3e524068b880f9a75112be67
C33 | sha | T5\cl1330_keyan10\wf\approval22\service_pc01\custody.py | 78bafd20279b5064ce31dc734cd7a5a6dafb9c25f9d0c14ed0390f738b37a932
C34 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\relay30.py | 93ce833f7f938b47ee699fc11580038ab18ded9b82fcda7338c8689749f6286e
C35 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\phase.py | 0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa
C36 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\bind241_r4.py | 6cb0ceb9c8ac2d0ada718e6bcf5d824376ac6125af9aaf874143d5100bdefa7e
C37 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\service241\bootstrap241.py | e595d37c1807cc93af81d646da1c5d3ab43f557ac2618e38afabecb26b96adf0
C38 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\service142\dependencies142.py | 16581843df098a85c02b5029443b13a5312cbb6a4149a85e4334133f72f86a46
C39 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\attach241.py | f111a1cb17a03967637c5481a561c12854a5258bf2d80a3720dea26a43cfa527
C40 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\site142_r2\attach142.py | 7faead7c1ee838394f67381e432df84890876c876c39bc14d44964ab24908549
C41 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\receive.py | e219a97b2543d74b7c6a04a8ae257966948a8179862ab3ee3ec905a36f28bd54
C42 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\return_bridge.py | 1f371df1a8d78c3786f05bfd3818572882dc9ef96403023168613aeee932b1ee
C43 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\split.py | 7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3
C44 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\joint_lf\forward142.py | e37f483ba6d8101e3b8584fdcba9449e9e1ed4787fce623b6f3f55cf3311ca88
C45 | sha | T5\cl1302_keyan10_preparation\wf142\r3\code\control04.py | a0634055767746c77481681c0c78d0423182408c922e30b84eeb92f49b32de00
C46 | sha | T5\cl1302_keyan10_preparation\wf142\r3\code\prechecks_r2.py | 0bc38cc31031cedbf022877aef6c75b86c547c30e037488f3d2e353391b4262e
C47 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\preflight.py | bf9ff5ca60316a7da9fd128f114f93cc04af7e3c44f76e0223078ab32c49a3a2
C48 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C49 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C50 | sha | T5\cl1330_keyan10\wf\approval22\link_pc01\history_project_admin01.txt | a944c186c320c1f8fc5447118e3cbff387dc5880104782e53afbb49b8c55e81b
C51 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\build01\issue_WF7B241_BUILD_A01\accepted.json | e48846467da04b2989b7c3cba5794ed85ffb37f2814fd5b58e31eb3f794b502f
C52 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\compare01\issue_WF7B241_COMPARE_A01\accepted.json | 96e4d917dfbf870517b06b219cbb14afde6d3878db44fa94966ec974bfab96c1
C53 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\accepted.json | 40aebfdd4a37941bb3a55d81360f90754b6b458ab47f3be008c1fc413fd5b801
C54 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\order.json | b4bb6f33a99854a927279996caa41d54e5dc94090bee6c2273c76a200359df2e
C55 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\permit.json | d0352aca8c6a6e960d0eed392f9ba7ea027247f5286154242ffb626ac6a1a924
C56 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\install01\FUTURE_INVENTORY.proposal.json | 7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502
```
