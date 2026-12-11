# 补充 07 验收计划（CL968 前提；首跑前定稿）

依据：补充 07（b8f7c116）第 2 节 P1、P2、P3。本计划写在两次本地开发演练之后（dev1、dev2，用的是脚本草稿，记录 `records\rehearse_s07_wsl_dev1.txt`、`_dev2.txt`），在正式演练 f1 与 241 第 20 轮之前。验收首跑顺序：本地正式演练 `rehearse_s07_wsl_r2.sh`（标签 f1），然后 241 第 20 轮。本文件摘要记下之后，下表脚本若再改，用新文件名并另写计划。

时间估计（补充 07 第 0 节，开工前）：从 20:15 读补充起，到交付约 2 至 2.5 小时，低于 5 小时。依据：CL133 在 241 上建 2,915 个场景用了 21 min 16 s（REPORT_CL133 第 52 行），按比例 55 个场景约 24 s；241 现负载 22.8，共 24 核（`records\r18_241_console.txt`），按慢几倍算也在几分钟内；拉取 223,945,687 B（`records\r19_243_console.txt`）在局域网内是分钟级；比较前对 23,043,800,111 B 的 dev H5 算一次 sha256，按 1 GB/s 量级估几分钟；其余是报告与提交检查。

脚本（均在 exec_h5pre\scripts，除另注）：

- JOB = s07_job.sh，88b93ab0d9418e9c24666e4a632084e563b0df839eb1616f5da2e3fa57a6e24a
- CMP = s07_compare.py，a4c28e8bea1ffe17c39cf2e3355f53aac9412b78bb5304166fcb8abd2aba7e0a（在其中按摘要 25cea6d8 核对并载入 241 上 CL133 的 cl133_compare.py）
- K1 = s07_p1check.py，931e1099475c72efa5cb195f3058500e1cc9aa21818e46691c03600c9f09cb9f
- K2 = s07_p2check.py，109ec956ad33dcd5002c720ce51856bac1e676f9d81c23429c9d5c7c715bada7
- SNAP = s06_treesnap.py d6de24e7…，TCMP = s06_treecmp.py f443989a…（补充 06 沿用，未改）
- 输入（exec_h5pre\s07_inputs，由 make_s07_inputs.py ed434275… 生成，记录 `records\make_s07_inputs_01.txt`）：s07_rows.json 179a5858…（dev2915.cbound.json 7ac982fa 中与补充 05 的 55 行相同的行，原样），manifest_s07.json f008007e…，s07_pull_sums.txt a55f7270…（243 源端摘要，第 19 轮），plan_s07.json 110eb73e…（CL133 计划 d64482cc 只改 6 个键）；scripts\s07_cl133_sums.txt 25e1c42a…（第 18 轮读到的 13 个 CL133 文件摘要）
- 发送脚本 r20_241_launch.sh 9782ebf3ddcdd8a8bf8e38466ff67b254a4b66269f2c32f0c3c5884c1473cae7，由 make_r20_script.py（2ca71f77…）以 r20_241_launch.sh.in（1a9825fc…）生成，记录 `records\make_r20_01.txt`
- 本地演练 REH = rehearse_s07_wsl_r2.sh，d42e45bf5f3296899106b33742006fae461316666f0db81afb8c6bf6efd434ba；替身目录 rehearse_s07_inputs\：standin_driver.py d1f869bb…（STAND-IN：代替 run_cl133_b1.py，同样的命令行与输出文件，记录是合成的，不导入写入器），build_fixture.py 40e3882e…（合成场景、合成 dev H5、合成清单；记录身份是合成的十六进制串）

|性质、出处|检查脚本|期望值及其来源|应通过情形|单字段反例（应失败）|
|---|---|---|---|---|
|P1 只建这 55 个锚点（补充 07 §2 P1）|K1：读新 H5 每组自带的 scenario_id、center_objects_id 数据集，取中心为 ego 的组；与 provenance 交叉核对|ego 键集合无重复，且等于由清单导出的 55 个键（start_token, ego）；清单来自补充 07 第 1 节第 3 条（dev2915.cbound.json 取这 55 行）。场景 metadata.sdc_id 为 ego 的个数作前提行打印|241 真跑与 REH R1：`P1 VERDICT: PASS`|REH：清单多放一行（第 56 行的 start_token 没有场景），`P1 VERDICT: FAIL`|
|P2 写入器是绑定的那份（补充 07 §2 P2）|JOB 在构建前后各对 `/home/thsxw/cl133/code/base_dataset_provenance_cl133.py` 取摘要与 inode、大小、修改时间；K2 读构建回执里构建进程导入后记下的 `modules['unitraj.datasets.base_dataset']`（模块对象的 __file__），并对该路径现算摘要|回执路径等于构建前快照路径与计划路径；该文件现算摘要、前后快照摘要都等于 651d3030…（补充 07 第 1 节第 3 条；全值见 REPORT_CL133 第 35 行）；前后 inode、大小、时间不变；回执 BUILT|241 真跑与 REH R1：`P2 VERDICT: PASS`|REH：回执改指另一份副本（多一行，字节不同）与另一路径（字节相同），两种都 `P2 VERDICT: FAIL`|
|P3 比较能分出不同（补充 07 §2 P3）|CMP 在主比较之前的对照：同一条 dev 记录读两次比较；一条 dev 记录与另一场景的新记录比较|前者 SAME（差异位置 0），后者 DIFFERENT 且报出至少一个字段路径；期望来自性质原文|241 真跑与 REH R1、R2：`P3 VERDICT: PASS`|REH：`--p3-stub-always-same`（比较一律判相同），`P3 VERDICT: FAIL`|
|X1 未列性质：就地读用的 CL133 目录与现行 dev H5 不被改（防的损失：改动所有 dev 评估共用的绑定写入器、源码副本或 dev H5；补充 07 第 3 节第 2 条）|SNAP --sha 对 `/home/thsxw/cl133` 前后快照 + TCMP same；dev H5 目录 `ls -l -i --full-time` 前后逐字节比较；CMP 对 dev 0.h5 现算 sha256|`X1-CL133 VERDICT: PASS`、`X2-DEVDIR VERDICT: PASS`；dev 0.h5 摘要等于 ab698b23…（REPORT_CL133 第 9 行），不等则比较停下不跑|241 真跑与 REH R1|同一 TCMP same 对改过时间的树判 FAIL，已在补充 06 演练情形 D 中走过（同一文件 f443989a）；摘要不等时 CMP 退出 2，REH 不另造|
|X2 未列性质：拉到 241 的输入逐文件等于 243 源（防的损失：用残缺或损坏的场景建 H5，差异被误归因；补充 07 第 1 节第 2 条要求逐文件核对）|JOB 拉取后 `sha256sum -c s07_pull_sums.txt`，并数 scenes 下文件数|57 行全部 OK，文件数等于摘要表行数 57（第 19 轮源端摘要）；不过则作业停下、不构建|241 真跑与 REH R1|REH R3：源端一个场景在取摘要后多一个字节，作业停在拉取核对处|

说明：新 H5 与 dev H5 的差异计数与归类是补充 07 要的结果，不是验收性质；出现归不进两类允许差异的字段差异时，作业照常写完 compare.json 与 X 行，报告停下，不改参数重跑（补充 07 第 3 节第 5 条）。REH R4 用真实发送脚本：全部摘要核对通过、作业启动、在 c0 处停下（替身目录的文件摘要与 241 不同）；同一目录再发一次被拒、退出 4。这两项属于执行方自己的工具检查。
