# PORT_DESIGN：rev10 / formal job / job_payload.json 中与 243 绑定的内容逐项归类（CL117 P1）

由 `make_port_design.py` 从权威 `PAYLOAD.json`（e2220753…）内的 `job_payload.json`（384d90ef…）生成；每行只归一类，任何一行无规则即脚本停止。`<T>` = 目标机上拷贝的项目根（241：`/mnt/evo/thsxw/unitraj_av2_v1`，只读）；`${project_root}` = formal 模板中待按主机填写的根。

## 0. 五类

- (a) 目标机 payload 生成器直接写成目标机原生值：28 行
- (b) 运行时内存映射（只 h5_path）：0 行
- (c) 按目标机路径重新表达、SHA 不变的绑定：28 行
- (d) 目标机上不适用，登记为偏离（账本）：2 行
- (e) 不变：100 行
- (b) 不出现在 job_payload.json 中：它作用于 `file_list.pkl` 内 15,772 条（0001 根）`h5_path`（`/mnt/disk1/...` 绝对路径），由入口 `entry_samples.map_h5_paths` 在数据集建好后改内存，file_list.pkl 字节与 SHA 不变。

## 1. job_payload.json 含 `/mnt/disk1` 的 158 行（逐行）

| 行 | JSON 路径 | 原值 | 类 | 目标机做法 |
|---|---|---|---|---|
| 15 | `common/approved_environment_exceptions/[]/real_path` | `"real_path": "/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/lightning_fabric/__init__.py"` | c | 裁定 2：real_path 换成目标机拷贝下同一文件，kind/module/sha256/版本字段逐字不变（make_payload_rev11.reexpress_exceptions） |
| 23 | `common/approved_environment_exceptions/[]/real_path` | `"real_path": "/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/__init__.py"` | c | 裁定 2：real_path 换成目标机拷贝下同一文件，kind/module/sha256/版本字段逐字不变（make_payload_rev11.reexpress_exceptions） |
| 30 | `common/approved_environment_exceptions/[]/real_path` | `"real_path": "/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/__init__.py"` | c | 裁定 2：real_path 换成目标机拷贝下同一文件，kind/module/sha256/版本字段逐字不变（make_payload_rev11.reexpress_exceptions） |
| 37 | `common/approved_environment_exceptions/[]/real_path` | `"real_path": "/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/__init__.py"` | c | 裁定 2：real_path 换成目标机拷贝下同一文件，kind/module/sha256/版本字段逐字不变（make_payload_rev11.reexpress_exceptions） |
| 44 | `common/approved_environment_exceptions/[]/real_path` | `"real_path": "/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/__init__.py"` | c | 裁定 2：real_path 换成目标机拷贝下同一文件，kind/module/sha256/版本字段逐字不变（make_payload_rev11.reexpress_exceptions） |
| 91 | `common/cache_path` | `"cache_path": "/mnt/disk1/thsxw/unitraj_av2_v1/data"` | a | 目标机数据根 `<T>/data`；base_dataset 第 48 行据此找 file_list.pkl |
| 114 | `common/interpreter_path` | `"interpreter_path": "/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"` | a | 目标机拷贝的同一解释器 `<T>/env/.../bin/python` |
| 118 | `common/ledger_endpoint/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/cross_stage_scheduler_v1/scheduler.sock"` | d | 本地预算模式：`ledger_endpoint` 显式 null（entry_config.LEDGER_ONLY_FIELDS） |
| 124 | `common/method_yaml/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/method/autobot.ya` | c | 路径换到 `<T>`，sha256 df0d98e9… 不变 |
| 144 | `common/site_pth_bindings/purelib` | `"purelib": "/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages"` | c | purelib 换到 `<T>`，四个 .pth 的 SHA 不变（裁定 2：环境文件不改） |
| 148 | `common/unitraj_root` | `"unitraj_root": "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch"` | a | 目标机拷贝的 UniTraj 源码树；其中文件按相对路径 SHA 绑定（bound_source_sha256 不变） |
| 150 | `common/upstream_config_yaml/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/config.yaml"` | c | 路径换到 `<T>`，sha256 d26a1f3f… 不变 |
| 154 | `common/write_domain` | `"write_domain": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3"` | a | 目标机写入域（241 分段：沙盒下相对路径，见 DECISIONS D03；formal 模板：`${project_root}/runtime/task_formal_rev11`） |
| 164 | `deploy_dir` | `"deploy_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3"` | a | 目标机部署目录（241 分段：`/mnt/evo/thsxw/cl117_dev/code/rev11_<attempt>`） |
| 175 | `interpreter` | `"interpreter": "/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"` | a | 同 interpreter_path |
| 179 | `ledger/socket` | `"socket": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/cross_stage_scheduler_v1/scheduler.sock"` | d | 本地预算模式不连账本；job 侧的 ledger_problems/ledger_after 在目标机无对应物 |
| 199 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 208 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 218 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0001-autobot-full.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 223 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 228 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0001-autobot-full.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 241 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_675f6a5dba724b13a7c382cb01884083.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 248 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 262 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 271 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 281 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0002-autobot-full.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 286 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 291 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0002-autobot-full.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 304 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0002/run-1793324090858532204/BATCH_RECEIPT.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 311 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0002-autobot-full"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 325 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 334 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0003-autobot-full-r2"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 344 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0003-autobot-full-r2.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 349 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 354 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0003-autobot-full-r2.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 367 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0003/run-1793357096154027779/BATCH_RECEIPT.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 374 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 388 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 397 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0004-autobot-full"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 407 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0004-autobot-full.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 412 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 417 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0004-autobot-full.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 430 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0004/run-1793357096154027779/BATCH_RECEIPT.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 437 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0004-autobot-full"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 451 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 460 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0005-autobot-full"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 470 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0005-autobot-full.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 475 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 480 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0005-autobot-full.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 493 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0005/run-1793357096154027779/BATCH_RECEIPT.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 500 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0005-autobot-full"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 514 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 523 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0006-autobot-full-r2"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 533 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0006-autobot-full-r2.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 538 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 543 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0006-autobot-full-r2.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 556 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL65_h5_batch0006_r2/D_PARENT_RECEIPT.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 563 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0006-autobot-full-r2"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 577 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 586 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0007-autobot-full"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 596 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0007-autobot-full.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 601 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_pilot_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 606 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0007-autobot-full.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 619 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL72_h5_serial/train-s02-batch-0007/run-1793119436212479036/BATCH_RECEIPT.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 626 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0007-autobot-full"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 640 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 649 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0008-autobot-full"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 659 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0008-autobot-full.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 664 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 669 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0008-autobot-full.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 682 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_b7e7505aaaf54087aa1aa77c625496bf.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 689 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0008-autobot-full"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 703 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 712 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0009-autobot-full"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 722 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0009-autobot-full.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 727 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 732 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0009-autobot-full.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 745 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0009/run-1793170699599229445/BATCH_RECEIPT.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 752 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0009-autobot-full"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 766 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 775 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0010-autobot-full"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 785 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0010-autobot-full.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 790 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 795 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0010-autobot-full.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 808 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0010/run-1793170699599229445/BATCH_RECEIPT.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 815 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0010-autobot-full"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 829 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 838 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0011-autobot-full"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 848 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0011-autobot-full.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 853 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 858 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0011-autobot-full.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 871 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0011/run-1793170699599229445/BATCH_RECEIPT.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 878 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0011-autobot-full"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 892 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 901 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0012-autobot-full"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 911 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0012-autobot-full.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 916 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 921 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0012-autobot-full.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 934 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0012/run-1793170699599229445/BATCH_RECEIPT.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 941 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0012-autobot-full"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 955 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 964 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0013-autobot-full"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 974 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0013-autobot-full.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 979 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 984 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0013-autobot-full.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 997 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0013/run-1793170699599229445/BATCH_RECEIPT.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 1004 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0013-autobot-full"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 1018 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 1027 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0014-autobot-full"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 1037 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0014-autobot-full.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1042 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1047 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0014-autobot-full.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1060 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0014/run-1793170699599229445/BATCH_RECEIPT.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 1067 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0014-autobot-full"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 1081 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 1090 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0015-autobot-full"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 1100 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0015-autobot-full.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1105 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1110 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0015-autobot-full.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1123 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0015/run-1793170699599229445/BATCH_RECEIPT.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 1130 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0015-autobot-full"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 1144 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 1153 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0016-autobot-full"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 1163 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0016-autobot-full.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1168 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1173 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0016-autobot-full.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1186 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0016/run-1793170699599229445/BATCH_RECEIPT.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 1193 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0016-autobot-full"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 1207 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 1216 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0017-autobot-full"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 1226 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0017-autobot-full.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1231 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1236 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0017-autobot-full.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1249 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0017/run-1793170699599229445/BATCH_RECEIPT.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 1256 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0017-autobot-full"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 1270 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 1279 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0018-autobot-full"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 1289 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0018-autobot-full.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1294 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1299 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0018-autobot-full.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1312 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0018/run-1793170699599229445/BATCH_RECEIPT.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 1319 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0018-autobot-full"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 1333 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 1342 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0019-autobot-full"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 1352 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0019-autobot-full.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1357 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1362 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0019-autobot-full.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1375 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0019/run-1793170699599229445/BATCH_RECEIPT.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 1382 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0019-autobot-full"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 1396 | `roots/[]/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"` | c | 签字补充件随部署写到目标机 `<deploy>/frozen/`，sha256 d847c1c5… 不变 |
| 1405 | `roots/[]/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0020-autobot-full"` | a | 目标机根目录 `<T>/data/h5_trainorder/<root>`；file_list.pkl 内的 h5_path 另按 (b) 映射 |
| 1415 | `roots/[]/repack/evidence/done/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0020-autobot-full.json"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1420 | `roots/[]/repack/evidence/rows/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1425 | `roots/[]/repack/evidence/verify/server_path` | `"server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0020-autobot-full.jsonl"` | e | 243 上重打包证据的出处记录；任何工具运行时都不读（只作出处） |
| 1438 | `roots/[]/v2/basis/path` | `"path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0020/run-1793170699599229445/BATCH_RECEIPT.json"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 1445 | `roots/[]/v2/h5_dir` | `"h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0020-autobot-full"` | e | v2 绑定的历史记录；任何工具运行时都不读 |
| 1456 | `runs/[]/control_path` | `"control_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/control/formal-s20261006-v3.stop_request.json"` | a | formal：目标机 `<deploy>/control/<run>.stop_request.json`；segment 不用 |
| 2432 | `write_domain` | `"write_domain": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3"` | a | 同 common/write_domain |

