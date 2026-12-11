# NDPNet 发布权重的本机四臂验证
Tier 1 - 错把单一场景的配对差推广成模型性能会影响选型；原始张量与真实边端点可复算。[C01][C02][C12]
Action: none

**结论。** 固定提交的作者 NDPNet 在 CPU 上严格加载了发布权重，四个合成输入均完成原生构图与前向。权重内训练配置明确保存了 11 帧历史。指定换入在这个合成窗口的配对 ADE 增益为 +28.623622 mm；仅删除为 +28.623362 mm。这样接近的数值只描述该夹具。供体只在早段可见时，两个历史窗的可换窗口数相同，但动作分母不同。[C03][C08][C11][C15]

## 权重、环境与执行层

- **权重身份 PASS。** 复用作者发布的 131497434 字节文件，运行前重新比对 SHA；见 C03。默认受限读取器静态检查未发现需额外许可的全局名。以 CPU、weights_only=True 读取，未放宽反序列化。训练记录含 epoch=30、1280 个 state_dict 条目及 hyper_parameters，含 num_historical_steps=11、num_future_steps=80、num_modes=6、dt=0.1、input_dim=output_dim=2、hidden_dim=128、output_head=False。配置中的 root 字符串指向 WOMD v1.3.0；未访问该路径。epoch 编号和目录字符串本身不足以认证发布指标或样本划分。[C03][C07][C08]
- **严格加载与历史消费 PASS。** 源码提交 814544e98171f2bd1e27e63f99aa4ba6794f05ab。用文件内超参构造原类，strict=True 全键匹配，缺失、额外键均为零。模型、agent encoder 与 decoder 现场值皆为 11。模型输入记录的对象有效掩码为 91 列，历史切片是前 11 列，后续位置未写入未来真值；预测目标为后 80 步。四臂均输出每节点 6×80×2 的有限精化坐标及六个有限 logits。[C08][C09][C11][C12]
- **入口范围。** 复用 CPU torch 2.8.0、PyG 2.6.1、torch-cluster 1.6.3，CPython 3.9.13。任务私有 venv 继承已装 CPU 包，另装作者版本 pytorch-lightning 2.5.5、torchmetrics 1.8.2。PyG 警告可选 torch-spline-conv 导入失败，其自身禁用此扩展；实际前向执行成功。对象预处理直接从固定源码提取未修改的 get_agent_features 函数体，在内存合成对象上执行。地图与信号由夹具按原生字段构造。完整 TFRecord／protobuf 数据管线及作者地图预处理入口未执行。前向调用未修改的原生 NDPNet.eval()、encoder、decoder 和注意力层。[C09][C11][C23]

## 四臂、同一自车与独立评分

原有槽位依次为 102、109、115、124、131、143、152、163、174、183、195、208、219、233。外部顺序 305、407。原生预处理与 PyG 输入均保留给定成员序列，其中 SDC 160 插在 163 前。默认目标只有 102。各臂按自车 ID 取行；对替换臂沿用基线行号的反例被拒绝。错选 305、把 407 放回原槽、删除补位三个反例有前次独立验收记录；本轮四个实际输入另逐项对照冻前的有序数组。共同 ID 的位置、速度、朝向、尺寸、历史与预测掩码逐项相等，地图、信号和静态边输入一致。[C04][C09][C11]

|输入|动作后非自车数|SDC 行（从 0 起）|注意力边次数¹|top-1 模式|ADE，mm|相对 S0 增益，mm|
|---|---:|---:|---:|---:|---:|---:|
|S0|14|7|22115|4|1174.275596|0|
|移出 143、压紧、末位补 407|14|6|20877|4|1145.651974|+28.623622|
|移出 143、压紧、无回填|13|6|19885|4|1145.652233|+28.623362|
|移出 143、压紧、末位补回 143|14|6|22115|4|1174.276675|−0.001080|

