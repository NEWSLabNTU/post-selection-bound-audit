# AutoBot 正式训练准备：阶段A报告

完成时间（UTC）：2026-10-13T11:37:27Z

**结论：阶段A通过，A5无缺项；六条数据放行条件全部满足。阶段B未获授权，未启动训练。**

## 放行条件逐条核对

| 条件 | 判定及证据 |
|---|---|
| 1 跨机 | 沿用data_check原表加批准补充表：10样本96,031字段逐位相同 |
| 2 冒烟 | 沿用冻结v2三类模型A/C及A/B逐位相同 |
| 3 环境及封装 | 实测4个冻结实现文件SHA一致；172行pip freeze --all清单一致；三个仓库HEAD与工作区一致；sampler和masked损失沿用补充通过结论 |
| 4 修订 | 注册10.1已登记新目标与监督定义，首次训练不变，本轮不实现修订 |
| 5 本轮核查 | 已完成数据核查；46个排除依据注册10.2统一计为转换失败，5c已满足 |
| 6 传输与读取 | 沿用70文件哈希、cache-only与两进程实际读取次序结论；本轮再次核对全部缓存 |

A1出处（实测）：A1/result.json；冻结记录来自prep/smoke_v2/frozen_code_sha256.txt。A2人工决定逐字节摘取提示词第七节，见HUMAN_DECISIONS.md。注册10.4保留于source/REGISTER_AS_RECEIVED.md；本轮没有修改注册、提示词或冻结代码。

## A4：正式规格及五次运行读取次序

formal_spec.json原样复制自data_check/item7/formal_data_spec_v2.json，哈希相同。27训练单元、8验证单元，8,819训练样本、218验证窗口，无子集。

五次运行各在独立CPU进程，按种子→对应模型构造→训练集→验证集的顺序取得键集合、数据集次序和100轮sampler索引/对应样本身份。所有运行次序一致；AutoBot首两轮与data_check A2、B清单逐项完全相同。只生成预期身份序列，不重新执行100轮数据遍历；前轮已实读首两轮。依据：code/expected_order.py及logs/order_*.log、A4/expected_order_*.json。

## A5：阶段C材料与可执行性

三个模型的冒烟评估checkpoint实际键包含model、optimizer、scheduler、rng四类状态、epoch、global_step、eval_history、order_sha、model_kind、lr_after_epoch、sampler；last和评估checkpoint由同一个ck对象保存。

已实测CPU加载、模型/优化器/调度器载入、sampler及评估历史epoch断言、Python/NumPy/torch CPU状态恢复。阶段A没有调用CUDA恢复；其既有GPU证据为prep v2冒烟A/B，正式验证在C4完成。checkpoint整体加载使其指标字段进入内存，但只检查键/类型和epoch，不访问或报告指标值。

eval_epoch_XXX.npz实际头信息包含ids、轨迹/概率float32、窗口指标float64；只读数组头和形状，不读数组值。keep-epoch-states在冻结代码中存在，保存四类RNG；原运行记录每步loss、读取次序、epoch模型/优化器状态哈希。C4可复制epoch45评估checkpoint为新目录last.pt，辅助记录截到45，再用原入口resume。已有stop-after 50，保持epochs=100，不需外部强杀。

证据：A5/result.json（实测及读代码）；冻结train_wrapper.py的build_checkpoint、save_checkpoint、load_checkpoint、restore、evaluate及main。A5无缺项。

## A6：磁盘核算

| 模型 | 冒烟checkpoint最大字节 | 正式运行估计字节 | 重放估计字节 |
|---|---:|---:|---:|
| autobot | 17951443 | 392168827 | 146452197 |
| gate | 4038101 | 99953785 | 35143369 |
| noagent | 3343461 | 85366790 | 29586276 |

五次正式运行合计约0.763GB；五次重放约0.276GB；一次最大运行现场副本约0.392GB。加2GB余量，要求约3.431GB；收尾实际空闲7.658GB，满足预算。按69步/epoch、100epoch、218验证窗口推算，属于容量估计，非磁盘占用保证。B启动前再次核对，多次中断须重新预算。出处：A6/budget.json、A1/df.txt。

## A7：启动方案与恢复规则

launch_plan.md及run_all.sh、code/b_driver.py、code/recovery.py已写出，Python语法和shell语法检查通过，没有执行。入口要求B_AUTHORIZATION.json，当前不存在。五次按冻结学习率和100epoch串行，返回码非零或次序差异即停止后续。

恢复先复制整目录保留现场，再依据完整checkpoint截断有效日志，恢复后核对无重复。冻结代码实际写出顺序：steps→order→epochs→评估NPZ→eval_history→last→评估checkpoint→可选epoch状态；不靠猜测排序。每步日志在epoch末才写出，突然中断的未提交epoch内更新数与精确耗时可能无法恢复，报告时写无法判定而不是0。计时以外部启动/退出记录限定；不修改冻结代码取得这些数字。

设备（只读查询）：{'driver': '595.71.05', 'cuda': '13.2', 'model': 'NVIDIA GeForce RTX 4090'}；与v2冒烟GPU型号/驱动/CUDA记录一致：True。当前查询无其他计算进程，未进行GPU运算。

## 工程失败与偏离

本轮辅助脚本先后修正了清单相对路径解析、scenarionet目录大小写和pip导出命令口径；第一次默认freeze少显示pip/setuptools/wheel，查证前轮使用--all后同口径逐行完全一致。首次输出及日志保留，判据未放宽；没有安装、卸载或修改任何包。

本轮无质量/封存数据访问、无新数据下载、无GPU训练、无模型前向；没有修改52950。只在本轮新目录写入。注册与r2提示词未修改。

## 前后文件清单与待决定事项

既有目录快照71,627条，收尾71,627条，大小及mtime变化0条；全部70缓存SHA及mtime再次一致。证据：snapshots/comparison.json、A1/result.json。

阶段B尚需用户明确写“授权阶段 B”，并说明质量集城市规则已冻结。首次质量检查前仍须落实新修订的内存/磁盘/训练机器；旧117,682目标及78GB不作为新预算。本轮不推进该研究。

阶段A未读取验证指标数值；因此没有研究结果数值章节。

## 执行记录限制

A4后台驱动、五个构造进程与材料核查进程均记录PID。部分短命只读子命令（pip、git、nvidia-smi）及一次性收尾辅助进程未逐一留存PID，这是执行约束第4条的记录偏离，不能事后补造。它们有完整命令/输出记录且已返回；本轮没有终止任何进程，也没有操作其他任务。启动B时所有直接启动的子进程均须在启动后立即登记PID。


## 阶段B启动交接补记

补记时间（UTC）：2026-10-13T12:58:03Z

11个恢复/监控分支全部通过：2026-10-13T12:51:23Z；执行器版本SHA未改变。7次GPU启动累计114.684秒，未超过8次/900秒。正式B1通过时间：2026-10-13T12:51:31Z，可用磁盘6865121280字节。

实际记录顺序偏离：ALL_PASS.json在开训前存在，但主report.md正文在正式训练开始之后才同步本节。所有测试与代码冻结的证据早于B1，不把补记时间冒称为开训前。本节同时补存e分支的干运行启动命令及只读现场证据，没有再启动GPU、没有修改执行器。

当前在运行AutoBot正式训练；后续4次串行运行，全部成功后由同一服务器驱动继续C。指标数值不写在进度汇报。


# 阶段B/C执行

2026-10-13T19:48:59Z UTC

阶段B与C完成

辅助执行器全部分支验证通过，最终代码哈希见EXECUTOR_FREEZE.json；限额账本见tests/SMOKE_LEDGER.json。

注册、r2提示词与冻结impl_v2未修改。辅助执行器已版本化更新，前后哈希见EXECUTOR_VERSIONS.json。统一执行器直接启动的CPU/GPU子进程均记录PID；初始化前一次SSH短命只读探针（nvidia-smi、df）未留存子PID，作为记录偏离披露，不补造。

C4 replay_autobot逐位重放通过；CPU随机路径解释：True，仅覆盖45至50。
C4 replay_gate_lr1e-3逐位重放通过；CPU随机路径解释：True，仅覆盖45至50。
C4 replay_gate_lr3e-4逐位重放通过；CPU随机路径解释：True，仅覆盖45至50。
C4 replay_noagent_lr1e-3逐位重放通过；CPU随机路径解释：True，仅覆盖45至50。
C4 replay_noagent_lr3e-4逐位重放通过；CPU随机路径解释：True，仅覆盖45至50。

## 最后一节：验证指标与选择记录

