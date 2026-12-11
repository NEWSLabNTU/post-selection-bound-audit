# CL788 补充 07 入口更正

Tier 1 - 出错会影响本机无标签统计，保留输出后可重算。
Action: none
写于 2026-11-30 18:27（台北时间）。沿用原验收计划。[C01][C02]

首次 31 槽运行在读第一窗的入口异常退出，原因是调用时省略了 `max_slots` 参数。原始输出和旧入口保留。新入口在这一行传入参数，度量函数与原比较项继续采用首版。[C03][C04][C05][C06]

修正后的 `check_rank_rates_s07_r2.py` 增加入口调用的替身核对。正确用例传入 `max_slots`，省略这个参数的旧调用会失败。依次重新执行替身、31 槽回归，回归逐字段一致后执行 AutoBot。[C07][C01]

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_SUPP07_AUTOBOT_BOUNDARY_20261130.md | d91bc4e0a84940a33c2ec702a59d4a1aba51d8a95b1d10dde5043d63652edf55
C02 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
C03 | output | cl788_wayformer_ledger_stage_b/records/S07_WAYFORMER_FULL_RAW.txt | regex ^TypeError: read_window\(\) missing 1 required positional argument: 'max_slots'$ | exactly 1
C04 | sha | cl788_wayformer_ledger_stage_b/code/rank_rates_s07.py | 28a4abd4fd006e82e5b1d11a96412c4e6fcb4e36837347d946a94caaad373a45
C05 | exec | cl788_wayformer_ledger_stage_b/code/rank_rates_s07_r2.py | 601799763ef02a3971f5991b71d3cddda3683cc968768d7bf326afe2efabb7a2
C06 | line | cl788_wayformer_ledger_stage_b/code/rank_rates_s07_r2.py | 404 | contains "window = read_window(archive, row, max_slots)"
C07 | exec | cl788_wayformer_ledger_stage_b/records/check_rank_rates_s07_r2.py | 85f3989bf3e212dca55916420644dee9943450f80252414becacaa05fca71941
```
