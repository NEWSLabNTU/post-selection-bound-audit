# 验收计划补充 02（承补充 01 r2 004b887c…）

写于 2026-12-23 01:31，科研（11）。在 r3 工具第一次运行之前记下本件摘要。

第一次反例总跑（tools\run_checks_r2_run01.txt）发现两处自己工具的缺陷：

1. 总跑脚本读子进程输出时没去掉 Windows 回车，七个例子全判“不符”。修法：先去掉回车再分行。
2. 真缺陷：neg_r2_dense 把一行带 DenseTNT 数值的文字塞进 D4 块里，R1 报“无法解析”，R2 却通过。原因是 R2 只扫能解析的材料行。修法：R2 逐行扫整包，只有已核为原件某行、且在允许表里的行才放过。

行、期望值和允许表都不变。

- 核查 `exec\tools\check_package_r3.py` ca195651226e0b2a2b3258e5a24521edb7c9414c7118b32fcbdde7c48c2afbe7
- 反例与总跑 `exec\tools\run_checks_r3.py` 767298bb735e5cee6c751dbc278da1c997bad6908298fd838931ea2c42f58742，反例放 `exec\neg_r3\`
