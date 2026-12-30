# NDPNet　P12_ND_29Q06 独核交接　29Q7 第三项 [C5245][C5249][C5261]
Tier 1 - 错配软件长度、资源或角色会影响受托核签。仅交本机软件与入参核收，原件不动，可退回原交接 [C7012][C7013][C7890][C7891]。
Action: none

同批两项软件认证长度已按原角色接入 original_sizes。前件 R3 所列两源长度缺口已补至行政转述和本机映射。五件的完整预签字段、真实签署和实扣仍须原受托端办理。现交 review7.py，原三件不重装，原岗九类取证不重复 [C5261][C5265][C5273][C5274][C7788][C7789]。

## R1　第零步和本岗范围 [C5247][C5248][C5251][C5252][C5263][C5264]
三份派单及各自相邻回执均核实存在、摘要、填时绑定和通过末行。第七版两技能按发布表核符，核对纪律沿第四版。上轮普通程序核收与原保管岗安装回单可沿用。九类入场、两件原程序的文件身份与读取归原保管岗，资源实扣归统筹。对本岗的受托分工、原锁用途和新资源代次未见相反原证 [C5245][C5246][C5249][C5250][C5261][C5262][C7012][C7013][C7890][C7891][C7892][C7795][C7796][C7788][C7789]。
本批沿环境岗已有记录和统筹的新位置绑定。旧拒保留。登记受理窗以台北二十九日 23:42 起、三十日 00:30 前为限。是否尚在窗内由同次原程序实时判定，本机没有观察当前站况或续期 [C5249][C7761][C7762][C7912][C7913][C7918][C7919][C7920]。

## R2　两项原源的实际依据 [C5253][C5254][C5259][C5260][C5261]
- reference_n.py 对应原表第四十八行、原加载器第十四行。landing_pin.py 对应原表第五十行、原加载器第十八行。两项版本锁由 kit_o.originals 从已锁加载程序的语法独立取得，角色由 kit_o.slots 按原表核定。长度来自统筹在本会话转述的原保管人 ND_TWO_BYTES_29Q7 同批答复，转述确认两项与原发布锁一致且前后身份一致。本岗未代开或导入这两件 [C7925][C7926][C1575][C5261][C5274][C5277]。
- 原稿中的两份行政缓冲由 pair_n2 第十二至十六行解为两份 JSON，其中 bytes 和 manifest_bytes 对应预测流与清单。独核需要的是原发布程序各自的字节长度，取自上述核授。不能用缓冲大小、成员大小、压缩长度或模板估数。原版职责及字段另见原保管人交接第十二行、后续第十五行及第十八行 [C709][C4852][C1555][C1249][C1606][C7001][C7026][C7129][C7130][C7230][C7231][C7542][C7543][C7712][C7713][C5254]。
- 本次按转述顺序以不回显输入接收两值。两项内存映射分别为原槽位到原锁及确切长度，核对结果只记状态。自主采集未取得可单独引证的原岗签字消息，转述来源与手工输入已列底单。原署由受托通道鉴别，程序不能从两个整数或核符布尔值判定签署身份 [C5267][C5268][C5269][C5274][C5277][C5278]。

