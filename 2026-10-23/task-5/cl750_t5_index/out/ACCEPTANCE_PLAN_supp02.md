# CL750 补充 02 验收计划

沿用 ACCEPTANCE_PLAN_supp01.md 的 P1b、P2、P3、P4 及 P5 原判据。派工 SHA-256 为 5e830a0f278660a0a7febc6685ba3f36ac2b2d943afefb1e232952423b50b80f。负责人确认 .nowfill 沿用原收录范围。重建一次，再依次执行五项验收，保留首次原始输出；正式性质失败即停。

|扩充性质|检查脚本与 SHA-256|预期及来源|正例|单项反例|
|---|---|---|---|---|
|P5|records\supp02\check_p5_supp02.py · b2127254878b6a99ff381d74a54f6a05edb514bd14e9263e2e30801cf4281baf|补充 02 §1.1。新增顶层目录名含 judgement（忽略大小写）的完整路径均为 protected，摘要栏为 PROTECTED_NOT_OPENED；五张出处表的这类路径数分别为 0|以完整清单和 CATALOG、HEX_INDEX、SUPERSEDES、MENTIONS、EDGES 的全部出处检查，保留原有保护条件及 MENTIONS 目标检查|向内存中一个文档出处字段放入一条受保护路径，优先选择实际顶层 judgement 路径，同一行检查应拒绝|

P1b、P3、P4 运行补充 01 的原脚本。P2 继续使用同一选样和独立 Get-FileHash，仅在其文件打开前同步新的保护范围，绑定 records\supp02\check_p2_supp02.ps1 · c649ddea20e74597c47e046ca9f2c23db205926321e07d932577159af1f60a11。构建脚本绑定 7d67b4317aeedba5dc61e19e334832b41e8bab9b846bd406ca810f0a2731427f，查询工具绑定 1f6c6699bd812591ea37f574c0f6c081fb7157c4aa7127d407f7dbebc815fac0。
