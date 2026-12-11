# 实际 mini 样本核验、打包与上传

本包只准备样本，不训练、不调用模型、不改旧缓存。需要 Python 3.9+ 和 NumPy；可使用本地 `wayformer` 环境。代码已用合成缓存和 SQLite 验证，真实本地缓存需要按下面步骤核验。

## 1. 在本地 PyCharm 的 WSL 终端核验

将 `mini_training_assets_v1.zip` 下载到 Windows Downloads。执行：

```bash
conda activate wayformer
cd /home/thsxw/real-Skillformer-master/real-Skillformer-master

python -m zipfile -e \
  /mnt/c/Users/12254/Downloads/mini_training_assets_v1.zip .

python -u -m mini_training_assets_v1 audit \
  --project /home/thsxw/real-Skillformer-master/real-Skillformer-master \
  --data-root /home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini \
  --output /home/thsxw/mini_training_audit_v1

cp /home/thsxw/mini_training_audit_v1/audit.json \
  /mnt/c/Users/12254/Downloads/mini_training_sample_audit_v1.json
```

先返回 `mini_training_sample_audit_v1.json` 和日志最后几行。选择具体缓存前，需要查看数组合同、来源及缺失身份。这里不要求凭记忆证明旧训练数据。

工具搜索当前项目、`/home/thsxw/real-Skillformer` 与 Wayformer 复现项目各自的 `config`、`temp_config` 缓存目录。额外缓存可显式追加 `--cache /绝对路径/文件.pkl`；不会扫整个 home，也不按缓存大小选源。每100个样本和每个数据库打印进度。

输出必须使用上述项目外的目录；已有目录不会覆盖，重跑用 `mini_training_audit_v2`。缓存来自同一 token 也不能直接跨项目合并。

## 2. 核验后打包选定的一份 SkillFormer 缓存

下列是此前查到的 SkillFormer 外部缓存路径，**不是自动确认它曾用于旧 checkpoint 训练**。在审核输出确认采用这份缓存后，执行：

```bash
cd /home/thsxw/real-Skillformer-master/real-Skillformer-master

python -u -m mini_training_assets_v1 stage \
  --audit /home/thsxw/mini_training_audit_v1/audit.json \
  --cache /home/thsxw/real-Skillformer/config/ex_list_nuplan_train.pkl \
  --output /home/thsxw/mini_training_export_v1
```

若缓存未通过核验、存在不一致身份或父日志重叠，会停止。保存所有原始行、形状、类型和顺序，不截断邻车、不合并、不去重。完全相同的重复行会记录并保留；后续训练清单需决定如何处理。

输出 `mini_training_samples.tar.gz`：逐样本 NPZ 数值数组、JSON 身份和哈希、只读审核记录、当前源文件/JSON 配置快照。不会携带地图 pickle，也不需要上传整个 mini 数据库。冻结 VAE 和 z 文件仅绑定哈希，已存在服务器的模型资产中。这个包不证明完整训练环境已安装。

## 3. 在本地 PyCharm 终端上传

下面使用此前确认的服务器地址；若控制台 SSH 地址变化，使用新的地址。

```bash
scp -P 52950 \
  /home/thsxw/mini_training_export_v1/mini_training_samples.tar.gz \
  root@connect.bjb2.seetacloud.com:/root/autodl-tmp/

scp -P 52950 \
  /mnt/c/Users/12254/Downloads/mini_training_assets_v1.zip \
  root@connect.bjb2.seetacloud.com:/root/autodl-tmp/
```

## 4. 在服务器终端复核

`--sha256` 填入第2步实际打印的64位哈希。不要填工具包的哈希。

```bash
cd /root/autodl-tmp

/root/autodl-tmp/envs/confirmation/bin/python -m zipfile -e \
  /root/autodl-tmp/mini_training_assets_v1.zip .

/root/autodl-tmp/envs/confirmation/bin/python -u -m mini_training_assets_v1 verify \
  --archive /root/autodl-tmp/mini_training_samples.tar.gz \
  --sha256 实际样本包SHA256 \
  --panel /root/autodl-tmp/confirmation_workspace_v1/panel/panel.json \
  --output /root/autodl-tmp/mini_training_samples_v1
```

服务器会重新核验完整包哈希、文件清单、每个数值数组、场景身份，以及原冻结面板的全部100父日志排除集合。生成 `verification.json`。无卡模式可完成这四步。

## 状态字段怎么读

| 字段 | 意义 |
|---|---|
| `portable_samples_ready=true` | 数值数组和场景seed的父日志来源已核验，未命中100父日志，可暂存上传 |
| `missing_iteration` / `missing_anchor_timestamp` | 缓存未保存的身份字段数量；不默认为0，不用seed时间戳代替anchor |
| `frozen_v3_source_match` | 当前原生源文件是否与此前冻结推理源的哈希一致，不等于训练入口已受控 |
| `frozen_vae_match` | 当前VAE是否与冻结v3 VAE字节一致 |
| `historical_checkpoint_binding=unknown` | 当前缓存不能补证旧checkpoint当时实际读取了什么 |
| `training_ready=false` | 还需要固定样本角色、输入合同、训练规则及必要的anchor恢复决定；此工具不启动训练 |

100个父日志包括同一录制中的其他DB片段、其他anchor和其他scene。它们一律不得用于新预测器训练、开发/early stopping、调参、VAE训练及z统计量估计。后续再评估这100场景，叫已观察面板上的跟进实验，不重新称未观察确认。
