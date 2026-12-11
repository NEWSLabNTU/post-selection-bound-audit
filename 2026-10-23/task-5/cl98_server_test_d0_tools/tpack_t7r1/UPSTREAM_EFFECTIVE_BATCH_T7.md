# CL v0.98 T7：上游有效 batch 核对

**登记结论：上游有效 batch 未证（三项里差一项）。** 按批准附言第 3 点，这不挡 T7 开工，但 F6 不能据此自动闭合。本轮没有下载，也没有新增服务器读取。

依据只有已绑定、已取回的文件（`route_a\evidence\t0t1_r2\offline_judge_01\files\t0`），内容 SHA 都与 `t1_config.json` 的 `bound_source_sha256` 相符。`tests\test_run_t7.py` 的 `t_upstream_batch` 每次都从这些字节重新核对。

| 项 | 依据 | 结果 |
|---|---|---|
| 每设备 batch | `autobot.yaml` 第 21 行 `train_batch_size: 128`；`train.py` 第 27 行 `max(cfg.method['train_batch_size'] // len(cfg.devices), 1)` | **已核：** 配置 128，除以设备数后每设备 128 |
| 设备数 | `config.yaml` 第 6 行 `devices: [ 0 ]`；`train.py` 第 53 行 `devices=1 if cfg.debug else cfg.devices` | **已核：** 1 个 |
| 梯度累积 | `train.py` 第 55 行 `# accumulate_grad_batches=…` 被注释掉，没有传给 Trainer | **未证：** 确认没有传，但 Trainer 默认值所在的 `pytorch_lightning/trainer/trainer.py` 不在绑定的 34 个文件里 |

**差的这一项：** 只差默认值的出处。Lightning 公开文档写的默认值是 1，如果成立，已绑定配置的有效 batch 就是 128×1×1=128。但这不是从绑定文件读到的，所以这里不写成已证。

**读这张表时还要注意：**

- 这只说明“已绑定配置写的是什么”，不说明作者实际怎么训练过。
- `config.yaml` 第 5 行默认 `debug: True`。非 debug 时，`train.py` 第 58 行用 `strategy="ddp"`，T7 固定用 `auto`。一张卡上两者的 batch 语义相同，这条只是登记差异。

## 对 F6 的影响（RULINGS 1614 第 7 项）

| T7 结果 | F6 |
|---|---|
| S=128，且累积默认值已确认 | 可登记“沿用上游、不缩放” |
| S=128，累积默认值仍未确认 | **不能自动闭合**，需要你接受这一点，或另批一次读取 |
| S=64 | T8 前另行裁定，不能从资源测试推出 |

T7 本身不受影响：单 GPU、`accumulate=1`、学习率 0.00075 不缩放，都是这次明确写定的值。
