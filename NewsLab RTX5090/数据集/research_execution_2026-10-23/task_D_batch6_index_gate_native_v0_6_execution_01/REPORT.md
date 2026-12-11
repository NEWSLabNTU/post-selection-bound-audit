# v0.6 单次服务器隔离运行原始结果

本次状态为 `ISOLATION_INDEX_TO_NATIVE_AUTOBOT_PASS`。只运行批准的第6批新索引→原生 AutoBot 冻结样本门控，结果不授予生产恢复权限。

## 实际结果

- C：24 recording / 3,532 既有场景引用；原场景新预占为0。索引5文件生成并提交，预占39,153,664 B、实占38,825,984 B。CLI exit=0，106.129758229秒。
- E：859/859目标，missing/unexpected/duplicate/unmapped均0；ego训练目标21/21；场景sdc映射24/24。checker exit=0，E CLI exit=0；E总时长225.704321528秒。
- E H5逻辑587,773,202 B；输出树提交590,241,792 B；预占967,966,720 B。H5原始writer回执SHA：98aca37d6712c67d78e04cbe40d8e35174652e7a2c00f58aa67bd5c9fbe994c3。
- 两笔测试预占均COMMITTED，无ACTIVE/HELD。索引释放327,680 B；E释放377,724,928 B。
- 控制器exit=0。本次测试scheduler精确身份1394812/640857930，按冻结代码SIGTERM退出，returncode=-15；末次只读快照中controller、supervisor、C、E、scheduler均已不存在。
- 退出后整个隔离目录物理占用664,006,656 B，小于4 GiB。controller写FINAL前记录663,728,128 B；差额来自之后写出的回执和日志，不把前一个值冒充最终值。

## 绑定与预算

包清单SHA：7c7168e4580a7f0ca22d90ca80de5707342babb87df2df211fcfc480bf441ee4。
启动清单SHA：aca8b04f8095ec0af78b79d545307fe3fecdaefe20d9e5039a1d41187eaf25f5。
C plan SHA：e73ce68f4e15339ab78ee944373fd3808ab9e44ea2de8618d473ae3cfee286e6。
实际E runtime SHA：b93a8980aa770089033d041585c97bbf3e03e84c1aee625f47d96bebef24bd11。

部署62文件逐SHA通过；C验收记录的4个实际消费者输入完整path+SHA与E runtime逐项相同。5个索引文件在退出后只读计算SHA，与同一验收记录一致。详见RESULTS.json的C_to_E_bindings及index字段。

索引前69项inventory，唯一未写承诺总额4,612,907,008 B；实时投影8,300,085,755,904 B，完成投影8,298,864,185,344 B。E前71项（加入当次账本及冻结副本），实时投影8,299,193,135,104 B，完成投影8,298,959,060,992 B。两次四闸全部通过，阶段值保存在原始budget_before_index.json/budget_before_E.json。

部署前代码确实通过deploy_boundary才落盘；但是批准脚本没有持久化predeploy函数返回的详细数值和known_deployment。不能把索引前数值当作该时点原始数值；此证据缺项保留，不改代码补跑。

## 生产只读对照与范围

前后business SHA均为53ea93eac51f2bce94bf5f18703c3793e30809489f00034707a09cbc29ecb771；355预占/357产物/46718事件/3预算/2元数据不变；两笔原HELD行逐字段一致。生产服务893054/629264735仍是原身份。

运行使用convert_nuplan的C入口及unitraj_cu128的E入口；gpu=false、threads=1、workers=1。symlink/hardlink两个隔离负例由实际E.no_link_realpath拒绝。E没有安装C recording守卫或内存比较外壳。C/E stderr均空；checker仅一条NumPy弃用warning，原文保留。

## 原始证据与限制

snapshot05/files保存最终40个回拷文件，逐文件SHA在snapshot05/FILES.json；snapshot01-04保留观测阶段证据。final_tail保存checker.stderr及退出后物理计量。源返回字节与本地解码文件SHA逐项核对。H5未下载、不重复全文件hash，其SHA取自实际writer回执。

supervisor自身OS退出码没有外部父进程记录；记录的是controller OS exit=0及随后supervisor不存在。checker记录PID1396510和exit=0，没有独立start-ticks/分段耗时。C、E、controller时间均取真实纳秒回执。

READINESS待批准原件保留为READINESS.before.json，SHA18558f03c045347f6e4660e77ffd7a3dfe7bcf453c95c4aeb4294f645bb05279；登记本次用户批准后SHA8310233478239cc0aa5cdec6e173332bdd11a147458b7c30d3b1ed139fc8618c。冻结代码、计划、预算、名单未修改。

未执行生产总恢复CLI、原HELD关闭、第7–20批、Wayformer、全量H5或训练；未重试、未删除文件。此处只提供原始事实，生产决定由主对话审阅。
