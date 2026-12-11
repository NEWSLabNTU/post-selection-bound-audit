# 独立录制日志确认实验：第一阶段只读审计

当前修补版为 **v1.2**。v1.1 已确认原模型身份一致，但两个新增的旧验证缓存因 `NuPlanMap` 读取限制未完成。此版对 `NuPlanMap` 及嵌套 `GPKGMapsDB` 的两个精确全限定类名使用本地空占位对象，丢弃地图对象，不导入 nuPlan、不执行原生构造或地图 IO。报告记录 `discarded_native_types` 和 `metadata_only_map_objects_discarded`；token/标签元数据按原值检查，其他未知原生对象继续拒绝。SHA256 未变的已有缓存仍复用完整旧审核行。实验协议和模型身份不变。

这一步回答两个具体问题：三个原模型和共享 VAE 的来源能追溯到什么程度；本机是否存在独立于既有 mini 日志的新 nuPlan 数据库。它不运行预测、不选择测试场景、不构建或更新 Dataset 缓存。

## 当前已知事实

此前 50 场景的 pilot 覆盖 40 个 recording；**全部 265 场景的旧诊断覆盖 42 个 recording**。已检查 mini 的 64 个 DB 属于 52 个 recording。本次保守排除全部已检查 mini 日志，并额外排除所有已知及新发现的 train/val 缓存日志。同一次录制的不同片段合为一个 recording，不能把片段当新日志。

你已确认三个模型及 VAE 当时都只使用 mini 训练、full nuPlan 尚未下载。它们作为直接用户确认写入配置及报告；精确绑定 checkpoint 的历史样本 manifest 暂缺。这允许按用户确认的训练范围推进 mini 以外的日志获取，但不能把当前缓存或轨迹匹配写成历史样本清单已恢复。

mini 中此前不在当前缓存/诊断中的 9 个候选日志，在保持原 14 种类型及有效 mission goal 过滤时，builder 返回 0 场景。关闭 goal filter 后有场景，仅用于解释空集合，不能替代本确认面板。

## 在哪里运行

**本地 PyCharm 的 Ubuntu 终端，使用现有 `wayformer` 环境。** 读取 CPU 权重需要已有 PyTorch/NumPy/dataclasses-json；不需要租云端 GPU或安装新依赖。程序对你自己的既有 checkpoint 使用 `torch.load(..., map_location='cpu', weights_only=False)`，只读取保存的配置与张量，不创建模型。

下载 `confirmation_audit_v1_2.zip` 到 Windows Downloads，解压后运行。v1.1 输出目录保留，这次使用新目录：

```bash
conda activate wayformer
cd /home/thsxw/real-Skillformer-master/real-Skillformer-master
python -m zipfile -e /mnt/c/Users/12254/Downloads/confirmation_audit_v1_2.zip .

python -u -m confirmation_audit_v1 \
  --output diagnostic_confirmation_audit_v1_2
```

默认配置已经填入已知的三模型、VAE、z_stats、已有缓存和 P1/P2 的运行 manifest 路径。含空格的 Wayformer 项目路径由 Python 参数传递。程序自动搜索三个关联项目的 `config`、`temp_config`、`processed_data` 内现有 nuPlan 缓存；v1.1 实际发现了 5 个缓存，其中 2 个旧验证缓存需本次补充读取。

若文件已经移动，修改包内 `audit_config.json` 的对应路径；保留模型身份及科学协议。输出目录已存在时程序拒绝覆盖，续次审计使用 `diagnostic_confirmation_audit_v2` 等新目录。

启动即显示 `Read-only audit v1.2 starting`。之后显示缓存路径、哈希命中与复用、每个 DB 开始扫描、模型 CPU header 等阶段。默认每 60 秒自动打印仍在执行的 Python 调用栈；该栈头部的 `Timeout` 只是耗时定位提示，不会终止程序，也不代表审计失败。可用 `--trace-after 0` 关闭，但排障期间保留默认值。

默认数据库搜索范围是：

- `/home/thsxw/Wayformer-Nuplan-dataset`
- `/home/thsxw/nuplan`
- `/home/thsxw/datasets`

搜索最多向下 7 层，并跳过地图、sensor blobs、Conda 环境等目录。不存在的备选搜索目录只记为不存在；不会把“未找到”解释为本机所有位置都没有数据。若将来 full 数据位于其他位置，追加参数（路径以真实目录为准）：

```bash
python -u -m confirmation_audit_v1 \
  --data-root /你的真实数据库目录 \
  --output diagnostic_confirmation_audit_v2
```

## 审计内容与解释边界

