# 统筹排期更正　显存够用即可共卡 [C2191]

Tier 1 - 把是否空卡当成启动条件会延误原任务。按当前可用显存与本人批准的任务需求判断，排期冲突按原优先级处理 [C13][C2191]。
Action: none
台北 2026-12-27 22:58。原统筹记录，按研究规范第 07 版和核对纪律 v4。适用于本线各执行岗后续已获准任务及资源交班 [C13][C27][C1800][C2191]。

1. 已获准的任务，目标设备当时可用显存够该任务实际所需，就可启动。允许共卡，不等无人使用、低利用率或利用率归零。别的任务在运行，或利用率显示 N/A，都不单独构成停点。按任务需要的设备数核对，不为单卡作业等另一张卡 [C2191][C13]。
2. 以后资源交班优先写可用显存、任务所需显存和能否容纳。直接记录设备或已分配实例的可用显存，只有总量与已用时分列并注明差额只作估计。不要把型号额定容量当作可用量，不把物理卡余量当作 MIG 分区余量。任务启动前沿已有获准的检查读数判断，不因本条额外探站或反复调度。没有另加统一空余比例、固定等待或独占门槛 [C2002][C2011][C2191]。
3. 保留 MTR nuPlan 的优先顺序和原预留。若任务停在本人决定、数据权限或其他独立停点，如实写出具体原因。此次两项清点继续只读，不借排期口径放行新的实验、真值访问、开封或对已有进程的操作 [C13][C1816][C2002][C2011][C2191]。

本次可直接复用 118 的原口第 6、7 行，两张卡各有 19005、18976 MiB 可用，虽两张利用率均为 100%，不能因此把两张卡判为不可用。243 的 0 号卡同次总量 32607、已用 14491 MiB，差额 18116 MiB，单列为估计。139、142、241 的原请求没有直接取可用显存。后续按已授权启动环节的实测判断，不重发本轮请求 [C2053][C2061][C2062][C2136][C2105][C2086][C2178][C2181][C2191]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1816 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLOSE_CUSTODY_PC_20261227.md | b42f4407444af6473106ddd39dee520ed2a590001177a92d1b2a49475c3802fc
C2002 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_cards_bytes27.json | cf03f1734c296e9f5b86554185a0319675f26ae47e2fd8540b90dcf6bef6614f
C2011 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_CARDS_AND_NONLABEL_ID_20261227.md | 7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2
C2053 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\card27_118_01.txt | 2df25366476c44dc02cbf63d5ddfad04c0b83431631868a827f5f80769927df6
C2061 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_card118_result_27.txt | a82f2fdfaa737bcff6124f53787964ec9f34c37710199f39e020ed82a4d95128
C2062 | sha | T5\cl1332_mtr_nuplan_118\card27_118_pc01\RESULT_CARD27_118_20261227.md | 5720879352af18509676019836f101e5d1e817fbed1e83830533d01978cf4eb5
C2086 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12751_10.4.42.241\stdout.txt | edb312b79c5a672a93d54f183d8fc876ad4926d5ccd5b17219fa5d731cd075e7
C2105 | sha | T5\cl471_wayformer_training\remote\ssh142_log\6185_10.2.15.142\stdout.txt | 3ba2d741c837c870918ba4c3435a69bff054d75d6b4a32a868e70d03b4321917
C2136 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\card27_139_ro_1227.out | 6110e5e8c58046485faeeb61611ca7868d331a7b460400b6e447bbbfd3808e10
C2178 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12752_10.4.42.243\stdout.txt | d20f599a894cf39598fb2c629de6848929028bd7cd12fe72e15b502408a5871e
C2181 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_ndp243_result_27.txt | 9d2549e58102add75449265adf3545ccb0b29dcba4f5a3fb19d022ece628b334
C2191 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_vram27.json | 347c01cb5b278549abc4bcb532bde2b871c06510007b59b7269a71d7e97d10bd
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
```