## R3　受托端最短接法 [C5265][C7786][C7787][C7716]
原先核版本和授权仍适用。V 为 review7，F 为本次 live 帧模块，I 为本次 live 签发模块，B 只取 F.B。R 为 port5，O 为 owner4，Y 为 side4，H 为 first_use，J 为 join2，M 为 control_joint，K 为 kit_o，A 为 assemble，U 为 owner_q2，P 为 owner_p。沿原目录关系和已认证普通程序，不新增工作者文件。原登记用的 frame 留在原解释器，wire 为登记公件原字节。公件只用于比较，不作配额回显 [C7912][C7913][C7914][C7918][C7919][C7892][C7752][C7786][C7717][C8005][C1555][C1575][C7406][C7308][C7310][C1606]。
1. 第三十八至四十六行用 V.open_registered(F, I, frame=frame, wire=wire) 取得 plan 与 quote。按原批、原登记入场点、原依据及原承诺顺序调用 I.open_plan，再与公件和 B.reservation 比回。已取这对原对象时直接沿用，本函数无需再开一份。只将公件的 row 还原为元组，原承诺顺序不改 [C5265][C7912][C7913][C7914][C7918][C7919][C5255][C5256][C5257][C5258][C5260]。
2. 两项 rows 仅含按原程序名索引的二元组，依次是已认证的原字节数和版本核符确认。order 取 ND_TWO_BYTES_29Q7，authenticated_attempt 和 authenticated_epoch 由原认证上下文给出。绑定本批业务号及 trust 的代次。受托端沿同一轮 R.evidence 的 witness 与原控制 g，不重新取元数据。folder 和 side_receipt 必须来自原三件实际安装审计，Y.service 在原域再核同版 [C5261][C5265][C7786][C7787][C7788][C7717][C8005]。
3. 第七十七至一百一十行只调一次。以下为已获受托实令后原函数的入参关系，非独立命令。受托端独核原署及同代理由后，程序用 I.row_scope 取核销前登记行，先 R.current 后 R.presign。控制中使用当次时点，不用公件的末时字段冒充实时时点 [C5265][C7914][C7786][C7787][C5274]。

```python
reviewed = V.before_signature(
    F, I, R, H, J, M, K, O, Y, A, U, P, plan=plan, quote=quote, wire=wire,
    order=order, authenticated_attempt=authenticated_attempt,
    authenticated_epoch=authenticated_epoch, rows=rows,
    folder=folder, side_receipt=side_receipt, client_bytes=client_bytes,
    parent_bytes=parent_bytes, trust=trust, bill=bill, loader=loader,
    g=g, witness=witness, grant_bytes=grant_bytes, grant_cap=grant_cap)
```

4. 原认证通道绑定 reviewed 的五槽完整映射、issuer_pin、逐槽确切上限及同批上下文。原保管人独立鉴别后才按原 R.match 核当次 pair 与派生件。原账方核实际开支、安置和观察条件并取得真实扣账回显，沿原 I.handover 取得完整条款。V.check_echo(I, wire=wire, quote=quote, echo=echo, terms=terms) 只比真实回显和条款，不发起第二次核销。核发时仍要以完整条款重核当前状态，安装与运行沿原分令 [C5265][C7786][C7787][C7716][C7912][C7914][C5249]。
本机尚未核得原通道的同批实例、首序号及签认上下文，实际只读目录与回读映射，当次九角色见证和原控制、观测方、视图三元组及授权字节与上限。不得据此生成三件派生版本、整套签章、实扣或受理结论。退后证据、历史签名不作本项先决条件 [C5245][C5249][C5261][C7787][C7890][C5274]。

## R4　验收计划与原输出 [C5269][C5270][C5271][C5272]
先固定计划、程序与摘要。四组新增核对一次退出零，二十三个引用核符，五处调用与实函数参数吻合。两次改核符位、行组型、承诺顺序、角色错接和回显自比共六个单改反例均按预期拒绝。原输出为 records/verify7.txt，运行前后摘要及退出在 records/run7.txt。只在内存核软件长度映射与公件。真实受托调用只核静态接法，未执行原帧导入、实扣、签名、安装或实验 [C5265][C5269][C5273][C5274][C5277]。

## R5　前提、底单与破坏性命令扫描 [C5276][C5277][C5278]
沿本岗 Codex 采集及前版扫描，范围为本会话本轮从 zero_q7.py 准备至采集器读回。两页五十三项，四十条命令、十三次新增。未命中破坏性或外部命令，无非零退出或未归属文件词。原样附 records/audit7.txt。records/premises7.tsv 共一百一十一行，逐行列前提对应 R 项、背景或工具 [C3479][C5239][C5275][C5276][C5277][C5278]。
手补包括转述及内存输入、原会话保留文本、程序内读取、文证依赖和采集后摘要、快照、审计、交接与回执。无新站端读数、命令或 SSH 行段，无应有却缺失的本机文件。受限未读项见 R3。未用工程重试 [C5266][C3295][C3296][C5268][C5277][C5278][C7012]。

