"""CL1179 approval, before hand-over: the owner asked at 12:31 for what this check shows and does not show. Adds section 4 and its claims; nothing approved is changed."""
import hashlib, re, sys
from pathlib import Path
p = Path(sys.argv[1]); t = p.read_text(encoding='utf-8')
section = '''## 4 这次核对证明了什么，没证明什么

负责人问：邻居截断会不会就是 NDPNet 不能逐位复现的来源，118 和 243 还能不能直接比 [N01]。

**证明了：**

- 118 卡上的权重、输入和算术是对的。处理器那边换了一段独立写的搜索程序，三颗和卡的最大差都不到 1e-4 m [C20]；换成别的种子就判没过 [C12]。
- 在这 66 条上，卡的取法就是按序号取前 300 个 [C20]。

**这次核对没证明，但已有别的数据回答：同一张卡上，截断不是不能逐位复现的来源。**

- 取错一批邻居时，碰上限的 14 条每一条都差 1e-4 m 以上，多数超过 1e-3 m，三颗都一样 [C21]。
- 118 同一张卡跑两遍，三颗各 5,858 窗，没有一窗超过 1e-3 m，最大差 2.2e-5 到 2.6e-5 m；同时没有一行逐位相同 [C22]。取的邻居如果会变，碰上限的窗就该出现上面那种大差。每一行都有小差，更像并行累加的次序不同 [N01]。这是推断：开发集里有多少窗碰上限还没数过 [N01]。

**没证明：**

1. **118 和 243 可以直接比。** 这次没有碰 243。等 243 的重复前向出来才能说 [N01]。
2. **别的片也对。** 找原因和验参照用的是同一批 66 条 [C18]。
3. **300 这个上限对模型合不合适。** 这是模型本身的设定，只披露，不改 [N01]。

所以补两项，都只用处理器、不读标签、不挡续跑 [N01]：

| 补什么 | 怎么做 | 怎么读 | 什么时候要 |
|---|---|---|---|
| 数开发集里碰上限的窗 | 5,858 窗只做地图那一处搜索，数命中超过 300 的窗。只用 A 那次已放行的只读输入 | 把 118 两遍之间、118 对 243、243 对它自己正式账本这三组差，按“碰上限”和“没碰”分开列。两边取的邻居不同，大差只会出在碰上限的窗；只是累加次序不同，两类窗都在 1e-5 m 上下 | 随 243 的交付 |
| 换一片没见过的 | 100 片按名字排序的最后一片，取前 66 条，三颗，用 `cpu_reference.py` 的取法，对全量里卡上的同一批 | 门限照旧：至少 64 条首选相同，至少 63 条在 1 cm 以内 [C08] | 三张 NDPNet 表绑定之前 |

第二项没过就停下报我，三张 NDPNet 表先不绑定 [N01]。

'''
claims = '''C20 | output | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\cl1148_diag_07 | regex ^CPU with the first ones in index order against the card \\d+ largest difference m [48]\\.\\d+e-05 over 1e-4 0 over 1e-2 0 same first choice 66 of 66 | exactly 3
C21 | output | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\cl1148_diag_05 | regex ^ndpnet \\d+ all modes, 30 frames, m: .* records over 1e-4 14 over 1e-3 1[34] over 1e-2 1[02] | exactly 3
C22 | output | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1147_118_abd\\outputs\\NUMBERS_ABD_01.txt | regex ^A \\d+ rows 5858 bitwise_equal 0 first_choice_differs 0 windows_over_1e-5 9\\d windows_over_1e-3 0 max_xy_m 2\\.\\d+e-05 | exactly 3
C23 | sha | T5\\cl1161_approval_118_abd_waiter_by_sha\\APPROVAL_CL1161_118_ABD_WAITER_BY_SHA.md | 46ff11a02d863db0262d798c8062716543e03b99ac0f5cb88f326e031213e4b8
'''
pairs = [
    ('**停下来报的：** 续跑脚本拒绝', section + '**停下来报的：** 续跑脚本拒绝'),
    ('只用 A 那次已放行的只读输入 |', '只用 A 那次已放行的只读输入 [C23] |'),
    ('N01 | nocode | 统筹的决定', claims + 'N01 | nocode | 统筹的决定'),
    ('READ   | pc  | T5\\cl635_skills_release_active', 'READ   | pc  | T5\\cl1161_approval_118_abd_waiter_by_sha\nREAD   | pc  | T5\\cl635_skills_release_active'),
]
for a, b in pairs:
    n = t.count(a); print('found', n, 'expected 1')
    if n != 1: sys.exit(1)
    t = t.replace(a, b)
t, n = re.subn(r'写于 2026-12-14 \d\d:\d\d，', '写于 {{NOW}}，', t); print('time', n, 'expected 1')
if n != 1: sys.exit(1)
p.write_bytes(t.encode('utf-8')); print(hashlib.sha256(p.read_bytes()).hexdigest())
