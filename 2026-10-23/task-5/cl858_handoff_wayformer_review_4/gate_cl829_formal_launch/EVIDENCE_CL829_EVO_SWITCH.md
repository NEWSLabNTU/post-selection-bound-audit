# CL829 evo 切换证据补充
Tier 2 - 若缺失会混淆原运行和新指定运行；以旧原件、精确新配置和迁移回执恢复。
Action: none

| 用途 | 保留对象与生产者 | 易失时点 / 消费与结论 |
|---|---|---|
| 数据完整与路径承接 | relocation写source/copy/source清单、reloc_manifest、reloc_ledger；旧目录成为指向机械盘的链接 | 释放aside前已比较；原始WOMD仍可供后续模型使用。目录cache_v2链接不展开 [C03] |
| MTR输入身份 | copy脚本的200文件摘要回执；正式入口按冻结root记录再核实际输入 | 新副本路径变化，内容和成员身份不变；核对结果才是落盘依据 [C04][C01] |
| 旧attempt处置 | stop前身份与checkpoint观察、原runner exit、a0001日志/暴露/lineage | 原件保留；停止原因是存储与工期，零完整轮不冒称恢复。已有checkpoint则停止本切换分支 [C05][N01] |
| 新指定运行 | 三颗原字节配置、application、registration及a0002启动记录 | 开始前指定首颗a0002；07/08仍a0001。新运行完整40轮；不按损失选择attempt [C01][C02][C06][N01] |
| 科学配方不漂移 | 全配置差异、22个包文件比对、读取器一行差异 | 成员、次序、原核、精度、批/累积、优化器与调度保持原值；后续以实际启动记录绑定 [C01][C02][N01] |
| 每轮和终态 | 原publisher、PC逐张量副本与ack、40轮终态 | 继承原放行与EVIDENCE，存储切换不免除原件和PC回执 [C07][N01] |
| 两周工期 | 真正训练计时与迁移/归档实际耗时 | 未承诺迁盘后达标；不拿纯顺序短测或早期27根替代完整轮测量 [C01][N01] |

无需重跑已有科学验收。读取器字节只有根目录改动；后续统计也不得把旧a0001前缀算进新a0002的训练轮数。[C02][N01]

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\PROPOSAL_CL829_EVO_MIGRATION_AND_CONTINUATION.md | e73aa8d9ea544a0f0fa17f32e8f5a2b10805fb3cadd2eb14dced19b8bc6371eb
C02 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\EVO_REVIEW_VERIFICATION.json | 20e800e8f72309fdb962b7c031124009666a1030e602b82fd71db5b5a1ddcdda
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\relocate_old_candidate.py | 0b9c2f1765c6e3d3654960edc526acae9d517cd61f0c2e25ae6b6814adec9f19
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\copy_mtr_inputs_candidate.py | 743946084e5d0897194f03003d57d79b97344316596b70648ed42d9627e35fe4
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\stop_a0001_candidate.sh | 9e2c089d5a68b483739d31dff8b58e426a2313c27375d2c3281252f42b25f997
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\start_20261006_evo_candidate.sh | 368d45ded20c6ee06b8fbdbf88748cfa550c24db7c58cc57242712320e6e2cbb
C07 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\RELEASE_CL829_WOMD_241_THREE_SEEDS.md | 568c2d55bc8c815b6d46ef301beeaef7e414dec451da2a85acbeb31dcdea562b
N01 | nocode | Review disposition, inherited evidence scope and future operating instruction; not a claim of an unobserved run.
```