## 2. job_payload.json 中其他与 243 有关、但不含 `/mnt/disk1` 的字段

| 字段 | 243 值 | 类 | 目标机做法 |
|---|---|---|---|
| `gpu_target.bus_id` / `index` / `visible` | `00000000:01:00.0` / 0 / `"0"` | a | 241：服务器工具运行时按 CL121 规则选空闲卡（先 GPU1 `00000000:04:00.0`，后 GPU0 `00000000:02:00.0`），把 `CUDA_VISIBLE_DEVICES` 与 rev11 新字段 `gpu_bus_id` 写进本次配置；入口 `check_gpu_bus` 在预占前核对逻辑 0 号卡的 PCI bus id |
| `runs[].env.CUDA_VISIBLE_DEVICES` | `"0"` | a | 同上，运行时写入 |
| `runs[].env`（其余三项） | CUBLAS_WORKSPACE_CONFIG / CUDA_DEVICE_ORDER / PYTHONHASHSEED | e | 不变；另加 `PYTHONPATH`（裁定 2，经 `required_process_env` 由启动器设置） |
| `ledger.stage` / `cap_bytes` / `fixed_overhead_bytes` | autobot_training / 17179869184 / 0 | d | 本地预算模式无账本阶段 |
| `common.formal_stage_cap_bytes` / `decisions.formal_stage_cap_bytes` | 17179869184 | d | 账本阶段额度；formal 申请里仍写（load_formal_application 核它与配置一致），但目标机上无账本执行它 |
| `runs[].reservation` | 4294967296 | e | 241：作为本地预算配额 `local_budget.quota_bytes`（= `budget_reservation_bytes`） |
| `common.exp_name` | `cl107-formal-v3-s20261006` | a | 241 分段：`cl117-seg-241-s20261006`；formal 模板：null |
| `common.entry_code_sha256` | rev10 13 个文件 | a | rev11 13 个文件的实测 SHA |
| `mps_name` / `wait` / `caps` / `decisions`（其余）/ `rng_sources` / `batch` / `samples` / `target_epochs` | — | e | 不变（241 分段的 samples 为 0001 根 15,772） |

