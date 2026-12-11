# CL788 补充 05 r2 · r6 范围验收计划

Tier 1 - r6 范围错误会把错误的种子或缓存引入下一轮放行。用本机替身核对入口变更。
Action: none

基线为既有 r5，交回 r6 差异。全量分支接受三颗登记种子和通过输入验收的冻结全量缓存。前向、装批、科学数值门及原回执写入沿用 r5 [C01][C02][C03][C04]。

| 性质 | 脚本与判据 | 通过例 | 单处变化拒绝例 |
| --- | --- | --- | --- |
| 三颗和全量身份 [C01][C03][C04][C05] | `test_full_scope_r6.py` 核受理的三个种子、冻结清单绑定、2,915 窗的匹配验收以及第三颗的末轮回执入口。 | 全部三个登记的种子准备好绑定输入。 | 只改成种子 20261009，或单独缺一个窗，或单独去掉第三颗末轮绑定。 |
| 控制窗口范围和排序 [C02][C04][C05] | `r6_scope.py` 延用已登记的 `SPEED_WINDOWS.json` 逐项顺序，为全量控制选择同一组窗，四窗演练保留四窗签名和原先后。 | 全量按绑定列表，四窗按已签字名单原序。 | 对调四窗原名单的顺序。 |
| 差异只在入场范围 [C01][C02][C03][C04] | `make_r6_scope.py` 先验 r5 清单逐项字节，生成新入口、账本入口、范围协助与 diff，保留 R5 的数值检查与写入。 | r5 绑定通过，旧核心代码 SHA-256 一致。 | 只改原 `run_stage_b_r5.py` 的一个字节。 |

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_SUPPLEMENT_05_CL788_AFTER_R5_r2.md | dbcb70cf19223d0122949c58675f860a911fd3850322ac80be02256bb098bf4c
C02 | sha | cl788_wayformer_ledger_stage_b/code/run_stage_b_r5.py | 7b94d4234be7c28157375127fd7cfdd572abbfa7cbdbc5a1351979d6d2fca902
C03 | sha | cl788_wayformer_ledger_stage_b/records/make_r6_scope.py | 9df5828544fdfb4d815bded71611c82a05eccccae7b6cac784d374b404b05e34
C04 | sha | cl788_wayformer_ledger_stage_b/code/r6_scope.py | f72a9229877913fbf15e6ec65cd66740110c74029c1c4df5d38ffce49071a5f7
C05 | sha | cl788_wayformer_ledger_stage_b/code/test_full_scope_r6.py | 7eb654d542b6db42dcc07776257793aeaa331fc7f28a7afd4eb547293b04b765
```
