# 验收计划补充三：241 上带先封的整链 r08（科研（11），2026-12-24）

接补充二 ACCEPTANCE_PLAN_T1_R5_20261224_supp02.md（66fdb032…）。依据不变：补充三 SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md（43ab8a21…）第二节；负责人 12-24 的裁定 ORDER_OWNER_R07_NOW_20261224.md；先封的性质照 SUPP02（ed9732bc…）第二节。本补充写在 r08 送到 241 之前，也写在 acc_t1s8.py 第一次在 241 上运行之前。

## 为什么有 r08

r07 跑完（rc 0），但三颗的先封都被我自己的 seal36 拒掉：日志是 “seal ValueError | truth coordinates or per-frame errors in an item”（seal_why_01_call01.txt），挡下它的只有每行的 `slots`（每颗 105 个窗口）和 `outside`（每颗 33 个窗口）恰好 30 个元素的整数列表（seal_diag_01_call01.txt）。这两个是不带标签的名册给出的物体编号，读本要求每个都是 int，不是坐标，也不是误差。r07 的验收：E1、E4 不过（没有先封件），E2、E3、E5、E6 通过（run_acc_t1s7_01_call01.txt）。正式产出没受影响，E2 六个文件与 r03 逐字节相同，这正是 SUPP02 第二节第二条在 241 上的实证。

这是我自己的工具出错，照补充三“自己修、换新编号再起”：seal37 只放宽这一处，`slots`、`outside` 两个字段的每个元素都是整数（int 或 numpy 整数，不含布尔）时放过，字段里出现别的东西仍按原规则查，其余字段和其余检查一字不改。读本一个字节也没改。

## 被检对象与程序

- 241 上 r08 的根目录 /home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r08；若 r08 按规停下，就是 S5 三路都退出后自动起的 r09。对照仍是 r03。
- 套件 kit05：t1.tgz ae411dcf…，FILES.json ad788ba1…（build_t1kit_05.py 7a1dfd43…）。与 kit04 只差三件：entry37.py 280a2cce…（替 entry36）、seal37.py c96bcfd6…（替 seal36）、t1_run.py r7 f7dc4997…（替 r6 d0ec7336…）。生成脚本 mk_seal37.py 53a32daa…、mk_entry37.py 9c70561f…、mk_host241d.py 1b96ea21…，每处替换都断言恰好一次。
- 起跑与守候：run_t1s8_01.sh b1ce980b…（内含 sup_t1s8_01.sh e9ee86ad…），由 build_t1s8_01.py 16c8226b… 从 run_t1s8.template.sh fedc5e52…、sup_t1s8.template.sh 20535e7a… 生成；这两个模板由 mk_t1s8_templates.py 702bf15d… 从 r07 的 run_t1s7.template.sh aa0166b2…、sup_t1s7.template.sh 74c6caa9… 生成，只改目录名、号数和套件。守候规则照负责人 12-24 的裁定原样（S5 仍在跑，所以量 S5）：起跑前量 10 分钟作底；起跑后第 10 分钟起，每 20 分钟量一次 10 分钟平均；连续两次低于底的 0.70 倍，就停我自己这一份，S5 三路退出后再起 r09。核避开 0、1、3 和 MTR 正在用的，凑不出 8 个就每 10 分钟再试。这次不另送只读试跑：守候逻辑与 r07 相同，r07 已在 241 上走完全程。
- 检查脚本：acc_t1s8.py afb5ff26…（由 mk_acc_t1s8.py d7a5cf3f… 从 acc_t1s7.py 155b4d80… 生成：E1–E6 一字不改，加 E7）；发送模板 run_acc_t1s8.template.sh d2e1e601…；生成脚本 build_acc_t1s8.py d99b7628…；导出程序 ndpx3.py 0a90b843…（原样）。

## 各行

E1–E6 与补充二相同（性质、来源、必须通过与必须不通过的情形都不变），被检对象换成 r08。新增一行：

| 行 | 性质 | 护住什么 | 检查与期望值的来源 | 必须通过的情形 | 必须不通过的单项违例 |
|---|---|---|---|---|---|
| E7 | 先封件里没有真值坐标、没有逐帧误差 | SUPP02 第二节第三条：“文件里出现坐标，验收不过”；seal37 改的正是这道检查，所以在 241 的真实先封件上另行查一遍 | 不导入 seal37，另写一遍：每颗 early_seal 下的 actions.jsonl 逐行、seed.json、components.npz 的数组形状；不许有真值类键名；不许有恰好 30 个元素且全是数或全是列表的列表，例外只有一行最上层的 `slots`、`outside` 且每个元素都是 int；数组不许有长 30 的轴。只打印行数、命中数和命中的键路径，不打印任何值 | r08 的真实先封件 | 在第一颗第一行的副本上：`slots` 换成 30 个浮点数；`outside` 掺一个浮点数；加一个 30 对数的字段；加一个形如 (30, 6, 2) 的字段；加键 `gt`；另在数组清单里加一个 (4, 30)。任一被放过，本行即 FAIL |

## 本机已经跑过的（都不算验收）

- seal37 的性质测试 test_seal37_01.py 2d011314…（mk_test_seal37.py b1d4e8e7…）在本机走查 r13q（walk_t1_r13q.py 947265d9…，mk_walk_r13q.py 6ad22090…，自造数据）上：好情形 test_seal37_good01.txt 0efd709d… 全过，包括新加的 S7（seal36 对 30 个整数编号照样拒，重现 r07；seal37 放过；浮点、数对、掺浮点、别的字段 30 个数、键 gt 都拒）；坏情形 test_seal37_fault01.txt b2bc7204… 全过（注入失败只记缺口，主产出与不封的 r11q 逐字节相同）。走查本身 walk_r13q_good01.txt 9b8f2e12…、walk_r13q_fault01.txt 79a54694… 都是 RESULT: PASS。
- acc_t1s8.py 在两套本机假目录上（mk_acc_fake_02.py c8c235a8…，先封件取自 r13q）：普通一套 acc8_smoke_plain_01.txt a473c3c9…，E7 三颗零命中、六个必须不通过的情形都被拦下；r07 形状一套 acc8_smoke_r07like_01.txt 00515a6b…，第一颗每行 `slots` 是 30 个整数时零命中，第二颗一行多一个 30 个浮点数的字段时命中，E7 不过。E4 在本机照旧不过（导出程序只在 241 上能过主机检查）；r07 形状那套的 E1 不过，是因为我改了先封件的内容，属预期。

## 未列出但要防的（我的工具，不阻断）

- E6 与守候判读照补充二。
- 若 actions.jsonl 与 r03 不同：先查清来源再报，比对办法不改。
- 峰值要重报（补充三：先封会在内存里复制逐窗口内容）。r07 的 maxrss 是 16,586,728 KiB，但那次三颗的先封都在写出之前被拒，所以写出这一步占的内存只有 r08 能量到。
