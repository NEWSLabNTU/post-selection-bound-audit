# 28J NDPNet 占位边界补件　短名单保留原生与删除 [C01][C09][C14]

Tier 1 - 满槽条件用错会漏窗，按实际占位和原动作顺序核对 [C06][C09][C10]。
Action: none
2026-12-28 23:05 台北。仅交本机新增接点。未接站、未打开真实材料，原判、资格与 W15 保持原状 [C01][C26]。

## 第 0 步与差异 [C01][C02][C11][C12]

本单、原单与上一交件的相邻回执及填时摘要核符，十五项依据核符。旧版第 36 行无条件要求满槽，旧手例第 33–34 行两窗均满槽。此前 55 项只按原样例收，保留且未重跑。此次另存 [适配器](bridge_occupancy.py) 和 [统一差异](records/occupancy.diff) [C01][C02][C03][C04][C05][C11][C12][C14][C15][C16]。

## 一　新增接点 [C07][C09][C10][C14]

- 合同第 25、71、148 行及主账入口第 6–7、72–79 行指向本机动作与名单定义。registered_pool 第 10–15 行先把自车列首，再取前 32 位，余者在槽外。只在有槽外候选时要求 31 个非自车占位。短窗与满槽无候选窗都保留，N1 和 N1b 在这些窗没有抽取行。超额、重复身份或短名单同时有槽外候选均拒 [C06][C07][C08][C10][C14]。
- layout 的 N2 输入是过滤前的完整正式动作四元组。先按 shared_actions 第 3–12 行核 S0、逐槽 D、逐槽逐候选 R、逐槽 O 的次序及名册、换出换入身份，再依 r4 第 121–125 行去 O。先前的简写手例不能用作完整序列。过滤后的行键用 check_keys 核，逐窗位置用 check_timing 核 [C04][C05][C07][C09][C14]。
- r4 第 463–472 行只在有非空位移映射时写 N2 落点。仅自车且无槽外候选时，动作定义给出一条 S0，落点为空。按此条件修正计划小计，不断言真实池中出现此类窗。仅凭投影键不能证明名单完整，须以独立原名单与原动作核对，不能从缺行反推占位 [C07][C09][C10][C14][C21]。

## 二　边界验收 [C13][C17][C18][C19][C20][C21]

[计划](PLAN.md) 在先，手例和候选在首跑前固定。新增 66 项观察均符合预期，退出码 0，前后摘要一致。仅验证所列虚构边界。见 [原始输出](records/boundary.txt) 与 [运行记录](records/run.txt) [C13][C17][C18][C19][C20][C21]。

## 三　前提底单 [C22][C23][C24][C25][C26]

[底单](records/register.txt) 逐项列明前提与工具。[扫描](records/scan.txt) 使用本轮内存保留的第 1–14 条命令及五份脚本，尾段另列。文证工具按自身设计核绑定文件 [C22][C23][C24][C25][C26]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NDP_OCCUPANCY_28J.md | 5f2e90ff24ee6351503a75ebc952631bd455db24b9f810de97bf6499947f0327
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_NDP_OCCUPANCY_28J.txt | 0dd4b77a8e6b3244aba769928ed7f0cacbb752f9ea1aa9cd442da549a6e485a7
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\HANDOFF_NDP_28J.md | 244efe8f3919edb7c024d2a35f008d31b9b01ee74deb7d9ed1c1b8fe7d9861c4
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\bridge.py | 4559e8a8184e1402ec7b3f41104cec63ae4aff1aa1d351bd561cd6ab4d9ca05a
C05 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\checks.py | b43d8c3db2eebcfaf77f35872b9f09ae6f99e5508888648e7958fe07d5da2398
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py | 0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\shared_actions.py | 36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\registered_pool.py | 220140f68e0d6c9dc9618ba8f63e5de3ba405df27945fce26118634e37b6a04a
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\pre.ps1 | 2247aeee4e593fc0e354e4981b3acb7a5ddee7d01afd1a84305c18fe60a3e85d
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\records\pre.txt | 2d615fafae63b3fa5b504f7a954ef9b3d03024d39d87ee074745803c9e122b29
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\PLAN.md | dbc2a176f75b1d249eecc85d749a9788a6b453fd8328222e1f8fe3e488e61cf8
C14 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\bridge_occupancy.py | 7c6ec73bfbdfaee2df6d4bb78b6eaa49af2304c476afd85bd22b9364aa51dfe8
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\delta.py | ee0d7757f9bd48abdc323cede3dc693a63cad24189ab8498a239633d6613e9a2
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\records\occupancy.diff | ee419e7d4f8956fd68e216ce5cda964825842f3f16f6122d24e8b382a55b1b45
C17 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\boundary.py | 175363faee6f2f423c0adf8638b123f1e66738f42f36c85fc00a3c859d3a0e5a
C18 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\records\pins.txt | c170e5d5034d3d8f2294cdbd37a49be581d271e2253aebcdb79aa01577ea2b98
C19 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\run.ps1 | 7083d1dfbe85f03ff2db16eb6d71caa9d170a475aaf6245bb4410a7c91dafa9f
C20 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\records\run.txt | a845544ffa63a870bdc2c79350605babea259191de3797a2e97c26ff128ca4f6
C21 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\records\boundary.txt | b70f2ce8707d80ef2e8748d8c0a1c4b50b92ba192d3fc7b1cba5f91533635ba3
C22 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\scan.py | b2be76cae5e2a881e7100db6784a19e8e40a0ecf40848564cf2707dd701e46b2
C23 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\records\commands1.jsonl | 7de9dc6938c9ba6fb413c403d85687b71b8960b8115db42efcfee1d4734718b1
C24 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\records\commands2.jsonl | e547fd06fda02d8100bb757b743b04b13ecd37dbad6a232adbd6deb6498f9c86
C25 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\records\scan.txt | e9c5979c6a65f28427ca70fd76f6424c3e695e9725986ec64811a522aac24606
C26 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\records\register.txt | b818f3755d14479e358eed40cf30834098189e58583996d094b7206120b37096
```
