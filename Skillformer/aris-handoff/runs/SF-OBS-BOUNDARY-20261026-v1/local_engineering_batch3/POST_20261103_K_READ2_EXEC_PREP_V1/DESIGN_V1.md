# 读取二执行链设计（仅本地准备）

沿用读取一v4：各动作独立init/open/一次runner/先close/读证据/record-result，无重试、清理、自动重连；VPN每次open前无参数rasdial单独提权，只有NEWSLAB442才继续；只为runner单条命令提权。相同T8 evidence v1五字段与clock公式、负载阈值/30秒/连续2次/1800秒等待、CUDA空值、本机和服务器起止记录、回传SHA/大小验收均保留。

## 分工及待完成前提

远端只运行D1身份鉴别与D0/V0/A排除原因统计，输出原提取器网格D1 normalized source及父日志counts；本地回传后依次rekey D1/D2、builder v2、bridge v4和comparator v2。不上传timeline或A内容到比较器；A只输出records（明确input-only候选）、排除数、原因分布和诊断比例，不读A身份数组。不读DB、B、地图、特征或目标数组。

真实读取二以决定V2为前提：全部D0（含历史首个D0回执）和全部V0完成工程验收，307个D0/V0父必须完整覆盖；A只包括截至scope快照时全部已验收的父日志，不另加“等全部45个A完成”的门槛。计划固定A验收快照，逐一列明45个冻结A的已验收/尚未验收状态、时间和来源说明，拒绝unknown/缺项或遗漏已验收A；执行前用户重新确认快照仍涵盖全部已验收A。当前V0尚未全部完成，本轮不读取真实回执/数组/排除文件，不伪造齐备状态。preparer要求经批准的完整catalog和具体预算，真实全量请求保持草案。

## 远端输入与自己的写入目录

未来动作使用WORK下新唯一k_read2_*目录。D1 adapter v2只在既有v1上兼容352父D2报告中的307父D2视图，全部D1鉴别/coverage原样保留。D2报告复用读取一自己的远端report.json（固定SHA，只读JSON，不重读DB），否则22MB报告不能装入原2MiB payload。必须在未来请求里明确批准这一metadata读取。

接受回执原字节和worker源码/spec压缩上传，解压后每文件校验SHA；只在新root创建平面文件。payload仍2MiB；解压总量32MiB，超限拒绝，不能靠截断回执或放宽原门槛适配。解压和JSON解析都有上限，不使用tar路径展开。真实catalog若装不下，停止并另提方案，不能自动拆动作或扩上限。

远端D0/V0只读receipt指明的inputs_manifest、record_id.npy、anchor_timestamp_us.npy与排除JSON；A只读receipt和其排除JSON。所有角色store路径限定自己的WORK，文件SHA、size、plain/single-link、回执status及精确父范围核对。read返回报告上限128MiB、stdout180MiB、stderr1MiB，D1/计数产物及本地比较逐一固定SHA。比较完成不论差异是否为0都记COMPARISON_REQUIRES_USER，交用户解释，不自行freeze K；失败/超时/未知不重试，hold处置由未来动作批准决定。

本轮全部gate/runner测试用合成policy、controls和真实长度路径，到SSH Popen仅替换该Popen；worker的实际文件读取仅用生产写法生成的合成数组/排除/回执。主线对其他policy条目的合法更新不作为K工具失败。

v0b01从init到收尾期间K线禁止init/open任何真实条目；本轮不解除该禁令。