| 检查 | 输出事实 | 不自动推导的结论 |
|---|---|---|
| 三个 checkpoint | SHA256、epoch/global_step、保存的 hyperparameters、与 pilot manifest 的权重/源码一致性 | 文件名和当前配置不证明历史训练样本 |
| VAE | 外部权重哈希、checkpoint 内嵌 VAE 的逐张量一致性 | 权重相同不证明数据来源相同；外部覆盖也可能与内嵌权重不同 |
| z_stats | 显式覆盖哈希、checkpoint buffers 与当前统计文件关系 | v3 的隐式配置路径不能冒充 v2 的显式覆盖 |
| 运行记录 | 相邻 hparams、TensorBoard/训练日志文件、可能的训练 manifest、VAE loss CSV 指纹 | 当前源码和文件时间不证明当时运行方式 |
| train/val 缓存 | 直接读取现有 pickle，token 映射到父录制日志，读前后哈希检查 | 当前缓存未与历史训练绑定时仍为 unknown |
| VAE 轨迹数组 | shape/哈希、与缓存标签的匹配数量和重复轨迹数 | 相同轨迹不等于相同场景身份，也不证明权重由该数组训练 |
| 原始数据库 | SQLite 只读 log 表、录制组、地图位置、标签数量、goal NULL 数 | metadata 计数不是原 builder/history/map 校验；目录叫 full 不保证新日志 |

checkpoint 的配置类在对应原项目的独立 CPU 子进程中读取，避免两个同名 `Wayformer` 包相互覆盖。失败/超时会记入摘要。数据库使用 `mode=ro`、`query_only=ON`，不调用 nuPlan 的数据集构造器。不读取 shell 历史、账号凭据或预测结果来选择日志。

本轮数据库发现不对每个大 DB 做完整内容哈希，只记录元数据与读前后 size/mtime；正式确认前会对实际选中数据库与候选池固定指纹。旧 token 用来确定日志归属，不要求 scenario seed 时间等于保存 anchor 时间，避免重现此前约 −3 秒的错误检查。

## 输出与交回文件

- `audit.json`：完整模型来源、缓存、数据库与候选日志审计。**上传这一份即可。**
- `audit_summary.json`：精简数量与检查问题。
- `candidate_recordings.json`、`recordings.csv`：候选及排除原因，候选不等于已认证历史训练未见。
- 三个 `*_header.json`：CPU checkpoint 元数据与 VAE/z buffers 检查。
- `output_manifest.json`：输出与本包代码指纹。

full 尚未下载时，候选新日志为 0 是预期结果。`full_confirmation_ready=false` 在本阶段始终保留，因为尚未执行原 builder 可用性核查、面板锁定及正式推理。退出码 0 表示审计报告成功写出，不表示新数据或来源认证已经通过；`inspection_issues` 需结合明细读取。

本次补充读取的目的仅是补齐两个现存验证缓存的日志排除范围。合成测试已验证两类地图对象不执行 SDK 构造；真实缓存是否包含其他原生类型，须以你运行后的报告为准。无需重跑 r=1/r=2、旧面板或训练。

## 后续顺序已固定

先依据审计结果定位 full nuPlan 的数据库分包与新日志，再保持原过滤规则核查 history/map 和 N>18。面板数量、覆盖日志数、按元数据采样的规则与完整 swap 预算须在看新预测结果前写入独立 manifest。随后三模型各跑一次完整 r=1，最后按 `confirmation_protocol.json` 进行相同 Top-5% 分析。

官方数据库/地图目录说明：[nuPlan Dataset Setup](https://github.com/motional/nuplan-devkit/blob/master/docs/dataset_setup.md)。mini 与其他分包可能包含同名日志，最终独立性以 DB 的 log 表和父 recording 为准。

## 新数据获取范围

从 [nuPlan 官方页面](https://www.nuscenes.org/nuplan) 登录下载区，先确认 v1.1 的非 mini 数据库分包名称及大小，再决定下载哪个分包。未登录页面无法核验当前分包名与大小，本包不猜测直链或容量。

当前 tracked-object/vector-map 诊断 pipeline 使用数据库和地图，不读取相机图像或原始点云，因此无需为本实验下载 sensor blobs。现有四城地图可先保留，数据库实际使用的地图名称/版本必须在 builder 可用性检查中匹配。新数据库放在独立目录，避免与 mini 混放；下载包名称、来源和 SHA256 应保留。

可以先获得一个非 mini 数据库分包，在不看预测结果的前提下核查是否有足够独立日志及 eligible scenes；本实验不要求先下载整个 full nuPlan。不要仅凭分包名认定独立；程序会排除全部已知 52 个 mini 父录制日志及现有缓存/旧诊断日志。该确认仍属于 nuPlan 内的新日志验证，不是跨数据集泛化。

## 测试与模块

`databases.py` 负责日志识别与只读扫描，`caches.py` 读取可信的既有缓存，`assets_worker.py` 隔离 CPU 头部检查，`audit.py` 汇总证据。

开发验证覆盖片段合组、跨日志 token 歧义、只读阻止写入、验证缓存排除、轨迹相同不认证来源、损坏缓存、签名篡改及输入哈希保持。真实本机 checkpoint/header 的读取仍需上述用户终端运行。

```bash
python -m unittest discover -s confirmation_audit_v1/tests -v
```
