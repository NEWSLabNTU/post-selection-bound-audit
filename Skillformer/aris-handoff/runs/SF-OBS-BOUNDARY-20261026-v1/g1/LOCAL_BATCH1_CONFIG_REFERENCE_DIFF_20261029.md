# 第一批本地工程：旧 JSON 只作结构参照的差异清单

状态：静态核对，供后续 R03/R06/R05/K 复审引用；不是运行授权。2026-10-29（北京时间）。
依据：已获批捕获的 `audit/source-text/batch1_approved_source/config/wayformer.1.json`，SHA-256 `9535bcee51f9e9dddc026e1c8bd5b68f59ff19d72b135106e0bda593622c3000`；当前预注册 SHA-256 `4af4c3333546237dc86923874b648e8469981e873649781203bec92c12edeaba`。预注册优先；不得从旧 JSON 继承启动权限、数据路径、权重或统计。

协作核对：`/root/batch1_r06_design` 只读现有捕获，未导入、执行、读取外部源/数据；这是实现辅助，不计作 fresh 复审。以下逐项覆盖旧 JSON 的34个字段。

| 旧字段 | 旧值 | 新入口要求 |
|---|---|---|
| exp_name | wayformer.skill_only | 每次唯一 run ID；旧名称不证明损失定义 |
| temp_file_dir | temp_config | 不自动建立；只写批准的新输出 |
| NUM_AGENTS | 19 | 预注册要求19邻居加ego。旧collect_agents会再减1，v1局部设20以实现有效19邻居；v2须直接落实有效预算，不能只比较配置名义值 |
| OPTION | factorized | 保留结构参照 |
| HIDDEN_SIZE | 256 | 保留 |
| DIM_T | 20 | 保留，2秒20历史帧 |
| DIM_FEEDFORWARD | 512 | 保留 |
| DROPOUT | 0.1 | 保留；StateAttnEncoder另有0.5，不擅自统一 |
| LATENT_QUERY | false | 保留 |
| USE_HISTORY | false | 保留其实际压缩路径，不表示删掉ego历史 |
| FACTORIZED | interleaved | 保留 |
| QUERY_RADIUS | 100 | 保留，登记查询半径 |
| GRAPH_HEADS | 4 | 保留 |
| GRAPH_DIM_FFN | 64 | 保留 |
| dim_D_h | 8 | 保留ego输入宽度 |
| dim_D_i | 9 | 保留邻居输入宽度；身份列清零 |
| radius | 50 | 不覆盖登记QUERY_RADIUS=100；已捕获模型计算代码未用它决定注意力半径 |
| num_decoder_blocks | 4 | 保留 |
| pred_horizon | 30 | 保留，3秒30未来帧 |
| output_dir | output | 不沿用；显式唯一新目录 |
| num_freq_bands | 64 | 保留真实FourierEmbedding |
| batch_size | 16 | S6登记32；codec独立128 |
| do_test | false | 不当权限开关；本批无B测试通路 |
| do_eval | false | 不沿用成关闭验证，必须V0选模 |
| do_train | true | 不当启动授权 |
| learning_rate | 3e-4 | 正式主臂网格1e-4/3e-4/1e-3，joint与A4为3e-4，codec为1e-3 |
| num_gpu | 1 | 不代表空闲或批准；本批合成测试CPU |
| max_epochs | 70 | S6按待A4标定的统一U，不按旧70epoch；codec最多400epoch |
| data_workers | 8 | 不继承旧自动缓存/数据集构造；旧train_wf实际上min(2,8)=2；新执行合同明确并发 |
| log_period | 2 | 不等于验证周期，S6按U/20验证并计实际更新 |
| use_z_norm | true | 登记false，不加载z统计 |
| z_stats_path | z_stats.pt | 不读取旧统计，旧资产SHA拒载门禁覆盖 |
| vae_ckpt_path | 旧VAE路径 | 不读取旧权重；新codec须来源/SHA门禁。旧dataclass使用vae_weight_path不同键，不能依赖旧解析器 |
| traj_loss_weight | 2.0 | 与登记joint λ=2一致，显式核验；旧dataclass未声明此字段，不能依赖getattr回退 |

## JSON外仍必须替换或记录的执行行为

- seed：旧train_wf使用时间模10000；codec-1=1，S6=1001/1002/1003，A4=1001。
- OneCycleLR：旧max_lr=learning_rate×2、steps_per_epoch=1；新max_lr=实际登记网格学习率，并按实际U步推进。
- 选模：旧train_wf监控val_loss，旧VAE按训练重建损失；新两者按V0记录加权ADE，不用训练集或B选模。
- 优化器：S6 AdamW wd=1e-4、eps=1e-4、clip=5、fp32；codec Adam lr=1e-3。相同值也须显式登记。
- FLOPs：旧入口未提供登记的前后向计量；新增FlopCounterMode固定形状batch前后向×实际更新数，同时报告总参数/可训练参数，推理成本单列。
- 数据：旧NuplanDataset的train/val标签、val_ratio=.2、reuse_cache=True不作为正式划分/许可；正式只接R03已验证D0/V0产物。
- 隐含结构：NUM_HEADS=2、NUM_BLOCKS=6、GRAPH_HIDDEN_SIZE=32、GRAPH_DEPTH=1显式化；地图预算60/10/5与登记一致，但捕获处理器只产lane/lane-connector，route/crosswalk覆盖缺口已列AMENDMENT，不声称已实现75项三类特征。
- config中的mini/map/processed-data路径与SCENARIOS_PER_TYPE=100不继承。
- 不导入旧config或实例化会mkdir的dataclass；用纯内存effective config。StateAttnEncoder、EncoderBlock和forward_history_embedding不能残留全局旧config；旧Decoder自动加载VAE路径禁用，以经过门禁的新codec注入。
- 真实层结构/数学须合成前后向和mask不变性测试后才可称已验证，静态可构造不等于测试通过。

## 解释器与依赖（已观测，不冒称一致）

- Windows：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`；Python3.9.13 / NumPy2.0.2 / torch2.8.0+cpu；nuplan-devkit未安装。
- WSL：`/home/thsxw/miniconda3/envs/wayformer/bin/python`；Python3.9.25 / NumPy2.0.2 / torch2.7.1+cu118 / nuplan-devkit1.2.2 / pyogrio0.11.1。
- 后续服务器另行批准后核对指定环境实际版本；不安装/升级来掩盖差异。

