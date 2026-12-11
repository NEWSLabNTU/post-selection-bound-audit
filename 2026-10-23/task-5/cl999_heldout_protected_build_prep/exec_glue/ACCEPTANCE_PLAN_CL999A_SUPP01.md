# CL999A 验收计划增补 01：`apply_heldout_r2.py` 与 `load_heldout.py`

补充（不取代）`ACCEPTANCE_PLAN_CL999A.md`（df31f4ea）。依据 `SUPPLEMENT_01_CL999A.md`（66e8f4ee）四条裁定。写于 2026-12-07，首次运行之前；本计划与被验文件的摘要同时记在 `records/PLAN_SUPP01_SHA256.txt`。

被验对象：
- `apply_heldout_r2.py`：驱动下一版，含配置阶段拒绝；
- `load_heldout.py`：新写的留出无标签载入器，只调用已绑的 `features_v1` 纯列函数、CL131 读取函数与 `cl162.core.Dev._hcv`，不读折文件、不编折。

检查脚本：
- `tools/loader_controls.py`
- `tools/acceptance_checks_02.py`
- `tools/compare_packages_02.py`（P1 期已交付，原样使用）

全部在 241 新的一次性目录 `/home/thsxw/cl999_glue_rehearsal/r2` 上运行，输入是 CL965 第一阶段重试用过的开发集缓存、账本与替身交接物。只有 P1 v2 的一次复跑读 r1 目录里已存的轨迹，不在 r1 写任何东西。不碰任何留出输入，不连 243。

规则：
- 某一行的违规情形只要有一个没被拒，这一行就不接受。
- 期望值不为让检查通过而改；检查工具自身的缺陷照规矩修，新版本另起文件名，旧版本和结果保留。
- 运行顺序：落盘 → 载入器对照（后台）→ 开跑前检查（P8、流拒绝、r1 轨迹的 P1 v2）→ 载入器对照通过后才启动驱动 → 运行后检查。

## 新增或改动的行