¹ 每臂 44 次注意力调用，重复使用的边逐次计数。钩子在实际层输入捕获端点和源／目标张量大小，逐边检查索引界内。四份压缩记录含节点 ID、槽、逐行有效掩码、层名及所有端点。按对象 ID、时间和模式重映射后，替换和删除均有 40 次调用的边多重集不同于 S0；顺序对照 44 次全部相同，但实际节点顺序改变。SDC 六模态全时域相对 S0 的最大坐标分量差为 0.0000190735 m。不能以此次近似相等证明严格置换不变。[C16][C18][C19][C20][C21][C22]

计分从原始精化输出和分数开始，每臂选该自车分数首个最大值；四臂均为模式 4。锚为 (100,−30) m，航向 +π/2。局部坐标转到世界系，对齐同一自车的 21–50 帧，30 帧均有效，按平均二维欧氏距离转 mm。没有调用默认提交时的筛模态、NMS 或降采样。另一个纯 Python 实现从落盘张量重新按 ID 取行和选模态，四臂均在预列 0.01 mm 容差内；手算反例区分首个并列最大、错后移一帧和错符号。基线复算增益的约 2.3×10⁻¹³ mm 为浮点舍入。[C05][C12][C13][C15]

## 共同支持

对同一合成场景的两个变体分别枚举，资格键含场景、锚 20、自车 160、有序基线和移出入 ID。两侧选择器按各自时窗内至少一次有效来过滤预定候选；其余合法性在夹具中固定，所有评分帧有效。项目侧按条款与构造验证，未跑 AutoBot。项目历史 0–20，候选历史 10–20，候选实际前向只看后者；对应 −2 至 0 秒与 −1 至 0 秒。相同的 30 个评分时点不能抹去历史差异。[C02][C05][C07][C08]

|变体|21 帧 窗口／动作|11 帧 窗口／动作|交集 窗口／动作|指定 143→407|
|---|---:|---:|---:|---|
|两供体均可见|1／28|1／28|1／28|两侧成立|
|仅让 407 在帧 0–9 有效|1／28|1／14|1／14|仅长历史成立 [C07][C08]|

差集为 14 个原槽各自换入 407 的动作，反向差集为空。短历史中的 305 仍可见，因此第二行整窗仍可换；若分母限定为指定 143→407，短历史及交集均为 0，其条件均值未定义。没有另选 305 替代该动作。本试验没有估计真实窗口覆盖率。[C07][C08]

## 复现与边界

第零步核过恢复裁定摘要、相邻回执及末行 PASS。先写计划、独立脚本及运行前摘要，后取得共同支持、默认受限读取结果和逐项模块状态；在私有环境安装依赖后，依次运行原生、复算和边比较脚本。每次执行前记录相应脚本摘要。以下从本目录执行；Python 进程均正常退出（0）。私有环境由 python -I -B -m venv --system-site-packages env 创建，安装日志见 C23。[C01][C05][C06][C10][C14][C17]

~~~powershell
python -I -B -X utf8 independent.py
env/Scripts/python -I -B -X utf8 native.py
env/Scripts/python -I -B -X utf8 rescore.py
env/Scripts/python -I -B -X utf8 edges.py
~~~

全部运行使用本机 CPU。读取限于指定治理文件、已签收权重及源码、上轮合成 verify.py 和准许的包／依赖声明；本轮脚本、虚拟环境、临时文件和结果置于 resume_01。未获取真实场景、留出、访问日志或实验服务器资料。旧探针首次错误保留。文末为交付文件清单及摘要。文档门禁只核这些本地绑定。[C01][C02][C04]

**留给讨论的三项含义。** 保留原生历史已有文件绑定的 11 帧设置与真实前向证据，论文比较仍需注明不同信息量。对齐历史需要明确两侧选择器／预测器的共同可见范围并重新界定共同支持，本次未在 21 帧配置下运行该权重。暂不采用的依据可以是尚未解决的比较口径或真实支持不足；本次合成结果没有测得真实支持或模型效应。模型去留及历史方案交由用户与 Claude 讨论。

