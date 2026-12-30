# W10 | DenseTNT 下游匹配索引工程回执 [C01]
Tier 1 - 混用头部将错配动作。原 AD2、首拒和人工复核保留，新增工作限内存虚构键 [C01][C02][C03]。
Action: none

## 1 接收和差异
第 07 版两技能及纪律 v4 沿用原单。八份派发、回执及原授权行政件核符，三对回执与填后摘要相符，未见原停点与本机范围相冲突 [C01][C02][C03][C04][C05][C06][C07]。
AD2 已核清单和虚构身份。原扫描两条警报、退出 1 与内存集合人工复核并列，未重跑旧件。本轮补候选数匹配位置和双档 N2 物理动作向量 [C01][C02][C03][C08][C09]。

## 2 纸面接口与适用边界
index10.py 的 match(windows, menus, original_u32) 输出按给定窗序的匹配行。窗口带原身份、最终支持位、L、槽及外部名单顺序、共同动作向量和原 U32 身份，菜单带同窗的 N1、N1b 及 N2 两档键。compare(reference, proposed) 对照方法、窗序及逐项位置 [C08][C21][C22][C23]。
索引均从 0 起，指向虚构向量内位置。最终支持位为真且 L 至少 32 时才取匹配行，保留原窗序号。N1 每槽取头 32 次，槽起点按 L 跨过，N1b 在独立的全局序列取头 992 次 [C08][C20][C24][C25][C26][C27][C28]。
两档 N2 逐项核原生、各槽删除及合法换入。共同键向量先核齐合法集合，再按给定物理顺序核每一档，排除 O。对虚构向量的完整性检查与匹配子集的筛选分开 [C08][C20][C29][C30]。
U32 只定位到外部给定的原行，随行保留原区间标识。原行表可以有自己的位置，不能用匹配后的压缩窗号替代。这里未推出 U32 的抽法、内部列序或实物位置 [C08][C20][C31][C32][C33]。
原保管端尚须认证同模型同颗正式 B 来源、已定完整窗序及最终支持、槽与外部候选及动作身份、两档 N2 和抽次键、原 U32 的行对应与区间身份。真实读取及其余门据、独立验收和签发仍循原停点。本件不增加权限，不把曲线列作匹配前提 [C01][C02][C20][C33]。

## 3 手例与证据
计划和主体先锁后跑。一个完整正例及 21 个单处反例与手列预期相符，退出 0，前后摘要一致 [C08][C09][C10][C11][C12]。
L 取 31 的最终窗与 L 取 32 的非最终窗均排除。L 取 33 时，N1 与 N1b 的第 33 个位置分别为 33、32，末位为 1021、991。L 取 32 的最终窗两列数位相同，交换方法身份仍报错。单改最终支持位、同数换错动作、原行或区间错配各有反例 [C09][C10][C12]。
首跑前另存手例稿，改为单翻最终位，避免同时引入额外行指针。旧稿未执行，未改判据 [C09][C10][C13]。

## 4 前提底单与扫描
本轮可见命令按角色记录，检查了 13 组规范化操作和三个本机程序的直接调用名，未命中所列破坏性及网络调用。原 AD2 机器首拒不在本扫重判范围 [C02][C14][C15][C16][C17][C18]。
未读会话存档，未扫描系统调用。截点后补列为本地扫描器、独占新增本回执、计算文证摘要及既定文证工具，原输出与相邻回执按原目录留存。未取实物或另查站点，未证项不推断为不存在 [C01][C14][C15][C16][C17][C18]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_W05_W10_NEXT_PC_28.md | 2c52e9d9a30e89fe38466d992c237f5b2a5d2411876b7a057f3e11a709510a94
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\AD2_CLOSURE_28B.md | 24bc464d1b84fc3ef065edb3dccb60c959f1e700d1668b8a7f542bed19fea64f
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\CLAIMS_AD2_CLOSURE_28B.txt | a036f4a1713a043119ee88eed816f4d2334cdcf477555dc50fa8b9719f0543b1
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\identity10.py | e3f54280aed48d7a8c33a6dcff6099ba6c62cfac395dfa4bc6429b63f7b58217
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\identity10.plan | 807f950e6f2794236764c062a82c4e9b1a212db680c466ed9081e988d831d6be
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\records\intake.pre | 9aee101fbfd9e07e16504053ad2ab591fda42f41af9398ef295e25e2a1b936ea
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\records\intake.post | 924b53cfcaadce5190e3e5508d9fc4b54ab6396a3e40ad03b87d0d06a5cee41d
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\index10.py | 242f0ecd16412a5dd5e3ae18aba413283dbb495d6913cb93b6f610b6ba4432a6
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\hand_delta10.py | e4178bf12fb78a0845f77813d16f7ea1f016b62f7876b5ff99cfa6b7e9b48091
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\hand.plan | 62d5413b200458ad4a162d49454f91613261eab9bfd88d573078c3dace9be3f5
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\records\hand.pre | 2ea0da0c367be232d7c31f6319af380c73cf4ba39c7bacfba548832da74f30e2
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\records\hand.post | fc2cfcea7bd9f8dc98ceadecfe4041a91a16e62d402b67f62c52559ca5f44492
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\preparation.note | 81898e2a78f50f3cbda56fe669bbf1148f9131e672f6dd2515881f273f642f10
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\records\tool_turn.tsv | 9f804385c4985d0888f73fde3072e6d7dda977b660e7f100f14aae5839504bf5
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\audit10.py | f1c94486fb8b2e04f4af0f0d10f454fcf57a07b4677924b399dc1e3a30f482f2
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\audit10.plan | 9bd370b5cc01d13fd261295cb9d832d4f4d2e4dab91845894e3ae724790c41f7
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\records\audit.pre | 41abeb162e2107fbdeb75cea02b4af6f73af1cc0948c0d2b27b99b3b9e855ea6
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\records\audit.post | 000f8563bc9f93d1a418d362201f046c85be6bd29dc474696dca619b265a1cdc
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\index10.py | 94 | contains "def match(windows, menus, original_u32):"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\index10.py | 131 | contains "def compare(reference, proposed):"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\index10.py | 127 | contains "Match(i, w.name, n1, n1b, pos, row)"
C24 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\index10.py | 121 | contains "if not w.final or w.L < 32:"
C25 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\index10.py | 89 | contains "i*w.L + q for i in range(31) for q in range(32)"
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\index10.py | 90 | contains "pooled = tuple(range(992))"
C27 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\check_pos.py | 25 | contains "for i, o in enumerate(near, 1) for q in range(len(far))"
C28 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\check_pos.py | 26 | contains "for q in range(len(near) * len(far))"
C29 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\index10.py | 77 | contains "all(type(k) is tuple"
C30 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\index10.py | 80 | contains "_need(_equal(keys, w.common), code)"
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\index10.py | 107 | contains "pointers[row.window] = (pos, row)"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w10_index28\index10.py | 125 | contains "_need(_equal(w.original, row)"
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 12 | contains "复用原 U32 行及其原区间"
```