| 行 | 性质（对应裁定） | 检查 | 必须通过的情形 | 单字段违规，必须被拒 |
| --- | --- | --- | --- | --- |
| L1 | 新载入器在开发集上给出与已绑载入器相同的决策时特征，且不带折字段（裁定 1） | `loader_controls.py` 正对照 | 三个系统各做一遍：同一进程内建 `cl449.inputs.LabelFree`（连同开发特征表 `x_o`/`x_oi`）与 `HeldoutInputs`（只读缓存和账本，读根不含特征表与折文件）。<br>以下逐字节（dtype、形状、字节）相同：<br>• `x_o`、`x_oi`、行/候选索引、H_cv 几何（`m_o`、`m_i`、`hcv_s`、`hcv_row`、`prox`）；<br>• F0 前 20 列；<br>• 2,915 个窗、2,455 个可替换窗。<br>以下也比较，结果一并报告：F0 后 16 列、Y0、S0 汇总、交换预测、分组（录制、车日、城市）对照开发表，以及缓存和账本表头。<br>新结构上 `fold`、`day_fold`、`fold_days`、`fold_counts`、`expected_fold_counts`、`feat_dir`、`manifest` 一个都没有 | 见 L2（同一脚本的负对照） |
| L2 | 给折文件或把某列换成别的列，载入器拒绝（裁定 1 负对照） | `loader_controls.py` 负对照 | 未改动的规格与逐窗属性行被接受（即 L1） | 以下七种，每种只改一处，都必须以 `HeldoutRefused` 被拒；其他异常不算拒绝：<br>① 规格里多一个 `folds_csv` 键；<br>② 把开发集 `folds.csv` 当逐窗属性行交给它（摘要随之更新）；<br>③ 属性行加一列 `fold`；<br>④ `recording_id` 与 `vehicle_day` 两列的值对调；<br>⑤ `city` 列改名为 `city_stratum`；<br>⑥ 规格的 split 改为 `confirmation`（不在允许的 split 里）；<br>⑦ F0 期望列序前两列对调后交给 `check_f0_names` |
| L3 | 真实模式在配置阶段核对已签批准记录及其已签草稿的摘要，不符即拒（裁定 1 末句、裁定 2） | `acceptance_checks_02.py p8` | 真实模式替身配置 `config_real_standin.json`：批准记录两份副本摘要等于 816d8a18（草稿 v3）和 14ecc30a（已签），授权 split 为 `heldout_rehearsal_split`。`load_config` 通过，返回的允许 split 只有这一个 | 下面三种都必须在 `load_config` 被拒：<br>• 草稿摘要改一位十六进制；<br>• 已签记录的副本多一个字节，配置里的摘要按副本更新；<br>• 删掉 `approval` 项 |
| L4 | 打开任何输入之前核完载入器、批准记录摘要、受保护回执与三份交接物的路径和摘要（只核摘要，不解析内容）；交接物只在全部前提核过后才打开（裁定 2） | `acceptance_checks_02.py p8`；载入器摘要由 P0 核 | 同 L3 的通过情形；正式演练（同样的前提核对后继续往下跑）rc 0 | 配置层面，每种都必须在 `load_config` 被拒：<br>• 某系统交接物路径指向不存在的文件；<br>• 某系统交接物摘要改一位；<br>• 授权 split 写成 `dev`；<br>• 某系统载入规格多一个 `folds_csv` 键。<br>进程层面，在 strace 下各跑一次驱动：<br>• 批准草稿摘要改一位：rc 3，错误是 Refused，三份交接物打开次数都是 0，缓存、账本、参照资产目录下零次打开；<br>• 交接物摘要改一位：rc 3，每份交接物最多打开一次（只算摘要），缓存、账本、参照资产目录下零次打开 |
| L5 | 受保护回执按名读，缺字段即拒，不自定字段；字段名由配置给出，等 CL999B 生产脚本定名（裁定 3） | `acceptance_checks_02.py p8`；正式演练 | 配置的 `protected_receipt_fields` 给全三个角色（`safe_keys_sha256`、`coverage`、`source`），名字都在回执里，安全键摘要等于配置所列 `safe_keys`。正式演练 rc 0 | 下面两种都必须在 `load_config` 被拒：<br>• 把 `coverage` 角色映射到回执里没有的字段名；<br>• 映射里删掉 `source` 角色 |
| P0 | 模块按摘要原样载入（新增 `load_heldout.py`） | `acceptance_checks_02.py p0` | r2 代码根里 34 个模块逐个等于驱动内嵌摘要表（P1 期 33 个，加 `load_heldout.py` 04643ffd），另外记下驱动自身摘要。内嵌 v5 表重算出 8bc12a07 | 下面两种都必须被拒：<br>• 代码根副本里 `load_heldout.py` 末字节翻转一位：`verify_code` 拒绝并点名该文件；<br>• 另一副本多放一个空 `numpy.py`：以 “unexpected file” 拒绝 |
| P1 v2 | 读集检查第二版（裁定 4，方案 A）：<br>• 代码根下的文件按绑定摘要表逐路径精确比对，表外文件即违规；<br>• 其余每条路径（含解释器环境、scenarionet 文件）做片段检查，禁用片段只用派发写的那些：`truth`、`真值`、`sealed`、`封存`、`confirmation`、`judgement`（派发约束 3），加 `.h5`（派发约束 1「不读留出场景或 H5」）；<br>• 读打开落在代码根、配置目录、所列输入与读根、私有区、运行库、伪文件系统、`/etc` 之外即违规 | `acceptance_checks_02.py p1v2 r2` | r2 正式演练轨迹：零违规；拒绝探针至少一次 `EACCES`，零次打开成功；报告读到的 scenarionet 文件清单 | 下面四种都必须被检出：<br>• 轨迹末尾加一行成功打开 `/home/thsxw/cl131/somewhere/source.h5`：标为违规；<br>• 加一行成功打开代码根里的表外文件 `extra_module.py`：标为违规；<br>• 加一行成功打开运行库目录里名含 `truth` 的文件：标为违规（片段检查覆盖解释器环境）；<br>• 配置 `read_roots` 多加一个 `.h5` 路径：`load_config` 以 “declared input path not allowed” 拒绝 |
| P1 v2-r1 | 在 r1 已存轨迹上只复跑检查，不重跑驱动（裁定 4）。P1 第一版在 r1 上的 FAIL 原样留在报告里 | `acceptance_checks_02.py p1v2 r1` | r1 轨迹：零违规；拒绝探针至少一次 `EACCES`，零次打开成功 | 同 P1 v2 的前三种植入（在 r1 轨迹上做）都必须被标为违规 |
| P2 | 交接物只由配置路径加回执摘要核对后载入 | `acceptance_checks_02.py p2` | 三系统替身交接物各载入 56 个字段，`mode` 为 `standin` | 下面两种都必须被拒：<br>• 同一替身按 `real` 模式载入；<br>• 配置里交接物摘要改一位十六进制，在解码前拒绝 |
| P3 | 标签前可读的只有退出状态、计数与合并位；标准流不是 `/dev/null` 时驱动拒绝运行 | `acceptance_checks_02.py p3`、`stream` | `PUBLIC.json` 只有三个键，与 `RC`、`PASS` 一致。<br>把标准输出接到文件跑一次 r2 驱动：rc 3，标准输出 0 字节，私有区只有 `PUBLIC.json` 与 `apply_error.txt`，错误是 “requires private standard streams”，轨迹里零次打开输入 | 摘要里多加一个 `member_count` 字段：检查拒绝 |
| P4 | 封存包组织与摘要（同 P1 期） | `acceptance_checks_02.py p4` | `seal_manifest.json` 所列 10 个文件摘要全部复算相符，各字段齐全（同 P1 期清单），`package.json` 有封存时刻 | 从元数据副本里删掉 `actions.M2.map_sha256`：报缺这一项 |
| P5 | 到封存为止不含连接后路径（扫描范围加上 `load_heldout.py`） | `acceptance_checks_02.py p5` | 驱动和载入器两份源码的 AST 里，禁用模块名零命中。代码根里没有标签侧文件，运行中从代码根载入的模块不含标签侧，且包括 `load_heldout`。证据里 `label_join_count` 为 0 | 在载入器源码副本末尾加一行 `import postlabel`：扫描报出 `postlabel` |
| R | 演练结果与 CL965 重试包逐字段一致，只有预期差异 | `compare_packages_02.py`（CL965 重试包对 r2，r1 对 r2）、`acceptance_checks_02.py cmpneg` | 两组比较都是 `COMPARE02 PASS`，预期差异表与 P1 期相同，未改 | 把 r2 包复制一份，做两处改动：`system_20261006.npz` 里一个浮点数组翻转一个字节，`displacement/20261007.json` 的 `system` 改为 0。比较器必须 rc 1，点名该数组，并把 `system` 列为意外差异 |

## 不在本计划覆盖之内（报告里写明）

- 真实留出输入：不碰。
- 真实交接物：真实模式只验到配置阶段，替身配置在配置阶段之后不再往下跑。
- 逐窗属性文件的生产方和字段名：等 CL999B 交付后，由审核方对齐。
- 留出库路径命名与 CL131 `guard_path`、驱动禁用片段的冲突：在报告里作为待裁事项列出。
