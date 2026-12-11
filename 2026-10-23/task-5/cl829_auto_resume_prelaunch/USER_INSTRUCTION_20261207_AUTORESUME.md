# User instruction in session "MTR WOMD（241）", 2026-12-07 (after the 00:28 GPU attribute record)

Copied verbatim from the session transcript 5d4331dc-768d-4222-841f-574e09df04b1.jsonl (user message; two paragraphs):

1. 先不查 Xorg 占哪张卡：两张卡 kernelExecTimeout 都是 1、型号相同，查出结果也不改变做法（没有权限关时限或停 gdm），而 241 要求 SSH 低频。06 继续按现有办法：断了就从最新已发布检查点续为新尝试，不重跑。
2. 另请准备（只准备、不启动）：一个服务器端自动续跑程序的方案，续跑步骤与你手工续跑完全相同（最新已发布检查点、新尝试编号、父链与配置校验、RNG 恢复、实时指针更新、每次续跑落记录），并给出它自己停下的条件（例如同一轮连续失败若干次、检查点缺失或校验不符即停，不再续）。按二级启动交 WALK/EVIDENCE 与验收计划，经审查（4）与统筹把关后交负责人签；签前不部署。
