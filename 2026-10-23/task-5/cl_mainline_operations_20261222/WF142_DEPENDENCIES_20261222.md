# Wayformer nuPlan 7b　142 传输软件导入回执

Tier 3 - 核对原受托进程在本次环境中的导入能力，不作传输或研究放行依据。〔[C01]–[C16]〕
Action: none
Kind: supplement

2026-12-22 台北 13:59:11 至 13:59:13，WF142_IMPORT_ONLY 经原口 #3266 实退成功，无错误输出。请求原摘要和原程序一致，日志文本按换行核符。原 #3265 身份、完成记录和 29 件与原验收相符。两岗原核验和本机独立核查留 [C21] 至 [C24]。先前协调岗临时把 49 项都当作普通摘要统计，澄清两项执行类别后按原件核齐再发，未重复上站。〔[C01]–[C05][C08]–[C24]〕

在同一隔离进程中，9 件传输模块、两件内存旁件和 11 件显式依赖的引用及符号按原程序核符，NumPy 及扩展两件的对象、加载路径和摘要未变，搜索路径未变。两件摘要均为本次观察值。正常传递导入不在 11 件显式绑定的完整性主张内。〔[C01]–[C07][C13][C17]–[C24]〕

本次无试握手、权重、数据、前向、套用、标签或留存。实际传输仍须当次两端身份、许可及各阶段收发核实。前向还须真实的独立键及掩码全比对。〔[C01][C11][C15][C19][C22]–[C24]〕

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\service142\lock3265_pc\check3265.sh | d40d99d13ba34863a78bf29fadcf73ae0b235f94c5cce967ec479525136d7f6b
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\service142\lock3265_pc\prepare_r2.py | 08009975b9475326889b34f40094ca4dc86ad0730c0a6dbb0fd8c2e79d6bfc3f
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\service142\lock3265_pc\probe142.py.in | 289011372a42fdb9f8d42247e66b4f6f106442911419926b7781a5dba8f66b12
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\service142\dependencies142.py | 16581843df098a85c02b5029443b13a5312cbb6a4149a85e4334133f72f86a46
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\pc13\ends13.py | b60b7738e569c36b2556caa9027e3d67926785c808099f155599ff1ce6719fa6
C06 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3264_10.2.15.142\stdout.txt | 58f5af3991a36f10e0dafde5aa8435c0126ea78b4a11e7f0278669e3261c804d
C07 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3264_10.2.15.142\meta.json | fe9095dd00a54000f7f423fa401d51d5489e048bce1f7678f4d1c03ba2cdca31
C08 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3265_10.2.15.142\stdout.txt | 19d70bbc023952d88df947e6bf4f6ec77afd6873d031bedb751ee19857c8c7c1
C09 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3265_10.2.15.142\meta.json | 16ca3a3595eb32bf8c4411cdacfe1d55af49c30a4b73080be96ccd89ef57a96b
C10 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\sw142_pc01\issue_WF142_SOFTWARE_ONLY\accepted.json | c61598e95b26646e74994e90c25042a5dcbaa33a1fb3db9262a1e146fa9ec537
C11 | sha | T5\cl_mainline_operations_20261222\WF142_SOFTWARE_RECEIPT_20261222.md | 35895f60eeb60f684263b9324eb6f5f17a66e39900eaa9226e2a010624c41123
C12 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF142_SOFTWARE_RECEIPT_20261222.txt | 037d7e946c65838e1049d296019697b5cb53d18d61aa545212802ecd49cb2b60
C13 | sha | T5\cl_mainline_operations_20261222\records\check_import142_pc01.txt | 9d6fc9869d478772784f5204e76e33412e2c9492a072b8338151b3bc041bd96f
C14 | sha | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C15 | sha | T5\cl_mainline_operations_20261222\WF142_IMPORT_ONLY.md | bf1f829b04756f934b784add12e83a0240a11304f9c2f4bf3ba5e28c9f99ffbe
C16 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF142_IMPORT_ONLY.txt | b44189ad5e5ace4367c16297fe2db82abc8e89a246bbf5d1fa50de20c5435da9
C17 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3266_10.2.15.142\meta.json | efc0282e6220fbc6895189c541dd9ed2e3f1a481546ae13b7b7eb22e30ec6799
C18 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3266_10.2.15.142\request.txt | f61e6a72fb2f4a861e1e44f7cd01e9b71389d90eb0482c39f1bb27144c1bb4b3
C19 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3266_10.2.15.142\stdout.txt | dc4cd3363db28dc4fca37d4716b59e5d0b5be0a04cae9c20d10fe5d484c37c27
C20 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3266_10.2.15.142\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C21 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\records\pre_import_142_01.txt | ffd2ae8e147da080e0537ebdafad4c28ffaa83c7032738954c3bf44ed4e7619e
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\records\pc_import_3266_receive01.txt | 70949a5aaea321aaa3fca4eb32cb23844309bf182a459b7f9ad47f4f9bfa8f6a
C23 | sha | T5\cl_mainline_operations_20261222\wf142_check_import_receipt01.py | c11828b6934601ad78907b8896490431c8fdd7209f80437dbdb0469b85b1165e
C24 | sha | T5\cl_mainline_operations_20261222\records\wf142_check_import_receipt01.txt | 863dacbaac822db6bca7fdaf673bd57e00d90383a9abe0431533debd57c81c37
```