## 3. 启动 payload（PAYLOAD.json `payload_fields`）

| 字段 | 243 值 | 类 | 目标机做法 |
|---|---|---|---|
| `hostname` | `newslab-server243` | a | 241：`newslab-server-241`（CL120 原文） |
| `python` / `interpreter` / `project_root` | `/mnt/disk1/...` | a | `<T>/...` |
| `deploy.dir` / `write_domain` | `/mnt/disk1/.../task_CL107_formal_v3` | a | 目标机新目录 |
| `ledger.socket` / `floor_bytes` 4,000,000,000,000 / `deploy_ceiling_bytes` | 243 账本 | d | 本地预算模式：`free_floor_bytes`（241 = 50,000,000,000，依据 CL116 守护阈值）替代 4 TB 地板 |
| `roots[].h5_dir`、`roots[].basis.path` | 同第 1 节 | a / c | 同第 1 节 |
| `gpu_target` | 同第 2 节 | a | 同第 2 节 |
| `logind`（/etc/systemd/... 路径）、`mps_name`、`caps`、`settle_s` | — | e | 系统路径，不随主机根变 |
| `run_reservations` | 4 GiB | d | 账本预占；本地模式只作配额 |
| `static.formal_application.json` | 绑 243 run 行 | a | formal：按目标机重新生成；segment 不用 |
| `static.FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` | d847c1c5… | c | 原字节部署到目标机 `<deploy>/frozen/`（即 basis） |

