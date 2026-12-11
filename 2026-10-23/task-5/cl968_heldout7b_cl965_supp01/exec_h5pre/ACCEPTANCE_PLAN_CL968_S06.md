# 补充 06 验收计划（CL968 前提；首跑前定稿）

依据：补充 06（d3b062fb）第 2 节 P1、P2、P3。本计划写在任何 s06 脚本运行之前；验收首跑顺序：本地正式演练 rehearse_s06_wsl.sh（标签 f1），然后 243 第 15 轮。本文件摘要记下之后，下表脚本若再改，用新文件名并另写计划。为与补充 05 的同名性质区分，脚本输出里写作 S06-P1、S06-P2、S06-P3；s05_compare.py 自带的 `P3 VERDICT` 是补充 05 的比较对照，本件只作信息。

脚本（均在 exec_h5pre\scripts，除另注）：

- JOB = s06_job.sh，fa669d8a78ec8118288d24b7e1434ef38afa46caae5d7fdd6f8c7b6515bd2d99
- SNAP = s06_treesnap.py，d6de24e771e46e9aca5f74cb41edfb9f1dc497bfc2996a555187cbd4bbfc9b12
- TCMP = s06_treecmp.py，f443989a759cd7fa71cc559f1ce4b974f0ff03b3ffe2d069dca2500534c5d46f
- PCHK = s06_pcheck.py，0153ae126a290c6bbb4cc7c192d21581c51c3020367775a3cf15d499b1ffa17d
- 沿用补充 05 已在 243 的文件（由发送脚本核摘要后才启动）：DR = s05_drive.py 36d05ea4…，CMP = s05_compare.py 59bca7f3…，K1 = s05_p1_check.py 077b7c6c…，成员表 a9eb7c32…，锚点表 78c9cf9c…；诊断 s05_bytediag.py 027577b6… 随本轮发送
- 发送脚本 r15_243_launch.sh 24dae93deda301996e336871524f6b050c057f74acb92ef5ff8c593c02fe2b0f，由 make_r15_script.py（bbe97d76…）以 r15_243_launch.sh.in（482ad0a4…）与 r15_fixed_sums.txt（805be734…）生成，生成记录 records\make_r15_01.txt
- 本地演练 REH = rehearse_s06_wsl.sh，11fada4333d6fcd873d2086686f8d28275a4f2cc07b6f94a49fbacef59847dae；替身目录 rehearse_s06_inputs\（适配器 1e194667… 标明 STAND-IN：首行打开一个地图文件保持 3 秒；对象字典的键序随字符串哈希种子变化；入口为第 8 轮原文重建的副本 550cc8e0）

|性质、出处|检查脚本|期望值及其来源|应通过情形|单字段反例（应失败）|
|---|---|---|---|---|
|S06-P1 两遍都用种子 0（补充 06 §2 P1）|JOB 第 5 步在每遍转换进程存活时抓取 /proc/<pid>/environ；PCHK 判定|两遍的环境里都恰有一行 `PYTHONHASHSEED=0`；0 来自补充 06 第 1 节第 2 条|243 真跑与 REH 情形 A：两遍各一行 `PYTHONHASHSEED=0`，`S06-P1 VERDICT: PASS`|REH 情形 B：第二遍不设种子，抓到的环境里没有该行，`S06-P1 VERDICT: FAIL`|
|S06-P2 地图来自副本（补充 06 §2 P2）|JOB 第 5 步在进程存活时读 cmdline 里的 `--map-root` 并 `readlink -f`，同时每 1 秒查一次进程打开的文件；PCHK 判定|两遍解析后的地图根都在 `cl968_rehearsal/maps/` 之下、不在共用地图树之下，且没看到共用树下的打开文件；出处补充 06 第 1 节第 2 条。看到副本下打开文件的个数只报告，不作条件|243 真跑与 REH 情形 A：`S06-P2 VERDICT: PASS`|REH 情形 C：第二遍 `--map-root` 指向共用地图树，`S06-P2 VERDICT: FAIL`|
|S06-P3 复制没有改源（补充 06 §2 P3）|SNAP（各层目录的修改与变更时间、各文件大小、时间与 sha256）+ TCMP same|复制前快照 S0 与复制后快照 S1 逐行相同；期望来自性质原文|243 真跑与 REH 情形 A：`S06-P3 VERDICT: PASS`，不过则作业停下、不转换|REH 情形 D：两次快照之间把源树一个子目录的时间改掉，`S06-P3 VERDICT: FAIL`|
|X1 未列性质：写入不出 cl968_rehearsal（防的损失：再次改动共用地图或 dev 场景；补充 06 第 1 节第 4 条要求照补充 05 执行）|DR 的写入守卫 + JOB 第 6 步：共用地图树 S2 对 S0、dev 场景目录 D1 对 D0（各层时间）逐行比较，及压缩包、代码目录、HOME 缓存目录的较新条目计数|守卫拒绝 0 次；`X1-MAP VERDICT: PASS`、`X1-DEV VERDICT: PASS`；较新条目 0（出处补充 06 第 3 节第 1 条）|243 真跑与 REH 情形 A|REH 情形 D 的同一比较器对改过时间的树判 FAIL（同一 TCMP same 路径）|
|X2 未列性质：副本逐文件与源相同（防的损失：用了缺文件或坏文件的地图，字段差异被误归因；补充 06 第 1 节第 1 条要求逐文件核对）|SNAP --sha + TCMP copy|源与副本的目录、文件、链接集合相同，每个文件大小与 sha256 相同；`COPY VERDICT: PASS`，不过则作业停下|243 真跑与 REH 情形 A|REH 情形 E：副本里一个文件改一个字节，`COPY VERDICT: FAIL`|

说明：A 对 B 是否逐字节相同、A 对 dev 与对补充 05 产物的字段比较，是补充 06 要的结果，不是验收性质；不同时照实报告，并用第 13 轮诊断说明差在哪里，不再改参数。发送路径另有演练情形 F（真实发送脚本：全部摘要核对通过并启动，作业在前置检查处停下，因替身 dbroot 没有真实成员）、G（同一根重跑被拒，退出 4）、H（改一个期望摘要则不启动，退出 5），属于执行方自己的工具检查。
