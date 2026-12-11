# A4 provisional U、预算与 codec-1 资源决定材料

状态 **DRAFT，待用户逐项决定**。依据当前预注册 SHA `d54aee7dc86a8efb081fa8f60c57b7f171e7d54461545adc7b3c6070a967af04`。

## U 的预注册原文

`unresolved.training_updates_optimizer_scheduler_precision.decision`

```json
{
  "optimizer": "AdamW weight_decay 1e-4 eps 1e-4",
  "scheduler": "OneCycleLR with max_lr equal to the grid learning rate",
  "gradient_clip": 5.0,
  "precision": "fp32",
  "batch_size": 32,
  "updates_U": "identical for all arms; the smallest U at which both A4 calibration runs improve V0 ADE by less than 1% over the last 25% of updates, capped by the stage-2 budget",
  "validation": "V0 evaluation every U/20 updates; checkpoint with the lowest V0 record-weighted ADE",
  "seed_and_selection_controls": "explicit seeds; the original dynamic time seed and mixed val_loss selection are replaced"
}
```

D0 60,830 条。生产 `formal_s6_train_v2.batches` 跨 shuffle 边界凑足 32 条，约 1,900.94 updates 消耗一遍 D0 的样本量。每次验证遍历 V0 78,437 条。下表候选均向上取整到 20 的倍数，供两个校准任务共同采用。

| provisional updates H | D0 等效遍数 | 验证间隔 H/20 | 最后四分之一 updates | 对最终 U 证据的影响 |
|---:|---:|---:|---:|---|
| 1,920 | 1.01 | 96 | 480 | 最短观察窗口。若两臂持续改善，短窗口可能看不到平台期。 |
| 3,820 | 2.01 | 191 | 955 | 增加中段观测机会。相较短窗口，检查点间距更大。 |
| 7,620 | 4.01 | 381 | 1,905 | 覆盖更长过程，增加训练成本。仍只有 20 个验证点，可能略过较早变化。 |

三个 H 使用不同的 OneCycleLR 全程长度。较长 run 的前段不能当成较短 H 的独立复现。两臂使用同一批准 H；正式 U 仍需依据登记规则、两条实测曲线和 stage-2 预算由用户另行决定。没有共同满足点时提交曲线和预算证据。阶段 2 的数字上限和计算单位须由用户确认；现有 raw/output_only 入口对**每臂**的 updates 做 `updates <= stage2_update_budget_cap`，因此若采用该字段，上限必须至少覆盖所选 H。两臂总训练更新数是 2H，分别做 20 次全 V0 验证。另行登记实测全网格天数和用户确认。预注册当前没有采用全局 GPU 小时硬上限。

每臂墙钟估算为 `H / 每秒训练 updates + 1,568,740 / 每秒验证记录 + 启动与 I/O 开销`。以下用 **5–20 updates/s、500–2,000 V0 记录/s** 做灵敏度示例，尚无本轮真实 S6 吞吐。每行是单臂计算和验证合计，另加准备、装载、复核与提交耗时；两臂串行各按自己的吞吐计。

| H | 假设快速端 | 假设慢速端 |
|---:|---:|---:|
| 1,920 | 14.7 min | 58.7 min |
| 3,820 | 16.3 min | 65.0 min |
| 7,620 | 19.4 min | 77.7 min |

## codec-1 的 400 epochs

实测来源 [合成 CPU 证据](test-evidence/A4_CODEC1_SYNTHETIC_CPU_V1.json)。Python 3.9.13、PyTorch 2.8.0+cpu、单线程，合成 `128×30×2`。载入固定 SHA 的 native VAE 定义，用冻结随机权重评估生产 loss（包含 10 个 latent Jacobian 采样）和生产 posterior-mean ADE。loss 的中位数 12.74 ms、P95 21.44 ms；ADE 中位数 1.23 ms、P95 2.09 ms。模型权重相等，无参数反向、无 optimizer 更新。

400 × ceil(60,830/128) = **190,400** 个训练批；400 × ceil(78,437/128) = **245,200** 个验证批。按 `训练批数 × 全步时间 + 验证批数 × 验证时间 + 其余墙钟` 作如下灵敏度估算。全步时间包含真实参数反向与 Adam 更新；表中倍率、I/O、服务器速度都是假设。

| 每训练批 | 每验证批 | 装载、验证、复核与提交等 | 400 epochs 墙钟 |
|---:|---:|---:|---:|
| 25 ms | 1.5 ms | 300 s | 1.51 h |
| 50 ms | 3 ms | 900 s | 3.10 h |
| 100 ms | 5 ms | 1,800 s | 6.13 h |

可供批准的单任务墙钟候选 **28,800 s（8 h）**，依据较慢情景加约 1.9 h 余量。生产加载器仍需校验 D0/V0 inputs、targets 与排除元数据，并复核 mmap 输入；仅回执记载的 4,912 个数组就有 23,844,253,272 B（约 22.21 GiB），服务器 I/O、共享资源、参数反向和提交耗时未实测。这个候选无法保证完成。超时按原门禁停，保留证据。正式草案的 `limits.seconds` 仍为 `null`。

合成全规模记录 ID 列表与 400 个曲线点序列化为 9,366,202 B，未训练模型的 state dict 序列化为 217,639 B。二者共约 9.14 MiB；可供批准的训练产物上限候选 **16,777,216 B（16 MiB）**，余量用于真实 `provenance.json` 的控制、资源字段及 `completion.json`。服务器 transport 和外层日志、回传单独定上限。角色目录汇总另计空间。这些数没有写进真实任务限额。
