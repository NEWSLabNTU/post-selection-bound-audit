# CL829：恢复实验执行，工程问题在执行方闭环

Tier 2 - 错误执行会浪费计算并损害实验可解释性；科学设置不变、原始证据保留、运行有界，工程失败修好再做。
Action: release T5\cl829_mtr_formal_training_entry\exec\run_gpu_v4_r2_config_118_r2.py

本派发取代未由负责人转发的 RELEASE_CL829_ONE_BOUNDED_ENGINEERING_RUN.md，以及本线此前“每修一项工程问题就交付停步”“只准一次尝试”“每次工程重绑须再请审查方放行”的限制。依据负责人本轮明确指示，不新增防护代码、检查器、合成测试或验收门；research-core 的科学约束与工程分工继续适用，旧流程中冲突的手续以本派发为准。[C01][C02][N01]

## 做到什么再交付

**把实验跑起来，取得原派发要求的真实结果。** 先用当前已通过本机验收的包完成 118 短段运行，随后在原有前提满足时连续推进原 CL829 派发的确定性／数值验收、短段训练与恢复比较。不要把“包已准备”“替身通过”或“工程修了一处”再次当成本轮交付。[C02][C03][N01]

118 WOMD 验收仍以原派发要求的落地证书获接受为前提；142 nuPlan 验收仍以原训练结束、20/20 批落地获接受、指定整卡空闲及原卡型规则为前提。执行方读现有记录核实，满足就继续，不为重复确认已经满足的前提另请示。前提不满足时推进另一条已具备条件的工作；不占卡等待。[C02][N01]

原派发 r2 及已收到科学补充中的 S1、S2、S3、独立启动比较、S5 描述量和 S6 版本断言的定义、输入与判据全部沿用，不重写计划、不增加测试项。CPU 成员／聚类成果与已经接受的本机审计证据直接复用。正式长训练仍在原最终启动门之后，本派发不把冒烟成功当成六次正式训练的启动许可。[C02][C03][N01]

S1 单精度误差读取仍以科学通过线补充已事先定稿并收到为前提；未满足时只推进原 r2 允许的双精度正确性和其他独立项目，不先看单精度误差再定线。[C02][N01]

## 工程由执行方处理，不再逐项请示

批准在本任务目录内诊断、修复、部署和重试必要的工程问题，包括路径、配置装配、序列化、日志解析、传输封装、现有环境中的依赖定位及本任务扩展构建。保留失败输出、修订差异和实际运行版本摘要；做与故障直接相关的必要验证后继续。无需为普通工程错误新写派发、检查器、长报告或等待负责人裁定。[C02][N01]

可为每次重试另建任务根内的尝试子目录并同步重绑工程路径和摘要；不覆盖旧结果，不伪造旧版本摘要或 PASS 回执。现发送器的授权行用于首次现成版本，后续等价工程修订的运行权限来自本派发，无需审查方再出一个授权文件；如果机械授权格式本身妨碍执行，允许作必要接口适配，保留版本记录即可。[C06][C07][N01]

工程错误先结束受影响的那次运行，查清原因后再试；不无诊断地原样重试。首次冒烟沿用现有 400 秒子运行及退出收尾，后续科学短段沿用原计划段长和资源预算。不以选到好结果为重试理由，不改科学输入、随机性、精度、算子语义、批量／累积或通过线。[C02][C06][N01]

**不再扩建防护系统。** 现有隔离和记录能直接用就用；不做通用沙箱／审计器重构，不穷举新的系统调用反例。正常缓存、任务自有 IPC 和必要 GPU I/O 按已有资源范围处理；工具对正常行为误判时按原始证据修工具，不改实验判据，不把实际越界解释成工具误判。[C04][N01]

## 保持的实质边界

- 每次只使用原来分配且当时空闲的卡，有人在场，结束确认本任务退出；不动他人的进程，不增加无人值守任务。[C02][C06][N01]
- 写入限原任务根及其新尝试目录；不改原始数据、旧结果、共享环境，不用 sudo、不自行挂载、不碰原 .nv/ComputeCache。自有缓存、临时文件和 IPC 保持任务内归属。[C02][C04][N01]
- 不读 dev／留出／评估标签。模型、成员、顺序、种子、科学数值、检查点身份和判据照原登记；失败与重试如实保留。[C02][N01]