## 4. rev10 入口（13 个文件）中的 243 绑定

| 位置 | 内容 | 类 | 说明 |
|---|---|---|---|
| 全部 13 个文件 | 无 `/mnt/` 字面路径、无 bus id 字面值（`grep` 实测） | e | 路径全部来自配置 |
| `entry_budget.FOUR_TB_FLOOR` | 4,000,000,000,000 B 全局地板 | d | 账本模式原样；本地预算模式用后端的 `floor_bytes`（rev11 `BudgetGuard.floor_bytes()`） |
| `entry_budget.backend_for` → `entry_ledger.backend_from_values` | 账本 RPC（unix socket） | d | `local_budget` 非 null 时改用 `LocalBudgetBackend`；null 时 rev10 原路 |
| `entry_ledger`（stage、check_application、TrainingLedgerBackend、read_worker_identity） | 账本语义 | d | 本地模式不调用；`load_formal_application` 只读申请文件，formal 分支仍用 |
| `train_entry.load_parents` → `backend.status()` | 父根账本状态 | d | 本地后端无 status，跳过（恢复流程的偏离） |
| `base_dataset` 内 h5_path（经 file_list.pkl） | `/mnt/disk1/.../0.h5` | b | `entry_samples.map_h5_paths` |
| `entry_determinism.ENV_WHITELIST` 含 PYTHONPATH | — | e | 使 PYTHONPATH 可经 required_process_env 设置与记录 |
| `entry_env.ACCEPTED_PTH` / editable finder 内 `/mnt/disk1/...repos` 映射 | 环境文件 | e | 不改环境文件（裁定 2）；finder 指向不存在的 243 路径，靠 PYTHONPATH 让 PathFinder 先找到拷贝的仓库（CL120 实测可导入） |

## 5. formal job 与启动工具中的 243 绑定（本任务不改这些工具，只归类）

| 文件:位置 | 内容 | 类 | 说明 |
|---|---|---|---|
| `run_formal.py:64` `P` | `/mnt/disk1/thsxw/unitraj_av2_v1` | a | 生成器常量；rev11 由 make_payload_rev11 的 `T241` / `${project_root}` 取代 |
| `run_formal.py:72` `GPU_ENV` | CUDA_VISIBLE_DEVICES "0" 等 | a | 运行时选卡写入 |
| `run_formal.py:74` `GPU_TARGET` | bus `00000000:01:00.0` | a | 同第 2 节 |
| `job_formal.py` `read_status`/`ledger_problems`/`ledger_after` | 账本 socket | d | 目标机无账本；formal 上 241/139 前需要无账本的作业版本（未决事项） |
| `job_formal.py` `card_check` | 读 payload `gpu_target` | a | 值由 payload 给 |
| `job_formal.py` `run_config` | 部署目录下 frozen/configs | a | 部署目录由 payload 给 |
| `job_formal.py` `event_problems` 种子/numpy 核对 | seeded 与 shuffle 前 numpy 状态相等 | e | data_order_seed≠seed 时此核对必然不等，formal 作业需随 D2 裁定改（未决事项） |
| `remote_formal_start.py` `check_ledger` | 账本 status、地板 4 TB | d | 目标机无账本 |
| `remote_formal_start.py` `read_frozen` 中 `opens != {h5_dir + "/0.h5"}` | file_list 行打开的文件 = 243 路径 | b | 目标机工具须按 243 原路径核对（file_list 未改），映射后的核对由入口做；241 分段工具 `sandbox/seg_tool.py frozen` 即如此 |
| `remote_formal_start.py` `check_logind` | /etc/systemd 读 | e | 系统路径 |
| `run_formal_status.py` / 状态读取 | 243 主机、路径 | a | 目标机另写读取工具 |

## 6. 无法归类的项

无（脚本对 158 行逐行套规则，0 行无规则、0 行多规则）。
