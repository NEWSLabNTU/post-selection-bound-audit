# NDPNet WOMD 机制读取走查

2027 年 1 月 1 日 · 单格读前稿 · CL858 与科研（11）

本稿列出拟发调用和输入边界，不授予实际访问权限。沿主件第五版、补充 01、02 第九版、03 第十六版和签字附页、04 第五版。维持正式 F0-29、原折、原科学判据、六个计算工人和同一场景的 2,000 次配对重抽。

## 正式入口和调用

[持件端入口](../../cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/first_read/rev/owner_bridge.py) 的 `start_production` 由原域持有者在隔离解释器中执行。原始授予值、只读输入和输出目录仅由实际获批的受理端交入，不通过命令行传递位置和名单。拟调用如下。

```python
rc = owner_bridge.start_production(
    nine=nine, first=first, proof=proof, p12=p12,
    draws=draws, tol_mm=tol_mm,
    channels=channels, output_dir_fd=output_dir_fd,
)
```

- `nine`、`first`、`proof` 分别提供同批九项无标签输入的读取凭据、首读绑定与成员依据。原版 `client_q.py` 与入口同级，原 T1 读端、补合并程序与首读来源按清单相对位置部署。入口将已核的九项只读接口及原三颗产品交 `from_holder`。校验同一批次、原序和折，`p12` 限本次单独获准的一趟共享目标。旧 T1 按种子预约机制仅用于追溯。
- [原接收程序](../../cl1329_keyan11/ndp_t1/r6/host241/t1_rejoin3.py#L191) 对应首读开始时的绑定，以及 20261006、07、08 各颗正式受理的摘要。按原三颗次序交 [正式产品](../../cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py#L341) 的种子记录和逐场景行。策略训练前的 `early_seal` 不代替正式产品。原抽号模块重建 20,000 行，原三颗整矩阵核符后只取前 2,000 抽。
- 真实读取取自 [kit05 原程序](../../cl1329_keyan11/ndp_t1/r5/kit05/t1/t1_site.py#L146)。同批名册和缓存直接复用，原定位表 5,867 项只核一遍。按超集索引恢复原 5,858 窗、原自车和锚点，不读取名单外的目标。三颗的原轴、有效位和折号须相符。

## 计算与写回

1. [同批取目标](../../cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/first_read/rev/owner_bridge.py#L176) 按原顺序每窗一次。第 20 帧为锚点，核自车与原点、朝向。取第 21 至 50 帧有效位，原来全有效的窗才取完整目标。三颗共用，世界坐标以米为单位。目标不落盘。
2. [转换与拟合](../../cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/first_read/rev/ndp_m.py#L80) 将目标、原生及候选和六条预测按原点、原航向变换到同一个局部坐标系，再按接口转为毫米。门按原增益判定，几何量独立核算。
3. 首读主视图的 S、N6、CG|F0、C|F0 分别减去同窗 C_eval。S、N6 的结果分别对应 W1、W4。S 门按弃权位和动作号有无核对。N6_abstain 逐颗按整视图处理。全有时取反逐窗核，整组缺失按原门位分级，局部缺失即停。不得由增量为零推断未出手。
4. [六工人入口](../../cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/first_read/rev/engine.py#L124) 将三颗逐窗投影交给原域写端，写回后核对同一批次、同一有序轴及逐窗字段，再产生同一份汇总。每次重抽保留原抽号和成对关系。
5. 保护目录内只写 `windows.npz`、`summary.json`、`access.jsonl`。逐窗及未公开汇总按标签同级保管。程序或输入摘要不符即停，开读后失败保留真实记录并报告，禁止补读。清单见[本格易逝证据](EVIDENCE_NDPNET_WOMD_P12_20270101.md)。