**只在实质越界或科学决策时上报：**科学判据失败或需改变科学设置；需要新增数据访问、共享资源／权限／预算；出现真实范围外写入；无法确认本任务进程已结束；挂载或外部资源问题确实需负责人介入。普通工程错误、预期反例拒绝、修订后摘要变化不构成整条任务停步理由。不能确认是否影响科学结论或外部状态时，报告具体证据，不让负责人代查代码。[C01][C02][N01]

## 入口与交付

首次直接用现有 run_gpu_v4_r2_config_118_r2.py，--after-ruling 指本文件，--ruling-sha256 指本文件提交后的摘要。现成入口所需识别行如下，无需再开发入口。[C06][C07]

CL829_GPU_V4_R2_CONFIG_118_AUTHORIZATION 97a18a5ec63ae1a281c747b3d92ba4b54af059d24658bfc38b1ea7d91ebc4bc3 f4a56286d4d0a117ed0c0a5b22b1413c8dd70501567526a6eaf47524137b2873 [C06][C07]

交付一份简短实验报告：实际运行身份／版本／卡型，原验收要求的结果与原始输出，检查点及副本摘要，失败重试记录，尚存的科学或外部阻碍。工程正常通过不单独报喜；得到科学结果、遇到上述实质停点、或原预算不足以继续时再报告。不能将缺失证据写成通过。[C02][N01]

阅读与限界：已核当前修订、实际入口本机截止点、路径和 15 项集成演练；本次重读原 CL829 执行顺序、科学要求和资源范围。目标运行事实仍由执行取得，未声称真实 CUDA 或第三方科学实现已通过。这里纠正的是执行权限和汇报粒度，不是降低结果标准。[C02][C03][C05][N01]

```access
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl858_handoff_wayformer_review_4
READ | pc | T5\cl722_mtr_trial_dispatch
READ | pc | T5\cl471_wayformer_training
READ | pc | T5\cl823_118_mtr_short_test
READ | pc | T5\cl820_labdrive_loader
READ | pc | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec
READ | 118 | /home/thsxw/cl820
READ | 118 | /home/thsxw/labdrive_home/cl820_sample1024
READ | 118 | /home/thsxw/labdrive_home/mtr_womd_lzf_v1
WRITE | 118 | /home/thsxw/mtr_formal_118
WRITE | 118 | /home/thsxw/labdrive_home/mtr_formal
WRITE | 142 | /tmp3/thsxw_mtr_formal
READ | 142 | /tmp3/thsxw_cl722_mtr_trial_20261128/src
FORBID | 118 | /home/thsxw/.nv
```

环境加载、设备和进程元数据读取沿用既有程序；142 输入和状态路径、包装器及准入沿用原派发第 4–6 节，不扩大检索。新增尝试根授权不允许删除或覆盖既有目录。[C02][C04][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v2\research-core_read_snapshot.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C02 | sha | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_GPU_V4_R2_TARGET_CONFIG.md | a5206ca5b637c23830259633550a17516f96b4e054d51fdad6efa87c543ed240
C04 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_closeout\SUPPLEMENT_CL829_GPU_RUNTIME_BOUNDARY.md | 03f77bc4ce5387086acc9e2f72a4197f1e0737d1dc978e92013a751f50c50a80
C05 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_config\review.stdout.txt | 404c8f2f070402f29ce60b94b14b2211f47fd0b3f6427bbe8b768dd43db281a2
C06 | exec | T5\cl829_mtr_formal_training_entry\exec\run_gpu_v4_r2_config_118_r2.py | f4a56286d4d0a117ed0c0a5b22b1413c8dd70501567526a6eaf47524137b2873
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2_config\manifest.json | 97a18a5ec63ae1a281c747b3d92ba4b54af059d24658bfc38b1ea7d91ebc4bc3
N01 | nocode | 按负责人本轮指示调整工程授权与汇报粒度，沿用原科学及资源约束，不宣称远端已运行
```
