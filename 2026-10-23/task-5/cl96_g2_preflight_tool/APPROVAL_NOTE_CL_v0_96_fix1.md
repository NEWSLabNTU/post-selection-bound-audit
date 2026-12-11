# 批准附言 CL v0.96 fix1（用户 2026-10-31 12:25 原文，逐字）

被修版本绑定：`cl96_g2_preflight_tool\DELIVERY_MANIFEST.sha256` 89afb8bcd2af894b7269614f5b12de0dec4dc24e46f7168f1c562eb4f005a3e4；stdin 3d1b81d8e20ff5c594c0638ac91011b63e8edf1f6b25910287ec395b00969e47；`run_g2_preflight.py` d549e4a93847e8fded08b2767723302e478582e772d70bc9e41d78a6c8bbaf80。本附言优先；未修改部分继续遵守 `APPROVAL_NOTE_CL_v0_96.md`（bd0aa8533ba7dd08d455e4ea853ae3340b392bb4131ed0ee41037dd443355b60）、`RULINGS_2026-10-31_1110_g2_tool_prep.md`（aa8252f26db88e660926895ec1ee7fc3abd92134253500e2e68252cda733d44f）与提示 `PROMPT_CL_v0_96_g2_preflight_tool_local.md`（872701c07c2c1e41d05091077fa0bf0288abae46c3ad580def09509a1e417ca0）。

---

批准 CL v0.96 fix1：G2 预检工具本地补漏修订。 当前不批准 G2 执行。20 项交付清单及工具绑定已核相符；这轮把下面几项一并收口。
1. 补齐计划漏项，但第 6 批参照不是只有一个文件。
按计划 v3 的绑定补入：identities.json 的 SHA、provenance.jsonl 的登记大小、manifest／cbound／A／mapping／ego 排除，以及第 0008 批验收记录。
第 6 批参照包含 0.h5 和 file_list.pkl 两份绑定文件，将这两份列为“不读其他批次产物”的明确例外。只做字节哈希，不解析 H5 或反序列化 pkl；完整路径、SHA、历史大小及读取上限必须从绑定配置取，列入清单。约 588 MB 的参照 H5 单列读取组，不套小文件组上限。
内存、PSI、OOM 环境仅按已审范围作背景登记，不新增系统日志搜索或通过阈值。同步列明每项检查在驱动创建控制目录之前还是之后；不要把外部预检条件写成驱动自身已有的保护。
2. WAL：不接受“披露后照常判通过”，也不能认定 immutable 必然忽略 WAL。
我核了 SQLite 官方说明：新版 SQLite 支持只读 WAL，immutable 是其中一种路径；它的关键限制是跳过锁与变更检测，必须满足文件不变的假设。非空 WAL 也不等于仍有未 checkpoint 的提交。[SQLite WAL 文档](https://www.sqlite.org/wal.html#read_only_databases)、[immutable 说明](https://www.sqlite.org/uri.html#uriimmutable)
所以这轮先做一个本地窄验证，不要改别人数据库，也不要直接更换服务器读法：

* 构造一条只存在于已提交 WAL 中、尚未 checkpoint 的预占，使用工具完全相同的 URI 和读取函数验证是否读到；记录 Python／SQLite 版本。
* 检查主库及 WAL／SHM 等相关文件的读取前后状态，并验证没有源文件写入；补变化、不可读、配套文件缺失的分支。
* 去掉“immutable 不读 WAL”和“补证只能写其他任务库”两句绝对判断。

判定依据是读取视图和稳定性证据，不是 WAL 文件是否非空。 非空本身不自动失败；但若无法确认所需数据已被纳入，或读取中发生变化，就不能把受影响的闸记为通过。配置中的历史 external 值取 max，也不是自动覆盖遗漏的证明。若本地验证暴露仍未解决的问题，交付时报告，不自行加复制库、checkpoint 或恢复操作。
3. SSH 超时：本次采用 7,200 秒。
这是预检执行的等待上限，不是耗时预测。超时、255 或结果不明均保存证据后停，不重试。
另改正后果描述：本地 ssh 超时退出不证明远端 Python 已退出，须记 remote_completion_unknown；不得为此新增远端 kill、清理或自动重连。这个数值供下一版 runner／执行申请使用，本条仍不授权 SSH。
4. 保留 sd-pam 的精确例外，但跟随 stat 必须后置。
明确允许：在确认父进程同账号、readlink 得到的 exe 符合既定 systemd 精确白名单后，对该父进程的 /proc/<pid>/exe 作跟随 stat，以核运行中文件属主。保留前后 PID 启动身份、亲子关系和其他既有条件。
当前实现把这次 stat 放在同账号与白名单确认之前，要移到之后。这是点名例外，不扩成一般 /proc 链接跟随权限；读不到或身份变化不豁免。
本轮绑定与边界：

* 原清单：89afb8bcd2af894b7269614f5b12de0dec4dc24e46f7168f1c562eb4f005a3e4
* 原 stdin：3d1b81d8e20ff5c594c0638ac91011b63e8edf1f6b25910287ec395b00969e47
* 原 runner：d549e4a93847e8fded08b2767723302e478582e772d70bc9e41d78a6c8bbaf80

只在 cl96 内另存修正版，旧交付保留；重跑相关夹具和变异检查，交完整读取清单、diff、新 stdin／runner SHA 与结果后停。不部署、不调用验收、不登记 SSH 尝试。G2 与 G3 扫描范围不同等既有局限照实保留。
