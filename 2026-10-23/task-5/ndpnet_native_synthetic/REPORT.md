# NDPNet 本机原生合成验证停止报告
Tier 1 - 误把材料身份当作前向证据会影响模型选择；保留原始材料和首次错误供复核。[C01][C06]
Action: none

CL635 active / v4。派发摘要与相邻 PASS 回执一致。上轮验收覆盖有序操作、自车取行与手算评分器。此次新增证据限于真实公开文件身份及作者代码的静态读取。[C01][C07]

|核查项|状态|观察与未决原因|
|---|---|---|
|权重身份|PASS|从 Pahok/NDPNet 固定修订 3227807d1630bc1b9d7f2757fe8ef854245a0e62 取得 NDPNet.ckpt，131497434 字节，实算 SHA-256 为 c437f3148045b6391a030104bf16005e2d41bee2bb208382fe44fed62413335a，与已签收的发布指针相符。[C02][C03]|
|源码身份|PASS|作者 GitHub 对应提交 814544e98171f2bd1e27e63f99aa4ba6794f05ab，固定提交的文件树已核，源码归档及其解包副本保存在本目录。[C04][C05][C08]|
|训练与推理历史|UNKNOWN|作者构造函数将 num_historical_steps 传给 encoder、decoder；agent encoder 切取该长度的历史，decoder 用该长度减一索引锚点。这只说明源码参数如何消费。尚未受限读取 checkpoint 超参或状态字典，未测实际载入值与严格匹配。|
|原生依赖与前向|UNKNOWN|CPython 3.9.13，已登记 torch 2.8.0+cpu、torch-geometric 2.6.1、torch-cluster 1.6.3。初次模块定位显示 pytorch_lightning 缺失；随后更广的模块定位因父包 google 缺失抛出异常，退出 1。原生模型没有实例化，也没有尝试反序列化权重。[C06]|
|四臂图、SDC、原生评分|UNKNOWN|尚无模型输入行、边、前向输出或独立复算。既有四臂的桩输出只供评分器验收。[C07]|
|21／11 帧共同支持|UNKNOWN|尚未执行分别判定合法动作再求交集的夹具。两段历史分别对应同一帧 20 锚点的 0–20 和 10–20 帧；共同未来评分窗为 21–50。没有观测分母、实际动作数或覆盖率。|

**第零步与首次错误。** 核派发后依次取得源码修订、文件树、权重与归档。均为官方 HTTPS GET，退出状态与 stderr 见 records 下 source_fetch、source_tree、checkpoint、archive 的对应文件。权重用 Get-FileHash -Algorithm SHA256 比对，再读作者预测器、编码器、解码器、工具导入与环境声明。首次失败的依赖探针命令、原始 traceback 和退出码另存 records/first_error.txt。探针自身没有处理缺失的父包；此处不能断言模型需要 google.protobuf 才能前向。依 v4 停在该调用，未改参数重试。[C01][C03][C06]

**跑前计划与缺件。** 停止发生在依赖侦察阶段、科学运行前；未冻结新的推理脚本与验收计划，未执行合成实验。待验证的通过条件为固定权重的严格加载、同一自车在四臂中的图和输出身份、独立支持集及逐臂评分复算。单项反例分别改变权重身份、换入 ID 或位置、删除占用数、自车行、供体可见历史、评分模式／时点／符号。以上为未执行项目，不构成验收通过。[C01]

**实际范围。** 前置材料为 research-core、原派发和回执及 v4；本轮另读签收报告 C10 指针行及指针文本、旧验收记录、旧 PLAN.md 和 verify.py、本机解释器版本及模块登记、任务目录中的官方材料。新写目录只含本轮来源、归档、解包代码、命令记录及本报告和回执。未读取正式及留出资料，未接入实验服务器。文末 claims 同时列出决定性材料及原始文件的摘要。[C01][C02][C04][C05][C06][C07][C08]

**留待讨论。** 保留原生历史的方案已有可明确定位的权重，尚缺绑定的实际配置与严格加载证据。对齐历史的方案还需要共同支持的动作计数和两端实际可见信息证据。暂不采用可保留为选项，本次环境探针没有产生任何关于预测能力的负面结果。模型去留与历史方案留待用户及 Claude 讨论。[C01][C06][C07]

```claims
C01 | sha | DISPATCH_NDPNET_NATIVE_SYNTHETIC.md | 434ada73c1492bf804191079803587cfb891185b2d8e60e607ac5be524d9002e
C02 | sha | records/third_model_review_20261125/publisher_pointer_metadata.txt | dde50e177c98657fdef77aee23ae34980df9df82392a0f516b6b1a5d6286f5f5
C03 | sha | ndpnet_native_synthetic/NDPNet.ckpt | c437f3148045b6391a030104bf16005e2d41bee2bb208382fe44fed62413335a
C04 | sha | ndpnet_native_synthetic/records/source_revision.json | 7c1276655020c16a42df4addf8d737f68739451ccb3e5a786dcd65a4d81b4fdb
C05 | sha | ndpnet_native_synthetic/source.zip | 6725d489bafe9d2e7830ea9c969c0b700d67ae0621db51a8f06eb53fe807b6b3
C06 | sha | ndpnet_native_synthetic/records/first_error.txt | 7390ee46d7daf1608e3854b0fd7b10514b936adbc5a06130d893e5fdff9cf805
C07 | sha | GATE_NDPNET_LOCAL_SYNTHETIC_ONE_SWAP.md | c0db4b80d273248b1bc19bc7e01ef6cc7ce404d3d5c9ac1b728552e2969e2cab
C08 | sha | ndpnet_native_synthetic/records/tree.json | 9cbf8634d22cc259ee73e9781cbd1b1677027bcfc31cff51b1cf76b755a575b0
```
