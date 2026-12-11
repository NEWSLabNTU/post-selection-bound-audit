# 检查脚本修订 01：`tests/test_cl739.py`（575716cc…）→ `tests/test_cl739_r2.py`

写于 2026-11-28 21:28（+08:00，按 21:23 记计划、21:31 记 r2 摘要之间的时钟），在修订文件写出之前。第一次运行的输出原样保留：`records/local_tests_run1.out`。

## 原因（三处都是检查本身写错，不是被测代码的行为）

1. `P04FamilyTwo.test_window_bijection_and_shared_over_systems` 失败（`observed=False`）。这一项用 P_del 植入（`plant('del', 4)`）构造派生表，再用 `shared_mapping_ok` 检查。该函数要求删除表的**全部三个指标**等于纯置换，而 P_del 植入按条文（05 §2 第 3 项“删除为背景 + a_del·f_del”）加在删除表的 Top-1 上，所以 Top-1 理应不等于纯置换。检查把正确行为判成错。
2. `P05PlantGateSign.test_gate_variants_fail` 失败。夹具的门列只取 0–4 五个整数值，90% 分位数恰好等于最大值 4，严格大于它的窗口为 0；在这组数上 `higher`、`nearest` 与第 7 型给出同一分位数，“换算法必须失败”的情形在这组数上无法区分。也就是说，这个反例本身没有设计成能失败。
3. `P12Seeds.test_streams_independent_of_policy_system_level_form` 报错：同一夹具上门开 0 个窗口，A(f_g) = 0，派生入口按条文拒绝稀疏阶梯（`LadderNotRun`）——这是被测代码的正确行为；检查选了一个在该夹具上不存在的组。

## 改法与比较范围（比较项一项不减，预期值的含义不变）

- 夹具 `make_fixture_739`：门列改取 0–19 的整数（仍有并列），使门开的窗口数 > 0、分位数处有并列；其余不变。全部检查在新夹具上重跑。
- 第 1 处：`shared_mapping_ok` 增加植入参数：被植入的那张表的 Top-1 必须等于“置换背景 + a·面”，另两个指标与另一张表的全部指标必须等于纯置换。原来查的每一项都还在，且多查一项（植入表 Top-1 的精确值）。P03 的同一检查也改用新函数（G_direct 植入，结论不变）。
- 第 2 处：门的算法检查改在构造的数上做，并保留夹具上的检查：(a) 数 1, 2, …, 8, 9, 9, 9（第 7 型 q = 9）：“严格大于”开 0 个、“大于等于”开 3 个，必须不同；(b) 数 0, 1, …, 9（第 7 型 q = 8.1）：numpy `higher` 给 9、`lower` 给 8，与 8.1 不同，且按 `higher` 开门的个数（0）不同于第 7 型（1）。被测函数是新抽出的 `planted.gate_of`（Surfaces 改为调用它，行为不变）。夹具上：门与 numpy `linear` 相同、开门数 > 0、并列 > 0。
- 第 3 处：不改，新夹具上稀疏阶梯有效，原检查照原样运行。
- 另：没有改动其他检查。

新文件的 SHA 与本文件的 SHA 写在新文件 `records/acceptance_plan_digest_r2.txt`，在第二次运行前记下；原 `acceptance_plan_digest.txt` 不改。

## 附：同一新文件里加了 P17（CL739 r2 补充 01）

补充 01 在 21:29 前后收到（文件写于 21:26），要求加一条性质；`test_cl739_r2.py` 尚未运行，P17 直接写进它，计划另见 `ACCEPTANCE_PLAN_CL739_SUPP01.md`。
