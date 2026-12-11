# 检查脚本修订 02：`tests/test_cl739_supp08.py`（e1a76899…）→ `tests/test_cl739_supp08_r2.py`

在修订文件写出之前写。第一次运行的输出原样保留：`records/local_tests_supp08_run1.out`（33 项：31 通过，1 失败，1 报错）。

## 原因（两处都是检查本身写错）

1. `P28Injections.test_five_failures_and_oom` 在第一种注入（load）上失败：`05_diff = ['CONFIG.json', 'MANIFEST.json']`。注入运行的 `CONFIG.json` 按设计记下 `test_inject: "s07:load"`（v1.2 起就记这个参数），参照运行没有注入，所以这两个文件不可能逐字节相同；`MANIFEST.json` 只因 `CONFIG.json` 的摘要不同而不同。检查把“记下了注入参数”判成“05 输出被改”。断言写在循环里，其余五种注入没有跑到。
2. `tests.test_cl739_r2.P01DerivedEntry.test_real_format_runs_unmarked_and_nothing_derived_on_disk` 报错：我在新测试文件里按名字导入了 `P01DerivedEntry`，unittest 因此把 r2 的原类也收进来跑；它用的解锁没有 r4 的新键 `addendum07_sha256`，r4 按设计拒绝。同一组测试以带新键的解锁在 `P31Addendum07`（子类）里跑过并通过。

## 改法与比较范围（比较项一项不减，预期值的含义不变）

- 第 1 处：05 输出的比较改成**精确刻画**差异：除 `CONFIG.json` 与 `MANIFEST.json` 外的每个文件逐字节相同（不变）；`CONFIG.json` 解析后去掉 `test_inject` 一键与参照相同，且该键的值恰为本次注入；`MANIFEST.json` 解析后除 `CONFIG.json` 一行外与参照相同。任何别的差异都判失败。六种注入（含 oom）都在循环里先收集结果、最后一起断言，每种都打印 `CHECK`。
- 第 2 处：改为导入模块（`from tests import test_cl739_r2 as T2`）并以 `T2.P01DerivedEntry` 作父类，原类不再出现在本模块的名字空间里，因此不被重复收集。其余检查（P27、P29–P32）原样复制。
- 新文件的 SHA 与本文件的 SHA 记在新文件 `records/acceptance_plan_digest_r7.txt`，在第二次运行前记下；只重跑一次。