autobot
```json
{
 "history": [
  {
   "epoch": 5,
   "global_step": 345,
   "windows": 218,
   "top1_ADE": 1.0789546547664983,
   "minADE6": 0.6238128335173772,
   "top1_ADE_hex": "3ff14365f4c16ce0",
   "minADE6_hex": "3fe3f64654d90802",
   "per_city_minADE6_hex": {
    "las_vegas": "3fe0a6cc16785aae",
    "sg-one-north": "3feaaa9a4da532c1",
    "us-ma-boston": "3fdc5dc798b050c8",
    "us-pa-pittsburgh-hazelwood": "3fe658cf22ee6a36"
   },
   "prediction_sha256": "4ab6ef9a85dff740d100c9a03806e97a948928536bd32ac6d3e1137b760f9212",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 10,
   "global_step": 690,
   "windows": 218,
   "top1_ADE": 0.9281647660493483,
   "minADE6": 0.4901912698481364,
   "top1_ADE_hex": "3fedb386986f67f9",
   "minADE6_hex": "3fdf5f4b343213c5",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd9e483ad2738e0",
    "sg-one-north": "3fe71d3756f1494d",
    "us-ma-boston": "3fd2b93c33611342",
    "us-pa-pittsburgh-hazelwood": "3fe1527f212eb82e"
   },
   "prediction_sha256": "d8ca5b97438c4ed2af0b06d7334567e59f3c3012d3b4ec9b048a53f7829e6062",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 15,
   "global_step": 1035,
   "windows": 218,
   "top1_ADE": 0.9016174005225088,
   "minADE6": 0.38711902626654066,
   "top1_ADE_hex": "3fecda0cbc17f56c",
   "minADE6_hex": "3fd8c68ee15e5897",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd2f1a785686c92",
    "sg-one-north": "3fe3208727fbc283",
    "us-ma-boston": "3fd0c4f0db893578",
    "us-pa-pittsburgh-hazelwood": "3fd92294d4903b4b"
   },
   "prediction_sha256": "bd2a7978e406c59089e4fe76815f6b5698c7f50ab8277d1c339b92cc8fe526eb",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 20,
   "global_step": 1380,
   "windows": 218,
   "top1_ADE": 0.8108556505943468,
   "minADE6": 0.3864562026218125,
   "top1_ADE_hex": "3fe9f2878ca28b73",
   "minADE6_hex": "3fd8bbb2cbe635cf",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd2432aca3304e3",
    "sg-one-north": "3fe2dd36b1f4c9c9",
    "us-ma-boston": "3fd0929a8454bbe3",
    "us-pa-pittsburgh-hazelwood": "3fda5e987d2782e3"
   },
   "prediction_sha256": "a0382a39d3c489437466d4e394bb39fbc7a9b7e6ba3ec7c74d1fa494a2db8c88",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 25,
   "global_step": 1725,
   "windows": 218,
   "top1_ADE": 0.7914209206933385,
   "minADE6": 0.31304781540690485,
   "top1_ADE_hex": "3fe95351f777f06c",
   "minADE6_hex": "3fd408f9b4507112",
   "per_city_minADE6_hex": {
    "las_vegas": "3fce820132f1b19b",
    "sg-one-north": "3fdea58b7aa1d31c",
    "us-ma-boston": "3fc8e0609918bbf6",
    "us-pa-pittsburgh-hazelwood": "3fd5cd2a709aba66"
   },
   "prediction_sha256": "96090a99f0fa716f0b7112a88b898aadc37c6f06a214575cfdbf3923c75b9580",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 30,
   "global_step": 2070,
   "windows": 218,
   "top1_ADE": 0.8252668970888926,
   "minADE6": 0.29592112077701527,
   "top1_ADE_hex": "3fea68961faefb6c",
   "minADE6_hex": "3fd2f05f23fbb566",
   "per_city_minADE6_hex": {
    "las_vegas": "3fca3efec9dd941a",
    "sg-one-north": "3fd9c8de6cae91a5",
    "us-ma-boston": "3fc41303b191aba5",
    "us-pa-pittsburgh-hazelwood": "3fdacf9ce588a415"
   },
   "prediction_sha256": "cca911e42518a75e8cbcad805f84c73b2be313cc001cc53f9131ccb3c2bb1b6b",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 35,
   "global_step": 2415,
   "windows": 218,
   "top1_ADE": 1.025569251795385,
   "minADE6": 0.26785846869405483,
   "top1_ADE_hex": "3ff068bb4dc3e8ee",
   "minADE6_hex": "3fd12497d8bfd8c4",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc650e73a34e561",
    "sg-one-north": "3fd9ce13d2fcfc3d",
    "us-ma-boston": "3fc5453f4dfb0c1b",
    "us-pa-pittsburgh-hazelwood": "3fd4f9384bea6e12"
   },
   "prediction_sha256": "8e6d6a899d82575276cbc18cd25bf1f6745c001aa28a4f61797c2150e5cdacc5",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 40,
   "global_step": 2760,
   "windows": 218,
   "top1_ADE": 0.851576520029026,
   "minADE6": 0.27680064723338726,
   "top1_ADE_hex": "3feb401d66f21df2",
   "minADE6_hex": "3fd1b71a0fd8420c",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc7089fae533902",
    "sg-one-north": "3fd8502429f29ba1",
    "us-ma-boston": "3fc2c706611c30f3",
    "us-pa-pittsburgh-hazelwood": "3fd9a4710db6b792"
   },
   "prediction_sha256": "c77e71ddf43474b8b32a74bf39267937ddf4a6a3a60d423056c1da9a76a70bb8",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 45,
   "global_step": 3105,
   "windows": 218,
   "top1_ADE": 0.7406001315755684,
   "minADE6": 0.26747561897119454,
   "top1_ADE_hex": "3fe7b2ff0c10f8bc",
   "minADE6_hex": "3fd11e520efd5a52",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc60d70d9ffccf8",
    "sg-one-north": "3fd8c03b0bcd2220",
    "us-ma-boston": "3fc1e3d6d1a57f2c",
    "us-pa-pittsburgh-hazelwood": "3fd7c0695a55a117"
   },
   "prediction_sha256": "b56d9821b9c4a26323a5a271084315835808fbc5f1e508978d45395c4500a63d",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 50,
   "global_step": 3450,
   "windows": 218,
   "top1_ADE": 0.876432006267388,
   "minADE6": 0.2662423697820938,
   "top1_ADE_hex": "3fec0bbb2282c152",
   "minADE6_hex": "3fd10a1d6fc1832e",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc71449a4a658bb",
    "sg-one-north": "3fd764441507cb70",
    "us-ma-boston": "3fc547b5c5d6a84b",
    "us-pa-pittsburgh-hazelwood": "3fd69631f4bfc0c2"
   },
   "prediction_sha256": "c72cca124c2cc9472738ed5b4c64ae3f46ab3a767ecdbe7507cbea9196e8140a",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 55,
   "global_step": 3795,
   "windows": 218,
   "top1_ADE": 0.8358847408372578,
   "minADE6": 0.2448831712883315,
   "top1_ADE_hex": "3feabf915b23e2fc",
   "minADE6_hex": "3fcf5854ee031759",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc65296ea579c85",
    "sg-one-north": "3fd69c5aa159f21f",
    "us-ma-boston": "3fc35453e7dd1a6d",
    "us-pa-pittsburgh-hazelwood": "3fd340d9d191e11a"
   },
   "prediction_sha256": "27576a96ab5d5a7d816d83ef11d17ecd440af7b6b5bd05f4b342ef4b293886bd",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 60,
   "global_step": 4140,
   "windows": 218,
   "top1_ADE": 0.714402459409548,
   "minADE6": 0.24455215422679294,
   "top1_ADE_hex": "3fe6dc628beb123d",
   "minADE6_hex": "3fcf4d7c284903a6",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc3ba1d81412bb3",
    "sg-one-north": "3fd64b52ed59524f",
    "us-ma-boston": "3fc175074c9a14b3",
    "us-pa-pittsburgh-hazelwood": "3fd5b812fc4b14ca"
   },
   "prediction_sha256": "bde04e86902830de6fddf997b275f5697d4b3900ce8b21fbf29113085b914c4d",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 65,
   "global_step": 4485,
   "windows": 218,
   "top1_ADE": 0.6764433193203926,
   "minADE6": 0.23959303253035816,
   "top1_ADE_hex": "3fe5a56c75c2854b",
   "minADE6_hex": "3fceaafc07889f01",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc33ce49f4ecf5e",
    "sg-one-north": "3fd5bad66b5c552b",
    "us-ma-boston": "3fc12cb2f5fac6a4",
    "us-pa-pittsburgh-hazelwood": "3fd56655d9101dd6"
   },
   "prediction_sha256": "72f1633496677a161cdc1d4202e0774b1dba8f4559402b952671589c332a4e62",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 70,
   "global_step": 4830,
   "windows": 218,
   "top1_ADE": 0.6856188949144286,
   "minADE6": 0.25902943260783284,
   "top1_ADE_hex": "3fe5f0970965ab10",
   "minADE6_hex": "3fd093f02f70220c",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc4dd06c865261c",
    "sg-one-north": "3fd74dea24a9d9ab",
    "us-ma-boston": "3fc2e296d79da02f",
    "us-pa-pittsburgh-hazelwood": "3fd72207c9154b62"
   },
   "prediction_sha256": "6b373c1fd67bbaa27b8f8855a0b01d080d727f5b1c1556661e442dfbacc07e08",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 75,
   "global_step": 5175,
   "windows": 218,
   "top1_ADE": 0.5228388281117199,
   "minADE6": 0.23199381329089314,
   "top1_ADE_hex": "3fe0bb187e7a33a1",
   "minADE6_hex": "3fcdb1f9287ab736",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc320c71f939b0e",
    "sg-one-north": "3fd4f747885889ed",
    "us-ma-boston": "3fc10562fb8fa264",
    "us-pa-pittsburgh-hazelwood": "3fd45995bb0b45c7"
   },
   "prediction_sha256": "f31eab17961e5eba46ce92538720339823969dd29ee9dfac48cec9bbf9d79555",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 80,
   "global_step": 5520,
   "windows": 218,
   "top1_ADE": 0.4767453405229721,
   "minADE6": 0.24449302670648015,
   "top1_ADE_hex": "3fde82fee3844256",
   "minADE6_hex": "3fcf4b8c28e6f626",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc5d7e335048a52",
    "sg-one-north": "3fd608acfde5a07c",
    "us-ma-boston": "3fc29ad045ac0fc5",
    "us-pa-pittsburgh-hazelwood": "3fd45511968ffec6"
   },
   "prediction_sha256": "7d10260ed40550c1a1aaf5a5f234fc4c56c62c0700a709423c28f86df23f2779",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 85,
   "global_step": 5865,
   "windows": 218,
   "top1_ADE": 0.4891802771240552,
   "minADE6": 0.23845190583463416,
   "top1_ADE_hex": "3fdf4ebacb06256c",
   "minADE6_hex": "3fce8597909d4398",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc2e7b6849dadb4",
    "sg-one-north": "3fd4f32117763e46",
    "us-ma-boston": "3fc27eaddff333ad",
    "us-pa-pittsburgh-hazelwood": "3fd564dbd77bd83b"
   },
   "prediction_sha256": "b334191cf9a223ecb46a48ae01bbeac6da69039d411c3899bc4b55f09fe06dda",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 90,
   "global_step": 6210,
   "windows": 218,
   "top1_ADE": 0.46252659514788313,
   "minADE6": 0.24363850537153123,
   "top1_ADE_hex": "3fdd9a0925ec2f5b",
   "minADE6_hex": "3fcf2f8bea4efb65",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc33ffdd1af826e",
    "sg-one-north": "3fd50eefc83ede87",
    "us-ma-boston": "3fc4914d3f03917d",
    "us-pa-pittsburgh-hazelwood": "3fd5678284058e4e"
   },
   "prediction_sha256": "03636a10f1f01901ce966cb5e456a0f80573a0caca4354de700b82ed08a8275e",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 95,
   "global_step": 6555,
   "windows": 218,
   "top1_ADE": 0.4661524479836543,
   "minADE6": 0.22855478146858393,
   "top1_ADE_hex": "3fddd57113c29198",
   "minADE6_hex": "3fcd414877e0415e",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc19c989780f1c2",
    "sg-one-north": "3fd52ea4fcdbe0b3",
    "us-ma-boston": "3fc22db467a17ebd",
    "us-pa-pittsburgh-hazelwood": "3fd36ec5735369ca"
   },
   "prediction_sha256": "fcb883bf4f0d47f0282d2e076ec4066f9ff6ef7acd97fc403d88018cd06b6b30",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 100,
   "global_step": 6900,
   "windows": 218,
   "top1_ADE": 0.45935932627384796,
   "minADE6": 0.2329383085265887,
   "top1_ADE_hex": "3fdd6624a8dd5c7f",
   "minADE6_hex": "3fcdd0ec288dba94",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc139f7fd41b34e",
    "sg-one-north": "3fd53176885e8112",
    "us-ma-boston": "3fc2da2fdd05c773",
    "us-pa-pittsburgh-hazelwood": "3fd4664ddb9936b6"
   },
   "prediction_sha256": "2a9a99109c7dccb35454c41402a52d113b56099a699d31f5fdb14f196fe6b76f",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  }
 ],
 "selection": {
  "selected_epoch": 100,
  "smoothed": 0.23504386512223463,
  "members": [
   90,
   95,
   100
  ],
  "candidates": [
   {
    "epoch": 15,
    "smoothed": 0.5003743765440181,
    "members": [
     5,
     10,
     15
    ]
   },
   {
    "epoch": 20,
    "smoothed": 0.42125549957882985,
    "members": [
     10,
     15,
     20
    ]
   },
   {
    "epoch": 25,
    "smoothed": 0.3622076814317527,
    "members": [
     15,
     20,
     25
    ]
   },
   {
    "epoch": 30,
    "smoothed": 0.33180837960191084,
    "members": [
     20,
     25,
     30
    ]
   },
   {
    "epoch": 35,
    "smoothed": 0.29227580162599165,
    "members": [
     25,
     30,
     35
    ]
   },
   {
    "epoch": 40,
    "smoothed": 0.28019341223481914,
    "members": [
     30,
     35,
     40
    ]
   },
   {
    "epoch": 45,
    "smoothed": 0.27071157829954556,
    "members": [
     35,
     40,
     45
    ]
   },
   {
    "epoch": 50,
    "smoothed": 0.2701728786622252,
    "members": [
     40,
     45,
     50
    ]
   },
   {
    "epoch": 55,
    "smoothed": 0.25953372001387326,
    "members": [
     45,
     50,
     55
    ]
   },
   {
    "epoch": 60,
    "smoothed": 0.2518925650990727,
    "members": [
     50,
     55,
     60
    ]
   },
   {
    "epoch": 65,
    "smoothed": 0.24300945268182753,
    "members": [
     55,
     60,
     65
    ]
   },
   {
    "epoch": 70,
    "smoothed": 0.24772487312166133,
    "members": [
     60,
     65,
     70
    ]
   },
   {
    "epoch": 75,
    "smoothed": 0.2435387594763614,
    "members": [
     65,
     70,
     75
    ]
   },
   {
    "epoch": 80,
    "smoothed": 0.24517209086840205,
    "members": [
     70,
     75,
     80
    ]
   },
   {
    "epoch": 85,
    "smoothed": 0.2383129152773358,
    "members": [
     75,
     80,
     85
    ]
   },
   {
    "epoch": 90,
    "smoothed": 0.2421944793042152,
    "members": [
     80,
     85,
     90
    ]
   },
   {
    "epoch": 95,
    "smoothed": 0.23688173089158307,
    "members": [
     85,
     90,
     95
    ]
   },
   {
    "epoch": 100,
    "smoothed": 0.23504386512223463,
    "members": [
     90,
     95,
     100
    ]
   }
  ]
 }
}
```
gate_lr1e-3
```json
{
 "history": [
  {
   "epoch": 5,
   "global_step": 345,
   "windows": 218,
   "top1_ADE": 0.7464327037912407,
   "minADE6": 0.5212143200462147,
   "top1_ADE_hex": "3fe7e2c6d66e57ef",
   "minADE6_hex": "3fe0adc9a759c596",
   "per_city_minADE6_hex": {
    "las_vegas": "3fdbc3d68180a712",
    "sg-one-north": "3fe90e444c36f30b",
    "us-ma-boston": "3fd2f33b8ae67a2a",
    "us-pa-pittsburgh-hazelwood": "3fe24d594afc92b2"
   },
   "prediction_sha256": "8a7333cbb435db86a75b0b7aa775e74b7a144c2cbd92774f8de5761ede72b461",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 10,
   "global_step": 690,
   "windows": 218,
   "top1_ADE": 0.6397408318308381,
   "minADE6": 0.4763432500528937,
   "top1_ADE_hex": "3fe478c1c3d4231b",
   "minADE6_hex": "3fde7c686629711c",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd86674e799572f",
    "sg-one-north": "3fe7fbbfe5ef5365",
    "us-ma-boston": "3fcd7b813340c5de",
    "us-pa-pittsburgh-hazelwood": "3fe16af625c6b1c4"
   },
   "prediction_sha256": "5b2d2ec7564b259d7068684aceb1b2d9ae3bc5fb11bd58e9f7305887c76a939a",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 15,
   "global_step": 1035,
   "windows": 218,
   "top1_ADE": 0.6969991001398838,
   "minADE6": 0.31904962833216977,
   "top1_ADE_hex": "3fe64dd10e8e26bf",
   "minADE6_hex": "3fd46b4f21df353c",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd0571177063102",
    "sg-one-north": "3fe1393bf156b03b",
    "us-ma-boston": "3fc2013e5f39efa8",
    "us-pa-pittsburgh-hazelwood": "3fd5e313fe2c4ba2"
   },
   "prediction_sha256": "e1aa3c96217513fa06a8c3f3c4325ad365095b24a61b7378dc0c0fb1105aa47e",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 20,
   "global_step": 1380,
   "windows": 218,
   "top1_ADE": 0.6699691169866925,
   "minADE6": 0.34728972004303027,
   "top1_ADE_hex": "3fe5706312d93601",
   "minADE6_hex": "3fd639fea974988c",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd0c3b0eeeabba5",
    "sg-one-north": "3fe0f65e196f3977",
    "us-ma-boston": "3fcb0a785ea1d945",
    "us-pa-pittsburgh-hazelwood": "3fd8b25154b846f8"
   },
   "prediction_sha256": "aee4f39463a4bdcc43ab01a6e7c07c30f69c54db039a7be57867e1169825b82d",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 25,
   "global_step": 1725,
   "windows": 218,
   "top1_ADE": 0.47769417632021405,
   "minADE6": 0.26511096032668957,
   "top1_ADE_hex": "3fde928a98323d10",
   "minADE6_hex": "3fd0f793f61a83a6",
   "per_city_minADE6_hex": {
    "las_vegas": "3fcd19f10105ad3b",
    "sg-one-north": "3fda4892aceffb60",
    "us-ma-boston": "3fb750bb2b4ec701",
    "us-pa-pittsburgh-hazelwood": "3fd53495e0238ada"
   },
   "prediction_sha256": "8a4c82b42e6ca9d7c997fcc747b4854b89e65b68688c2b89561d2e341921d5f7",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 30,
   "global_step": 2070,
   "windows": 218,
   "top1_ADE": 0.4666865551303141,
   "minADE6": 0.26531172683674,
   "top1_ADE_hex": "3fddde3148f1205c",
   "minADE6_hex": "3fd0fade098094d4",
   "per_city_minADE6_hex": {
    "las_vegas": "3fcc3409d8945756",
    "sg-one-north": "3fdad25d0e28fe83",
    "us-ma-boston": "3fbee717113adac3",
    "us-pa-pittsburgh-hazelwood": "3fd3455067407271"
   },
   "prediction_sha256": "7747ab2eb06d280bf07143af4d46acdcef59aa8b1815699088cbbc6f11759e79",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 35,
   "global_step": 2415,
   "windows": 218,
   "top1_ADE": 0.5511911963729139,
   "minADE6": 0.24462289513379443,
   "top1_ADE_hex": "3fe1a35bb8487912",
   "minADE6_hex": "3fcf4fcd9339eb04",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc8a8b8f3a4cd77",
    "sg-one-north": "3fd8f36341581db1",
    "us-ma-boston": "3fb9787710521179",
    "us-pa-pittsburgh-hazelwood": "3fd2f9bda734cd3d"
   },
   "prediction_sha256": "a8814ceb26e80f362bfaf3263b0254361742333abba10fcf10a1fb246af75060",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 40,
   "global_step": 2760,
   "windows": 218,
   "top1_ADE": 0.5360990532442844,
   "minADE6": 0.2514692535564562,
   "top1_ADE_hex": "3fe127b933a33976",
   "minADE6_hex": "3fd018127efe5e64",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc8b8d80ea0012b",
    "sg-one-north": "3fd93639742b58ff",
    "us-ma-boston": "3fbaf25da0b17a32",
    "us-pa-pittsburgh-hazelwood": "3fd4110d1851c172"
   },
   "prediction_sha256": "aec2ab08ac1c270bb1a85d2866751a256b6fa6283adfb048fc2d6f52b2d8adca",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 45,
   "global_step": 3105,
   "windows": 218,
   "top1_ADE": 0.4476963249859323,
   "minADE6": 0.24074494364931695,
   "top1_ADE_hex": "3fdca70e7c96a765",
   "minADE6_hex": "3fced0baf5d359d7",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc8306e9257a423",
    "sg-one-north": "3fd7b2b70b23ae1b",
    "us-ma-boston": "3fbabac0a56f7d37",
    "us-pa-pittsburgh-hazelwood": "3fd327d76dfb5434"
   },
   "prediction_sha256": "04b4298713b2bb77c887027cb7ddd3ec763fdcda08cbf0611b32ad8faffb94d1",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 50,
   "global_step": 3450,
   "windows": 218,
   "top1_ADE": 0.44653981037662827,
   "minADE6": 0.23338378923356456,
   "top1_ADE_hex": "3fdc941bb67b7f8c",
   "minADE6_hex": "3fcddf851f165d1e",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc7bc72eddbf3e2",
    "sg-one-north": "3fd76953672142b4",
    "us-ma-boston": "3fb7ce5dbcee75d3",
    "us-pa-pittsburgh-hazelwood": "3fd283e5f0e1e024"
   },
   "prediction_sha256": "dacd18540c19ef54420323c7d7bef6414b34f1116ec5c654a33b98b8b403fbeb",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 55,
   "global_step": 3795,
   "windows": 218,
   "top1_ADE": 0.4609746679928718,
   "minADE6": 0.23426098000993711,
   "top1_ADE_hex": "3fdd809be4d415fe",
   "minADE6_hex": "3fcdfc4387ef9040",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc8264489ab7815",
    "sg-one-north": "3fd68eb99afb66e1",
    "us-ma-boston": "3fb8fe1a7ca569cb",
    "us-pa-pittsburgh-hazelwood": "3fd3172490e4a322"
   },
   "prediction_sha256": "51b4fb839898b5ab66758669430dea899669b16d56ffcc189becbe18aa477bb1",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 60,
   "global_step": 4140,
   "windows": 218,
   "top1_ADE": 0.46866656390418965,
   "minADE6": 0.2369391371732904,
   "top1_ADE_hex": "3fddfea20b2c9ebd",
   "minADE6_hex": "3fce54058aa69f6c",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc7aaccd34759d3",
    "sg-one-north": "3fd775053da95948",
    "us-ma-boston": "3fb9156a43437007",
    "us-pa-pittsburgh-hazelwood": "3fd31844dd2f5ca3"
   },
   "prediction_sha256": "2d956fd0b156f6c1d85920b9932b6facd4a3d43276a25c010a34eb7030999685",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 65,
   "global_step": 4485,
   "windows": 218,
   "top1_ADE": 0.469572450476654,
   "minADE6": 0.23343332675640252,
   "top1_ADE_hex": "3fde0d799b799677",
   "minADE6_hex": "3fcde124ac1b8cad",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc76b2f3034442f",
    "sg-one-north": "3fd70e2912b02eb5",
    "us-ma-boston": "3fb8f773477b7393",
    "us-pa-pittsburgh-hazelwood": "3fd2c0abdb8debaa"
   },
   "prediction_sha256": "b6949a7e4b3f4775fb9ed4a0fdf40886fc3001e8eacd724ffd18ab9db731bc1a",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 70,
   "global_step": 4830,
   "windows": 218,
   "top1_ADE": 0.46329351632480764,
   "minADE6": 0.23040365224240372,
   "top1_ADE_hex": "3fdda699d94416ca",
   "minADE6_hex": "3fcd7dddeba14a56",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc79d8e5e986d1a",
    "sg-one-north": "3fd69c9a402662e0",
    "us-ma-boston": "3fb9fedff4a225ed",
    "us-pa-pittsburgh-hazelwood": "3fd210a26aa771c5"
   },
   "prediction_sha256": "e48b65b36d8a87222483258caef3ec68ef0b0a9d10a84214cbd707fc28d68ba7",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 75,
   "global_step": 5175,
   "windows": 218,
   "top1_ADE": 0.45682017585316825,
   "minADE6": 0.23209271874290704,
   "top1_ADE_hex": "3fdd3c8ab0dc4f14",
   "minADE6_hex": "3fcdb536d651fc4c",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc8170a28328508",
    "sg-one-north": "3fd68e08f2e9365f",
    "us-ma-boston": "3fbb3e32a20d8d88",
    "us-pa-pittsburgh-hazelwood": "3fd20152fd1e1c53"
   },
   "prediction_sha256": "97052803cfe5dad8d3ef09a14e1e23281d379a7c4038bf1669bdd847e97679fe",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 80,
   "global_step": 5520,
   "windows": 218,
   "top1_ADE": 0.4492012143197497,
   "minADE6": 0.23025050076808784,
   "top1_ADE_hex": "3fdcbfb67334ea7c",
   "minADE6_hex": "3fcd78d93157e134",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc775437a303df7",
    "sg-one-north": "3fd672c5683385b5",
    "us-ma-boston": "3fba2c10940003a7",
    "us-pa-pittsburgh-hazelwood": "3fd2394718641ccf"
   },
   "prediction_sha256": "8a7e702008319d8dabcb89019d53038795d2cba19f923afebcfb9c2080dcb0c3",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 85,
   "global_step": 5865,
   "windows": 218,
   "top1_ADE": 0.46513354593540734,
   "minADE6": 0.22929692645741434,
   "top1_ADE_hex": "3fddc4bf7e042a68",
   "minADE6_hex": "3fcd599a081a9cda",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc74b03de84ffc5",
    "sg-one-north": "3fd6a60cfe8e65d4",
    "us-ma-boston": "3fba01a042fb1888",
    "us-pa-pittsburgh-hazelwood": "3fd1e73d11a58ddc"
   },
   "prediction_sha256": "234545b58d8b2591d9e18ea36080117eceeb479859464b5501d75880988c2836",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 90,
   "global_step": 6210,
   "windows": 218,
   "top1_ADE": 0.45421468125282793,
   "minADE6": 0.22678522332027606,
   "top1_ADE_hex": "3fdd11da74560372",
   "minADE6_hex": "3fcd074c56b035d0",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc779de5fbdb6ac",
    "sg-one-north": "3fd616c86a016583",
    "us-ma-boston": "3fb92040802f997a",
    "us-pa-pittsburgh-hazelwood": "3fd1f2d0f374446b"
   },
   "prediction_sha256": "dd4117e345939d871a1ca7330ffc85bfb735741dda25195e84f8c5bfa72df82d",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 95,
   "global_step": 6555,
   "windows": 218,
   "top1_ADE": 0.454208087139718,
   "minADE6": 0.23136346066201063,
   "top1_ADE_hex": "3fdd11becbf600ef",
   "minADE6_hex": "3fcd9d516084301c",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc723f55e34a190",
    "sg-one-north": "3fd67c60fe021454",
    "us-ma-boston": "3fbb925bb5e5430a",
    "us-pa-pittsburgh-hazelwood": "3fd247b02672aa5a"
   },
   "prediction_sha256": "f0415bf9a9ceca43f388ca3b40575190fe10f5c63ce3f0cd98c3447f5f55e422",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 100,
   "global_step": 6900,
   "windows": 218,
   "top1_ADE": 0.4420068743395418,
   "minADE6": 0.2274780426732811,
   "top1_ADE_hex": "3fdc49d733795018",
   "minADE6_hex": "3fcd1e0020eb7fb4",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc758297b8e22b3",
    "sg-one-north": "3fd68c18cb8b958d",
    "us-ma-boston": "3fb9abd9f7c46d82",
    "us-pa-pittsburgh-hazelwood": "3fd198dc3a933d21"
   },
   "prediction_sha256": "0f290442501ac0f22149557d366f5228a600b45e2c08b8ba431fd51d8973e896",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  }
 ],
 "selection": {
  "selected_epoch": 100,
  "smoothed": 0.2285422422185226,
  "members": [
   90,
   95,
   100
  ],
  "candidates": [
   {
    "epoch": 15,
    "smoothed": 0.43886906614375937,
    "members": [
     5,
     10,
     15
    ]
   },
   {
    "epoch": 20,
    "smoothed": 0.38089419947603126,
    "members": [
     10,
     15,
     20
    ]
   },
   {
    "epoch": 25,
    "smoothed": 0.3104834362339632,
    "members": [
     15,
     20,
     25
    ]
   },
   {
    "epoch": 30,
    "smoothed": 0.2925708024021533,
    "members": [
     20,
     25,
     30
    ]
   },
   {
    "epoch": 35,
    "smoothed": 0.258348527432408,
    "members": [
     25,
     30,
     35
    ]
   },
   {
    "epoch": 40,
    "smoothed": 0.2538012918423302,
    "members": [
     30,
     35,
     40
    ]
   },
   {
    "epoch": 45,
    "smoothed": 0.2456123641131892,
    "members": [
     35,
     40,
     45
    ]
   },
   {
    "epoch": 50,
    "smoothed": 0.24186599547977927,
    "members": [
     40,
     45,
     50
    ]
   },
   {
    "epoch": 55,
    "smoothed": 0.2361299042976062,
    "members": [
     45,
     50,
     55
    ]
   },
   {
    "epoch": 60,
    "smoothed": 0.23486130213893067,
    "members": [
     50,
     55,
     60
    ]
   },
   {
    "epoch": 65,
    "smoothed": 0.23487781464654334,
    "members": [
     55,
     60,
     65
    ]
   },
   {
    "epoch": 70,
    "smoothed": 0.23359203872403222,
    "members": [
     60,
     65,
     70
    ]
   },
   {
    "epoch": 75,
    "smoothed": 0.23197656591390445,
    "members": [
     65,
     70,
     75
    ]
   },
   {
    "epoch": 80,
    "smoothed": 0.23091562391779955,
    "members": [
     70,
     75,
     80
    ]
   },
   {
    "epoch": 85,
    "smoothed": 0.23054671532280305,
    "members": [
     75,
     80,
     85
    ]
   },
   {
    "epoch": 90,
    "smoothed": 0.2287775501819261,
    "members": [
     80,
     85,
     90
    ]
   },
   {
    "epoch": 95,
    "smoothed": 0.2291485368132337,
    "members": [
     85,
     90,
     95
    ]
   },
   {
    "epoch": 100,
    "smoothed": 0.2285422422185226,
    "members": [
     90,
     95,
     100
    ]
   }
  ]
 }
}
```
gate_lr3e-4
```json
{
 "history": [
  {
   "epoch": 5,
   "global_step": 345,
   "windows": 218,
   "top1_ADE": 0.9090949799342344,
   "minADE6": 0.6517971291900158,
   "top1_ADE_hex": "3fed174e5af8cf5d",
   "minADE6_hex": "3fe4db85a72fee04",
   "per_city_minADE6_hex": {
    "las_vegas": "3fe35a1aaff7844e",
    "sg-one-north": "3fec9774b79bba35",
    "us-ma-boston": "3fd4df6e0d94e0cf",
    "us-pa-pittsburgh-hazelwood": "3fe90cd02e620923"
   },
   "prediction_sha256": "d8fcbb212f64ec32b2a959a2457b33266e0206b95b2e6c28ba5d8dea79631a6c",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 10,
   "global_step": 690,
   "windows": 218,
   "top1_ADE": 1.1636800567047274,
   "minADE6": 0.6042989555395606,
   "top1_ADE_hex": "3ff29e6efaa8de20",
   "minADE6_hex": "3fe3566ac3619472",
   "per_city_minADE6_hex": {
    "las_vegas": "3fe116ebc8fc3f48",
    "sg-one-north": "3fecac36f7f9b4a9",
    "us-ma-boston": "3fd6cbe5bddcf23d",
    "us-pa-pittsburgh-hazelwood": "3fe430956da1e4bc"
   },
   "prediction_sha256": "a9146f791b0c4bbb00a1f970255350cfda71ea2be5539458e43dd7d65003774a",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 15,
   "global_step": 1035,
   "windows": 218,
   "top1_ADE": 0.6080345197318492,
   "minADE6": 0.48308659412053895,
   "top1_ADE_hex": "3fe37504cf22cba5",
   "minADE6_hex": "3fdeeae408b88f35",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd87c1230b4c37a",
    "sg-one-north": "3fe804536f3a0e4c",
    "us-ma-boston": "3fcb8efd92349148",
    "us-pa-pittsburgh-hazelwood": "3fe2afac254f8a10"
   },
   "prediction_sha256": "17c7ec08189c77be14af9569b1d5cc3f33eafe62424ff13ae6edbd249f970360",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 20,
   "global_step": 1380,
   "windows": 218,
   "top1_ADE": 0.5904103887330696,
   "minADE6": 0.43140138419597024,
   "top1_ADE_hex": "3fe2e4a453da7844",
   "minADE6_hex": "3fdb9c148d24885f",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd640f3390ddd3f",
    "sg-one-north": "3fe6ca7e331dd975",
    "us-ma-boston": "3fc81ad9657bb42c",
    "us-pa-pittsburgh-hazelwood": "3fde8cf5e28ab73d"
   },
   "prediction_sha256": "591da08a28d22c7ba80d8bb704cbb54b909a95d1a46102bfbbfab266f5262056",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 25,
   "global_step": 1725,
   "windows": 218,
   "top1_ADE": 0.5944570591757291,
   "minADE6": 0.42152018136751596,
   "top1_ADE_hex": "3fe305cacf8127ad",
   "minADE6_hex": "3fdafa2fc864f543",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd4d1be378aff81",
    "sg-one-north": "3fe65f1980fbbb95",
    "us-ma-boston": "3fc75346c3fa7ea6",
    "us-pa-pittsburgh-hazelwood": "3fdeaf2a86141f0b"
   },
   "prediction_sha256": "d49feb1d90c9d9268b3798ab2a0ad4107353e47e555815a04883a73f3b1ea129",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 30,
   "global_step": 2070,
   "windows": 218,
   "top1_ADE": 0.5750659385852216,
   "minADE6": 0.4087670027102366,
   "top1_ADE_hex": "3fe266f0aee88bd9",
   "minADE6_hex": "3fda293d1314c320",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd43d463075f7e7",
    "sg-one-north": "3fe54b18a628a047",
    "us-ma-boston": "3fc477c90aea87ad",
    "us-pa-pittsburgh-hazelwood": "3fdf95984a169032"
   },
   "prediction_sha256": "cafe85633102b0cdcbdd3cda09629228c42e6d9f01f7690c5398be2677c066dd",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 35,
   "global_step": 2415,
   "windows": 218,
   "top1_ADE": 0.5942416508902462,
   "minADE6": 0.38631760152910166,
   "top1_ADE_hex": "3fe30407110fd43a",
   "minADE6_hex": "3fd8b96d761bf218",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd2d927a0a706ef",
    "sg-one-north": "3fe43f93db4058cc",
    "us-ma-boston": "3fc67cedd35fde78",
    "us-pa-pittsburgh-hazelwood": "3fdc4eef9798209d"
   },
   "prediction_sha256": "b14247dda7f0010c5bfd6a01f9dff8b379370513188e1d4acdffa35faeafc8f7",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 40,
   "global_step": 2760,
   "windows": 218,
   "top1_ADE": 0.5693582503774409,
   "minADE6": 0.3698908008950199,
   "top1_ADE_hex": "3fe2382ecb228641",
   "minADE6_hex": "3fd7ac4a773bdce8",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd2271e61fb945e",
    "sg-one-north": "3fe3d0c708070d3b",
    "us-ma-boston": "3fc6ee6311835763",
    "us-pa-pittsburgh-hazelwood": "3fd9714be224191e"
   },
   "prediction_sha256": "a3534985714e25cc3805e735836e274f16691e8fffbc80385bdf314fe9fee36b",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 45,
   "global_step": 3105,
   "windows": 218,
   "top1_ADE": 0.5559703133483904,
   "minADE6": 0.35904776876979727,
   "top1_ADE_hex": "3fe1ca82412c1a4a",
   "minADE6_hex": "3fd6faa37e245aec",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd1b40ca318abca",
    "sg-one-north": "3fe3483e73323527",
    "us-ma-boston": "3fc67a3a0548de58",
    "us-pa-pittsburgh-hazelwood": "3fd868e76c6fe66e"
   },
   "prediction_sha256": "3cdcae328943405551a03781ff416af64c20ba8b105ffb63b4965ce5a957abd3",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 50,
   "global_step": 3450,
   "windows": 218,
   "top1_ADE": 0.5444191463917789,
   "minADE6": 0.351166392073899,
   "top1_ADE_hex": "3fe16be1b3a234a6",
   "minADE6_hex": "3fd679829a5a5974",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd16259e26170eb",
    "sg-one-north": "3fe2f5c0271ead89",
    "us-ma-boston": "3fc60f1cecf89a90",
    "us-pa-pittsburgh-hazelwood": "3fd790a1c24e4c8e"
   },
   "prediction_sha256": "9d8ae8f9b7c35bdcd1e33174953a7499a08e9b255e7382717726a83f1446cfb2",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 55,
   "global_step": 3795,
   "windows": 218,
   "top1_ADE": 0.5355973907447937,
   "minADE6": 0.3474829160468854,
   "top1_ADE_hex": "3fe1239d23a24c5e",
   "minADE6_hex": "3fd63d28fc15c3fa",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd13cc1ddb0fab4",
    "sg-one-north": "3fe2c41c77096fcb",
    "us-ma-boston": "3fc5ad1ab9b509d4",
    "us-pa-pittsburgh-hazelwood": "3fd7591bc7b8b0b2"
   },
   "prediction_sha256": "c4867c977b02be2818f782cf5370c124fb689dd40d08a4701d595d3a40cb2fba",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 60,
   "global_step": 4140,
   "windows": 218,
   "top1_ADE": 0.5446785826715218,
   "minADE6": 0.3438574007659889,
   "top1_ADE_hex": "3fe16e01c76cfc77",
   "minADE6_hex": "3fd601c278b1c25c",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd1188549c99530",
    "sg-one-north": "3fe29f6811b91597",
    "us-ma-boston": "3fc587ba4347e714",
    "us-pa-pittsburgh-hazelwood": "3fd6ebd753e75587"
   },
   "prediction_sha256": "fdefbba8de2ca1dc185745b0db160544c22f6c4aafb766c4d7620e82b1346c9d",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 65,
   "global_step": 4485,
   "windows": 218,
   "top1_ADE": 0.5363090844665297,
   "minADE6": 0.3419887917568391,
   "top1_ADE_hex": "3fe12971ab4a9b36",
   "minADE6_hex": "3fd5e324f50c6d6b",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd0ecd2be8039b6",
    "sg-one-north": "3fe2927f354037dc",
    "us-ma-boston": "3fc5cd8080a0841d",
    "us-pa-pittsburgh-hazelwood": "3fd694026ae0ca31"
   },
   "prediction_sha256": "a079abbdcdcc0be7c184f3c0d4247303674c8b209495f71f4e73d614f8d2a72d",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 70,
   "global_step": 4830,
   "windows": 218,
   "top1_ADE": 0.5438140759957819,
   "minADE6": 0.34203031291920627,
   "top1_ADE_hex": "3fe166ecc6f033f4",
   "minADE6_hex": "3fd5e3d31c0ea1fe",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd0fe641bd0acff",
    "sg-one-north": "3fe2af2e126e14a0",
    "us-ma-boston": "3fc503631e83036d",
    "us-pa-pittsburgh-hazelwood": "3fd6b0daa04c3002"
   },
   "prediction_sha256": "3375e3738b39250e95085e76de79f1f889700b2dede1f9ceedbd9af1e1e592e0",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 75,
   "global_step": 5175,
   "windows": 218,
   "top1_ADE": 0.5250296269549802,
   "minADE6": 0.3372028428490699,
   "top1_ADE_hex": "3fe0cd0aeea67caf",
   "minADE6_hex": "3fd594bb3b89eb3c",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd0ca54f2ac3ccb",
    "sg-one-north": "3fe266abc6a86a17",
    "us-ma-boston": "3fc4eb2d4d52ef65",
    "us-pa-pittsburgh-hazelwood": "3fd645a9c7812443"
   },
   "prediction_sha256": "36547b564d147f323c9bcafc632a67834589595ecb06f0f93c787d711376f40e",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 80,
   "global_step": 5520,
   "windows": 218,
   "top1_ADE": 0.5238248524872521,
   "minADE6": 0.3344526665801046,
   "top1_ADE_hex": "3fe0c32c56487903",
   "minADE6_hex": "3fd567ac284160ef",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd0a787fe4d6f96",
    "sg-one-north": "3fe20cf12885b68b",
    "us-ma-boston": "3fc58511a5acb09e",
    "us-pa-pittsburgh-hazelwood": "3fd61abd7ed64ec0"
   },
   "prediction_sha256": "99d23c4029594bc5d69bc77c0e860201394aef7178959bdc2a25f07b7135ede0",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 85,
   "global_step": 5865,
   "windows": 218,
   "top1_ADE": 0.5270138575241662,
   "minADE6": 0.33476180860480853,
   "top1_ADE_hex": "3fe0dd4c2a535cf5",
   "minADE6_hex": "3fd56cbccafa13e4",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd0a90fc9565a9e",
    "sg-one-north": "3fe2137330ac7ecb",
    "us-ma-boston": "3fc44fde96952aed",
    "us-pa-pittsburgh-hazelwood": "3fd6bb0db5ee61e6"
   },
   "prediction_sha256": "59273b1e803fe11b43828acff64fe2ba2bd6bdd48215f70c75100a55c1b30780",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 90,
   "global_step": 6210,
   "windows": 218,
   "top1_ADE": 0.528754967973251,
   "minADE6": 0.33300882752408334,
   "top1_ADE_hex": "3fe0eb8f89e15d50",
   "minADE6_hex": "3fd5500441dfb20e",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd0918eae8d8290",
    "sg-one-north": "3fe1dd2606b8e6f3",
    "us-ma-boston": "3fc4a728d2b32953",
    "us-pa-pittsburgh-hazelwood": "3fd6a0a1e225e316"
   },
   "prediction_sha256": "e83ee775ba53d34f0830b6c1555da1663cd0b66d541e85d5bb74e5edcffcde11",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 95,
   "global_step": 6555,
   "windows": 218,
   "top1_ADE": 0.5204130224633626,
   "minADE6": 0.33248443940075556,
   "top1_ADE_hex": "3fe0a73935fc90a3",
   "minADE6_hex": "3fd5476cd069edcc",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd078d737b5ee82",
    "sg-one-north": "3fe1b5903e213c72",
    "us-ma-boston": "3fc4eba782e4c3e6",
    "us-pa-pittsburgh-hazelwood": "3fd6c3e7cc3cedd9"
   },
   "prediction_sha256": "f22ae226ca64d11e9891eac3d384fee501e04b9893e832eabda037d413d990b0",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 100,
   "global_step": 6900,
   "windows": 218,
   "top1_ADE": 0.5169087390645912,
   "minADE6": 0.33131653935910216,
   "top1_ADE_hex": "3fe08a843229918c",
   "minADE6_hex": "3fd5344a494af59b",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd05703fd09c8df",
    "sg-one-north": "3fe18dbe32ef13a7",
    "us-ma-boston": "3fc4f1f18491607d",
    "us-pa-pittsburgh-hazelwood": "3fd6e5affffb3602"
   },
   "prediction_sha256": "fa19b34148933e7ab94ceeb1f3cab104203bb749282a320903ecf44024be594f",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  }
 ],
 "selection": {
  "selected_epoch": 100,
  "smoothed": 0.33226993542798033,
  "members": [
   90,
   95,
   100
  ],
  "candidates": [
   {
    "epoch": 15,
    "smoothed": 0.5797275596167051,
    "members": [
     5,
     10,
     15
    ]
   },
   {
    "epoch": 20,
    "smoothed": 0.5062623112853566,
    "members": [
     10,
     15,
     20
    ]
   },
   {
    "epoch": 25,
    "smoothed": 0.4453360532280084,
    "members": [
     15,
     20,
     25
    ]
   },
   {
    "epoch": 30,
    "smoothed": 0.4205628560912409,
    "members": [
     20,
     25,
     30
    ]
   },
   {
    "epoch": 35,
    "smoothed": 0.40553492853561807,
    "members": [
     25,
     30,
     35
    ]
   },
   {
    "epoch": 40,
    "smoothed": 0.38832513504478605,
    "members": [
     30,
     35,
     40
    ]
   },
   {
    "epoch": 45,
    "smoothed": 0.3717520570646396,
    "members": [
     35,
     40,
     45
    ]
   },
   {
    "epoch": 50,
    "smoothed": 0.3600349872462387,
    "members": [
     40,
     45,
     50
    ]
   },
   {
    "epoch": 55,
    "smoothed": 0.3525656922968605,
    "members": [
     45,
     50,
     55
    ]
   },
   {
    "epoch": 60,
    "smoothed": 0.34750223629559107,
    "members": [
     50,
     55,
     60
    ]
   },
   {
    "epoch": 65,
    "smoothed": 0.34444303618990446,
    "members": [
     55,
     60,
     65
    ]
   },
   {
    "epoch": 70,
    "smoothed": 0.34262550181401147,
    "members": [
     60,
     65,
     70
    ]
   },
   {
    "epoch": 75,
    "smoothed": 0.3404073158417051,
    "members": [
     65,
     70,
     75
    ]
   },
   {
    "epoch": 80,
    "smoothed": 0.3378952741161269,
    "members": [
     70,
     75,
     80
    ]
   },
   {
    "epoch": 85,
    "smoothed": 0.33547243934466103,
    "members": [
     75,
     80,
     85
    ]
   },
   {
    "epoch": 90,
    "smoothed": 0.33407443423633215,
    "members": [
     80,
     85,
     90
    ]
   },
   {
    "epoch": 95,
    "smoothed": 0.3334183585098825,
    "members": [
     85,
     90,
     95
    ]
   },
   {
    "epoch": 100,
    "smoothed": 0.33226993542798033,
    "members": [
     90,
     95,
     100
    ]
   }
  ]
 }
}
```
noagent_lr1e-3
```json
{
 "history": [
  {
   "epoch": 5,
   "global_step": 345,
   "windows": 218,
   "top1_ADE": 0.7367996581205787,
   "minADE6": 0.4742187579558027,
   "top1_ADE_hex": "3fe793dce06a9ea6",
   "minADE6_hex": "3fde5999a2247972",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd9d7ca4300631b",
    "sg-one-north": "3fe5ff5120ff74a9",
    "us-ma-boston": "3fd162c7c3f4d6a4",
    "us-pa-pittsburgh-hazelwood": "3fe116991fcee15c"
   },
   "prediction_sha256": "7adcd26c0d43645a14769911227d1c69dc548a2cbeecce7764ff3f5d8caa1965",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 10,
   "global_step": 690,
   "windows": 218,
   "top1_ADE": 0.7446325210282436,
   "minADE6": 0.38297315273969246,
   "top1_ADE_hex": "3fe7d40794ab56be",
   "minADE6_hex": "3fd882a1d390d4dc",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd49670e0560581",
    "sg-one-north": "3fe325feec158c03",
    "us-ma-boston": "3fca33e065f26894",
    "us-pa-pittsburgh-hazelwood": "3fda0e2862c901a2"
   },
   "prediction_sha256": "34a5a95d04af08d8b61b33a121f71fe449e76dc469e4e8c323a701c12e027da6",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 15,
   "global_step": 1035,
   "windows": 218,
   "top1_ADE": 0.48952903030800543,
   "minADE6": 0.33310796147575594,
   "top1_ADE_hex": "3fdf547191e763f6",
   "minADE6_hex": "3fd551a40e24d6a0",
   "per_city_minADE6_hex": {
    "las_vegas": "3fcfa886f94a16ee",
    "sg-one-north": "3fe280f238c1ba36",
    "us-ma-boston": "3fc4f9ff1869032d",
    "us-pa-pittsburgh-hazelwood": "3fd5f368be365906"
   },
   "prediction_sha256": "ab2fc7abbaf44ba8512556e9a286b2b87ca36693bca741192a532aaf8797cf03",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 20,
   "global_step": 1380,
   "windows": 218,
   "top1_ADE": 0.4885866708982192,
   "minADE6": 0.27173307119986767,
   "top1_ADE_hex": "3fdf450107313d4d",
   "minADE6_hex": "3fd164131b82e272",
   "per_city_minADE6_hex": {
    "las_vegas": "3fcbbc9453bea38a",
    "sg-one-north": "3fdb104077e5e373",
    "us-ma-boston": "3fc09c8d6b9d1ab5",
    "us-pa-pittsburgh-hazelwood": "3fd4537b1677c736"
   },
   "prediction_sha256": "50323d4731e08897ca3308d7770a2dbe019ae6dfcd91b0ee2b6a137ef9d5c83f",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 25,
   "global_step": 1725,
   "windows": 218,
   "top1_ADE": 0.5921198600739092,
   "minADE6": 0.2687389879666383,
   "top1_ADE_hex": "3fe2f2a5594a8b8f",
   "minADE6_hex": "3fd13305031e84b2",
   "per_city_minADE6_hex": {
    "las_vegas": "3fcb55147c6bc4d0",
    "sg-one-north": "3fdad73955aaca0b",
    "us-ma-boston": "3fc334522914cfe8",
    "us-pa-pittsburgh-hazelwood": "3fd2b027640efe5e"
   },
   "prediction_sha256": "0497487b681b39a423800feaa358b7e72f96f914eed2505e3fea22f30415c6d1",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 30,
   "global_step": 2070,
   "windows": 218,
   "top1_ADE": 0.4889571069922184,
   "minADE6": 0.2250182751480508,
   "top1_ADE_hex": "3fdf4b12bfeb6a1a",
   "minADE6_hex": "3fcccd661a61b0cb",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc77bef878736a2",
    "sg-one-north": "3fd5024374b36055",
    "us-ma-boston": "3fbfd12bb566e903",
    "us-pa-pittsburgh-hazelwood": "3fd0e6460ef2abb0"
   },
   "prediction_sha256": "3f90cb3f75c4ae45c55a2a807fedf2a81252a186fd6084363a6a9439561c7af4",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 35,
   "global_step": 2415,
   "windows": 218,
   "top1_ADE": 0.41442518641835857,
   "minADE6": 0.21380435077209325,
   "top1_ADE_hex": "3fda85f137938e30",
   "minADE6_hex": "3fcb5df0e32781f0",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc541a91a1baa35",
    "sg-one-north": "3fd420670d538231",
    "us-ma-boston": "3fbe2b403d66583d",
    "us-pa-pittsburgh-hazelwood": "3fd06fd61c941684"
   },
   "prediction_sha256": "a4df250b04959949870cf1eb48972a2e18b41aa2a3d55258a8df2bf870847b82",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 40,
   "global_step": 2760,
   "windows": 218,
   "top1_ADE": 0.4577841990388115,
   "minADE6": 0.21319754435805416,
   "top1_ADE_hex": "3fdd4c5618dfd2f2",
   "minADE6_hex": "3fcb4a0ea04d7c2c",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc604f5c6d36e16",
    "sg-one-north": "3fd402cb0cfc2b9f",
    "us-ma-boston": "3fbbf69b5cc2c80f",
    "us-pa-pittsburgh-hazelwood": "3fd09130790463a9"
   },
   "prediction_sha256": "5ce0c7da872dc234b1e92664e06c0ab8fb011deea51fab56c1809bcd8c36c273",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 45,
   "global_step": 3105,
   "windows": 218,
   "top1_ADE": 0.40366717422896575,
   "minADE6": 0.20715575066139078,
   "top1_ADE_hex": "3fd9d5aed7f20e9d",
   "minADE6_hex": "3fca841463226eb7",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc3a4069949c929",
    "sg-one-north": "3fd37472fa33c3f7",
    "us-ma-boston": "3fbe2a3eb5c0cc7d",
    "us-pa-pittsburgh-hazelwood": "3fd03722d1fc01c2"
   },
   "prediction_sha256": "ee3f1c1d8fca1314021cbb32d2aa7dc6e7b1f533ebd7c711c539ec3bac946922",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 50,
   "global_step": 3450,
   "windows": 218,
   "top1_ADE": 0.4176930422555862,
   "minADE6": 0.20902465054099922,
   "top1_ADE_hex": "3fdabb7b9910498b",
   "minADE6_hex": "3fcac151db10d262",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc4ce7e70486c92",
    "sg-one-north": "3fd2f3b25cb675e0",
    "us-ma-boston": "3fc09df5a009328a",
    "us-pa-pittsburgh-hazelwood": "3fcfb16ea284bead"
   },
   "prediction_sha256": "7e933aad9d906afbd943ecd447f4266224e11877d4636eb9f05f6416dfacab35",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 55,
   "global_step": 3795,
   "windows": 218,
   "top1_ADE": 0.41171101359243367,
   "minADE6": 0.20436111848776384,
   "top1_ADE_hex": "3fda597926b214b6",
   "minADE6_hex": "3fca2881503d4d78",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc3759d5955d372",
    "sg-one-north": "3fd29e1e3c1dde6e",
    "us-ma-boston": "3fbf068516c144ef",
    "us-pa-pittsburgh-hazelwood": "3fd036747201818d"
   },
   "prediction_sha256": "ae51b87e2a34cbdd63cfc9ed0c8857e2e41877c9708b5652017bb10e90e90144",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 60,
   "global_step": 4140,
   "windows": 218,
   "top1_ADE": 0.41456003591940427,
   "minADE6": 0.2061166015191221,
   "top1_ADE_hex": "3fda8826d12027c2",
   "minADE6_hex": "3fca62075f57f93a",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc349aceebaec15",
    "sg-one-north": "3fd24255293d734d",
    "us-ma-boston": "3fc16e2226e39ec3",
    "us-pa-pittsburgh-hazelwood": "3fd025d20aa339b9"
   },
   "prediction_sha256": "967ab008987a8299394b0157ea5ecb01de2b98d428af2787d2068bafd396dad6",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 65,
   "global_step": 4485,
   "windows": 218,
   "top1_ADE": 0.43070929750728276,
   "minADE6": 0.20071065652471193,
   "top1_ADE_hex": "3fdb90bdbab81f5b",
   "minADE6_hex": "3fc9b0e304ddbce2",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc2f2b98109e004",
    "sg-one-north": "3fd1e97435bb2cb4",
    "us-ma-boston": "3fc0e30629328454",
    "us-pa-pittsburgh-hazelwood": "3fcf1ae3fdc435c6"
   },
   "prediction_sha256": "4e4eba16d6b77765a471f6ffdff5407f75163358d66bbb5be10851c561e57e48",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 70,
   "global_step": 4830,
   "windows": 218,
   "top1_ADE": 0.42656353677133474,
   "minADE6": 0.20002511637273318,
   "top1_ADE_hex": "3fdb4cd1260655a0",
   "minADE6_hex": "3fc99a6c4a9988aa",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc2a52e61435c16",
    "sg-one-north": "3fd1faa32904f7a7",
    "us-ma-boston": "3fc0c3fb3665fb12",
    "us-pa-pittsburgh-hazelwood": "3fcf0b4140b2dc30"
   },
   "prediction_sha256": "801dba39b2188025f92b6733dc3a6ede1b7cbafdd165f5dea2a05f565b582f48",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 75,
   "global_step": 5175,
   "windows": 218,
   "top1_ADE": 0.43023192679148614,
   "minADE6": 0.19989246328959892,
   "top1_ADE_hex": "3fdb88eb7dd0ed8e",
   "minADE6_hex": "3fc996138445d9c2",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc2a1266d21862d",
    "sg-one-north": "3fd1a9b208ad04e5",
    "us-ma-boston": "3fc19c81bac5d914",
    "us-pa-pittsburgh-hazelwood": "3fcec741d7d5fdfa"
   },
   "prediction_sha256": "75a0367c4d888a04844299bd0bcd9fd9a563d35e63faa6efa8e89dc2addfade5",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 80,
   "global_step": 5520,
   "windows": 218,
   "top1_ADE": 0.4205410425357782,
   "minADE6": 0.19713800163547493,
   "top1_ADE_hex": "3fdaea24fa14484a",
   "minADE6_hex": "3fc93bd16ae95d49",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc2f38b9da41840",
    "sg-one-north": "3fd1e2a6e9212405",
    "us-ma-boston": "3fbe055ac523dacf",
    "us-pa-pittsburgh-hazelwood": "3fcf33bed92d2775"
   },
   "prediction_sha256": "8ea340ac1bc17623087d3ddab2dca5dae90024ab9c4d01265ee88d027132d9ca",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 85,
   "global_step": 5865,
   "windows": 218,
   "top1_ADE": 0.42910338489947214,
   "minADE6": 0.198163826222891,
   "top1_ADE_hex": "3fdb766e0b2fc0a5",
   "minADE6_hex": "3fc95d6ea870535d",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc2d20c96bf2c87",
    "sg-one-north": "3fd1d3aca2a0a86d",
    "us-ma-boston": "3fc0617bd93e8225",
    "us-pa-pittsburgh-hazelwood": "3fce9ad8ec824df0"
   },
   "prediction_sha256": "abefdecb5852a1960570f04723e00f2abf4c7ca7285b6772bcc110bc149600d0",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 90,
   "global_step": 6210,
   "windows": 218,
   "top1_ADE": 0.43853785822296876,
   "minADE6": 0.19748131661354368,
   "top1_ADE_hex": "3fdc110117c808c6",
   "minADE6_hex": "3fc947115a368d72",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc2d9b6acb7c73d",
    "sg-one-north": "3fd15ddf6c0edd72",
    "us-ma-boston": "3fc118e2bf801397",
    "us-pa-pittsburgh-hazelwood": "3fce6ded2484a012"
   },
   "prediction_sha256": "b300cf054a8d23d42d36434b3e336bee85fbaa5e9fc305220ca50e760112c777",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 95,
   "global_step": 6555,
   "windows": 218,
   "top1_ADE": 0.4200543591025062,
   "minADE6": 0.19854223260092985,
   "top1_ADE_hex": "3fdae22badb8ccde",
   "minADE6_hex": "3fc969d4f5f2aa30",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc24e18e0af9e88",
    "sg-one-north": "3fd180cb69dc95e3",
    "us-ma-boston": "3fc16c4cfdea249d",
    "us-pa-pittsburgh-hazelwood": "3fceeb572577b9d3"
   },
   "prediction_sha256": "e62c0554b480a72b900f0c47ac1c800735ba54a40b555d004e0fea5c80426dfb",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 100,
   "global_step": 6900,
   "windows": 218,
   "top1_ADE": 0.4213272847667764,
   "minADE6": 0.1965001773861238,
   "top1_ADE_hex": "3fdaf706b73f1714",
   "minADE6_hex": "3fc926eaf5c40b7c",
   "per_city_minADE6_hex": {
    "las_vegas": "3fc27e89c6d54170",
    "sg-one-north": "3fd17017c2a45c79",
    "us-ma-boston": "3fc0218799a41129",
    "us-pa-pittsburgh-hazelwood": "3fcf1b6af14e2265"
   },
   "prediction_sha256": "df177035e68c10bec2d95986a756ac2b470602ede560405704cc2082bf5c5ba9",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  }
 ],
 "selection": {
  "selected_epoch": 100,
  "smoothed": 0.19750790886686578,
  "members": [
   90,
   95,
   100
  ],
  "candidates": [
   {
    "epoch": 15,
    "smoothed": 0.39676662405708374,
    "members": [
     5,
     10,
     15
    ]
   },
   {
    "epoch": 20,
    "smoothed": 0.32927139513843867,
    "members": [
     10,
     15,
     20
    ]
   },
   {
    "epoch": 25,
    "smoothed": 0.2911933402140873,
    "members": [
     15,
     20,
     25
    ]
   },
   {
    "epoch": 30,
    "smoothed": 0.2551634447715189,
    "members": [
     20,
     25,
     30
    ]
   },
   {
    "epoch": 35,
    "smoothed": 0.23585387129559413,
    "members": [
     25,
     30,
     35
    ]
   },
   {
    "epoch": 40,
    "smoothed": 0.2173400567593994,
    "members": [
     30,
     35,
     40
    ]
   },
   {
    "epoch": 45,
    "smoothed": 0.21138588193051275,
    "members": [
     35,
     40,
     45
    ]
   },
   {
    "epoch": 50,
    "smoothed": 0.2097926485201481,
    "members": [
     40,
     45,
     50
    ]
   },
   {
    "epoch": 55,
    "smoothed": 0.20684717323005128,
    "members": [
     45,
     50,
     55
    ]
   },
   {
    "epoch": 60,
    "smoothed": 0.20650079018262837,
    "members": [
     50,
     55,
     60
    ]
   },
   {
    "epoch": 65,
    "smoothed": 0.20372945884386595,
    "members": [
     55,
     60,
     65
    ]
   },
   {
    "epoch": 70,
    "smoothed": 0.2022841248055224,
    "members": [
     60,
     65,
     70
    ]
   },
   {
    "epoch": 75,
    "smoothed": 0.20020941206234802,
    "members": [
     65,
     70,
     75
    ]
   },
   {
    "epoch": 80,
    "smoothed": 0.199018527099269,
    "members": [
     70,
     75,
     80
    ]
   },
   {
    "epoch": 85,
    "smoothed": 0.19839809704932163,
    "members": [
     75,
     80,
     85
    ]
   },
   {
    "epoch": 90,
    "smoothed": 0.19759438149063654,
    "members": [
     80,
     85,
     90
    ]
   },
   {
    "epoch": 95,
    "smoothed": 0.19806245847912152,
    "members": [
     85,
     90,
     95
    ]
   },
   {
    "epoch": 100,
    "smoothed": 0.19750790886686578,
    "members": [
     90,
     95,
     100
    ]
   }
  ]
 }
}
```
noagent_lr3e-4
```json
{
 "history": [
  {
   "epoch": 5,
   "global_step": 345,
   "windows": 218,
   "top1_ADE": 0.8218375774218027,
   "minADE6": 0.5369907254732307,
   "top1_ADE_hex": "3fea4c7e51b4d0fc",
   "minADE6_hex": "3fe12f072c8535fc",
   "per_city_minADE6_hex": {
    "las_vegas": "3fdf16259dd86722",
    "sg-one-north": "3fe7a4e89ca7e744",
    "us-ma-boston": "3fd5dfc25d58c213",
    "us-pa-pittsburgh-hazelwood": "3fe29c4017d45c13"
   },
   "prediction_sha256": "b417951758e587f6099df5b6b96c7554467dd67c85bb40c39dda2066c7a51fa3",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 10,
   "global_step": 690,
   "windows": 218,
   "top1_ADE": 0.6649968740495288,
   "minADE6": 0.451632867096702,
   "top1_ADE_hex": "3fe547a7863f84c5",
   "minADE6_hex": "3fdce78d8a7ea8bf",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd7cf6047c751fe",
    "sg-one-north": "3fe639be5b8b125d",
    "us-ma-boston": "3fcb13d50da3a14c",
    "us-pa-pittsburgh-hazelwood": "3fe0e8b75225adce"
   },
   "prediction_sha256": "f0cc4bb5ec8d40752bbcab392cd480c8fea06db2a71b6eadb67e90f479aeb4a4",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 15,
   "global_step": 1035,
   "windows": 218,
   "top1_ADE": 0.6045266737983872,
   "minADE6": 0.42623709207428806,
   "top1_ADE_hex": "3fe3584852b0c26c",
   "minADE6_hex": "3fdb4777f0b346fe",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd5dc02471e4ed5",
    "sg-one-north": "3fe591f458ba0e4b",
    "us-ma-boston": "3fc8b52bb58a8dc1",
    "us-pa-pittsburgh-hazelwood": "3fdfc35eef7569aa"
   },
   "prediction_sha256": "a21b833e422867b517bdb3a45087365047e9cb3059b7e0b70f5234978f2ee60e",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 20,
   "global_step": 1380,
   "windows": 218,
   "top1_ADE": 0.5675867722257619,
   "minADE6": 0.40385466508917833,
   "top1_ADE_hex": "3fe229abbc0b4258",
   "minADE6_hex": "3fd9d8c13cb94890",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd50293b72d97cc",
    "sg-one-north": "3fe5088b310220b1",
    "us-ma-boston": "3fc66618da1ed2ca",
    "us-pa-pittsburgh-hazelwood": "3fdd1c4e6ca3dfaa"
   },
   "prediction_sha256": "37effd879c08f93efb72954539e3495f764691014bbf1c9b72aa85e4313540a5",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 25,
   "global_step": 1725,
   "windows": 218,
   "top1_ADE": 0.558040145212785,
   "minADE6": 0.3899424133015313,
   "top1_ADE_hex": "3fe1db7701b16878",
   "minADE6_hex": "3fd8f4d1061d0461",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd3aee34929d60a",
    "sg-one-north": "3fe4a593b2e75984",
    "us-ma-boston": "3fc525f0fba8fbe0",
    "us-pa-pittsburgh-hazelwood": "3fdc4640eba70a83"
   },
   "prediction_sha256": "6963717ef0148764411fdb0596b931dd4c770c55f25a06ee7d09209dba248683",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 30,
   "global_step": 2070,
   "windows": 218,
   "top1_ADE": 0.5384166680994735,
   "minADE6": 0.37344721487032223,
   "top1_ADE_hex": "3fe13ab597a3790a",
   "minADE6_hex": "3fd7e68f25a99ed3",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd34a7e663c13d2",
    "sg-one-north": "3fe3eba2aad9786a",
    "us-ma-boston": "3fc5d2f4536274a8",
    "us-pa-pittsburgh-hazelwood": "3fd98efeb1063c54"
   },
   "prediction_sha256": "7e85f7027680ca83857fae8b3b5b1f1aa0a31ce8f8471e4d62a616ca408e194a",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 35,
   "global_step": 2415,
   "windows": 218,
   "top1_ADE": 0.5250482833626797,
   "minADE6": 0.3497386856447169,
   "top1_ADE_hex": "3fe0cd320ebba306",
   "minADE6_hex": "3fd6621e5e3f5d88",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd207d6cb8b4551",
    "sg-one-north": "3fe323b153dadc24",
    "us-ma-boston": "3fc546f2c5a30f98",
    "us-pa-pittsburgh-hazelwood": "3fd695c6a2eaf0ba"
   },
   "prediction_sha256": "aa0ffb4a63427c3be11c6f0b3d28e068685f72e374c91f268297991a6d667dd4",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 40,
   "global_step": 2760,
   "windows": 218,
   "top1_ADE": 0.5128139589823832,
   "minADE6": 0.3334244951173744,
   "top1_ADE_hex": "3fe068f8d1d85f34",
   "minADE6_hex": "3fd556d3b18db94c",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd1238339a08309",
    "sg-one-north": "3fe2947a40ba5c38",
    "us-ma-boston": "3fc47fa488ec3b1f",
    "us-pa-pittsburgh-hazelwood": "3fd4cf04c6ab8c26"
   },
   "prediction_sha256": "2670986935bb77d27f1414f759cb2a991264b24874190b2486a052e2b46e4265",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 45,
   "global_step": 3105,
   "windows": 218,
   "top1_ADE": 0.4996102201735781,
   "minADE6": 0.31815955317469685,
   "top1_ADE_hex": "3fdff99d251924e7",
   "minADE6_hex": "3fd45cb9e2f2e621",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd0b312ac8e6dbb",
    "sg-one-north": "3fe209e169e91071",
    "us-ma-boston": "3fc5255079733e63",
    "us-pa-pittsburgh-hazelwood": "3fd21969ceb16ab5"
   },
   "prediction_sha256": "85a52a63a6a3a92943f6329d01cbcd4bd9c519fc67afb54fee2464aeee6daba1",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 50,
   "global_step": 3450,
   "windows": 218,
   "top1_ADE": 0.4970815662882174,
   "minADE6": 0.3097878310685038,
   "top1_ADE_hex": "3fdfd02f33a9c01a",
   "minADE6_hex": "3fd3d39056c8d4f0",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd09a6fd322a589",
    "sg-one-north": "3fe1b1a4e3cebea7",
    "us-ma-boston": "3fc52cc3ec0ca904",
    "us-pa-pittsburgh-hazelwood": "3fd0ba25ca5cdc65"
   },
   "prediction_sha256": "d49d2972d13a0bae514429bd5a9ca245cc728735b67cb41c34fbf588efa567bf",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 55,
   "global_step": 3795,
   "windows": 218,
   "top1_ADE": 0.48129291013247794,
   "minADE6": 0.30536903324377984,
   "top1_ADE_hex": "3fdecd80c73433c5",
   "minADE6_hex": "3fd38b2a8ebf901e",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd061247e9216ae",
    "sg-one-north": "3fe18060e46efa76",
    "us-ma-boston": "3fc49f6fe9183292",
    "us-pa-pittsburgh-hazelwood": "3fd07b0bff021b95"
   },
   "prediction_sha256": "e4a12af7c77c6153665ddc9fb25eea7feb3cf874567cdbeb0f3b51dd1fb6fa10",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 60,
   "global_step": 4140,
   "windows": 218,
   "top1_ADE": 0.4777040431758932,
   "minADE6": 0.3009766639190794,
   "top1_ADE_hex": "3fde92b3faa6e030",
   "minADE6_hex": "3fd34333a0191074",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd059278c74a37b",
    "sg-one-north": "3fe14920b0482cac",
    "us-ma-boston": "3fc3585690b95fa2",
    "us-pa-pittsburgh-hazelwood": "3fd0753a4b02952c"
   },
   "prediction_sha256": "e07714ca60ca542b37ef45be832d67877baf21de2aaa5d3519a776ace2b49f26",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 65,
   "global_step": 4485,
   "windows": 218,
   "top1_ADE": 0.47673856876196696,
   "minADE6": 0.2983475901063167,
   "top1_ADE_hex": "3fde82e27c64c488",
   "minADE6_hex": "3fd318207d9635f5",
   "per_city_minADE6_hex": {
    "las_vegas": "3fd00cd481173699",
    "sg-one-north": "3fe121afabd57dd6",
    "us-ma-boston": "3fc460cea5ae3585",
    "us-pa-pittsburgh-hazelwood": "3fcfbfcd957f159b"
   },
   "prediction_sha256": "0476d8fcae24ea1de33b07e94e583baeba29ea531d03c5d886ad7126299db8d5",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 70,
   "global_step": 4830,
   "windows": 218,
   "top1_ADE": 0.4715167472017924,
   "minADE6": 0.29419978777241645,
   "top1_ADE_hex": "3fde2d54942fdf32",
   "minADE6_hex": "3fd2d42b58be4037",
   "per_city_minADE6_hex": {
    "las_vegas": "3fcffc3e5f911c52",
    "sg-one-north": "3fe0e8db3c065f69",
    "us-ma-boston": "3fc31247971319e9",
    "us-pa-pittsburgh-hazelwood": "3fcfef67df344ddb"
   },
   "prediction_sha256": "2cc35b470a411418143ba88319953c423d70200f616d4ddfa755a619ad55100c",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 75,
   "global_step": 5175,
   "windows": 218,
   "top1_ADE": 0.46982296239843274,
   "minADE6": 0.29291532550978927,
   "top1_ADE_hex": "3fde1194549a4f91",
   "minADE6_hex": "3fd2bf1febe3f38a",
   "per_city_minADE6_hex": {
    "las_vegas": "3fcf8aaec71f31fe",
    "sg-one-north": "3fe0e064134e80bd",
    "us-ma-boston": "3fc402e27360ea6a",
    "us-pa-pittsburgh-hazelwood": "3fcee9ddd7657cf5"
   },
   "prediction_sha256": "81671c6a5b376fc2e613dfeadb749d83a2ac45a9de7a65d808666620d184d53c",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 80,
   "global_step": 5520,
   "windows": 218,
   "top1_ADE": 0.46766578628970445,
   "minADE6": 0.2887905003253701,
   "top1_ADE_hex": "3fddee3c7a64a24c",
   "minADE6_hex": "3fd27b8b2692bf90",
   "per_city_minADE6_hex": {
    "las_vegas": "3fcf7a42781b4533",
    "sg-one-north": "3fe09f2f6ee77358",
    "us-ma-boston": "3fc341c426c6260b",
    "us-pa-pittsburgh-hazelwood": "3fcea394da16c3e0"
   },
   "prediction_sha256": "28d10b6e456f5cade5d38f4d0814a0330e945cf8eea317647be54dca924fd1d0",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 85,
   "global_step": 5865,
   "windows": 218,
   "top1_ADE": 0.4668301127240691,
   "minADE6": 0.2885651647013914,
   "top1_ADE_hex": "3fdde08b68bc0611",
   "minADE6_hex": "3fd277da064a11b0",
   "per_city_minADE6_hex": {
    "las_vegas": "3fcf5328213eef7d",
    "sg-one-north": "3fe0a39a251b7bb0",
    "us-ma-boston": "3fc2adb5a3b4cc1e",
    "us-pa-pittsburgh-hazelwood": "3fcf2f89d8eee32a"
   },
   "prediction_sha256": "d265c190d731a2d6a3d42480188d371590521142f40c767a7390b77598982a67",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 90,
   "global_step": 6210,
   "windows": 218,
   "top1_ADE": 0.4687348198774277,
   "minADE6": 0.28716093586686886,
   "top1_ADE_hex": "3fddffc05477ae20",
   "minADE6_hex": "3fd260d8430f2a46",
   "per_city_minADE6_hex": {
    "las_vegas": "3fcf12c7050ff5a3",
    "sg-one-north": "3fe09b9f13ddc8dd",
    "us-ma-boston": "3fc297d3f0fb2ab6",
    "us-pa-pittsburgh-hazelwood": "3fceedaad2f70e60"
   },
   "prediction_sha256": "ed0278a4885d08b3c3c32e030afcb72eb663cdd3d1bf792b6c7872c593182050",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 95,
   "global_step": 6555,
   "windows": 218,
   "top1_ADE": 0.459527155381898,
   "minADE6": 0.28588372953707497,
   "top1_ADE_hex": "3fdd68e495ff4e6f",
   "minADE6_hex": "3fd24beb45347eea",
   "per_city_minADE6_hex": {
    "las_vegas": "3fceb420543f7cd3",
    "sg-one-north": "3fe07d9e84c77b4d",
    "us-ma-boston": "3fc37d1b899369eb",
    "us-pa-pittsburgh-hazelwood": "3fce37a438b3235d"
   },
   "prediction_sha256": "b1e3a236dc303269532676fde3be496bd89f772dc360d1c545716054e1a805b7",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  },
  {
   "epoch": 100,
   "global_step": 6900,
   "windows": 218,
   "top1_ADE": 0.46320591067505423,
   "minADE6": 0.28609686052276073,
   "top1_ADE_hex": "3fdda52a676a72c6",
   "minADE6_hex": "3fd24f6934dbbef8",
   "per_city_minADE6_hex": {
    "las_vegas": "3fcee15b8dda033e",
    "sg-one-north": "3fe06a8a6483fd41",
    "us-ma-boston": "3fc2fb0cf1f5bee3",
    "us-pa-pittsburgh-hazelwood": "3fcef4b794fe4098"
   },
   "prediction_sha256": "03697ebdc21d3da659bfc7a11903c581bb87b950dc38f9a4c46c0924e50e24e1",
   "eval_mode_during": true,
   "batch_size": 1,
   "train_mode_restored": true,
   "params_unchanged": true
  }
 ],
 "selection": {
  "selected_epoch": 100,
  "smoothed": 0.28638050864223485,
  "members": [
   90,
   95,
   100
  ],
  "candidates": [
   {
    "epoch": 15,
    "smoothed": 0.4716202282147403,
    "members": [
     5,
     10,
     15
    ]
   },
   {
    "epoch": 20,
    "smoothed": 0.4272415414200561,
    "members": [
     10,
     15,
     20
    ]
   },
   {
    "epoch": 25,
    "smoothed": 0.4066780568216659,
    "members": [
     15,
     20,
     25
    ]
   },
   {
    "epoch": 30,
    "smoothed": 0.3890814310870106,
    "members": [
     20,
     25,
     30
    ]
   },
   {
    "epoch": 35,
    "smoothed": 0.37104277127219015,
    "members": [
     25,
     30,
     35
    ]
   },
   {
    "epoch": 40,
    "smoothed": 0.35220346521080453,
    "members": [
     30,
     35,
     40
    ]
   },
   {
    "epoch": 45,
    "smoothed": 0.333774244645596,
    "members": [
     35,
     40,
     45
    ]
   },
   {
    "epoch": 50,
    "smoothed": 0.32045729312019167,
    "members": [
     40,
     45,
     50
    ]
   },
   {
    "epoch": 55,
    "smoothed": 0.3111054724956602,
    "members": [
     45,
     50,
     55
    ]
   },
   {
    "epoch": 60,
    "smoothed": 0.3053778427437877,
    "members": [
     50,
     55,
     60
    ]
   },
   {
    "epoch": 65,
    "smoothed": 0.3015644290897253,
    "members": [
     55,
     60,
     65
    ]
   },
   {
    "epoch": 70,
    "smoothed": 0.29784134726593753,
    "members": [
     60,
     65,
     70
    ]
   },
   {
    "epoch": 75,
    "smoothed": 0.2951542344628408,
    "members": [
     65,
     70,
     75
    ]
   },
   {
    "epoch": 80,
    "smoothed": 0.2919685378691919,
    "members": [
     70,
     75,
     80
    ]
   },
   {
    "epoch": 85,
    "smoothed": 0.2900903301788503,
    "members": [
     75,
     80,
     85
    ]
   },
   {
    "epoch": 90,
    "smoothed": 0.28817220029787677,
    "members": [
     80,
     85,
     90
    ]
   },
   {
    "epoch": 95,
    "smoothed": 0.2872032767017784,
    "members": [
     85,
     90,
     95
    ]
   },
   {
    "epoch": 100,
    "smoothed": 0.28638050864223485,
    "members": [
     90,
     95,
     100
    ]
   }
  ]
 }
}
```
