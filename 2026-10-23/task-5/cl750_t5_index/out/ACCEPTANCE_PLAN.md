# CL750 r2 验收计划

适用派工 SHA-256 为 e8f1c8785d50de01b6ef019e598869db618284bdc4402412b92775eafa2ddc12。来源为派工第 1、2、4、5 节、C02 所引 claims 格式及负责人关于原文照录的澄清。运行次序为第一次完整构建，然后 P1、P2、P3、P4、P5。任一正式性质失败，保留首次输出并停止。反例使用内存副本，不改源文件和已生成的表。

|性质|检查脚本与 SHA-256（相对 out）|预期值与来源|正例|单项反例|
|---|---|---|---|---|
|P1|records\check_windows.ps1 P1 · 088dce9a7aa595acbf6ce1158d1ffbdb2736a61390d70f29c1be415a9cbbb7ad|派工 §4 P1。CSV 行数、独立 .NET 枚举数、唯一相对路径数相等，集合差集为空|用 DirectoryInfo 递归枚举，含隐藏文件，排除 out，对比快照清单|从清单路径集合删掉一项，集合比对必须拒绝|
|P2|records\check_windows.ps1 P2 · 088dce9a7aa595acbf6ce1158d1ffbdb2736a61390d70f29c1be415a9cbbb7ad|派工 §4 P2。20 个实际文件的清单摘要与 PowerShell Get-FileHash 的 SHA-256 逐项相等|按摘要、相对路径的 ordinal 顺序取前 20 个文件，逐一重算|首项摘要替换一位，比较必须拒绝|
|P3|records\check_index.py P3 · 8855a485417267390a20d498a7dcd51094d8154b3bc8c25a93b1994bfcbae214|派工 §4 P3、C02 和派工自己的 claims 块。原条目、编号、类型、目标及摘要逐项相同，目标存在且实际摘要相符|用独立方式从派工原文生成期望行，与 EDGES.csv 中该派工的所有行比较|在内存中把解析器的条目分隔符从竖线替换为分号，同一派工必须无法通过|
|P4|records\check_index.py P4 · 8855a485417267390a20d498a7dcd51094d8154b3bc8c25a93b1994bfcbae214|派工 §1/§4 P4。所列文件 IO 调用中越界写入点为零|列出两个交付脚本中的文件打开、数据库、输出、发布和清理等调用，对照只读来源及受 out_path 限制的写目标|给构建源码副本加入一处写 T5 根文件的调用，静态检查必须指出新增行|
|P5|records\check_index.py P5 · 8855a485417267390a20d498a7dcd51094d8154b3bc8c25a93b1994bfcbae214|派工 §1.2/§4 P5。受保护标志及 PROTECTED_NOT_OPENED 占位匹配路径规则，三张表的受检列越界数为零|独立检查全清单及 CATALOG、HEX_INDEX、MENTIONS 全部出处；一并查 MENTIONS 被提到的路径|插入一条受保护的实际路径作为内存中的 CATALOG 出处，行检查必须拒绝|

原始输出保存至 records\P1.txt 至 records\P5.txt。第一条失败后，后续性质标为未运行。摘要按字典排序遇到相同摘要时按路径定序。内容索引按快照中的源文件和行定位，大小以字节记录。