```claims
C01 | sha | RESUME_NDPNET_NATIVE_AFTER_DEPENDENCY_PROBE.md | d5202523af82b67edba6a41919e5348bed7fc3025f35c11d9471d1bb79c9f6ef
C02 | sha | DISPATCH_NDPNET_NATIVE_SYNTHETIC.md | 434ada73c1492bf804191079803587cfb891185b2d8e60e607ac5be524d9002e
C03 | sha | ndpnet_native_synthetic/NDPNet.ckpt | c437f3148045b6391a030104bf16005e2d41bee2bb208382fe44fed62413335a
C04 | sha | GATE_NDPNET_LOCAL_SYNTHETIC_ONE_SWAP.md | c0db4b80d273248b1bc19bc7e01ef6cc7ce404d3d5c9ac1b728552e2969e2cab
C05 | sha | ndpnet_native_synthetic/resume_01/PLAN.md | 68d0e33e4550bc6fa4780c46c9f63bef54b97039569ef7a50337f30d7d195886
C06 | sha | ndpnet_native_synthetic/resume_01/preflight.txt | 3b27266b8a88db9fc9ea95c7ff68231658dc02f94b80945c7e4ebbc784b49ffc
C07 | sha | ndpnet_native_synthetic/resume_01/independent.py | 0d9c87302ee6d6ab4339ff6bcd76e26f20b32e936f7edc037bb0f55c25fbeda7
C08 | sha | ndpnet_native_synthetic/resume_01/independent.txt | c5331fa93bdf95e6c2818b6945ebca46d83825ace1eb6b0c6007668f9305d679
C09 | sha | ndpnet_native_synthetic/resume_01/native.py | 67c2a595e998d5f1cca11bb0923afe406450b4401d5d010d39d4311772e3e7bd
C10 | sha | ndpnet_native_synthetic/resume_01/native_preflight.txt | 3c2d2261d499b488a0d25e22a4f1993d330e924f8048faac2e695a0b7c30ea6b
C11 | sha | ndpnet_native_synthetic/resume_01/native.txt | 99f96688d634afa3b1866b2b6d1a45662a2d5aa72a7e013a4aa9a277eef8d357
C12 | sha | ndpnet_native_synthetic/resume_01/predictions.json | 9ff0f11fa4fa30c41f615ad299df9029260a5e33327eae81e2f57573adefe066
C13 | sha | ndpnet_native_synthetic/resume_01/rescore.py | cf878bb637ce32586418f88ae955689f3cb058431e01627a3ba890f433518f4e
C14 | sha | ndpnet_native_synthetic/resume_01/rescore_preflight.txt | d523441c6984f89aec5b756bee8bbadcd00bfa63885c96dacb33015ac03893d1
C15 | sha | ndpnet_native_synthetic/resume_01/rescore.txt | fa2517516bb803c8d48535e744e6b00bf3751099fd53ff41d958cf2bcecb2354
C16 | sha | ndpnet_native_synthetic/resume_01/edges.py | 2aac4e617caa00ce8fcc6b397f9c8e0754eef6112e3758ea09b40cb0a298b716
C17 | sha | ndpnet_native_synthetic/resume_01/edges_preflight.txt | 9590eb602d1cca3c3fe4761c23ea31f24d13a7aaec61aa3d36c531c032983031
C18 | sha | ndpnet_native_synthetic/resume_01/edges.txt | a80d0113d69c866e336a7754a487a1f8a87936ae55230a8a3d3b91c3306c90ff
C19 | sha | ndpnet_native_synthetic/resume_01/native_graph.json.gz | 2c2fcf1a9805ec2fc105635a04ea9a5b036e3056acbe924c69fb391327ca163e
C20 | sha | ndpnet_native_synthetic/resume_01/swap_graph.json.gz | 7826cb5b76ed143e8864057fd02575cdc90b226370320a1d315a9b8226b80975
C21 | sha | ndpnet_native_synthetic/resume_01/delete_graph.json.gz | 2c30f16e3b54b36959293d827a2fc80359745bdb0d1f7c4ccf54e7575dc8b3c8
C22 | sha | ndpnet_native_synthetic/resume_01/order_graph.json.gz | e95759e8e77ec27fa9a6e7b751a62c3d77f5d3e154ecc9bb8598d15b741a3f3a
C23 | sha | ndpnet_native_synthetic/resume_01/install.txt | 71d75b272ce11a80c37408ea2831b8700f31a3880dcfc53011ee38b81fc799cb
```
