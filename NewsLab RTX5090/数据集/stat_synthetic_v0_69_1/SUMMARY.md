# CL v0.69.1 r2 合成验证汇总

调度状态：COMPLETED。
已验证完成 20 / 20 格。

20 格共享随机数结构，不是独立实验重复。

| 情景 | 0.0 | 0.005 | 0.01 | 0.02 |
|---|---|---|---|---|
| iid_normal | 0.0305 ± 0.0038451105315712316; usable=2000/2000; FPR=0.0305 | 0.0305 ± 0.0038451105315712316; usable=2000/2000 | 0.0305 ± 0.0038451105315712316; usable=2000/2000 | 0.0305 ± 0.0038451105315712316; usable=2000/2000 |
| iid_heavy_tail | 0.023 ± 0.003351939736928455; usable=2000/2000; FPR=0.023 | 0.023 ± 0.003351939736928455; usable=2000/2000 | 0.023 ± 0.003351939736928455; usable=2000/2000 | 0.023 ± 0.003351939736928455; usable=2000/2000 |
| skew_shared_j0 | 0.034 ± 0.0040524066923249445; usable=2000/2000; FPR=0.034 | 0.034 ± 0.0040524066923249445; usable=2000/2000 | 0.034 ± 0.0040524066923249445; usable=2000/2000 | 0.034 ± 0.0040524066923249445; usable=2000/2000 |
| sparse_swap | 0.0375 ± 0.004248161366991607; usable=2000/2000; FPR=0.0375 | 0.0375 ± 0.004248161366991607; usable=2000/2000 | 0.0375 ± 0.004248161366991607; usable=2000/2000 | 0.0375 ± 0.004248161366991607; usable=2000/2000 |
| vehicle_date_dependence | 0.512 ± 0.011177119485806708; usable=2000/2000; FPR=0.512 | 0.512 ± 0.011177119485806708; usable=2000/2000 | 0.512 ± 0.011177119485806708; usable=2000/2000 | 0.512 ± 0.011177119485806708; usable=2000/2000 |

## G1 / V1

G1：满足；FPR=0.0305，all_four_usable=2000，界限=0.0646201915。
V1 iid_heavy_tail × 0.0：满足；非覆盖率=0.023，界限=0.0646201915。
V1 skew_shared_j0 × 0.0：满足；非覆盖率=0.034，界限=0.0646201915。
V1 sparse_swap × 0.0：满足；非覆盖率=0.0375，界限=0.0646201915。

vehicle_date_dependence 及非零效应只报告数字，不设新增阈值。

## 原 JSON 顶层 release 字段（仅抄录）

- iid_normal__effect_0.0: true
- iid_normal__effect_0.005: null
- iid_normal__effect_0.01: null
- iid_normal__effect_0.02: null
- iid_heavy_tail__effect_0.0: null
- iid_heavy_tail__effect_0.005: null
- iid_heavy_tail__effect_0.01: null
- iid_heavy_tail__effect_0.02: null
- skew_shared_j0__effect_0.0: null
- skew_shared_j0__effect_0.005: null
- skew_shared_j0__effect_0.01: null
- skew_shared_j0__effect_0.02: null
- sparse_swap__effect_0.0: null
- sparse_swap__effect_0.005: null
- sparse_swap__effect_0.01: null
- sparse_swap__effect_0.02: null
- vehicle_date_dependence__effect_0.0: null
- vehicle_date_dependence__effect_0.005: null
- vehicle_date_dependence__effect_0.01: null
- vehicle_date_dependence__effect_0.02: null

## 基线复现

REPRODUCED
在此次绑定输入、代码和运行条件下，基线的登记统计输出得到复现。
历史基线保留，不与新基线合并为 4,000 次重复。