```claims
C1249 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ISSUER_INTERFACE.json | 00f638888cf9d24f8876aa2fb6dcd7acf8b4a4170276ba65651eeaf82e3f5121
C1555 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\first_use.py | f48a49d26ff641c05a88c7fa40639ce6952bb8d57ac0283e82d6ecbaf848df93
C1575 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\kit_o.py | d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b
C1606 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\owner_p.py | 09170a423a17b16e11e3c6c8c8cc8c81d3c489299069e99b96e8f6d32564c00a
C3295 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C3296 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C3479 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\pages_j.js | ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d
C4852 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n2\owner_n2.py | 6ac8c9676f912fcf08d5fc32078f57c3082d7e8d2271612f61a2edacd1ffab55
C5239 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\audit6.py | 8c5c10e7c0cb3f11196e9145ddee46fff89eb37bcf6ae44814dac5637265ed17
C5245 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ND_SCOPE_29Q7.md | b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe
C5246 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_SCOPE_29Q7.txt | 8530a4117b5500d4c098e38b74d740cef889477ea6c436649ef68e15eaeb90e6
C5247 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\zero_q7.py | ab9bcae05f8837ea980bf6bdf0c2207120cd7c5720b0f5d30af19c753d314590
C5248 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\records\zero_q7.txt | 20a0d9480bd5be6d52339e78578fce9d2bcae6fbd7ceea3f68a065fe96698d3c
C5249 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ND_BOOK_29Q7.md | ce1508f4891cdc741e46d3f03c46a1dc489725e7f3782c6bfe372b2989bc1d6a
C5250 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_BOOK_29Q7.txt | 896be7444a970417dd073fc45a89e3b101b1e5f12c0f6d5b12c75aa8654415e6
C5251 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\bookzero7.py | 49cced734ded700763e282fa91c5fad4c23c51d339d152ba669d36af5d15a4b4
C5252 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\records\bookzero7.txt | bebdac8e43718adaf1367e6c6aa7178b2ed2a2a352af7aa427c7c5e60b72a2d3
C5253 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\provenance7.py | d4af2a63876b62534dba8c1b006a8b72c7d539f798228928e8a52486ca7c62f9
C5254 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\records\provenance7.txt | 9f08f8ead22323d97cd341d6a2a9f41f0d058f2b9d48a7f17eef47e2f54f42ed
C5255 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\public7.py | 2dbe719c485ead5ed23f3ca845985c8ade9ed2e4e5ef8b3ac3d10c3798c63fd2
C5256 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\records\public7.txt | 14a81e5502bab7011c13c32cebe81997a70aa2b7c6a619cb14bfec2ec249e095
C5257 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\live_source7.py | 8803dd327723121f6414ebb3257f0d88574855c26dd868a180e94b65ba24ef31
C5258 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\records\live_source7.txt | 519428d96639fc007ce569f24c40bb25ec0e57f2c8c5a3e3aee4d74de9281009
C5259 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\shape7.py | 3a54a2129130dc44eff0ec56134f27577f25fea7fc265827ceb37aea026c8c28
C5260 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\records\shape7.txt | 35e995993699394313d9b68a2058f0a09bf30c8c76f649dfd8d87a93d6c235b4
C5261 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ND_TWO_BYTES_29Q7.md | 70b613aa07fa3ff39f68102b1f68d9b0d23225ddef08d8e6929a04ec4ace2156
C5262 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_TWO_BYTES_29Q7.txt | b42696868548f590e88d0c93a72e0ced583cda7561a59e19ec9fba7774edc274
C5263 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\pairzero7.py | 7b25de87ce072ae362ad66d0431090b3b7531bbd66d94958a05a62d91e1c199b
C5264 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\records\pairzero7.txt | 876b24a9e217f31ce66a2430c54b7c53fce4511b4ab7f3bdde382b34f228c47a
C5265 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\review7.py | fde0a8997ae9929d591ce6bc34cec0d740f55698850b3a0c866d84d47f476649
C5266 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\gate_q7.py | 1dda7e98456da849c296736dc45c5dcdecd351412d22b78bbc4c79ca120912e9
C5267 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\notice7.js | 68ac6bf946694d9bf7c5e8b9c601feab2fdb8497434339ae3d9dfc2b1c1ec94d
C5268 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\records\notice7.json | 6e09d2c8bd3ee258506734975262881961f00b8335935e4f8db24cdad7eaa114
C5269 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\verify7.py | 94da87b8126c3d69069a8a47bfd3d789bcfac106fe89caa458d40afc49bc193f
C5270 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\PLAN_Q7.md | f76954494063b9fbffd12beaf9426d8333a1e1b9c7735e8f047e0bcb8961c0c1
C5271 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\CLAIMS_PLAN_Q7.txt | 02064d0caebc5e47a985914cd3895a54f4f50dc3bfefe3d18b4e031be5994af5
C5272 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\records\gate_plan_q7.txt | 2c50a0c46baa456b08b87cb468570e67e93b566670975673ec5503efb53f4a2f
C5273 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\records\run7.txt | 2f6faeb1d406e7f84650cce0a845195883b1e431ef9700e4422b45fa85879e2c
C5274 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\records\verify7.txt | b16e82d4150c7c68425cf9711705d5dee2b19b059d1bba867a3b098a44fc55aa
C5275 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\records\session7.json | 955c50fda0ed09d21f7305d7c045de08998d157b909451b44904636fb371212c
C5276 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\audit7.py | 5eb661ae8ccc838ad4a9831bd4c61dbb765b977c384a514ef57cd077e0e1010a
C5277 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\records\audit7.txt | 192c244389280b4a8b17e1b7bea0c90de7db0daa91d580b736afca4d28f68b28
C5278 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\records\premises7.tsv | 8f50b7ce89c81b48bd6976133e2756ad54e4c669a0d4f01ab5445d9acf820adc
C7001 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\HANDOFF_ND_KIT_r2.md | 239aa6203827aa6709b194d3b9e0302fd83bec8257089781b9fe3994b63f4663
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7026 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\CLAIMS_HANDOFF_ND_KIT_r2.txt | 8e36a20e53d2f6efc8aa7563c21c0c1503b9319fda2870496384e8b5edf28f45
C709 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n2\pair_n2.py | 5ff22d480f47b4e401c5824cfb3da12a5e246adba3f615f4d7970f76bf1771c0
C7129 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\HANDOFF_ND_29P_r2.md | 6bc63ee065d4f099ac522ab651d87dc5407ff62bcd21ac8f2b5c243ddd5c1c8e
C7130 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\CLAIMS_HANDOFF_ND_29P_r2.txt | be0e07d38dca64a51a88a786a4df87ae060060dccaee49c9d136beefe1690e73
C7230 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\HANDOFF_ND_29Q.md | 33dd5a1260db44e7593dad41cb9939a62d90e312e58ea282270af4fd8e0e59b2
C7231 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\CLAIMS_HANDOFF_ND_29Q.txt | 73e1bd5e0be6df01344b6257381deedee1a1950b31120fca6fe6c9a052fa22e6
C7308 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\assemble.py | 2e4282cff7add8cebe8dde02bbe8e0ffe4bd31c099d0c928a985e942773ad5f1
C7310 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\owner_q2.py | ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3
C7406 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\control_joint.py | c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e
C7542 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\HANDOFF_ND_JOINT_R2.md | fab7ccba2516a2cf6439b954181b8c215a1a49dd97d2e4ebf76e956f54d47544
C7543 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\CLAIMS_HANDOFF_ND_JOINT_R2.txt | 05860b9a539ac03be1747a705a2b5ee85ece216bc6453aab0cccd027eeac081f
C7712 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\HANDOFF_ND_Q4.md | b7e53f7dc26beaf278abb91629add016a30ea8d5aacff247f38f72795f7d0995
C7713 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\CLAIMS_HANDOFF_ND_Q4.txt | 3133608b1ad10634913777cff750715a250e01ca228a57ded5f49a7d826326b4
C7716 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\CALL4.txt | 55e9a374ff07549a43e6fa533566e462166bc8d072d433767ad3221297fef04e
C7717 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\owner4.py | 40b612bbbf2a9db0f8173d40d8b01abd9c72288f7780a64703d148f86cc3aaf7
C7752 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\issue_q5.py | 36c249d946c1d5710e572c4040bfadf715681f2fd7836f434b11337853906c67
C7761 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\HANDOFF_P12_29Q5_r2.md | 58d01c3386593274cf0e7520c1daf9f08d413215b4aceef161e13abeec00cdc4
C7762 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\CLAIMS_HANDOFF_P12_29Q5_r2.txt | 1303182744ac3755f488395bcc750d31f720cb064051137151663f6003f813cd
C7786 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\port5.py | 66f57fd63db29b51bb6a69ab07a2469a66cced54eba1a1f4f712488f7a029252
C7787 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\PORT5.txt | d86252cbd7c43123447b287eed9fd2fe4bf850a2d3b7a367fbc8f712f1412629
C7788 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\RECEIPT_ND_SIDE3_Q5.md | f765720a5b572ff3997443d91a6871c174ce73f6d829624949291476c9608170
C7789 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\CLAIMS_RECEIPT_ND_SIDE3_Q5.txt | 30dcd05dc0f5bc0e01d44b5056bf013f64b48cdadbccaf63c5fee548de44a7a2
C7795 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_REAL_ADMISSION_29Q6.md | 679d4c2eff3d9b8758260ade3ddd281efc297514fe62a1ff7ef93f948017282b
C7796 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_REAL_ADMISSION_29Q6.txt | d35677d98b5b404fc92fb9844c6811cbb16ed34843f1d6250897d21bdead84b1
C7890 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\HANDOFF_Q6.md | bff0094201e1d3d85dc9676f21acb45458fb594133c4dcbc83f792afdfdb8346
C7891 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\CLAIMS_HANDOFF_Q6.txt | 909e08eb0f926599a85adb75af6a862565c69721c1b70c48da4ea20459fc919d
C7892 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\records\ordinary_q6.tsv | 1581c9a5015e3d4c0f38f6cecb8492b79c13ee42ae4854b4b397fdd93ece9b30
C7912 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd_book_29q5_12866_live.py | 49a69a6997a6510f2b97de9d6b79e258b749fcc73b43cd7b689144a54b7d5181
C7913 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd_frame_29q5_12866_live.py | b042deb6b47693f6dc2bd57f9a9c117fb792d071099b62dcdd73f09dd4f5c858
C7914 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd_issue_q5_12866_live.py | fefc34f63562242858abf8cf6e98c805e47381b56e180b032759c2e1653b3aa2
C7918 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd_resource_29q06.py | c93c8f061e5488e0473416001ff2848e360eb47bb1a7ac65217d630372e442cb
C7919 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd_resource_29q06.json | 55685ed698f0c730d34e686b2babcd3aa4b21fdffa63633bc07dd4a0723e118b
C7920 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd_rebind_12866_live_result.txt | bf038937adb7374e0a3a4192ca8f4e21fad1887bf8b8be8d2f66aa5444cdc16c
C7925 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n2\load_n2.py | fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7
C7926 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\SOFTWARE.tsv | 8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790
C8005 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\side4.py | dc8a082a9c0922644c4edc8015a4a992529720dff50248c3eb20aa4435e923c0
```
